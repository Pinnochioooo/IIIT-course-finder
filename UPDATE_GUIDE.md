# Updating the course finder

1. Archive the previous `data/courses.json`.
2. Add or convert the new syllabus source into `data/courses.json`.
3. Update `scripts/build_data.py` if the syllabus layout introduces different parsing
   markers.
4. Run:

   ```powershell
   python scripts/build_data.py --semester "Spring 2028" --version "Ver. 1" --date "DD-MM-YYYY"
   ```

5. Review the generated report for missing fields and duplicate course IDs.
6. Review project-work estimates in `data/courses.json` and place confirmed
   corrections in `config/overrides.json`.
7. Update `config/sections.json` if the topic-section grouping changes.
8. Update each course's `curriculumYears` from the new curriculum; leave it
   empty when an elective has no fixed year.
9. Start a local server and check search, section navigation, the course sheet,
   project filters, mobile layout, and dark/light themes.
10. Commit and push to `main`. Vercel redeploys automatically when GitHub is
   connected.
