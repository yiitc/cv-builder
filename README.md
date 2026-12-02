# cv-builder

Build a one-page CV (`.docx` and PDF) from a JSON file, in a fixed house style.

![Example CV](docs/example.png)

## Requirements

- Python 3 with [`python-docx`](https://pypi.org/project/python-docx/)
- LibreOffice (`soffice` on your `PATH`) for the PDF export
- Optional fonts: Playfair Display and Open Sans

## Usage

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install python-docx

mkdir -p applications/my-application
cp template/cv.example.json applications/my-application/cv.json
# edit cv.json, then:
python3 template/build_cv.py applications/my-application/cv.json
```

This writes `cv.docx` and `cv.pdf` next to the JSON file.

## Files

| Path | Purpose |
|---|---|
| `template/build_cv.py` | Turns the JSON into a `.docx` and converts it to PDF |
| `template/base.docx` | Page setup and base styles |
| `template/cv.example.json` | Example input ([output](template/cv.example.pdf)) |
| `template/STYLE.md` | Layout and writing rules |
| `CLAUDE.md` | Instructions for tailoring CVs with Claude Code |

The Claude Code workflow also expects a `master-profile.md` holding the facts about you. It and `applications/` are gitignored, so personal data stays local.
