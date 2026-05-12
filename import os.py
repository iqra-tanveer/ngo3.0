import os
import re

# File extensions to process
EXTENSIONS = ('.py', '.js', '.java', '.c', '.cpp', '.h', '.cs')

def remove_comments_from_code(code):
    # Remove single-line comments (//...)
    code = re.sub(r'//.*', '', code)

    # Remove multi-line comments (/* ... */)
    code = re.sub(r'/\*[\s\S]*?\*/', '', code)

    # Remove Python single-line comments (#...)
    code = re.sub(r'#.*', '', code)

    # Remove Python docstrings ("""...""" or '''...''')
    code = re.sub(r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\')', '', code)

    return code


def process_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        cleaned = remove_comments_from_code(content)

        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(cleaned)

        print(f"Processed: {file_path}")

    except Exception as e:
        print(f"Error processing {file_path}: {e}")


def process_folder(folder_path):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(EXTENSIONS):
                full_path = os.path.join(root, file)
                process_file(full_path)


if __name__ == "__main__":
    folder = input("Enter folder path: ").strip()
    
    if os.path.exists(folder):
        process_folder(folder)
        print("Done removing comments!")
    else:
        print("Invalid folder path.")