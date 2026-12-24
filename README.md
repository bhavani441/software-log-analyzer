# Software Log Analyzer

A beginner-friendly Python command-line learning project for summarizing local software logs. No third-party libraries are needed.

## Features
- Count DEBUG, INFO, WARNING, ERROR, CRITICAL, and unrecognized log lines
- Display the five most frequent error messages
- Export a text report

## Run
```bash
python log_analyzer.py sample.log
python log_analyzer.py sample.log --output report.txt
python -m unittest -v
```

The sample log contains fictional entries. Replace it with your own non-sensitive log to try the tool.

## Concepts
File handling, regular expressions, dictionaries and counters, functions, command-line arguments, and basic unit tests. The code is an AI-assisted starter implementation; review and customize it as part of your own learning.
