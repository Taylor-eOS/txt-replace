INPUT_PATH = "input.txt"
OUTPUT_PATH = "output.txt"

REPLACEMENTS = [
    ('\n\n', '\n'),
    ('Skip to content\n', ''),
    ('Chat history\n', ''),
    ('\nDocument\n', '\n'),
    ('You said:\n', 'User:\n'),
    ('\nUser:\n', '\n\n---\n\nUser:\n'),
    ('\nChatGPT said:\n', '\n\n---\n\nAssistant:\n')
    ]
