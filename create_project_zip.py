import os
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ZIP_NAME = "Flipkart_Transaction_Analysis_Project.zip"
ZIP_PATH = os.path.join(BASE_DIR, ZIP_NAME)

EXCLUDE_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache'}
EXCLUDE_FILES = {ZIP_NAME, '.DS_Store'}

def create_zip():
    print(f"[ZIP] Packaging all project files into {ZIP_PATH}...")
    file_count = 0
    with zipfile.ZipFile(ZIP_PATH, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(BASE_DIR):
            # Prune excluded directories
            dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
            
            for file in files:
                if file in EXCLUDE_FILES or file.endswith('.pyc'):
                    continue
                
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, BASE_DIR)
                
                # Write to zip archive
                zipf.write(full_path, rel_path)
                file_count += 1

    size_mb = os.path.getsize(ZIP_PATH) / (1024 * 1024)
    print(f"[ZIP] Successfully packed {file_count} files into {ZIP_NAME} ({size_mb:.2f} MB)")

if __name__ == '__main__':
    create_zip()
