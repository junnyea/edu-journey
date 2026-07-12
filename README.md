# Family Education Platform

## Overview
A comprehensive education management platform for families.

## Installation

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e ".[dev]"
```

## Development

```bash
# Run tests
pytest tests/ -v

# Code formatting
black .

# Linting
ruff check .

# Type checking
mypy src/
```

## Project Structure

```
family-edu/
├── src/
│   └── family_edu/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── docs/
├── scripts/
├── .env.example
├── pyproject.toml
└── README.md
```

## License

MIT License
