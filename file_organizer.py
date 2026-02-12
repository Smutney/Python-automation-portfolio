"""
File Automation Tool
Organize, rename, and manage files automatically
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

class FileOrganizer:
    """Automate file organization and management tasks"""
    
    def __init__(self, directory):
        self.directory = Path(directory)
        if not self.directory.exists():
            print(f"✗ Directory not found: {directory}")
        else:
            print(f"✓ Working in: {self.directory}")
    
    def list_files(self, extension=None):
        """List all files, optionally filtered by extension"""
        if not self.directory.exists():
            return []
        
        if extension:
            files = list(self.directory.glob(f"*.{extension}"))
            print(f"✓ Found {len(files)} .{extension} files")
        else:
            files = [f for f in self.directory.iterdir() if f.is_file()]
            print(f"✓ Found {len(files)} files")
        
        return files
    
    def organize_by_extension(self):
        """Organize files into folders by file extension"""
        if not self.directory.exists():
            print("✗ Directory not found")
            return
        
        organized_count = 0
        
        for file in self.directory.iterdir():
            if file.is_file():
                # Get file extension
                extension = file.suffix[1:] if file.suffix else 'no_extension'
                
                # Create folder for this extension
                ext_folder = self.directory / extension
                ext_folder.mkdir(exist_ok=True)
                
                # Move file to extension folder
                try:
                    shutil.move(str(file), str(ext_folder / file.name))
                    organized_count += 1
                except Exception as e:
                    print(f"✗ Error moving {file.name}: {e}")
        
        print(f"✓ Organized {organized_count} files")
    
    def rename_with_timestamp(self, extension=None):
        """Add timestamp to file names"""
        files = self.list_files(extension)
        renamed_count = 0
        
        for file in files:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            new_name = f"{file.stem}_{timestamp}{file.suffix}"
            new_path = file.parent / new_name
            
            try:
                file.rename(new_path)
                renamed_count += 1
            except Exception as e:
                print(f"✗ Error renaming {file.name}: {e}")
        
        print(f"✓ Renamed {renamed_count} files")
    
    def batch_rename(self, old_text, new_text):
        """Replace text in all file names"""
        renamed_count = 0
        
        for file in self.directory.iterdir():
            if file.is_file() and old_text in file.name:
                new_name = file.name.replace(old_text, new_text)
                new_path = file.parent / new_name
                
                try:
                    file.rename(new_path)
                    renamed_count += 1
                    print(f"  {file.name} → {new_name}")
                except Exception as e:
                    print(f"✗ Error renaming {file.name}: {e}")
        
        print(f"✓ Renamed {renamed_count} files")
    
    def delete_empty_folders(self):
        """Remove empty subdirectories"""
        deleted_count = 0
        
        for item in self.directory.iterdir():
            if item.is_dir():
                try:
                    # Try to remove directory (only works if empty)
                    item.rmdir()
                    deleted_count += 1
                    print(f"  Deleted: {item.name}")
                except OSError:
                    # Directory not empty, skip
                    pass
        
        print(f"✓ Deleted {deleted_count} empty folders")
    
    def get_file_stats(self):
        """Get statistics about files in directory"""
        if not self.directory.exists():
            print("✗ Directory not found")
            return
        
        files = [f for f in self.directory.iterdir() if f.is_file()]
        
        # Count by extension
        extensions = {}
        total_size = 0
        
        for file in files:
            ext = file.suffix[1:] if file.suffix else 'no extension'
            extensions[ext] = extensions.get(ext, 0) + 1
            total_size += file.stat().st_size
        
        print(f"\n📊 File Statistics:")
        print(f"Total files: {len(files)}")
        print(f"Total size: {total_size / (1024*1024):.2f} MB")
        print(f"\nFiles by extension:")
        for ext, count in sorted(extensions.items()):
            print(f"  .{ext}: {count} files")

# Example usage
if __name__ == "__main__":
    # Example: Organize downloads folder
    organizer = FileOrganizer("./my_files")
    
    # Show current state
    organizer.get_file_stats()
    
    # Organize files by extension
    # organizer.organize_by_extension()
    
    # Batch rename files
    # organizer.batch_rename("old_name", "new_name")
    
    # Clean up empty folders
    # organizer.delete_empty_folders()
