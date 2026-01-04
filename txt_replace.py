import sys
from settings import replacements

input_path = "input.txt"
output_path = "output.txt"

def perform_replacements(text, replacements):
    for old, new in replacements:
        text = text.replace(old, new)
    return text

def main(input_file, output_file, replacements):
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        sys.exit(1)
    except IOError as e:
        print(f"Error reading input file: {e}")
        sys.exit(1)
    modified_content = perform_replacements(content, replacements)
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(modified_content)
    except IOError as e:
        print(f"Error writing output file: {e}")
        sys.exit(1)
    print(f"Replacements complete. Modified text saved to '{output_file}'.")

if __name__ == "__main__":    
    main(input_path, output_path, replacements)

