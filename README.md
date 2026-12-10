
# Local AI Study Buddy

A local AI-powered study assistant built with Python and Ollama.

## Overview

Local AI Study Buddy is a command-line application that helps users learn and solve mathematical problems.

The application uses a local large language model (LLM) to explain concepts and a Python-based calculator to solve arithmetic questions.

It uses a custom router to decide whether a question should be handled by the calculator or the LLM.

## Features

- Answer general study questions using a local LLM.
- Solve arithmetic problems using Python.
- Support mathematical expressions and operator precedence.
- Understand word-based calculations such as "10 plus 20".
- Maintain conversation history during a session.
- Reset conversation history when requested.
- Handle calculator errors such as division by zero.
- Run automated tests using pytest.



## Architecture

Local AI Study Buddy uses a Python-based orchestrator to coordinate the application's components.

### Main Components

- **Orchestrator (`app.py`):** Receives user questions, manages conversation history, and coordinates the router and LLM.
- **Router (`router.py`):** Attempts to solve mathematical questions using AST or word-based operation detection.
- **Calculator (`tools.py`):** Performs arithmetic operations such as addition, subtraction, multiplication, and division.
- **Local LLM (Ollama):** Answers questions that the mathematical router cannot handle.

### Request Flow

1. The user enters a question.
2. The orchestrator sends the question to the math router.
3. The router attempts to evaluate the question using AST.
4. If AST cannot handle the expression, the router tries word-based calculation.
5. If the router returns a result, the orchestrator displays it.
6. Otherwise, the orchestrator sends the question to the local LLM.
7. The answer is added to conversation history.



## Installation

### Prerequisites

Before running Study Buddy, make sure you have:

- Python 3.10 or newer
- Git
- Ollama installed on your computer

### 1. Clone the repository

```bash
git clone https://github.com/ishmaelnortey26/01-local-study-buddy.git
cd 01-local-study-buddy
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the Ollama model

Make sure Ollama is installed and running.

```bash
ollama pull llama3.2:3b
```

### 5. Run Study Buddy

```bash
python app.py
```

Type `exit` to quit or `reset` to clear conversation history.

### 6. Run automated tests

```bash
python -m pytest -v
```



## Project Structure

```text
01-local-study-buddy/
│
├── app.py              # Main application and orchestrator
├── router.py           # Math routing and AST evaluation
├── tools.py            # Calculator operations
├── test_app.py         # Tests for the StudyBuddy application
├── test_router.py      # Tests for mathematical routing
├── requirements.txt    # Python dependencies
├── .gitignore          # Files excluded from Git tracking
└── README.md           # Project documentation
```



## Current Limitations

- The application runs in the terminal; it does not have a graphical interface.
- The local LLM's responses depend on the capabilities of the installed Ollama model.
- Mathematical expressions support addition, subtraction, multiplication, division, parentheses, and negative numbers.
- Word-based calculations support basic arithmetic but do not fully handle mixed operations.
- The calculator supports a limited set of AST operations rather than arbitrary Python expressions.
- Conversation history is stored in memory and is not preserved after the application closes.
- The application uses Python-based tool routing rather than LLM-driven tool selection.

## Future Improvements

- Add more mathematical operations.
- Improve natural-language mathematical expression handling.
- Introduce LLM-driven tool calling.
- Add persistent conversation history.
- Build a graphical user interface.
- Expand the agent with additional tools.
