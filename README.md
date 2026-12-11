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
`curriculumYears` lists the academic year or years assigned in the Spring 2027
curriculum. An empty list means the curriculum does not give the elective a
fixed year.

For project filters, `projectWeight` is `0` when no project is mentioned, a
positive number for the estimated percentage of the grade, and `null` when a
project is mentioned but its grade share is not stated. The matching grading
excerpt is stored in `projectSource` when available.

Course bookmarks are saved in the current browser's local storage and can be
shown with the **Saved** filter.

## Update for a new semester

See `UPDATE_GUIDE.md`.
