#!/usr/bin/env python3
"""
Test script to verify the chat recovery tools work correctly.
"""

import os
import sys
from pathlib import Path

def test_workspace_storage_path():
    """Test if we can find Cursor's workspace storage directory."""
    home = Path.home()
    
    # Check different possible paths
    possible_paths = [
        home / "Library/Application Support/Cursor/User/workspaceStorage",  # macOS
        home / "AppData/Roaming/Cursor/User/workspaceStorage",  # Windows
        home / ".config/Cursor/User/workspaceStorage",  # Linux
    ]
    
    print("Testing Cursor workspace storage paths:")
    for path in possible_paths:
        if path.exists():
            print(f"✓ Found: {path}")
            
            # Check for state.vscdb files
            state_files = list(path.glob("*/state.vscdb"))
            print(f"  Found {len(state_files)} state.vscdb files")
            
            if state_files:
                print("  Sample workspace directories:")
                for state_file in state_files[:3]:  # Show first 3
                    workspace_name = state_file.parent.name
                    print(f"    - {workspace_name}")
            
            return path
        else:
            print(f"✗ Not found: {path}")
    
    print("\nNo Cursor workspace storage found!")
    print("Make sure Cursor is installed and has been used.")
    return None

def test_python_script():
    """Test if the export_chats.py script can be imported."""
    try:
        # Add current directory to path
        sys.path.insert(0, os.getcwd())
        
        # Try to import the script
        import export_chats
        print("✓ export_chats.py script is valid")
        return True
    except ImportError as e:
        print(f"✗ Error importing export_chats.py: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_node_dependencies():
    """Test if Node.js dependencies are installed."""
    try:
        import subprocess
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ Node.js version: {result.stdout.strip()}")
        else:
            print("✗ Node.js not found")
            return False
    except Exception as e:
        print(f"✗ Error checking Node.js: {e}")
        return False
    
    try:
        # Check if package.json exists
        if Path("package.json").exists():
            print("✓ package.json found")
        else:
            print("✗ package.json not found")
            return False
        
        # Check if node_modules exists
        if Path("node_modules").exists():
            print("✓ node_modules found")
        else:
            print("✗ node_modules not found - run 'npm install'")
            return False
        
        return True
    except Exception as e:
        print(f"✗ Error checking Node.js dependencies: {e}")
        return False

def main():
    """Run all tests."""
    print("=== Cursor Chat Recovery Tools Test ===\n")
    
    # Test 1: Check workspace storage
    print("Test 1: Checking Cursor workspace storage...")
    workspace_path = test_workspace_storage_path()
    print()
    
    # Test 2: Check Python script
    print("Test 2: Checking Python script...")
    python_ok = test_python_script()
    print()
    
    # Test 3: Check Node.js dependencies
    print("Test 3: Checking Node.js dependencies...")
    node_ok = test_node_dependencies()
    print()
    
    # Summary
    print("=== Test Summary ===")
    if workspace_path:
        print("✓ Workspace storage: Found")
    else:
        print("✗ Workspace storage: Not found")
    
    if python_ok:
        print("✓ Python script: Valid")
    else:
        print("✗ Python script: Invalid")
    
    if node_ok:
        print("✓ Node.js dependencies: Installed")
    else:
        print("✗ Node.js dependencies: Missing")
    
    print()
    
    if workspace_path and python_ok and node_ok:
        print("🎉 All tests passed! You can now use the recovery tools.")
        print("\nNext steps:")
        print("1. Run: python3 export_chats.py --keywords 'your keywords'")
        print("2. Run: node clean_history.js process exported_chats/*.json")
    else:
        print("❌ Some tests failed. Please fix the issues above before proceeding.")
        
        if not workspace_path:
            print("\nTo fix workspace storage issues:")
            print("- Make sure Cursor is installed")
            print("- Open Cursor and create/use some workspaces")
            print("- Check if the path exists manually")
        
        if not node_ok:
            print("\nTo fix Node.js issues:")
            print("- Install Node.js from https://nodejs.org/")
            print("- Run: npm install")

if __name__ == "__main__":
    main()
