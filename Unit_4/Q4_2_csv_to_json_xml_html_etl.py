# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 4 - File Handling & Introduction to NumPy
# Question   : 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict
from xml.dom import minidom

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)
THRESHOLD = 60

RECORDS = [
    (1, "Aarav Mehta", "CSE", 88, "Pass"), (2, "Diya Sharma", "ECE", 72, "Pass"),
    (3, "Kabir Singh", "CSE", 55, "Fail"), (4, "Ishita Rao", "ME", 91, "Pass"),
    (5, "Rahul Nair", "ECE", 47, "Fail"), (6, "Sana Khan", "ME", 66, "Pass"),
    (7, "Vivaan Gupta", "CSE", 79, "Pass"), (8, "Meera Joshi", "CIVIL", 83, "Pass"),
    (9, "Arjun Patel", "CIVIL", 58, "Fail"), (10, "Neha Verma", "ECE", 95, "Pass"),
    (11, "Yash Tiwari", "ME", 62, "Pass"), (12, "Priya Das", "CSE", 69, "Pass"),
]


def create_csv():
    with open(path("students.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv():
    with open(path("students.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def summarize(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores),
        "per_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in groups.items()},
    }


def to_json(rows, summary):
    with open(path("students_clean.json"), "w") as f:
        json.dump({"summary": summary, "records": rows}, f, indent=4)


def to_xml(rows):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for k in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, k.lower()).text = str(r[k])
    pretty = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    with open(path("students_clean.xml"), "w") as f:
        f.write(pretty)


def to_html(rows, summary):
    style = ("body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}"
             "th{background:#2c3e50;color:#fff;padding:8px}td{border:1px solid #ccc;padding:8px;text-align:center}"
             "tr:nth-child(even){background:#f2f2f2}")
    html = [f"<html><head><title>Student Report</title><style>{style}</style></head><body>",
            f"<h2>Student Report (Score &ge; {THRESHOLD})</h2>",
            f"<p>Mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']} | Count: {summary['count']}</p>",
            "<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
    for r in rows:
        html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                    f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>")
    html.append("</table></body></html>")
    with open(path("students_report.html"), "w") as f:
        f.write("\n".join(html))


def main():
    create_csv()
    rows = read_csv()
    print("Overall summary:", json.dumps(summarize(rows), indent=2))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\nRecords meeting threshold (>= {THRESHOLD}): {len(filtered)} of {len(rows)}")
    summary = summarize(filtered)
    to_json(filtered, summary)
    to_xml(filtered)
    to_html(filtered, summary)
    print("Exported: students.csv, students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
