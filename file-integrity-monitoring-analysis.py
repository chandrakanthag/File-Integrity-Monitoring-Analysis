#!/usr/bin/env python3
import pandas as pd
import json
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.dates as mdates

#------------------------------------------------------------------------------------------------------------------------------- log open
count = 0
rows = []

LOG_FILE = "/home/kali/Log.json"

try:
    with open(LOG_FILE) as f:
        content = f.read().strip()
        if not content:
            raise ValueError("Log file is empty")

        for no, line in enumerate(content.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                count += 1
                print(f"Skipped wrong format line: {no}")

except FileNotFoundError:
    print("Error: Log file not found:", LOG_FILE)
    raise SystemExit(1)

except PermissionError:
    print("Error: Permission denied for log file:", LOG_FILE)
    raise SystemExit(1)

except ValueError as e:
    print("Error:", e)
    raise SystemExit(1)


data = pd.DataFrame(rows)

#------------------------------------------------------------------------------------------------------------------------------- string to real date time

data["Log Time"] = pd.to_datetime(data["Log Time"], dayfirst=True, errors="coerce")
data["Change Time"] = pd.to_datetime(data["Change Time"], dayfirst=True, errors="coerce")
#------------------------------------------------------------------------------------------------------------------------------- print raw data

#print("\n========== Raw Logs ==========")
#print(f"Wrong Format Lines Skipped : {count}\n")
#print(data)

#-------------------------------------------------------------------------------------------------------------------------------  removing dup
del_dup_data = data.drop_duplicates(
    subset=["Filename", "Status", "Hash Value", "Change Time"],
    keep="first").copy()

#print("\n========== After Removing Duplicates ==========")
#print(del_dup_data)
#-------------------------------------------------------------------------------------------------------------------------------
MD_Count = del_dup_data[ del_dup_data["Status"] == "Modified" ].shape[0]
CR_Count = del_dup_data[ del_dup_data["Status"] == "Created" ].shape[0]
DL_Count = del_dup_data[ del_dup_data["Status"] == "Deleted" ].shape[0]
MC_Count = del_dup_data[ del_dup_data["Status"] == "MetaData Changed" ].shape[0]
RN_Count = del_dup_data[ del_dup_data["Status"] == "Renamed" ].shape[0]
FR_Count = del_dup_data[ del_dup_data["Status"] == "File Replaced" ].shape[0]
#------------------------------------------------------------------------------------------------------------------------------- top 5 files based on changes

MD = del_dup_data [del_dup_data["Status"] == "Modified"]["Filename"].value_counts().head(5)
MD="Nothing found" if MD.empty else MD.rename_axis(None).to_string()

CR = del_dup_data [del_dup_data["Status"] == "Created"]["Filename"].value_counts().head(5)
CR="Nothing found" if CR.empty else CR.rename_axis(None).to_string()

DL = del_dup_data [del_dup_data["Status"] == "Deleted"]["Filename"].value_counts().head(5)
DL="Nothing found" if DL.empty else DL.rename_axis(None).to_string()

MC = del_dup_data [del_dup_data["Status"] == "MetaData Changed"]["Filename"].value_counts().head(5)
MC="Nothing found" if MC.empty else MC.rename_axis(None).to_string()

RN = del_dup_data [del_dup_data["Status"] == "Renamed"]["Filename"].value_counts().head(5)
RN="Nothing found" if RN.empty else RN.rename_axis(None).to_string()

FR = del_dup_data [del_dup_data["Status"] == "File Replaced"]["Filename"].value_counts().head(5)
FR="Nothing found" if FR.empty else FR.rename_axis(None).to_string()

#------------------------------------------------------------------------------------------------------------------------------- peak time and count

change_time_df = del_dup_data.dropna(subset=["Change Time"])

time_windows = change_time_df["Change Time"].dt.floor("min")
changes_per_minute = change_time_df.groupby(time_windows).size()

if not changes_per_minute.empty:
    peak_window = changes_per_minute.idxmax()
    peak_count = changes_per_minute.max()
    
else:
    peak_window = None
    peak_count = 0
#------------------------------------------------------------------------------------------------------------------------------- peak change files

if peak_window is not None:
    files_in_peak = change_time_df[
        change_time_df["Change Time"].dt.floor("min") == peak_window
    ][["Filename", "Status", "Change Time"]]
else:
    files_in_peak = pd.DataFrame(columns=["Filename", "Status", "Change Time"])

#------------------------------------------------------------------------------------------------------------------------------- files severity

severity_map = {
    "Deleted": "Low",
    "File Replaced": "High",
    "MetaData Changed": "High",
    "Modified": "Medium",
    "Renamed": "Medium",
    "Created": "High"
}

del_dup_data["Severity"] = del_dup_data["Status"].map(severity_map).fillna("Unknown")

high_files = del_dup_data[del_dup_data["Severity"] == "High"]["Filename"].unique()
medium_files = del_dup_data[del_dup_data["Severity"] == "Medium"]["Filename"].unique()
low_files = del_dup_data[del_dup_data["Severity"] == "Low"]["Filename"].unique()

high_str = "\n".join(f"- {f}" for f in high_files) if len(high_files) else "None"
medium_str = "\n".join(f"- {f}" for f in medium_files) if len(medium_files) else "None"
low_str = "\n".join(f"- {f}" for f in low_files) if len(low_files) else "None"

#------------------------------------------------------------------------------------------------------------------------------- suspicous files

SUSPICIOUS_EXTS = (".sh", ".py", ".elf", ".bin")

def is_suspicious_file(filename):
    name = str(filename).lower()
    return name.endswith(SUSPICIOUS_EXTS) or name.startswith(".")


suspicious_df = del_dup_data[del_dup_data["Filename"].apply(is_suspicious_file)]


suspicious_files = suspicious_df["Filename"].unique()


suspicious_str = (
    "\n".join(f"- {f}" for f in sorted(suspicious_files))
    if len(suspicious_files)
    else "None"
)

#------------------------------------------------------------------------------------------------------------------------------- report

report = f"""
============================================================
                   \033[1mREPORT\033[0m
============================================================

Total Raw Logs          : {len(data)}
Total Cleaned           : {len(del_dup_data)}
Duplicate Logs Removed  : {len(data) - len(del_dup_data)}
------------------------------------------------------------
Log Period

From                    : {del_dup_data['Log Time'].min()}
To                      : {del_dup_data['Log Time'].max()}
------------------------------------------------------------
File Correpted Types

Modified                : {MD_Count}
Created                 : {CR_Count}
Deleted                 : {DL_Count}
MetaData Changed        : {MC_Count}
Renamed                 : {RN_Count}
File Replaced           : {FR_Count}
------------------------------------------------------------
Most Change detected Files

{del_dup_data["Filename"].value_counts().head(5).rename_axis(None).to_string()}
------------------------------------------------------------
Most Modified Files

{MD}
------------------------------------------------------------
Most Created Files

{CR}
------------------------------------------------------------
Most Deleted Files

{DL}
------------------------------------------------------------
Most MetaData Changed  Files

{MC}
------------------------------------------------------------
Most Renamed Files

{RN}
------------------------------------------------------------
Most File Replaced Files

{FR}
------------------------------------------------------------
Peak change window
{peak_window} : {peak_count}

Files changed during peak window

{files_in_peak.to_string(index=False)}
------------------------------------------------------------
Files Based on Severity Level

HIGH

{high_str}

MEDIUM
 
{medium_str}

LOW

{low_str}
------------------------------------------------------------
Suspicious files

{suspicious_str}
------------------------------------------------------------
"""

print(report)

#------------------------------------------------------------------------------------------------------------------------------- GUI part
ypoints = np.array([MD_Count, CR_Count, DL_Count, MC_Count, RN_Count, FR_Count])
plabel = ["Modified", "Created", "Deleted", "MetaData Changed", "Renamed", "File Replaced"]


fig, axes = plt.subplots(1, 4, figsize=(15, 5))

wedges, _ = axes[0].pie(ypoints)
axes[0].set_title("Change Types")
axes[0].legend(wedges, plabel, title="Status", loc="best")
#------------------------------------------------------------------------------------------------------------------------------- bar
top5_files = del_dup_data["Filename"].value_counts().head(5)

if not top5_files.empty:
    top5_files.plot(kind="bar", ax=axes[1])
    axes[1].set_title("Top 5 Files by Change Count")
    axes[1].set_xlabel("Filename")
    axes[1].set_ylabel("Number of Changes")
else:
    axes[1].set_title("No file change data to plot")

def count_files(s):
    if not s or s.strip() == "None":
        return 0
    return len([line for line in s.splitlines() if line.strip() and line.strip() != "None"])
#------------------------------------------------------------------------------------------------------------------------------- bar
high_count = count_files(high_str)
medium_count = count_files(medium_str)
low_count = count_files(low_str)

sev_labels = ["High", "Medium", "Low"]
sev_values = [high_count, medium_count, low_count]

axes[2].bar(sev_labels, sev_values)
axes[2].set_title("Severity Distribution")
axes[2].set_xlabel("Severity")
axes[2].set_ylabel("Count")

#------------------------------------------------------------------------------------------------------------------------------- graph
change_time_df = del_dup_data.dropna(subset=["Change Time"])

changes_per_hour = (
    change_time_df
    .set_index("Change Time")
    .resample("1h")
    .size()
    .asfreq("1h", fill_value=0) 
)

if not changes_per_hour.empty:
    axes[3].plot(changes_per_hour.index, changes_per_hour.values)
    axes[3].set_title("Changes Detected Over Time")
    axes[3].set_xlabel("Time")
    axes[3].set_ylabel("Number of Changes")


    axes[3].xaxis.set_major_locator(mdates.HourLocator(interval=4))
    axes[3].xaxis.set_major_formatter(mdates.DateFormatter('%d-%m %H:%M'))
    axes[3].figure.autofmt_xdate()
else:
    axes[3].set_title("No change-time data available")


plt.tight_layout()
plt.show()
