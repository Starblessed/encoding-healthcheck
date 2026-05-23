# Simple Project File Encoding Health Checker

This project allows developers and file enthusiasts to diagnostic their files' encodings to ensure there are no mismatches that could break programs.

## Dependencies

- chardet>=7.4.3

## Example usage

### Clone the repo

```bash
git clone https://github.com/Starblessed/encoding-healthcheck.git .
```

### Install the dependencies

```bash

# For UV (Recommended)
uv sync

# For pip
## Create the virtual enviroment
python -m venv .venv

## Activate the venv (Use only one of the two followin options based on your OS)
.venv\Scripts\activate # Windows
source .venv/bin/activate # Linux

## Install dependencies
pip install .
```

### Run the main file

```bash
# Run

## UV (Recommended)
uv run src\main.py --input-folder examples --output-folder tests --extensions py

## Plain Python
python src\main.py --input-folder examples --output-folder tests --extensions py
```