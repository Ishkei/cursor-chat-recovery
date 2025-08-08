# Cursor Chat History Recovery Guide

## Overview

This guide helps you recover lost chat history from Cursor's workspace storage using two powerful tools:

1. **`export_chats.py`** - Searches through Cursor's SQLite databases
2. **`clean_history.js`** - Processes and cleans the exported data

## Quick Start

### 1. Setup
```bash
# Install Node.js dependencies
npm install

# Test the tools
python3 test_tools.py
```

### 2. Export Chat History
```bash
# Basic search
python3 export_chats.py --keywords "your project keywords"

# Advanced search with date range
python3 export_chats.py \
  --keywords "survey bot python implementation" \
  --start-date 2024-01-01 \
  --end-date 2024-01-31 \
  --output my_project_chats.json
```

### 3. Clean and Process
```bash
# Process exported data
node clean_history.js process exported_chats/chat_export_*.json \
  --keywords "survey,bot,python" \
  --min-length 50 \
  --output-prefix my_project
```

## Detailed Workflow

### Step 1: Identify What You're Looking For

Before starting the recovery process, think about:

1. **Project-specific terms:**
   - Your project name
   - Key features you were working on
   - Technology stack (Python, React, Node.js, etc.)

2. **Implementation details:**
   - Function names
   - Class names
   - API endpoints
   - Database schemas

3. **Time period:**
   - When you were working on the lost code
   - Recent debugging sessions
   - Feature development timeline

### Step 2: Multi-Pass Search Strategy

#### First Pass - Broad Search
```bash
python3 export_chats.py \
  --keywords "survey bot" \
  --start-date 2024-01-01 \
  --output broad_search.json
```

#### Second Pass - Code-Focused Search
```bash
python3 export_chats.py \
  --keywords "function class implementation database" \
  --start-date 2024-01-01 \
  --output code_search.json
```

#### Third Pass - Error/Debug Search
```bash
python3 export_chats.py \
  --keywords "error bug fix debug issue" \
  --start-date 2024-01-01 \
  --output debug_search.json
```

### Step 3: Process and Clean Results

#### Process Broad Results
```bash
node clean_history.js process exported_chats/broad_search.json \
  --keywords "survey,bot,python" \
  --output-prefix broad
```

#### Process Code-Focused Results
```bash
node clean_history.js process exported_chats/code_search.json \
  --keywords "function,class,implementation,database" \
  --min-length 100 \
  --output-prefix code
```

#### Process Debug Results
```bash
node clean_history.js process exported_chats/debug_search.json \
  --keywords "error,bug,fix,debug" \
  --output-prefix debug
```

### Step 4: Analyze Results

Check the `cleaned_chats/` directory for:

1. **`*_conversations.txt`** - Human-readable conversations
2. **`*_code_snippets.txt`** - Extracted code snippets
3. **`*_summary.json`** - Processing statistics

### Step 5: Reconstruct Your Work

#### From Conversations:
- Look for implementation discussions
- Find code review comments
- Identify debugging sessions
- Extract feature requirements

#### From Code Snippets:
- Identify function implementations
- Find class definitions
- Extract configuration examples
- Recover API endpoints

#### From Both:
- Match conversations with code snippets by timestamp
- Reconstruct implementation flow
- Identify missing pieces
- Recreate the development process

## Effective Search Strategies

### Project-Specific Keywords
```
# For a survey bot project
--keywords "survey bot python flask database"

# For a web application
--keywords "react frontend backend api"

# For a data analysis project
--keywords "pandas numpy matplotlib analysis"
```

### Implementation Keywords
```
# Code structure
--keywords "function class method implementation"

# Database work
--keywords "database schema migration sql"

# API development
--keywords "endpoint route api authentication"

# Configuration
--keywords "config settings environment variables"
```

### Debug Keywords
```
# Error handling
--keywords "error exception bug fix debug"

# Performance issues
--keywords "slow performance optimization"

# Integration issues
--keywords "connection timeout integration"
```

## Advanced Techniques

### Time-Based Filtering
```bash
# Recent work (last week)
python3 export_chats.py \
  --keywords "your keywords" \
  --start-date $(date -d '7 days ago' +%Y-%m-%d)

# Specific time period
python3 export_chats.py \
  --keywords "your keywords" \
  --start-date 2024-01-15 \
  --end-date 2024-01-22
```

### Content Length Filtering
```bash
# Only substantial conversations
node clean_history.js process file.json --min-length 100

# Include all content
node clean_history.js process file.json --min-length 1
```

### Multiple Output Formats
```bash
# Process with custom prefix
node clean_history.js process file.json \
  --output-prefix my_project \
  --keywords "relevant,keywords"
```

## Troubleshooting

### No Results Found
1. **Try broader keywords:**
   ```bash
   python3 export_chats.py --keywords "python"
   ```

2. **Remove date restrictions:**
   ```bash
   python3 export_chats.py --keywords "your keywords"
   ```

3. **Check workspace storage:**
   ```bash
   python3 test_tools.py
   ```

### Too Many Results
1. **Add more specific keywords:**
   ```bash
   python3 export_chats.py --keywords "specific function name"
   ```

2. **Narrow date range:**
   ```bash
   python3 export_chats.py \
     --keywords "your keywords" \
     --start-date 2024-01-20 \
     --end-date 2024-01-25
   ```

3. **Use content length filtering:**
   ```bash
   node clean_history.js process file.json --min-length 50
   ```

### Database Access Errors
1. **Close Cursor completely**
2. **Check file permissions**
3. **Verify SQLite database integrity**

## File Structure

```
.
├── export_chats.py          # Python export script
├── clean_history.js         # Node.js cleaning script
├── test_tools.py           # Testing script
├── example_workflow.sh     # Example workflow
├── package.json           # Node.js dependencies
├── README_recovery.md     # Detailed documentation
├── RECOVERY_GUIDE.md     # This guide
├── exported_chats/        # Raw exported data
└── cleaned_chats/         # Processed data
```

## Output Files Explained

### From export_chats.py:
- `exported_chats/chat_export_YYYYMMDD_HHMMSS.json`
  - Raw data from Cursor's databases
  - Contains all matching chat entries
  - Preserves original structure

### From clean_history.js:
- `cleaned_chats/*_conversations.json`
  - Cleaned conversation data
  - Markdown formatting removed
  - Structured for analysis

- `cleaned_chats/*_code_snippets.json`
  - Extracted code blocks
  - Preserved with context
  - Ready for reconstruction

- `cleaned_chats/*_conversations.txt`
  - Human-readable format
  - Easy to scan through
  - Good for manual review

- `cleaned_chats/*_code_snippets.txt`
  - Code-focused view
  - Timestamped entries
  - Ready for copy-paste

## Best Practices

1. **Start broad, then narrow down**
2. **Use multiple search passes**
3. **Save intermediate results**
4. **Review both conversations and code snippets**
5. **Cross-reference timestamps**
6. **Document what you find**

## Security Notes

- All processing happens locally
- No data is sent to external services
- Exported files contain your chat data
- Handle exported files with care
- Delete sensitive files when done

## Getting Help

If you encounter issues:

1. Run `python3 test_tools.py` to diagnose problems
2. Check the troubleshooting section above
3. Try different search parameters
4. Verify Cursor installation and usage
5. Ensure proper file permissions

The tools are designed to be safe and non-destructive, but always backup important data before running recovery tools.
