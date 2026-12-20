# Name: Yash Kumar Nirmalkar
# Roll Number (ERP): RU-25-11628
# Section: B
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime

LOG_LINES = [
    ("2026-12-01 08:00:01", "INFO", "Server started on port 8080"),
    ("2026-12-01 08:00:05", "INFO", "Database connection established"),
    ("2026-12-01 08:05:12", "WARNING", "High memory usage detected"),
    ("2026-12-01 08:10:44", "INFO", "User login successful"),
    ("2026-12-01 08:15:30", "ERROR", "Database query timeout"),
    ("2026-12-01 08:16:02", "INFO", "Retrying database query"),
    ("2026-12-01 08:20:19", "INFO", "User login successful"),
    ("2026-12-01 08:25:48", "WARNING", "Disk space below 20 percent"),
    ("2026-12-01 08:30:00", "INFO", "Scheduled backup started"),
    ("2026-12-01 08:42:11", "ERROR", "Backup failed due to disk space"),
    ("2026-12-01 08:45:27", "INFO", "User logout successful"),
    ("2026-12-01 09:00:03", "INFO", "Cache cleared successfully"),
    ("2026-12-01 09:10:50", "WARNING", "Slow response from payment service"),
    ("2026-12-01 09:12:34", "ERROR", "Payment service unreachable"),
    ("2026-12-01 09:13:00", "INFO", "Retrying payment service"),
    ("2026-12-01 09:15:21", "INFO", "Payment service restored"),
    ("2026-12-01 09:30:42", "INFO", "User login successful"),
    ("2026-12-01 09:45:09", "WARNING", "High memory usage detected"),
    ("2026-12-01 10:00:00", "INFO", "Scheduled backup started"),
    ("2026-12-01 10:20:15", "INFO", "Backup completed successfully"),
    ("2026-12-01 10:35:40", "ERROR", "Database query timeout"),
    ("2026-12-01 10:36:10", "INFO", "Database connection restored"),
    ("2026-12-01 11:00:00", "INFO", "User logout successful"),
    ("2026-12-01 11:05:59", "INFO", "Server shutdown initiated"),
]
LEVELS = ("INFO", "WARNING", "ERROR")


def main():
    # 1. write mode: generate the log
    with open("server.log", "w") as f:
        for ts, level, msg in LOG_LINES:
            f.write(f"{ts} {level} {msg}\n")

    # 2. read mode: analyse
    lines = words = chars = 0
    severity = Counter()
    word_counter = Counter()
    with open("server.log", "r") as f:
        for line in f:
            lines += 1
            chars += len(line)
            words += len(line.split())
            for lvl in LEVELS:
                if f" {lvl} " in line:
                    severity[lvl] += 1
            for w in re.findall(r"[A-Za-z]+", line.lower()):
                if w.upper() not in LEVELS:           # ignore severity labels
                    word_counter[w] += 1
    top5 = word_counter.most_common(5)

    # 3. write mode: report
    with open("report.txt", "w") as rep:
        rep.write("========== SERVER LOG REPORT ==========\n")
        rep.write(f"Total lines      : {lines}\n")
        rep.write(f"Total words      : {words}\n")
        rep.write(f"Total characters : {chars}\n\n")
        rep.write("Severity counts:\n")
        for lvl in LEVELS:
            rep.write(f"  {lvl:<8}: {severity[lvl]}\n")
        rep.write("\nTop 5 most frequent words (excluding severity labels):\n")
        for rank, (w, c) in enumerate(top5, start=1):
            rep.write(f"  {rank}. {w:<12} {c}\n")

    # 4. append mode: audit trail
    with open("audit.txt", "a") as audit:
        audit.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - report.txt generated from server.log\n")

    with open("report.txt") as rep:
        print(rep.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
