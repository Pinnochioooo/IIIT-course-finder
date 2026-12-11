#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


def estimate_project_weight(course):
    assessment = str(course.get("assess", "") or "")
    course_text = " ".join(str(course.get(key, "") or "") for key in (
        "name", "syl", "teach", "prog", "prereq", "co", "assess"
    ))
    if not re.search(r"\bprojects?\b", course_text, re.I):
        return 0
    if not assessment.strip():
        return None
    if not re.search(r"\bprojects?\b", assessment, re.I):
        return 0

    match = re.search(r"\bprojects?\s+(\d{1,3})\b", assessment, re.I)
    if match:
        return min(int(match.group(1)), 100)

    match = re.search(r"\bprojects?\b.{0,80}?(\d{1,3})\s*%", assessment, re.I)
    if match:
        return min(int(match.group(1)), 100)
    return None


def main():
    parser = argparse.ArgumentParser(description="Normalize and validate the course finder data.")
    parser.add_argument("--input", default="data/courses.json")
    parser.add_argument("--semester", default="Spring 2027")
    parser.add_argument("--version", default="Ver. 2")
    parser.add_argument("--date", default="10-12-2026")
    args = parser.parse_args()

    path = Path(args.input)
    data = json.loads(path.read_text(encoding="utf-8"))
    courses = data.get("courses", data) if isinstance(data, dict) else data
    if not isinstance(courses, list):
        raise SystemExit("Input JSON must contain a course array")

    problems = []
    ids = set()
    for index, course in enumerate(courses, 1):
        if not isinstance(course, dict):
            problems.append(f"Entry {index}: not an object")
            continue
        course_id = course.get("id")
        if course_id in ids:
            problems.append(f"Duplicate id: {course_id}")
        ids.add(course_id)
        for field in ("code", "name", "ltpc", "credits", "faculty", "sec"):
            if field not in course or course[field] in ("", None, []):
                problems.append(f"{course.get('code', course_id)}: missing {field}")
        if "projectWeight" not in course:
            course["projectWeight"] = estimate_project_weight(course)

    output = {
        "meta": {
            "semester": args.semester,
            "version": args.version,
            "date": args.date,
            "courseCount": len(courses),
            "dataVersion": 1,
        },
        "courses": courses,
    }
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Validated {len(courses)} courses")
    if problems:
        print(f"Found {len(problems)} problem(s):")
        for problem in problems:
            print(f"- {problem}")
    else:
        print("No structural problems found")


if __name__ == "__main__":
    main()
