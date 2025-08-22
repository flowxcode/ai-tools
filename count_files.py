import os
from pathlib import Path
import mimetypes

def count_words_in_folder(folder_path: str, skip_dirs: list = None) -> dict:
    """
    Count words in all text-based files in a folder and its subdirectories.
    
    Args:
        folder_path (str): Path to the folder to analyze.
        skip_dirs (list): Directories to skip (e.g., ['node_modules', '.git']).
    
    Returns:
        dict: Dictionary with file paths as keys and word counts as values, plus total count.
    """
    folder_path = Path(folder_path).resolve()
    skip_dirs = skip_dirs or ['node_modules', '.git', 'dist', 'build']
    
    # Supported text file extensions (add more if needed)
    text_extensions = {'.txt', '.md', '.py', '.ts', '.tsx', '.js', '.jsx', '.css', '.html', '.json'}
    
    # Store results: {file_path: word_count}
    results = {}
    total_words = 0
    
    def is_text_file(file_path: Path) -> bool:
        """Check if a file is likely text-based using extension and MIME type."""
        ext = file_path.suffix.lower()
        if ext in text_extensions:
            return True
        mime_type, _ = mimetypes.guess_type(file_path)
        return mime_type and mime_type.startswith('text')
    
    def count_words_in_file(file_path: Path) -> int:
        """Count words in a single file."""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
                # Split on whitespace, filter out empty strings
                words = [word for word in content.split() if word.strip()]
                return len(words)
        except (UnicodeDecodeError, IOError) as e:
            print(f"Error reading {file_path}: {e}")
            return 0
    
    # Walk through directory
    for root, dirs, files in os.walk(folder_path, topdown=True):
        # Skip specified directories
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        
        for file in files:
            file_path = Path(root) / file
            if is_text_file(file_path):
                word_count = count_words_in_file(file_path)
                results[str(file_path)] = word_count
                total_words += word_count
                print(f"{file_path}: {word_count} words")
            else:
                print(f"Skipping non-text file: {file_path}")
    
    results['total_words'] = total_words
    print(f"\nTotal word count: {total_words}")
    return results

if __name__ == "__main__":
    # Specify the folder to analyze (change to your project root)
    folder_to_analyze = "C:/dev/projectx"  # Current directory; replace with actual path if needed
    word_counts = count_words_in_folder(folder_to_analyze)