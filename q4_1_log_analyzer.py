# Name: Aakriti Singh | Roll No: RU-25-10007 | Unit: 4 | Question: 4.1
import random
from collections import Counter
from datetime import datetime

# 1. Generate sample log (write mode)
levels = ["INFO", "WARNING", "ERROR"]
msgs = ["User login successful", "Disk usage high", "Database connection failed",
        "Request processed", "Cache miss detected", "Timeout while calling API",
        "Service started", "Memory usage high", "File not found", "Backup completed"]
random.seed(1)
with open("server.log", "w") as f:
    for i in range(25):
        ts = datetime(2026, 12, 1, 8, i * 2, 0).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {random.choice(levels)} {random.choice(msgs)}\n")

# 2. Analyse (read mode)
lines = words_total = chars = 0
sev = Counter()
word_freq = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        parts = line.split()
        words_total += len(parts)
        sev[parts[2]] += 1
        word_freq.update(w.lower() for w in parts[3:])

top5 = word_freq.most_common(5)

# 3. Report (write mode)
with open("report.txt", "w") as r:
    r.write("SERVER LOG REPORT\n=================\n")
    r.write(f"Total lines     : {lines}\nTotal words     : {words_total}\nTotal characters: {chars}\n\n")
    for lvl in levels:
        r.write(f"{lvl:<8}: {sev[lvl]}\n")
    r.write("\nTop 5 frequent words (message text):\n")
    for w, c in top5:
        r.write(f"  {w:<12}{c}\n")

# 4. Audit (append mode)
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
