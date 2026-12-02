# House CV style (copied from my chosen CV)

Page: US Letter, ~0.75" top/bottom margins, 1.25" left/right. One page.
Fonts: Playfair Display bold for the name (18pt) and section titles (13pt); Open Sans 10pt for everything else.
(If Playfair Display is not installed, Word/LibreOffice falls back to a sans font. That is fine.)

Layout, top to bottom:
1. Name.
2. Two contact lines, items separated by "  |  " in grey: location | phone | email, then LinkedIn | GitHub. Links are plain black text.
3. Sections, each with a bold title and a thin grey line under it:
   Profile -> Education -> Experience -> Additional Experience -> Skills -> Interests.
   Reorder or drop sections when the job calls for it (e.g. add "Projects" before Skills).
4. Entry = bold title on the left, date right-aligned on the same line, italic subtitle below (degree or role + team), then bullets.
5. Additional Experience and Skills use one-line bullets with a bold label ("Programming:" / "Job title,").

Writing rules:
- Profile: 2-3 sentences, rewritten for each application.
- Bullets: start with a past-tense verb, max two lines, include a number or result when the profile has one. 2-4 bullets per entry.
- Dates: "Sep 2023 – Expected 2028", "Jun 2026 – Present", single month for short stints ("Jul 2026").
- Skills labels: Programming, Technical, Languages. Edit them to fit the job.
- Interests is its own last section: one plain line, comma-separated, 3-5 items from master-profile.md. Keep it short; pick the ones that fit the job or show character. Never invent interests.
- Grades: GPA goes after the degree in the italic subtitle ("B.Sc. in Chemical Engineering | GPA 3.xx / 4.00"). Relevant coursework is one bullet under the university entry, e.g. "Relevant coursework: Thermodynamics (AA), Mass Transfer (BA)". See the Grades rules in CLAUDE.md.
- Plain text only: no tables, columns, icons, photos or colors (keeps it readable by application systems).

JSON block types (see cv.example.json):
- {"type":"paragraph","text":...}
- {"type":"entry","title":...,"date":...,"subtitle":...,"bullets":[...]}  (date, subtitle, bullets optional)
- {"type":"bullets","items":["plain", {"label":"Bold label:","text":"rest"}]}
