# Universal Log + Browser Collector  
A cross-platform Python tool that collects **system logs, Sysmon logs, and browser logs** from both **Windows** and **Linux** machines.

This script helps in digital forensics, incident response, and troubleshooting by automatically gathering logs from multiple sources.

---

## 🚀 Features

### **Windows**
- Collects all Windows Event Logs using `wevtutil`
- Collects Sysmon logs (`Microsoft-Windows-Sysmon/Operational`)
- Collects browser data:
  - Google Chrome
  - Microsoft Edge
  - Mozilla Firefox
- Saves everything in `C:\AllLogs`

### **Linux**
- Collects `/var/log/*` files
- Collects Sysmon logs (if Sysmon for Linux is installed)
- Collects browser data:
  - Chrome (`~/.config/google-chrome`)
  - Firefox (`~/.mozilla/firefox`)
- Saves everything in `~/all_logs`

---

## 📦 Folder Structure (Output)

AllLogs/ (Windows)
all_logs/ (Linux)
│
├── Browser_Logs/
│ ├── Chrome/
│ ├── Edge/
│ └── Firefox/
│
├── Sysmon/ 
│
└── *.txt (Event logs)