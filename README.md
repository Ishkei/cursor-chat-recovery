# Cursor Chat Recovery Tools

A comprehensive toolkit for recovering lost chat history from Cursor's workspace storage. This tool helps you search through Cursor's SQLite databases to find and export chat conversations, then clean and organize the results.

## 🚀 Features

- **Search Cursor's workspace storage** for chat data across multiple workspaces
- **Filter by keywords, dates, and content** to find relevant conversations
- **Extract code snippets** from chat conversations
- **Clean markdown formatting** for better readability
- **Export in multiple formats** (JSON, TXT) for easy analysis
- **Cross-platform support** (macOS, Windows, Linux)

## 📋 Prerequisites

- **Python 3.6+** (uses built-in modules only)
- **Node.js 14+** (for processing and cleaning)
- **Cursor IDE** (to access workspace storage)

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/cursor-chat-recovery.git
   cd cursor-chat-recovery
   ```

2. **Install Node.js dependencies:**
   ```bash
   npm install
   ```

3. **Test the installation:**
   ```bash
   python3 test_tools.py
   ```

## 🎯 Quick Start

### 1. Export Chat History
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

### 2. Clean and Process Results
```bash
# Process exported data
node clean_history.js process exported_chats/chat_export_*.json \
  --keywords "survey,bot,python" \
  --min-length 50 \
  --output-prefix my_project
```

### 3. Review Results
Check the `cleaned_chats/` directory for:
- `*_conversations.txt` - Human-readable conversations
- `*_code_snippets.txt` - Extracted code snippets
- `*_summary.json` - Processing statistics

## 📁 Project Structure

```
cursor-chat-recovery/
├── 📄 Core Scripts:
│   ├── export_chats.py          # Python export script
│   ├── clean_history.js         # Node.js cleaning script
│   └── test_tools.py           # Testing script
│
├── 📚 Documentation:
│   ├── README.md               # This file
│   ├── README_recovery.md      # Detailed usage
│   └── RECOVERY_GUIDE.md      # Comprehensive guide
│
├── 🛠️ Utilities:
│   ├── example_workflow.sh     # Example workflow
│   └── package.json           # Node.js dependencies
│
├── 📦 Dependencies:
│   └── node_modules/           # Node.js packages
│
└── 📊 Output Directories:
    ├── exported_chats/         # Raw exported data
    └── cleaned_chats/          # Processed results
```

## 🔍 Search Strategies

### Multi-Pass Approach
1. **Broad search** - Project-specific terms
2. **Code-focused search** - Implementation details
3. **Debug search** - Error and troubleshooting conversations

### Example Commands
```bash
# First pass - broad search
python3 export_chats.py --keywords "survey bot python" --start-date 2024-01-01

# Second pass - code-focused
python3 export_chats.py --keywords "function class implementation database" --start-date 2024-01-01

# Third pass - debug-focused
python3 export_chats.py --keywords "error bug fix debug" --start-date 2024-01-01
```

## 📊 Output Files

### From `export_chats.py`:
- `exported_chats/chat_export_YYYYMMDD_HHMMSS.json` - Raw exported data

### From `clean_history.js`:
- `cleaned_chats/*_conversations.json` - Cleaned conversations
- `cleaned_chats/*_code_snippets.json` - Extracted code snippets
- `cleaned_chats/*_conversations.txt` - Human-readable conversations
- `cleaned_chats/*_code_snippets.txt` - Human-readable code snippets
- `cleaned_chats/*_summary.json` - Processing summary

## 🎯 Use Cases

- **Recover lost code implementations**
- **Find debugging conversations**
- **Reconstruct development workflows**
- **Extract code snippets from chat history**
- **Analyze project development timeline**

## 🔒 Security & Privacy

- **Local processing only** - No data sent to external services
- **Read-only access** - Only reads from Cursor's storage
- **Safe and non-destructive** - Doesn't modify original data
- **Personal data handling** - Exported files contain your chat data

## 🆘 Troubleshooting

### Common Issues

1. **No results found:**
   ```bash
   # Try broader keywords
   python3 export_chats.py --keywords "python"
   
   # Remove date restrictions
   python3 export_chats.py --keywords "your keywords"
   ```

2. **Database access errors:**
   - Close Cursor completely
   - Check file permissions
   - Verify SQLite database integrity

3. **Too many results:**
   ```bash
   # Add more specific keywords
   python3 export_chats.py --keywords "specific function name"
   
   # Use content length filtering
   node clean_history.js process file.json --min-length 50
   ```

### Debug Commands
```bash
# Test tools
python3 test_tools.py

# List exported files
node clean_history.js list

# Check workspace storage
python3 export_chats.py --workspace-path /path/to/cursor/storage
```

## 📚 Documentation

- **[RECOVERY_GUIDE.md](RECOVERY_GUIDE.md)** - Complete recovery workflow and strategies
- **[README_recovery.md](README_recovery.md)** - Detailed usage instructions
- **[example_workflow.sh](example_workflow.sh)** - Example workflow demonstration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This tool is designed to help recover lost chat history from Cursor's workspace storage. It only reads data and does not modify any original files. Always backup important data before running recovery tools.

The exported files contain your personal chat data - handle them with care and delete them when no longer needed.

## 🆘 Support

If you encounter issues:

1. Check the [troubleshooting section](#troubleshooting) above
2. Review the [documentation](#documentation) links
3. Open an [issue](https://github.com/yourusername/cursor-chat-recovery/issues) on GitHub
4. Ensure you have proper permissions and Cursor is properly installed

---

**Made with ❤️ for the Cursor community**
