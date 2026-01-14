INPUT_PATH = "input.txt"
OUTPUT_PATH = "output.txt"

REPLACEMENTS = [
    # Escape double quotes that already exist in text
    ('"', r'\"'),
    # Mark real newlines so we can find consecutive ones later
    ('\n', '\nPLACEHOLDER_NEWLINE\n'),
    # Turn two consecutive newlines + placeholder into our JSON structure
    ('\nPLACEHOLDER_NEWLINE\nPLACEHOLDER_NEWLINE\n', '''\
"
{"label": "h3", "text": "1"}
{"label": "p", "text": "'''),
    # Example of something more complex - literal text including quotes and backslashes
    ('TODO: fix later', r'replaced \"content\" with \\backslashes\\'),
]
