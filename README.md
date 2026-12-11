# IIIT Course Finder

A static, reusable course-syllabus browser for IIIT Hyderabad.

## Run locally

Open `index.html` in a browser, or serve the repository:

```powershell
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Data

The site reads `data/courses.json`. Its `meta` block controls the semester name,
syllabus version, date, and course count. Course entries contain code, title,
professors, section, credits, syllabus text, outcomes, references, grading, and
an estimated `projectWeight`.

For project filters, `projectWeight` is `0` when grading text indicates no
project, a positive number for the estimated percentage of the grade, and
`null` when the grading text does not state a project weight. The matching
grading excerpt is stored in `projectSource` when available.

## Update for a new semester

See `UPDATE_GUIDE.md`.
