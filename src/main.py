import argparse
from scanner import Scanner

if __name__ == "__main__":
    
    parser = argparse.ArgumentParser()

    # Single folder path
    parser.add_argument(
        "--input-folder",
        type=str,
        required=True,
        help="Path to the input folder"
    )
    
    # Single folder path
    parser.add_argument(
        "--output-folder",
        type=str,
        required=True,
        help="Path to the output folder"
    )

    # List of strings
    parser.add_argument(
        "--extensions",
        nargs="+",   # one or more strings
        required=True,
        help="Extensions to consider"
    )

    args = parser.parse_args()

    input_folder = args.input_folder
    output_folder = args.output_folder
    extension_mask = args.extensions

    scanner = Scanner(extension_mask=extension_mask)
    
    res = scanner.get_encodings(input_folder, output_folder)

