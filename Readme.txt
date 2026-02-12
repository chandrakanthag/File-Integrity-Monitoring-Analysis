-----------------------------------------------------------------------------------------------------------------
🔐 File Integrity Monitoring (FIM) Log Analyzer – Python

This project is a Python-based File Integrity Monitoring (FIM) log analysis tool.
It reads FIM logs in JSON format, cleans the data, analyzes file changes, and shows visual reports using graphs.

This helps in detecting suspicious file activity on a Linux system such as:

File modifications

File creation & deletion

Metadata changes

File replacements

Renamed files

Suspicious file types

-----------------------------------------------------------------------------------------------------------------

📌 Features

✅ Reads FIM logs from JSON file
✅ Skips wrong formatted log lines safely
✅ Removes duplicate logs
✅ Detects:

Modified files

Created files

Deleted files

Metadata changes

Renamed files

Replaced files

-----------------------------------------------------------------------------------------------------------------

✅ Finds:

Most changed files

Peak attack time window

Files changed during peak time

Severity level of changes (High / Medium / Low)

Suspicious file extensions (.sh, .py, .elf, .bin, hidden files)

-----------------------------------------------------------------------------------------------------------------

✅ Generates:

Terminal security report

GUI charts using Matplotlib

Change type pie chart

Top changed files bar chart

Severity distribution

Changes over time graph

-----------------------------------------------------------------------------------------------------------------

🧠 What This Project Demonstrates

File Integrity Monitoring concept

Log parsing and cleaning

Security event analysis

Suspicious behavior detection

Data analysis using Pandas

Visualization using Matplotlib

Linux security awareness


file-integrity-monitoring-analysis/
│
├── analyzer.py          # Your main Python script
├── hash_log.json        # FIM log file (not uploaded with real values)
├── README.md

-----------------------------------------------------------------------------------------------------------------

⚙️ Requirements

Python 3.10+

Linux (Tested on Kali Linux)

Python Libraries

pip install pandas matplotlib numpy

-----------------------------------------------------------------------------------------------------------------

▶️ How to Run

1️⃣ Update log file path in code:

LOG_FILE = "/home/kali/BACKUP/back_up_hash/Integrity_check_with_Hash_and_Mdate/hash_log.json"

2️⃣ Run the script:

chmod +x analyzer.py
./analyzer.py

or 

python3 analyzer.py

-----------------------------------------------------------------------------------------------------------------

📊 Output
Terminal Report

Total logs

Cleaned logs

Duplicate removed

Peak activity window

Most modified files

Severity level report

Suspicious file list

GUI Dashboard

Pie chart: Change types

Bar chart: Top modified files

Bar chart: Severity distribution

Line chart: Changes over time

| Status           | Severity |
| ---------------- | -------- |
| Deleted          | Low      |
| Modified         | Medium   |
| Renamed          | Medium   |
| MetaData Changed | High     |
| File Replaced    | High     |
| Created          | High     |

-----------------------------------------------------------------------------------------------------------------

🚩 Suspicious File Detection

Files are flagged if:

They end with .sh, .py, .elf, .bin

They are hidden files (.filename)

-----------------------------------------------------------------------------------------------------------------

🎯 Use Cases

Mini project for cybersecurity students

File tampering detection

SOC practice

Log analysis practice

Blue team learning

Interview portfolio project

-----------------------------------------------------------------------------------------------------------------

🔮 Future Improvements (Optional)

Email / Slack alerts

Real-time file monitoring

Export report to PDF

Web dashboard

Machine learning based anomaly detection

-----------------------------------------------------------------------------------------------------------------

🧑‍💻 Author

Chandrakanth A G
Cybersecurity & Python Automation Learner

GitHub: https://github.com/chandrakanthag
Website: https://chandrakanthag.github.io/CHANDRAKANTH-A-G/
LinkedIn: https://www.linkedin.com/in/chandrakanth-a-g/