"""Summarize severity levels and frequent errors in a local log file."""
import argparse
from collections import Counter
from pathlib import Path
import re

LEVEL = re.compile(r"\b(DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL|FATAL)\b", re.IGNORECASE)


def analyze_log(path):
    counts = Counter()
    errors = Counter()
    total = 0
    with open(path, encoding="utf-8", errors="replace") as file:
        for line in file:
            total += 1
            match = LEVEL.search(line)
            if not match:
                counts["UNKNOWN"] += 1
                continue
            severity = match.group(1).upper()
            severity = {"WARN": "WARNING", "FATAL": "CRITICAL"}.get(severity, severity)
            counts[severity] += 1
            if severity in ("ERROR", "CRITICAL"):
                message = line[match.end():].strip(" ]:-\t\r\n")
                errors[message or "(no message)"] += 1
    return total, counts, errors


def format_report(total, counts, errors):
    report = ["Software Log Analyzer", f"Total lines: {total}", "", "Severity counts:"]
    for level in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL", "UNKNOWN"):
        report.append(f"  {level}: {counts[level]}")
    report.extend(["", "Top error messages:"])
    if errors:
        for message, count in errors.most_common(5):
            report.append(f"  {count}x {message}")
    else:
        report.append("  None")
    return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(description="Analyze a local software log.")
    parser.add_argument("logfile", help="Path to the input log")
    parser.add_argument("--output", help="Optional path for a text report")
    args = parser.parse_args()
    try:
        total, counts, errors = analyze_log(args.logfile)
        report = format_report(total, counts, errors)
        print(report)
        if args.output:
            if Path(args.output).resolve() == Path(args.logfile).resolve():
                raise ValueError("Report must not overwrite the log file.")
            Path(args.output).write_text(report + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
