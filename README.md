# 🧹 UNCLE - Ultimate Mac System Cleaner

A comprehensive Python-based system cleaner for macOS that intelligently detects and removes cache files, junk files, and helps identify large directories consuming disk space. Features animated loading indicators and interactive file selection for safe cleanup operations.

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- 🔍 **Intelligent Scanning**: Automatically detects cache files, temporary files, and system junk
- 📊 **Size Analysis**: Shows file and folder sizes in human-readable format (KB, MB, GB)
- 🎬 **Animated Interface**: Beautiful loading animations with real-time progress updates
- ⚡ **Interactive Selection**: Choose exactly which files to delete with flexible selection options
- 🛡️ **Safe Deletion**: Confirmation prompts and error handling to prevent accidental data loss
- 📁 **Comprehensive Coverage**: Scans major system locations and user directories
- 🎯 **Pattern Matching**: Finds common junk files like .DS_Store, Thumbs.db, and temporary files

## 🎯 What It Finds

### Cache Files
- `~/Library/Caches` - Application caches
- `~/Library/Logs` - System and application logs
- `~/Library/Application Support/CrashReporter` - Crash reports
- `~/Library/Saved Application State` - App state files
- `~/Library/Containers` - Sandboxed app data
- `/var/log` - System logs
- `/tmp` and `/private/var/tmp` - Temporary files

### Junk Files
- `.DS_Store` - macOS folder metadata files
- `Thumbs.db` - Windows thumbnail cache files
- `desktop.ini` - Windows folder configuration files
- `*.tmp`, `*.log`, `*.cache` - Temporary and cache files
- `*.old`, `*.bak`, `*.swp` - Backup and swap files

### Large Directories
- Downloads folder
- Desktop files
- Documents, Movies, Music, Pictures
- Applications folder
- System caches (when accessible)

## 🚀 Quick Start

### Prerequisites

- **macOS** (macOS 10.12 or later recommended)
- **Python 3.6+** (comes pre-installed on macOS)

### Installation

1. **Clone or download the script:**
   ```bash
   git clone <repository-url>
   cd ultimate-cleaner
   ```
   
   Or download `mac_cleaner.py` directly to your desired folder.

2. **Make the script executable:**
   ```bash
   chmod +x mac_cleaner.py
   ```

### Usage

**Run the cleaner:**
```bash
python3 mac_cleaner.py
```

**Alternative execution:**
```bash
./mac_cleaner.py
```

## 📖 How to Use

### Step-by-Step Guide

1. **Launch the Script**
   ```bash
   python3 mac_cleaner.py
   ```

2. **Watch the Animated Scanning Process**
   - Cache files scanning with spinner animation
   - Junk file hunting with progress bar
   - Directory analysis with dots animation

3. **Review the Results**
   Each category shows items sorted by size (largest first):
   ```
   ==================== CACHE FILES ====================
     1. [DIR ] 2.3 GB - /Users/username/Library/Caches/com.apple.Safari
     2. [FILE]  145.2 MB - /Users/username/Library/Logs/DiagnosticReports
     3. [DIR ]   89.1 MB - /Users/username/Library/Caches/com.spotify.client
   ```

4. **Select Items to Delete**
   Choose items using various selection methods:
   - **Individual items**: `1,3,5`
   - **Range**: `1-5`
   - **All items**: `all`
   - **Skip category**: Press Enter

5. **Confirm Deletion**
   Review the items to be deleted and confirm with `yes` or `y`

6. **View Summary**
   See how many files were deleted and disk space freed

## 🎮 Selection Examples

```bash
# Select specific items
Your selection: 1,3,7

# Select a range
Your selection: 1-5

# Select multiple ranges and individual items
Your selection: 1-3,7,9-12

# Delete everything in this category
Your selection: all

# Skip this category
Your selection: [Press Enter]
```

## 🔧 Dependencies

### Built-in Python Modules
The script uses only Python standard library modules:

- `os` - Operating system interface
- `sys` - System-specific parameters
- `shutil` - High-level file operations  
- `pathlib` - Object-oriented filesystem paths
- `threading` - Thread-based parallelism (for animations)
- `time` - Time-related functions (for animations)
- `typing` - Type hints support

### System Requirements

- **Python 3.6+** (for f-string support and pathlib)
- **macOS** (Darwin platform detection)
- **Terminal/Console** (for animation display)

**No external dependencies required!** ✨

## ⚠️ Safety Features

- **Platform Check**: Only runs on macOS systems
- **Permission Handling**: Gracefully handles permission errors
- **Confirmation Prompts**: Always asks before deleting files
- **Error Recovery**: Continues operation even if some files can't be deleted
- **Root Warning**: Displays warning when running as root user
- **Path Validation**: Verifies file existence before deletion

## 🎨 Animation Styles

The script features three different animation styles:

- **Spinner** (`⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏`) - General scanning operations
- **Dots** (`🔍 Loading...`) - Directory analysis  
- **Progress Bar** (`📁 Loading [████████░░]`) - File operations

## 📊 Output Examples

### Cache Files Detection
```
=============== CACHE FILES ===============
  1. [DIR ]   1.2 GB - /Users/john/Library/Caches/com.apple.Safari
  2. [DIR ] 456.7 MB - /Users/john/Library/Caches/com.spotify.client
  3. [FILE]  23.4 MB - /Users/john/Library/Logs/app.log
```

### Deletion Summary
```
Summary:
Deleted: 15 items
Space freed: 2.1 GB
```

## 🛡️ Security Considerations

- **Review before deletion**: Always check what files will be deleted
- **Backup important data**: Consider backing up important files first
- **Avoid running as root**: Run with your regular user account when possible
- **Test on non-critical systems**: Try the script on a test system first

## 🔧 Customization

You can modify the script behavior by editing these variables in `mac_cleaner.py`:

```python
# Add more cache locations
self.cache_locations = [
    "~/Library/Caches",
    "~/Your/Custom/Cache/Path"  # Add custom paths
]

# Add more junk file patterns
self.junk_patterns = [
    ".DS_Store",
    "*.your_custom_extension"  # Add custom patterns
]
```

## 🐛 Troubleshooting

### Common Issues

**Permission Denied Errors**
```bash
# Some system directories require elevated permissions
# The script will skip these safely and continue
```

**Script Won't Run**
```bash
# Make sure you have Python 3.6+
python3 --version

# Make the script executable
chmod +x mac_cleaner.py
```

**No Items Found**
```bash
# This is normal if your system is already clean
# The script will show "No [category] found" messages
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## ⭐ Support

If you find this tool helpful, please consider:
- ⭐ Starring the repository
- 🐛 Reporting bugs or issues
- 💡 Suggesting new features
- 🔄 Sharing with others

---

**⚠️ Disclaimer**: This tool modifies your file system. While it includes safety features, always backup important data before running system cleanup tools. Use at your own risk.
