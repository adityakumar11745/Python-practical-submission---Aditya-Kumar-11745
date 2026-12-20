# Name       : Aditya Kumar
# Roll No    : ERP : RU-25-11745
# Unit       : 4 - File Handling & Introduction to NumPy
# Question   : 4.1 - Multi-File Log Analyzer & Report Generator
import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

LOG_LINES = [
    "2026-12-20 08:00:01 INFO Server started on port 8080",
    "2026-12-20 08:00:05 INFO Database connection established",
    "2026-12-20 08:01:12 INFO User login successful for user admin",
    "2026-12-20 08:03:45 WARNING High memory usage detected on server",
    "2026-12-20 08:05:10 INFO Request processed successfully in 120ms",
    "2026-12-20 08:07:22 ERROR Database connection timeout after 30 seconds",
    "2026-12-20 08:07:30 INFO Retrying database connection",
    "2026-12-20 08:07:35 INFO Database connection established",
    "2026-12-20 08:10:00 WARNING Disk space low on server volume",
    "2026-12-20 08:12:18 INFO User login successful for user guest",
    "2026-12-20 08:15:41 ERROR Failed to load configuration file",
    "2026-12-20 08:16:02 INFO Configuration reloaded successfully",
    "2026-12-20 08:20:33 INFO Request processed successfully in 98ms",
    "2026-12-20 08:25:47 WARNING Slow response detected for request",
    "2026-12-20 08:30:00 INFO Scheduled backup started",
    "2026-12-20 08:35:12 INFO Scheduled backup completed successfully",
    "2026-12-20 08:40:09 ERROR Unauthorized access attempt blocked",
    "2026-12-20 08:45:55 WARNING Certificate expires soon on server",
    "2026-12-20 08:50:20 INFO User logout for user admin",
    "2026-12-20 08:59:59 INFO Server health check passed",
    "2026-12-20 09:05:00 INFO Server shutdown initiated",
]


def create_log():
    with open(LOG, "w") as f:                       # 'w' mode
        f.write("\n".join(LOG_LINES) + "\n")


def analyze():
    lines = words = chars = 0
    levels = Counter()
    word_freq = Counter()
    with open(LOG, "r") as f:                       # 'r' mode
        for line in f:
            lines += 1
            chars += len(line)
            tokens = line.split()
            words += len(tokens)
            if len(tokens) > 2:
                levels[tokens[2]] += 1
                msg = " ".join(tokens[3:])
                word_freq.update(w.lower() for w in re.findall(r"[A-Za-z]+", msg))
    return lines, words, chars, levels, word_freq.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT, "w") as f:
        f.write("=" * 45 + "\n        SERVER LOG ANALYSIS REPORT\n" + "=" * 45 + "\n")
        f.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
        f.write("Severity level counts\n" + "-" * 25 + "\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"{lvl:<10}: {levels.get(lvl, 0)}\n")
        f.write("\nTop 5 most frequent words\n" + "-" * 25 + "\n")
        for i, (w, c) in enumerate(top5, 1):
            f.write(f"{i}. {w:<15} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                     # 'a' mode
        f.write(f"Log analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    create_log()
    stats = analyze()
    write_report(*stats)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
