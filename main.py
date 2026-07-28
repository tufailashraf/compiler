import re

# -------------------------------
# Keywords
# -------------------------------
KEYWORDS = {
    "int", "float", "char", "double", "void",
    "if", "else", "while", "for", "return",
    "break", "continue", "main", "print"
}

# -------------------------------
# Token Patterns
# -------------------------------
TOKEN_SPECIFICATION = [
    ("COMMENT",    r"//.*"),
    ("STRING",     r'"[^"\n]*"'),
    ("NUMBER",     r"\d+(\.\d+)?"),
    ("OPERATOR",   r"==|!=|<=|>=|\+\+|--|\+|-|\*|/|=|<|>"),
    ("SEPARATOR",  r"[(){}\[\],;]"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("NEWLINE",    r"\n"),
    ("SKIP",       r"[ \t]+"),
    ("MISMATCH",   r"."),
]

token_regex = "|".join(
    f"(?P<{name}>{pattern})"
    for name, pattern in TOKEN_SPECIFICATION
)

# -------------------------------
# Lexical Analyzer Function
# -------------------------------
def lexical_analyzer(code):
    tokens = []

    for match in re.finditer(token_regex, code):
        token_type = match.lastgroup
        lexeme = match.group()

        if token_type in ("SKIP", "NEWLINE", "COMMENT"):
            continue

        if token_type == "IDENTIFIER":
            if lexeme in KEYWORDS:
                token_type = "KEYWORD"

        if token_type == "MISMATCH":
            token_type = "INVALID"

        tokens.append((token_type, lexeme))

    return tokens

# -------------------------------
# Main Program
# -------------------------------
print("=" * 70)
print("             PYTHON LEXICAL ANALYZER")
print("=" * 70)

print("\nEnter your source code.")
print("Press ENTER twice to analyze.\n")

lines = []

while True:
    line = input()
    if line == "":
        break
    lines.append(line)

source_code = "\n".join(lines)

tokens = lexical_analyzer(source_code)

print("\n" + "=" * 70)
print("{:<5} {:<20} {:<25}".format("No", "TOKEN TYPE", "LEXEME"))
print("=" * 70)

for i, (token, lexeme) in enumerate(tokens, start=1):
    print("{:<5} {:<20} {:<25}".format(i, token, lexeme))

print("=" * 70)
print("Total Tokens:", len(tokens))
