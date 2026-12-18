# Telecomm Quiz Tutor Bot

A Python application for learning telecom plan details through an interactive quiz and a command-line tutor. It retrieves relevant information from a local knowledge base and provides answer feedback using OpenAI when configured, or a built-in evaluator when no API key is available.

## Features

- Flask web interface with multiple-choice questions and typed answers
- Command-line quiz with shuffled questions
- In-memory retrieval of relevant telecom plan details
- Explanations and retrieved knowledge snippets to support learning
- OpenAI-powered feedback when `OPENAI_API_KEY` is configured, with a local fallback otherwise
- Automated linting and tests through GitHub Actions

## Requirements

- Python 3.10 or later
- An OpenAI API key is optional

## Quick start

```bash
cd letstry
python -m pip install -r requirements.txt
```

To enable OpenAI evaluations, set `OPENAI_API_KEY` in your environment or create a `.env` file in `letstry/`:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

PowerShell:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

Without a key, the app uses its built-in local evaluator.

### Run the web app

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). The default host and port can be changed with the `HOST` and `PORT` environment variables.

### Run the command-line quiz

```bash
python telecomm_tutor.py
```

## Knowledge base

Quiz questions and plan details are stored in [`letstry/data/plan_details.json`](letstry/data/plan_details.json). The web and command-line apps load the questions from this file and build an in-memory vector store from the plan details at startup. Add or edit entries in this JSON file to change the quiz content and telecom information.

## Tests and lint

The GitHub Actions workflow installs the project requirements plus `pytest` and `flake8`. To run the same checks locally from the repository root:

```bash
python -m pip install -r letstry/requirements.txt pytest flake8
flake8 letstry --count --select=E9,F63,F7,F82 --show-source --statistics
flake8 letstry --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
PYTHONPATH=letstry python -m pytest
```

## Project layout

```text
letstry/
├── app.py                 # Flask web app and evaluation endpoint
├── telecomm_tutor.py      # Command-line quiz
├── quiz_engine.py         # Knowledge loading and retrieval helpers
├── vector_db.py           # In-memory vector store
├── llm_client.py          # OpenAI integration and local fallback
├── data/plan_details.json # Plan information and quiz questions
├── templates/             # Web interface
├── static/                # Styles and demo assets
└── tests/                 # Automated tests
```

## Maintainer

Maintained by [@mohddilshadkhan2003](https://github.com/mohddilshadkhan2003).
