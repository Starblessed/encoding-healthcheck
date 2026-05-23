import os

ENCODINGS = ['utf-8', 'latin-1', 'cp1252']

EXAMPLE_FILE = os.path.join("examples", "example.py")
if __name__ == "__main__":
        
    filename, ext = os.path.splitext(EXAMPLE_FILE)
    content: str
    
    with open(EXAMPLE_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
        
    for enc in ENCODINGS:
        with open(f"{filename}_{enc}{ext}", "w", encoding=enc) as f:
            f.write(content)
            