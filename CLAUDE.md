# CV Builder

My background is described in `master-profile.md` (kept local, not in git).
This folder is where you create tailored CVs (and cover letters on request) for my applications.

## Source of truth
- `master-profile.md` is the ONLY source of facts about me. Read it fully before every task.
- Files in `source/` (old CVs, transcripts, READMEs) are supporting evidence. If they contradict
  master-profile.md, ask me which is right. Do not silently pick one.

## Hard rules
1. Never invent or exaggerate: no made-up jobs, dates, numbers, skills, grades or tools.
2. If a detail is marked TODO or is missing, ask me. Do not fill it in or leave a fake placeholder in the output.
3. Reword for relevance and clarity, but keep the meaning identical to what the profile says.
4. Do not claim a skill unless the profile shows I used it.

## Grades
- Grades live in master-profile.md ("Coursework & grades"). Copy them exactly. Never round up, estimate or change the scale.
- If a grade is missing or unclear, check source/transcript.pdf, then ask me.
- Show the overall GPA in Education only if I say so or the job asks for one. Always write the scale (e.g. "GPA 3.xx / 4.00").
- Add a "Relevant coursework" bullet under the university entry only when it matches the job: at most 4-5 courses.
- Include a course grade only if it is strong and clearly relevant. Never include a weak grade to fill space; leave the course out instead.
- If the job explicitly asks for grades or a transcript, include what it asks for and tell me.

## Workflow for each application
1. I give you a job/program description (pasted text, file, or URL) and any extra notes.
2. Briefly list the 5-8 requirements/keywords you found, and which parts of my profile match. Show me this first.
3. Create `applications/<short-name>/` (example: `applications/siemens-intern-2026/`).
4. Save the job description there as `job.md`.
5. Write the CV as `applications/<short-name>/cv.json`. Follow the format in `template/cv.example.json` and the rules in `template/STYLE.md`. Do not write the .docx by hand.
6. Build it: `python3 template/build_cv.py applications/<short-name>/cv.json`. This creates `cv.docx` and `cv.pdf` in the same folder. Open the PDF (convert to PNG with `pdftoppm -r 70 -png`) and check it fits on one page and looks right. If the build fails, tell me why instead of retrying silently.
7. Finish with a short list of (a) what you emphasized, (b) what you left out, (c) any gaps between the job and my profile.

## Style
- The look is fixed by `template/base.docx` and `template/build_cv.py`. Never change them unless I ask.
- Content rules are in `template/STYLE.md` (one page, verb-first bullets, no filler, no buzzwords without evidence).
- Match the job's wording only where it truthfully describes what I did.
- Always include the Interests section (last, one line, from master-profile.md Interests).
- English by default.

## Cover letters (only when I ask)
- Under 300 words, same facts as the CV, specific to the organization, saved as `cover-letter.md` in the same application folder.

## Working style
- I am comfortable in the terminal and nvim. Plain files and short explanations are fine.
- When you set something up (LaTeX, Typst, pandoc), explain what it is and why, step by step.
- `applications/`, `master-profile.md` and `source/` are private and gitignored. Never commit or force-add them. This repo is public.
