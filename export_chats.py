#!/usr/bin/env python3
"""
Cursor Chat History Exporter
Searches through Cursor's workspace storage SQLite databases to find and export chat history.
"""

import sqlite3
import os
import json
import argparse
from datetime import datetime, timedelta
from pathlib import Path
import re
from typing import List, Dict, Any, Optional
import sys

class CursorChatExporter:
    def __init__(self, workspace_storage_path: Optional[str] = None):
        """Initialize the exporter with the workspace storage path."""
        if workspace_storage_path:
            self.workspace_storage_path = Path(workspace_storage_path)
        else:
            # Default paths for different operating systems
            home = Path.home()
            if sys.platform == "darwin":  # macOS
                self.workspace_storage_path = home / "Library/Application Support/Cursor/User/workspaceStorage"
            elif sys.platform == "win32":  # Windows
                self.workspace_storage_path = home / "AppData/Roaming/Cursor/User/workspaceStorage"
            else:  # Linux
                self.workspace_storage_path = home / ".config/Cursor/User/workspaceStorage"
        
        self.output_dir = Path("exported_chats")
        self.output_dir.mkdir(exist_ok=True)
    
    def find_state_files(self) -> List[Path]:
        """Find all state.vscdb files in the workspace storage directory."""
        state_files = []
        
        if not self.workspace_storage_path.exists():
            print(f"Workspace storage path not found: {self.workspace_storage_path}")
            return state_files
        
        for workspace_dir in self.workspace_storage_path.iterdir():
            if workspace_dir.is_dir():
                state_file = workspace_dir / "state.vscdb"
                if state_file.exists():
                    state_files.append(state_file)
        
        print(f"Found {len(state_files)} state.vscdb files")
        return state_files
    
    def search_chat_data(self, state_file: Path, keywords: List[str] = None, 
                        start_date: Optional[datetime] = None, 
                        end_date: Optional[datetime] = None) -> List[Dict[str, Any]]:
        """Search for chat data in a state.vscdb file."""
        results = []
        
        try:
            conn = sqlite3.connect(str(state_file))
            cursor = conn.cursor()
            
            # Get all table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            for table in tables:
                table_name = table[0]
                
                # Look for tables that might contain chat data
                if any(keyword in table_name.lower() for keyword in ['chat', 'conversation', 'message', 'history']):
                    try:
                        cursor.execute(f"SELECT * FROM {table_name}")
                        rows = cursor.fetchall()
                        
                        # Get column names
                        cursor.execute(f"PRAGMA table_info({table_name})")
                        columns = [col[1] for col in cursor.fetchall()]
                        
                        for row in rows:
                            row_dict = dict(zip(columns, row))
                            
                            # Convert row to string for keyword search
                            row_str = json.dumps(row_dict, default=str).lower()
                            
                            # Check if row contains any keywords
                            if keywords:
                                if not any(keyword.lower() in row_str for keyword in keywords):
                                    continue
                            
                            # Check date range if specified
                            if start_date or end_date:
                                row_date = self.extract_date_from_row(row_dict)
                                if row_date:
                                    if start_date and row_date < start_date:
                                        continue
                                    if end_date and row_date > end_date:
                                        continue
                            
                            results.append({
                                'table': table_name,
                                'workspace': state_file.parent.name,
                                'data': row_dict,
                                'timestamp': self.extract_date_from_row(row_dict)
                            })
                    
                    except sqlite3.Error as e:
                        print(f"Error reading table {table_name}: {e}")
                        continue
            
            conn.close()
            
        except sqlite3.Error as e:
            print(f"Error opening database {state_file}: {e}")
        
        return results
    
    def extract_date_from_row(self, row_dict: Dict[str, Any]) -> Optional[datetime]:
        """Extract date from a row dictionary."""
        # Look for common date fields
        date_fields = ['timestamp', 'created_at', 'date', 'time', 'created', 'updated']
        
        for field in date_fields:
            if field in row_dict:
                value = row_dict[field]
                if isinstance(value, (int, float)):
                    # Try to convert timestamp
                    try:
                        if value > 1e10:  # Unix timestamp in milliseconds
                            return datetime.fromtimestamp(value / 1000)
                        elif value > 1e9:  # Unix timestamp in seconds
                            return datetime.fromtimestamp(value)
                    except (ValueError, OSError):
                        continue
                elif isinstance(value, str):
                    # Try to parse date string
                    for fmt in ['%Y-%m-%d %H:%M:%S', '%Y-%m-%d', '%H:%M:%S']:
                        try:
                            return datetime.strptime(value, fmt)
                        except ValueError:
                            continue
        
        return None
    
    def export_results(self, results: List[Dict[str, Any]], filename: str = None):
        """Export search results to JSON file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"chat_export_{timestamp}.json"
        
        output_file = self.output_dir / filename
        
        # Prepare data for export
        export_data = {
            'export_timestamp': datetime.now().isoformat(),
            'total_results': len(results),
            'results': results
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, default=str)
        
        print(f"Exported {len(results)} results to {output_file}")
        return output_file
    
    def search_all_workspaces(self, keywords: List[str] = None, 
                            start_date: Optional[datetime] = None,
                            end_date: Optional[datetime] = None,
                            output_filename: str = None) -> Path:
        """Search all workspace databases and export results."""
        state_files = self.find_state_files()
        all_results = []
        
        for state_file in state_files:
            print(f"Searching {state_file.name}...")
            results = self.search_chat_data(state_file, keywords, start_date, end_date)
            all_results.extend(results)
            print(f"Found {len(results)} matches in {state_file.name}")
        
        return self.export_results(all_results, output_filename)

def parse_date(date_str: str) -> datetime:
    """Parse date string in various formats."""
    formats = [
        '%Y-%m-%d',
        '%Y-%m-%d %H:%M:%S',
        '%Y-%m-%dT%H:%M:%S',
        '%Y-%m-%dT%H:%M:%S.%f'
    ]
    
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    
    raise ValueError(f"Unable to parse date: {date_str}")

def main():
    parser = argparse.ArgumentParser(description='Export Cursor chat history from workspace storage')
    parser.add_argument('--workspace-path', help='Path to Cursor workspace storage directory')
    parser.add_argument('--keywords', nargs='+', help='Keywords to search for in chat data')
    parser.add_argument('--start-date', help='Start date for search (YYYY-MM-DD)')
    parser.add_argument('--end-date', help='End date for search (YYYY-MM-DD)')
    parser.add_argument('--output', help='Output filename for results')
    
    args = parser.parse_args()
    
    # Parse dates
    start_date = None
    end_date = None
    
    if args.start_date:
        start_date = parse_date(args.start_date)
    
    if args.end_date:
        end_date = parse_date(args.end_date)
    
    # Create exporter
    exporter = CursorChatExporter(args.workspace_path)
    
    # Perform search
    output_file = exporter.search_all_workspaces(
        keywords=args.keywords,
        start_date=start_date,
        end_date=end_date,
        output_filename=args.output
    )
    
    print(f"\nSearch completed! Results exported to: {output_file}")
    print("You can now use clean_history.js to process these results.")

if __name__ == "__main__":
    main()
