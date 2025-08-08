# Changelog

All notable changes to the Cursor Chat Recovery Tools project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial release of Cursor Chat Recovery Tools
- Python script for exporting chat data from Cursor's workspace storage
- Node.js script for cleaning and processing exported chat data
- Comprehensive documentation and guides
- Cross-platform support (macOS, Windows, Linux)
- Multi-pass search strategy for effective recovery
- Code snippet extraction from conversations
- Markdown cleaning and formatting
- Multiple output formats (JSON, TXT)
- Testing and validation tools

### Features
- **export_chats.py**: Searches through Cursor's SQLite databases
  - Keyword-based filtering
  - Date range filtering
  - Cross-workspace search
  - Automatic workspace detection
  - Safe read-only access

- **clean_history.js**: Processes and cleans exported data
  - Conversation filtering by relevance
  - Code snippet extraction
  - Markdown formatting cleanup
  - Multiple output formats
  - Summary statistics

- **test_tools.py**: Validates tool functionality
  - Workspace storage detection
  - Python script validation
  - Node.js dependency checking
  - Cross-platform compatibility testing

### Documentation
- **README.md**: Main project overview and quick start guide
- **README_recovery.md**: Detailed usage instructions
- **RECOVERY_GUIDE.md**: Comprehensive recovery strategies
- **CONTRIBUTING.md**: Contribution guidelines
- **LICENSE**: MIT License
- **CHANGELOG.md**: Version history

### Utilities
- **example_workflow.sh**: Complete workflow demonstration
- **package.json**: Node.js dependencies and scripts
- **.gitignore**: Proper file exclusions for Git

## [1.0.0] - 2025-08-08

### Added
- Initial release of Cursor Chat Recovery Tools
- Complete toolkit for recovering lost chat history from Cursor
- Cross-platform support for macOS, Windows, and Linux
- Comprehensive documentation and guides
- Safe, read-only access to Cursor's workspace storage
- Multiple search strategies for effective recovery
- Code snippet extraction and conversation cleaning
- Multiple output formats for easy analysis

### Technical Features
- Python 3.6+ compatibility with built-in modules only
- Node.js 14+ support for advanced processing
- SQLite database access for Cursor workspace storage
- JSON and text output formats
- Command-line interface with comprehensive options
- Error handling and validation
- Privacy-focused local processing only

### Security & Privacy
- Local processing only - no data sent to external services
- Read-only access to Cursor's storage
- Safe and non-destructive operation
- Personal data handling with care instructions

---

## Version History

### v1.0.0 (2025-08-08)
- **Initial Release**: Complete toolkit for Cursor chat recovery
- **Core Features**: Export, clean, and process chat history
- **Documentation**: Comprehensive guides and examples
- **Cross-Platform**: Support for macOS, Windows, and Linux
- **Security**: Local-only processing with privacy focus

---

## Contributing

To add entries to this changelog:

1. **For new features**: Add under `### Added`
2. **For bug fixes**: Add under `### Fixed`
3. **For changes**: Add under `### Changed`
4. **For deprecations**: Add under `### Deprecated`
5. **For removals**: Add under `### Removed`
6. **For security fixes**: Add under `### Security`

### Format
```
### Added
- New feature description

### Fixed
- Bug fix description

### Changed
- Change description
```

### Version Numbers
- **Major.Minor.Patch** (e.g., 1.2.3)
- **Major**: Breaking changes
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes, backward compatible

---

## Links

- [GitHub Repository](https://github.com/yourusername/cursor-chat-recovery)
- [Issues](https://github.com/yourusername/cursor-chat-recovery/issues)
- [Releases](https://github.com/yourusername/cursor-chat-recovery/releases)
