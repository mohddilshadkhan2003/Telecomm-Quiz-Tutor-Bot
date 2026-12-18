# Telecomm Quiz Tutor Bot

A Python learning app for telecom plan details, with a Flask web quiz and a command-line quiz. It retrieves relevant plan information from a local JSON knowledge base and provides answer feedback through OpenAI when configured, or a built-in local evaluator without an API key.

## Requirements

- Python 3.10 or later
- OpenAI API key (optional)

## Install

From this directory:

```bash
python -m pip install -r requirements.txt
```

For OpenAI-powered feedback, set `OPENAI_API_KEY` in your environment or create a `.env` file in this directory:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

PowerShell:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

Without a key, the built-in evaluator is used.

## Start the web app

```bash
python app.py
```

Visit [http://127.0.0.1:5000](http://127.0.0.1:5000). Set `HOST` or `PORT` to change the default host or port.

## Start the command-line quiz

```bash
python telecomm_tutor.py
```

## Knowledge base

[`data/plan_details.json`](data/plan_details.json) contains the telecom plan details and quiz questions used by both apps. The project builds its in-memory retrieval store from these plan details at startup; edit the JSON file to update the available content.

## Tests

From the repository root, install the test tools and run:

```bash
python -m pip install -r letstry/requirements.txt pytest flake8
PYTHONPATH=letstry python -m pytest
```

The GitHub Actions workflow also runs `flake8` and the test suite on pushes and pull requests.
