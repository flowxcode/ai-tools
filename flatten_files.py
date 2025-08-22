import os
import shutil
from pathlib import Path

def flatten_files(parent_dir: str, skip_dirs: list = None, skip_files: list = None) -> None:
    """
    Flattens all files in subdirectories to the parent directory, renaming them to reflect folder structure.
    
    Args:
        parent_dir (str): The root directory to flatten files into.
        skip_dirs (list): Directories to skip (e.g., ['node_modules', '.git']).
        skip_files (list): Files to skip (e.g., ['package.json', '.gitignore']).
    """
    parent_path = Path(parent_dir).resolve()
    skip_dirs = skip_dirs or ['node_modules', '.git', 'dist', 'build']
    skip_files = skip_files or ['package.json', '.gitignore', '.gitattributes', 'README.md']

    # Dictionary to track used filenames to avoid overwrites
    used_filenames = set()

    def get_flattened_name(file_path: Path, parent_path: Path) -> str:
        """Generate a flattened filename reflecting the folder structure."""
        relative_path = file_path.relative_to(parent_path).parent
        # Replace path separators with underscores
        name_parts = str(relative_path).replace(os.sep, '_').split('/')
        name_parts = [part for part in name_parts if part != '.']
        base_name = file_path.name
        flattened_name = '_'.join(name_parts + [base_name]) if name_parts else base_name
        return flattened_name

    def resolve_name_conflict(flattened_name: str, used_filenames: set) -> str:
        """Handle filename conflicts by appending a counter."""
        if flattened_name not in used_filenames:
            return flattened_name
        base, ext = os.path.splitext(flattened_name)
        counter = 1
        while f"{base}_{counter}{ext}" in used_filenames:
            counter += 1
        return f"{base}_{counter}{ext}"

    # Walk through directory recursively
    for root, dirs, files in os.walk(parent_dir, topdown=True):
        # Skip specified directories
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for file in files:
            if file in skip_files:
                print(f"Skipping file: {file}")
                continue

            file_path = Path(root) / file
            # Skip files already in the parent directory
            if file_path.parent == parent_path:
                print(f"File already in parent directory: {file}")
                used_filenames.add(file)
                continue

            # Generate flattened filename
            flattened_name = get_flattened_name(file_path, parent_path)
            flattened_name = resolve_name_conflict(flattened_name, used_filenames)
            destination_path = parent_path / flattened_name

            try:
                # Move and rename file
                shutil.move(str(file_path), str(destination_path))
                print(f"Moved: {file_path} -> {destination_path}")
                used_filenames.add(flattened_name)
            except (shutil.Error, OSError) as e:
                print(f"Error moving {file_path}: {e}")

if __name__ == "__main__":
    # Specify the parent directory (change to your project root)
    parent_directory = "C:/dev/project"  # Current directory; replace with actual path if needed
    flatten_files(parent_directory)