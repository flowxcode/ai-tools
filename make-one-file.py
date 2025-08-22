import os
from pathlib import Path
import mimetypes

def combine_files_to_one(folder_path: str, output_file: str = "combined_output.txt", skip_dirs: list = None) -> None:
    """
    Combines all text-based files in a folder and its subdirectories into a single file,
    with each file's content preceded by '/////// filename'.
    
    Args:
        folder_path (str): Path to the folder to process.
        output_file (str): Name of the output file to create.
        skip_dirs (list): Directories to skip (e.g., ['node_modules', '.git']).
    """
    folder_path = Path(folder_path).resolve()
    output_path = folder_path / output_file
    skip_dirs = skip_dirs or ['node_modules', '.git', 'dist', 'build']
    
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
    
    # Open output file in write mode
    with open(output_path, 'w', encoding='utf-8') as outfile:
        # Walk through directory
        for root, dirs, files in os.walk(folder_path, topdown=True):
            # Skip specified directories
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            
            for file in files:
                file_path = Path(root) / file
                if is_text_file(file_path):
                    # Get relative path for cleaner filename in output
                    relative_path = file_path.relative_to(folder_path)
                    file_content = read_file_content(file_path)
                    # Write separator and content
                    outfile.write(f"/////// {relative_path}\n")
                    outfile.write(file_content)
                    outfile.write("\n\n")  # Add spacing between files
                    print(f"Added: {relative_path}")
                else:
                    print(f"Skipping non-text file: {file_path}")
    
    print(f"\nCombined file created at: {output_path}")

if __name__ == "__main__":
    # Specify the folder to process (change to your project root)
    folder_to_process = "C:/dev/project"  # Current directory; replace with actual path if needed
    combine_files_to_one(folder_to_process)