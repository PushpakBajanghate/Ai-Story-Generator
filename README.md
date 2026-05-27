# AI Story Generator

A simple command‑line tool that uses HuggingFace's `transformers` library with the GPT‑2 model to generate short stories.

## Features
- Generate **space**, **horror**, or **motivational** stories.
- Customizable prompt, length, temperature, and number of returned sequences.

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
python app.py <story_type> [prompt]
```
- `<story_type>`: `space`, `horror`, or `motivational`
- `[prompt]` (optional): Seed text (default: "In the year 2050, robots started")

## Example
```bash
python app.py space "The year 2100" 
```

## License
MIT
