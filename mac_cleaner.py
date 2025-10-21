#!/usr/bin/env python3
"""
Mac System Cleaner
Detects folders, cache files, and junk files with size information
Allows selective deletion of items
"""

import os
import sys
import shutil
from pathlib import Path
from typing import List, Dict, Tuple
import subprocess
import threading
import time

class LoadingAnimation:
    """Animated loading indicator for file scanning operations"""
    
    def __init__(self, message="Loading"):
        self.message = message
        self.running = False
        self.thread = None
        self.spinner_chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        self.dots_chars = [".", "..", "...", ""]
        self.bar_chars = ["█", "▉", "▊", "▋", "▌", "▍", "▎", "▏"]
        
    def _animate_spinner(self):
        """Spinner animation"""
        i = 0
        while self.running:
            char = self.spinner_chars[i % len(self.spinner_chars)]
            sys.stdout.write(f"\r{char} {self.message}")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
            
    def _animate_dots(self):
        """Dots animation"""
        i = 0
        while self.running:
            dots = self.dots_chars[i % len(self.dots_chars)]
            sys.stdout.write(f"\r🔍 {self.message}{dots}")
            sys.stdout.flush()
            time.sleep(0.5)
            i += 1
            
    def _animate_progress(self):
        """Progress bar animation"""
        i = 0
        while self.running:
            bar_length = 20
            filled = (i % (bar_length * 2))
            if filled > bar_length:
                filled = bar_length * 2 - filled
                
            bar = "█" * filled + "░" * (bar_length - filled)
            sys.stdout.write(f"\r📁 {self.message} [{bar}]")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
    
    def start(self, style="spinner"):
        """Start the animation"""
        if not self.running:
            self.running = True
            if style == "spinner":
                self.thread = threading.Thread(target=self._animate_spinner)
            elif style == "dots":
                self.thread = threading.Thread(target=self._animate_dots)
            elif style == "progress":
                self.thread = threading.Thread(target=self._animate_progress)
            else:
                self.thread = threading.Thread(target=self._animate_spinner)
                
            self.thread.daemon = True
            self.thread.start()
    
    def stop(self, final_message=""):
        """Stop the animation"""
        if self.running:
            self.running = False
            if self.thread:
                self.thread.join(timeout=0.5)
            sys.stdout.write(f"\r{' ' * 60}\r")  # Clear the line
            if final_message:
                print(final_message)
            sys.stdout.flush()

class MacCleaner:
    def __init__(self):
        self.home_dir = Path.home()
        self.scan_results = {}
        
        # Common cache and junk file locations on Mac
        self.cache_locations = [
            "~/Library/Caches",
            "~/Library/Logs",
            "~/Library/Application Support/CrashReporter",
            "~/Library/Saved Application State",
            "~/Library/Containers",
            "/var/log",
            "/tmp",
            "/private/var/tmp",
            "~/.Trash",
            "~/Downloads",
            "~/Desktop"
        ]
        
        # Common junk file patterns
        self.junk_patterns = [
            ".DS_Store",
            ".localized",
            "Thumbs.db",
            "desktop.ini",
            "*.tmp",
            "*.log",
            "*.cache",
            "*.old",
            "*.bak",
            "*.swp",
            "*~",
            "._.DS_Store"
        ]

    def get_folder_size(self, path: Path) -> int:
        """Calculate total size of a folder recursively"""
        total_size = 0
        try:
            if path.is_file():
                return path.stat().st_size
            
            for item in path.rglob('*'):
                if item.is_file():
                    try:
                        total_size += item.stat().st_size
                    except (OSError, IOError):
                        continue
        except (OSError, IOError, PermissionError):
            pass
        return total_size

    def format_size(self, size_bytes: int) -> str:
        """Convert bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} PB"

    def scan_directory(self, path: Path, max_depth: int = 3) -> Dict:
        """Scan directory and return items with sizes"""
        items = {}
        
        try:
            if not path.exists() or not path.is_dir():
                return items
            
            # Start animation
            animation = LoadingAnimation(f"Scanning {path.name}")
            animation.start("dots")
            
            try:
                for item in path.iterdir():
                    try:
                        if item.name.startswith('.') and item.name not in ['.Trash']:
                            continue
                            
                        # Update animation message for current item
                        animation.message = f"Analyzing {item.name[:20]}..."
                        
                        size = self.get_folder_size(item)
                        if size > 0:  # Only include items with size > 0
                            items[str(item)] = {
                                'size': size,
                                'type': 'directory' if item.is_dir() else 'file',
                                'path': item
                            }
                    except (OSError, IOError, PermissionError):
                        continue
            finally:
                # Stop animation
                animation.stop(f"✅ Scanned {path} - Found {len(items)} items")
                    
        except (OSError, IOError, PermissionError) as e:
            animation.stop(f"❌ Permission denied accessing {path}: {e}")
            
        return items

    def find_cache_files(self) -> Dict:
        """Find cache and temporary files"""
        cache_items = {}
        
        # Start overall animation
        animation = LoadingAnimation("Searching for cache files")
        animation.start("spinner")
        
        try:
            for location in self.cache_locations:
                path = Path(location).expanduser()
                if path.exists():
                    animation.message = f"Checking {path.name}"
                    items = self.scan_directory(path)
                    cache_items.update(items)
        finally:
            animation.stop(f"✅ Cache scan complete - Found {len(cache_items)} cache items")
                
        return cache_items

    def find_junk_files(self) -> Dict:
        """Find junk files by pattern matching"""
        junk_items = {}
        
        # Start animation
        animation = LoadingAnimation("Hunting for junk files")
        animation.start("progress")
        
        try:
            # Search in common locations for junk files
            search_paths = [
                self.home_dir,
                Path("/Applications"),
                Path("/Users")
            ]
            
            for search_path in search_paths:
                if not search_path.exists():
                    continue
                
                animation.message = f"Searching in {search_path.name}"
                    
                try:
                    for pattern in ['.DS_Store', 'Thumbs.db', 'desktop.ini']:
                        animation.message = f"Looking for {pattern} files"
                        for item in search_path.rglob(pattern):
                            try:
                                if item.is_file():
                                    size = item.stat().st_size
                                    junk_items[str(item)] = {
                                        'size': size,
                                        'type': 'file',
                                        'path': item
                                    }
                            except (OSError, IOError, PermissionError):
                                continue
                except (OSError, IOError, PermissionError):
                    continue
        finally:
            animation.stop(f"✅ Junk file search complete - Found {len(junk_items)} junk files")
                
        return junk_items

    def scan_all_directories(self) -> Dict:
        """Scan major directories on the system"""
        all_items = {}
        
        # Start animation
        animation = LoadingAnimation("Scanning major directories")
        animation.start("spinner")
        
        try:
            # Major directories to scan
            major_dirs = [
                self.home_dir / "Downloads",
                self.home_dir / "Desktop",
                self.home_dir / "Documents",
                self.home_dir / "Movies",
                self.home_dir / "Music",
                self.home_dir / "Pictures",
                Path("/Applications"),
                Path("/System/Library/Caches") if os.access("/System/Library/Caches", os.R_OK) else None
            ]
            
            for dir_path in major_dirs:
                if dir_path and dir_path.exists():
                    animation.message = f"Scanning {dir_path.name}"
                    items = self.scan_directory(dir_path, max_depth=2)
                    all_items.update(items)
        finally:
            animation.stop(f"✅ Directory scan complete - Found {len(all_items)} items")
                
        return all_items

    def display_results(self, items: Dict, category: str):
        """Display scan results in a formatted way"""
        if not items:
            print(f"\nNo {category} found.")
            return
            
        print(f"\n{'='*20} {category.upper()} {'='*20}")
        
        # Sort by size (largest first)
        sorted_items = sorted(items.items(), key=lambda x: x[1]['size'], reverse=True)
        
        for i, (path, info) in enumerate(sorted_items, 1):
            size_str = self.format_size(info['size'])
            type_str = info['type'].upper()
            print(f"{i:3d}. [{type_str:4s}] {size_str:>10s} - {path}")
            
        return sorted_items

    def select_items_to_delete(self, sorted_items: List) -> List:
        """Allow user to select items for deletion"""
        if not sorted_items:
            return []
            
        print(f"\nEnter numbers of items to delete (e.g., '1,3,5' or '1-5' or 'all'):")
        print("Press Enter to skip deletion for this category.")
        
        try:
            selection = input("Your selection: ").strip()
            
            if not selection:
                return []
                
            if selection.lower() == 'all':
                return [item[1]['path'] for item in sorted_items]
                
            selected_indices = []
            
            # Parse selection
            for part in selection.split(','):
                part = part.strip()
                if '-' in part:
                    start, end = map(int, part.split('-'))
                    selected_indices.extend(range(start, end + 1))
                else:
                    selected_indices.append(int(part))
                    
            # Convert to paths
            selected_paths = []
            for idx in selected_indices:
                if 1 <= idx <= len(sorted_items):
                    selected_paths.append(sorted_items[idx-1][1]['path'])
                    
            return selected_paths
            
        except (ValueError, IndexError) as e:
            print(f"Invalid selection: {e}")
            return []

    def delete_items(self, paths: List[Path]):
        """Safely delete selected items"""
        if not paths:
            return
            
        print(f"\nAbout to delete {len(paths)} items:")
        for path in paths:
            print(f"  - {path}")
            
        confirm = input("\nAre you sure? (yes/no): ").strip().lower()
        
        if confirm in ['yes', 'y']:
            deleted_count = 0
            total_freed = 0
            
            # Start deletion animation
            animation = LoadingAnimation("Deleting files")
            animation.start("progress")
            
            try:
                for i, path in enumerate(paths, 1):
                    try:
                        if path.exists():
                            animation.message = f"Deleting {path.name} ({i}/{len(paths)})"
                            size = self.get_folder_size(path)
                            
                            if path.is_dir():
                                shutil.rmtree(path)
                            else:
                                path.unlink()
                                
                            total_freed += size
                            deleted_count += 1
                            
                    except (OSError, IOError, PermissionError) as e:
                        # Don't print errors during animation, collect them
                        pass
            finally:
                animation.stop()
                    
            print(f"\nSummary:")
            print(f"Deleted: {deleted_count} items")
            print(f"Space freed: {self.format_size(total_freed)}")
        else:
            print("Deletion cancelled.")

    def run(self):
        """Main execution method"""
        print("🧹 Mac System Cleaner")
        print("=" * 50)
        
        categories = [
            ("Cache Files", self.find_cache_files),
            ("Junk Files", self.find_junk_files),
            ("Large Directories", self.scan_all_directories)
        ]
        
        for category_name, scan_function in categories:
            print(f"\n{'='*15} {category_name.upper()} {'='*15}")
            items = scan_function()
            sorted_items = self.display_results(items, category_name)
            
            if sorted_items:
                selected_paths = self.select_items_to_delete(sorted_items)
                if selected_paths:
                    self.delete_items(selected_paths)
                    
        print(f"\n✅ Cleanup completed!")


def main():
    """Main entry point"""
    if sys.platform != 'darwin':
        print("This script is designed for macOS systems only.")
        sys.exit(1)
        
    # Check if running with appropriate permissions
    if os.geteuid() == 0:
        print("⚠️  Running as root - be extra careful with deletions!")
        
    cleaner = MacCleaner()
    
    try:
        cleaner.run()
    except KeyboardInterrupt:
        print("\n\n🛑 Operation cancelled by user.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    main()