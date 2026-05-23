from output import ScanOutput
from encoding import get_file_encoding

import os

class Scanner:
    def __init__(self, extension_mask: list[str]) -> None:
        self.extensions: list[str] = extension_mask
        self.output: ScanOutput | None = None
        
    def _get_paths(self, folder: str) -> list[str]:
        valid_files: list[str] = []
        
        for root, _, files in os.walk(top=folder):
            for f in files:
                ext = os.path.splitext(f)[1][1:]
                if ext in self.extensions:
                    valid_files.append(os.path.join(root, f))

        return valid_files
    
    def get_encodings(self, folder: str, out_path: str) -> None:
        result: list = []
        
        for vf in self._get_paths(folder=folder):
            enc = get_file_encoding(filepath=vf)
            
            result.append({"filename": vf, "encoding": enc[0], "probability": enc[1]})
            
        self.output = ScanOutput(result, os.path.basename(folder))
        
        self.output.to_txt(out_path=out_path)

