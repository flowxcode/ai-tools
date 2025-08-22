import os
import sys
from pathlib import Path
import mimetypes
from datetime import datetime

def combine_files_to_one(folder_path: str) -> None:
    """
    Combines all text-based files in a folder and its subdirectories into a single timestamped file,
    with each file's content preceded by a separator block.
    
    Args:
        folder_path (str): Path to the folder to process.
    """
    folder_path = Path(folder_path).resolve()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"{timestamp}-aggregated-project-file.txt"
    output_path = Path(os.getcwd()) / output_file
    skip_dirs = ['node_modules', '.git', 'dist', 'build']
    
    # Supported text file extensions (add more if needed)
    text_extensions = {'.txt', '.md', '.py', '.ts', '.tsx', '.js', '.jsx', '.css', '.html', '.json'}
    
    def is_text_file(file_path: Path) -> bool:
        """Check if a file is likely text-based using extension and MIME type."""
        ext = file_path.suffix.lower()
        if ext in text_extensions:
            return True
        mime_type, _ = mimetypes.guess_type(file_path)
        return mime_type and mime_type.startswith('text')
    
    def read_file_content(file_path: Path) -> str:
        """Read content of a file, handling errors."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                return file.read()
        except (UnicodeDecodeError, IOError) as e:
            print(f"Error reading {file_path}: {e}")
            return f"// Error: Could not read file content due to {e}\n"
    
    total_words = 0
    files_processed = 0
    
    # Open output file in write mode
    with open(output_path, 'w', encoding='utf-8') as outfile:
        # Walk through directory
        for root, dirs, files in os.walk(folder_path, topdown=True):
            # Skip specified directories
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            
            for file in files:
                file_path = Path(root) / file
                if is_text_file(file_path):
                    # Get relative path including the source folder name
                    relative_path = str(file_path.relative_to(folder_path.parent)).replace('/', '\\')
                    content = read_file_content(file_path)
                    # Count words
                    words = [word for word in content.split() if word.strip()]
                    word_count = len(words)
                    total_words += word_count
                    files_processed += 1
                    # Write separator and content
                    outfile.write("\n// filepath ------------------------ {relative_path} ------------------------\n\n".format(relative_path=relative_path))
                    outfile.write(content)
                    print(f"Added: {relative_path}")
                else:
                    print(f"Skipping non-text file: {file_path}")
    
    print(f"\nCombined file created at: {output_path}")
    print(f"Total word count: {total_words}")
    print(f"Files processed: {files_processed}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python combine-src-folder.py <source_folder>")
        sys.exit(1)
    folder_to_process = sys.argv[1]
    combine_files_to_one(folder_to_process)