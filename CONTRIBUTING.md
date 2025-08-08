# Contributing to Cursor Chat Recovery Tools

Thank you for your interest in contributing to the Cursor Chat Recovery Tools! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Issues

Before creating an issue, please:

1. **Check existing issues** - Search for similar issues that might already be reported
2. **Test the latest version** - Make sure you're using the most recent code
3. **Provide detailed information** - Include:
   - Your operating system and version
   - Python and Node.js versions
   - Cursor version
   - Steps to reproduce the issue
   - Error messages (if any)

### Suggesting Features

When suggesting new features:

1. **Check existing features** - The feature might already be implemented
2. **Explain the use case** - Why would this feature be useful?
3. **Provide examples** - How would you use this feature?

### Code Contributions

#### Prerequisites

- Python 3.6+
- Node.js 14+
- Git

#### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/cursor-chat-recovery.git
   cd cursor-chat-recovery
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Test the installation**
   ```bash
   python3 test_tools.py
   ```

#### Making Changes

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Update documentation if needed

3. **Test your changes**
   ```bash
   # Test the Python script
   python3 test_tools.py
   
   # Test the Node.js script
   node clean_history.js --help
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Provide a clear description of your changes
   - Include any relevant issue numbers
   - Add screenshots if applicable

## 📋 Code Style Guidelines

### Python Code
- Use Python 3.6+ syntax
- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Add docstrings for functions and classes

### JavaScript/Node.js Code
- Use ES6+ features
- Follow standard JavaScript conventions
- Use meaningful variable names
- Add JSDoc comments for functions

### General Guidelines
- Keep functions focused and small
- Use descriptive variable and function names
- Add comments for complex logic
- Handle errors gracefully
- Test your changes thoroughly

## 🧪 Testing

### Running Tests
```bash
# Test the tools
python3 test_tools.py

# Test export functionality
python3 export_chats.py --help

# Test cleaning functionality
node clean_history.js --help
```

### Testing Checklist
- [ ] Tools work on your operating system
- [ ] Export script can find Cursor workspaces
- [ ] Cleaning script processes data correctly
- [ ] No new errors or warnings
- [ ] Documentation is updated if needed

## 📚 Documentation

When contributing, please:

1. **Update relevant documentation** if you add new features
2. **Add examples** for new functionality
3. **Update README.md** if you change the interface
4. **Add comments** in the code for complex logic

## 🐛 Bug Reports

When reporting bugs, please include:

### Required Information
- **Operating System**: macOS/Windows/Linux version
- **Python Version**: `python3 --version`
- **Node.js Version**: `node --version`
- **Cursor Version**: Version number from Cursor
- **Steps to Reproduce**: Detailed steps
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Error Messages**: Any error output

### Optional Information
- **Screenshots**: If applicable
- **Log Files**: Any relevant logs
- **Workspace Information**: Type of project you're working with

## 🚀 Feature Requests

When requesting features, please include:

1. **Use Case**: Why do you need this feature?
2. **Expected Behavior**: How should it work?
3. **Examples**: How would you use it?
4. **Priority**: Is this critical, important, or nice-to-have?

## 📝 Pull Request Guidelines

### Before Submitting
- [ ] Code follows style guidelines
- [ ] Tests pass
- [ ] Documentation is updated
- [ ] No new warnings or errors
- [ ] Changes are focused and minimal

### Pull Request Template
```markdown
## Description
Brief description of your changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring

## Testing
- [ ] Tested on my system
- [ ] All tests pass
- [ ] No new warnings

## Checklist
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] Changes are minimal and focused
```

## 🏷️ Version Control

### Commit Message Format
```
Type: brief description

- Add: new feature
- Fix: bug fix
- Update: documentation or minor changes
- Refactor: code restructuring
- Test: adding or updating tests
```

### Examples
```
Add: support for custom workspace paths
Fix: handle empty database files gracefully
Update: improve error messages
Refactor: simplify date parsing logic
Test: add unit tests for export functionality
```

## 🤝 Community Guidelines

- **Be respectful** - Treat others with kindness
- **Be helpful** - Help others when you can
- **Be patient** - Maintainers are volunteers
- **Be constructive** - Provide helpful feedback

## 📞 Getting Help

If you need help contributing:

1. **Check the documentation** - README.md, RECOVERY_GUIDE.md
2. **Search existing issues** - Your question might already be answered
3. **Ask in issues** - Use the issue tracker for questions
4. **Be specific** - Provide details about your problem

## 🙏 Recognition

Contributors will be recognized in:
- The README.md file
- Release notes
- The project's GitHub contributors page

Thank you for contributing to the Cursor Chat Recovery Tools! 🎉
