# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 4 | Question: 4.2
import csv, json
import xml.etree.ElementTree as ET
from collections import defaultdict

rows = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 92, "Pass"),
    (3, "Kabir", "CSE", 35, "Fail"), (4, "Meera", "MECH", 76, "Pass"),
    (5, "Rohan", "ECE", 58, "Pass"), (6, "Isha", "MECH", 41, "Pass"),
    (7, "Arjun", "CSE", 67, "Pass"), (8, "Sneha", "ECE", 29, "Fail"),
    (9, "Vivek", "MECH", 83, "Pass"), (10, "Tara", "CSE", 95, "Pass"),
]
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(rows)

with open("students.csv", newline="") as f:
    data = [dict(r, ID=int(r["ID"]), Score=float(r["Score"])) for r in csv.DictReader(f)]

scores = [d["Score"] for d in data]
print(f"Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for d in data:
    groups[d["Branch"]].append(d["Score"])
for b, s in groups.items():
    print(f"{b}: count={len(s)}, avg={sum(s)/len(s):.2f}")

THRESHOLD = 50
filtered = [d for d in data if d["Score"] >= THRESHOLD]
print(f"{len(filtered)} records with Score >= {THRESHOLD}")

# JSON
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

# XML
root = ET.Element("students")
for d in filtered:
    s = ET.SubElement(root, "student", id=str(d["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, k.lower()).text = str(d[k])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# HTML
html = ["<html><head><style>table{border-collapse:collapse;font-family:Arial}",
        "th{background:#2c3e50;color:#fff}th,td{border:1px solid #999;padding:6px 12px}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        "<h2>Students with Score &ge; %d</h2><table>" % THRESHOLD,
        "<tr>" + "".join(f"<th>{h}</th>" for h in filtered[0]) + "</tr>"]
for d in filtered:
    html.append("<tr>" + "".join(f"<td>{v}</td>" for v in d.values()) + "</tr>")
html.append("</table></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))
print("Created students.csv, students.json, students.xml, students.html")
