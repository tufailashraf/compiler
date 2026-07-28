🔍 Lexical Analyzer in Python

A simple Lexical Analyzer (Lexer) developed in Python for the Compiler Construction course.

---

📖 Project Overview

This project is a simple Lexical Analyzer (Lexer) developed in Python for the Compiler Construction course.

A lexical analyzer is the first phase of a compiler. It reads the source code, identifies meaningful words (called tokens), and classifies them into categories such as keywords, identifiers, numbers, operators, separators, and strings.

---

✨ Features

- ✅ Reads source code from the keyboard.
- ✅ Recognizes Keywords.
- ✅ Recognizes Identifiers.
- ✅ Recognizes Numbers (Integer & Float).
- ✅ Recognizes Strings.
- ✅ Recognizes Operators.
- ✅ Recognizes Separators.
- ✅ Ignores comments and whitespace.
- ✅ Detects invalid characters.
- ✅ Displays all detected tokens in a well-formatted table.
- ✅ Uses Python Regular Expressions ("re" module).

---

🛠 Technologies Used

- Python 3.x
- Python Regular Expression ("re") Module

---

📁 Project Structure

Lexical-Analyzer/
│
├── lexical_analyzer.py
├── README.md
└── input.txt (Optional)

---

🏷 Token Types

The lexer recognizes the following token types:

- KEYWORD
- IDENTIFIER
- NUMBER
- STRING
- OPERATOR
- SEPARATOR
- INVALID

---

📚 Supported Keywords

int
float
char
double
void
if
else
while
for
return
break
continue
main
print

---

🚀 How to Run

Step 1: Install Python

Check whether Python is installed:

python --version

or

python3 --version

---

Step 2: Save the Program

Save the source code as:

lexical_analyzer.py

---

Step 3: Run the Program

Windows

python lexical_analyzer.py

Linux / macOS

python3 lexical_analyzer.py

---

⌨️ Providing Input

After running the program, type your source code.

Example

int main()
{
    int age = 20;

    if(age >= 18)
    {
        print("Adult");
    }

    return 0;
}

After entering the code, press Enter twice to analyze the source code.

---

📊 Sample Output

======================================================================
No    TOKEN TYPE           LEXEME
======================================================================
1     KEYWORD              int
2     KEYWORD              main
3     SEPARATOR            (
4     SEPARATOR            )
5     SEPARATOR            {
6     KEYWORD              int
7     IDENTIFIER           age
8     OPERATOR             =
9     NUMBER               20
10    SEPARATOR            ;
...
======================================================================
Total Tokens: 40

---

⚙️ Working Process

The lexical analyzer performs the following steps:

1. Read the source code.
2. Ignore comments and whitespace.
3. Match patterns using Regular Expressions.
4. Identify token types.
5. Store detected tokens.
6. Display the tokens in a formatted table.

---

🔄 Compiler Phases

The lexical analyzer is the first phase of the compiler.

Source Code
      │
      ▼
Lexical Analysis
      │
      ▼
Syntax Analysis
      │
      ▼
Semantic Analysis
      │
      ▼
Intermediate Code Generation
      │
      ▼
Code Optimization
      │
      ▼
Code Generation

---

📖 Concepts Used

- Compiler Basics
- Compiler Phases
- Lexical Analysis
- Tokens
- Lexemes
- Patterns
- Regular Expressions
- Tokenization
- Compiler Scanner

---

🚀 Future Improvements

- Read source code directly from a file.
- Support multi-line comments.
- Recognize character constants.
- Recognize hexadecimal and binary numbers.
- Export tokens to a CSV or text file.
- Add a Graphical User Interface (GUI).
- Improve error reporting with line numbers.

---

👨‍💻 Author

Tufail Ashraf

- Course: Compiler Construction
- Language: Python
- Project: Lexical Analyzer (Lexer)

---

📄 License

This project is created for educational purposes as part of a Compiler Construction course assignment.
