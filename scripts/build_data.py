#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


def estimate_project_weight(course):
    text = " ".join(str(course.get(key, "") or "") for key in (
        "assess", "name", "syl", "prog", "teach"
    ))
    low = text.lower()
    match = re.search(r"project.{0,80}?(\d{1,3})\s*%", low)
    if match:
        return min(int(match.group(1)), 100)
    if re.search(r"\bno project\b|\bwithout project\b", low):
        return 0
    if re.search(r"\bproject\b", low):
        percentages = [int(n) for n in re.findall(r"(\d{1,3})\s*%", text)]
        return max((n for n in percentages if n <= 100), default=40)
    return 14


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
