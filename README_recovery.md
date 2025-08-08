# Cursor Chat History Recovery Tools

This toolkit helps you recover lost chat history from Cursor's workspace storage. It consists of two main scripts:

1. **`export_chats.py`** - Searches through Cursor's SQLite databases to find and export chat data
2. **`clean_history.js`** - Processes and cleans the exported chat history

## Prerequisites

### Python Requirements
- Python 3.6+
- Built-in modules: `sqlite3`, `json`, `argparse`, `pathlib`, `datetime`

### Node.js Requirements
- Node.js 14+
- Install dependencies: `npm install`

## Quick Start

1. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

2. **Export chat history:**
   ```bash
   python3 export_chats.py --keywords "your project keywords" --start-date 2024-01-01
   ```

3. **Clean and process the exported data:**
   ```bash
   node clean_history.js process exported_chats/chat_export_*.json --keywords "relevant,keywords"
   ```

## Detailed Usage

### Step 1: Export Chat History

The `export_chats.py` script searches through Cursor's workspace storage databases for chat data.

#### Basic Usage:
```bash
python3 export_chats.py
```

#### Advanced Usage:
```bash
python3 export_chats.py \
  --keywords "survey bot python" \
  --start-date 2024-01-01 \
  --end-date 2024-01-31 \
  --output my_project_chats.json
```

#### Options:
- `--workspace-path`: Custom path to Cursor workspace storage (auto-detected by default)
- `--keywords`: Space-separated keywords to search for
- `--start-date`: Start date in YYYY-MM-DD format
- `--end-date`: End date in YYYY-MM-DD format
- `--output`: Custom output filename

### Step 2: Clean and Process Chat History

The `clean_history.js` script processes the exported data to filter, clean, and organize conversations.

#### Basic Usage:
```bash
node clean_history.js process exported_chats/chat_export_20240101_120000.json
```

#### Advanced Usage:
```bash
node clean_history.js process exported_chats/chat_export_20240101_120000.json \
  --keywords "survey,bot,python,implementation" \
  --min-length 50 \
  --output-prefix my_project
```

#### Options:
- `--keywords`: Comma-separated keywords to filter conversations
- `--min-length`: Minimum content length to include (default: 10)
- `--output-prefix`: Prefix for output files (default: "cleaned")

#### List Available Files:
```bash
node clean_history.js list
```

## Output Files

### From export_chats.py:
- `exported_chats/chat_export_YYYYMMDD_HHMMSS.json` - Raw exported data

### From clean_history.js:
- `cleaned_chats/cleaned_YYYY-MM-DDTHH-MM-SS_conversations.json` - Cleaned conversations
- `cleaned_chats/cleaned_YYYY-MM-DDTHH-MM-SS_code_snippets.json` - Extracted code snippets
- `cleaned_chats/cleaned_YYYY-MM-DDTHH-MM-SS_summary.json` - Processing summary
- `cleaned_chats/cleaned_YYYY-MM-DDTHH-MM-SS_conversations.txt` - Human-readable conversations
- `cleaned_chats/cleaned_YYYY-MM-DDTHH-MM-SS_code_snippets.txt` - Human-readable code snippets

## Search Strategy Guide

### Effective Search Terms

1. **Project-specific terms:**
   - Your project name
   - Key functionality words
   - Technology stack terms (Python, Node.js, React, etc.)

2. **Implementation-related terms:**
   - "function", "class", "method", "implementation"
   - "error", "bug", "fix", "debug"
   - "API", "endpoint", "database", "config"

3. **Time-based filtering:**
   - Use date ranges to focus on recent work
   - Start with broad ranges, then narrow down

### Multi-Pass Search Strategy

1. **First Pass - Broad Search:**
   ```bash
   python3 export_chats.py --keywords "survey bot" --start-date 2024-01-01
   ```

2. **Second Pass - Refined Search:**
   ```bash
   python3 export_chats.py --keywords "python implementation database" --start-date 2024-01-15
   ```

3. **Third Pass - Specific Features:**
   ```bash
   python3 export_chats.py --keywords "API endpoint authentication" --start-date 2024-01-20
   ```

### Processing Strategy

1. **Initial Processing:**
   ```bash
   node clean_history.js process exported_chats/chat_export_*.json --keywords "survey,bot"
   ```

2. **Code-Focused Processing:**
   ```bash
   node clean_history.js process exported_chats/chat_export_*.json --keywords "function,class,implementation" --min-length 100
   ```

3. **Error/Debug Processing:**
   ```bash
   node clean_history.js process exported_chats/chat_export_*.json --keywords "error,bug,fix,debug"
   ```

## Reconstructing Lost Work

### From Conversations:
1. Look for implementation discussions
2. Find code review comments
3. Identify debugging sessions
4. Extract feature requirements

### From Code Snippets:
1. Identify function implementations
2. Find class definitions
3. Extract configuration examples
4. Recover API endpoints

### From Both:
1. Match conversations with code snippets by timestamp
2. Reconstruct implementation flow
3. Identify missing pieces
4. Recreate the development process

## Troubleshooting

### Common Issues:

1. **No results found:**
   - Try broader keywords
   - Check date ranges
   - Verify workspace storage path

2. **Too many results:**
   - Add more specific keywords
   - Narrow date ranges
   - Use min-length filter

3. **Database access errors:**
   - Ensure Cursor is closed
   - Check file permissions
   - Verify SQLite database integrity

### Debug Commands:

```bash
# Check available workspaces
python3 export_chats.py --workspace-path /path/to/cursor/storage

# List exported files
node clean_history.js list

# Test with minimal filtering
node clean_history.js process file.json --min-length 1
```

## File Structure

```
.
├── export_chats.py          # Python script to export chat data
├── clean_history.js         # Node.js script to clean chat data
├── package.json            # Node.js dependencies
├── README_recovery.md      # This file
├── exported_chats/         # Directory for exported data
└── cleaned_chats/          # Directory for processed data
```

## Security Notes

- The scripts only read data from Cursor's storage
- No data is sent to external services
- All processing happens locally
- Exported files contain your chat data - handle with care

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Verify your Cursor installation path
3. Ensure you have proper permissions
4. Try with different search parameters

The tools are designed to be safe and non-destructive, but always backup important data before running recovery tools.
