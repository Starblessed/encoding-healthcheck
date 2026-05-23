import os
from time import time

class ScanOutput:
    def __init__(self, encodings: list[dict], scanned_project_name: str) -> None:
        self.encodings = encodings
        self.project_name = scanned_project_name
        
    def to_txt(self, out_path: str) -> None:
        if not os.path.exists(out_path):
            os.makedirs(out_path)
        
        if not os.path.isdir(out_path): raise NotADirectoryError(f"{out_path} is not a directory!")
        
        with open(os.path.join(out_path, self.project_name + str(time()) + '.txt'), 'w', encoding='utf8') as f:
            
            for enc in self.encodings:
                f.write(f"{os.path.relpath(enc['filename'])} | {enc['encoding']} | {enc['probability']*100:.2f}% chance\n")
            