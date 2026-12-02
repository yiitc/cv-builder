# cv-builder

A project for generating tailored, one-page CVs with [Claude Code](https://claude.com/claude-code). You give Claude a job description, and it writes a CV for it using only the facts in your profile.

**The workflow design and the structure of `CLAUDE.md` are mine; the code and Markdown files, this README included, were written by Claude.**

## How it works

1. Keep the facts about yourself in `master-profile.md`.
2. Open the folder in Claude Code and give it a job description (text, file or URL).
3. Claude lists the key requirements and how your profile matches them.
4. It writes `applications/<name>/cv.json`, builds the `.docx` and PDF, and checks that the CV fits on one page.
5. It reports what it emphasized, what it left out and where there are gaps.

The rules Claude follows, such as never inventing facts, are in [`CLAUDE.md`](CLAUDE.md). Cover letters are written only on request.

![Example CV](docs/example.png)

## Requirements

- Python 3 with [`python-docx`](https://pypi.org/project/python-docx/)
- LibreOffice (`soffice` on your `PATH`) for the PDF export
- Optional fonts: Playfair Display and Open Sans

## Building a CV by hand

The build script also works without Claude.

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

`master-profile.md` is not included: create your own. It and `applications/` are gitignored, so personal data stays local.
