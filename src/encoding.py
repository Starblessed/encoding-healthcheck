import chardet

def get_file_encoding(filepath: str) -> tuple[str, float]:
    with open(filepath, "rb") as f:
        raw_data = f.read()
        result = chardet.detect(raw_data)
                
    return result['encoding'], result['confidence']
