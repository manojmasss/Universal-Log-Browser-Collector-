import os
import platform
import subprocess
import shutil
import time
from pathlib import Path


def run_cmd(cmd):
    try:
        result = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout + result.stderr
    except:
        return "Error executing command"


# ====================================
#   BROWSER LOG COLLECTION
# ====================================

def collect_browser_logs_windows(folder):

    user = os.getlogin()
    chrome_path = fr"C:\Users\{user}\AppData\Local\Google\Chrome\User Data\Default"
    edge_path = fr"C:\Users\{user}\AppData\Local\Microsoft\Edge\User Data\Default"
    firefox_path = fr"C:\Users\{user}\AppData\Roaming\Mozilla\Firefox\Profiles"

    browser_folder = os.path.join(folder, "Browser_Logs")
    os.makedirs(browser_folder, exist_ok=True)

    paths = {
        "Chrome": chrome_path,
        "Edge": edge_path,
        "Firefox": firefox_path
    }

    for browser, path in paths.items():
        if os.path.exists(path):
            out_dir = os.path.join(browser_folder, browser)
            print(f"[+] Collecting {browser} logs...")
            shutil.copytree(path, out_dir, dirs_exist_ok=True)
        else:
            print(f"[-] {browser} not found.")


def collect_browser_logs_linux(folder):

    chrome_path = "/home/$USER/.config/google-chrome/Default"
    firefox_path = "/home/$USER/.mozilla/firefox"

    browser_folder = os.path.join(folder, "Browser_Logs")
    os.makedirs(browser_folder, exist_ok=True)

    if os.path.exists(os.path.expandvars(chrome_path)):
        shutil.copytree(os.path.expandvars(chrome_path),
                        os.path.join(browser_folder, "Chrome"),
                        dirs_exist_ok=True)

    if os.path.exists(os.path.expandvars(firefox_path)):
        shutil.copytree(os.path.expandvars(firefox_path),
                        os.path.join(browser_folder, "Firefox"),
                        dirs_exist_ok=True)


# ====================================
#   WINDOWS SYSTEM + SYSMON LOGS
# ====================================

def collect_windows_logs():
    folder = "C:\\AllLogs"
    os.makedirs(folder, exist_ok=True)

    # 1. Event Logs
    logs = run_cmd("wevtutil el").splitlines()
    for log in logs:
        safe = log.replace("/", "_")
        out = f"{folder}\\{safe}.txt"
        run_cmd(f'wevtutil qe "{log}" /f:text > "{out}"')

    # 2. Sysmon logs
    sysmon_out = f"{folder}\\sysmon_logs.txt"
    run_cmd(f'wevtutil qe "Microsoft-Windows-Sysmon/Operational" /f:text > "{sysmon_out}"')

    # 3. Browser logs
    collect_browser_logs_windows(folder)

    print("[✔] WINDOWS LOG COLLECTION COMPLETED")


# ====================================
#   LINUX SYSTEM + SYSMON LOGS
# ====================================

def collect_linux_logs():
    folder = os.path.expanduser("~/all_logs")
    os.makedirs(folder, exist_ok=True)

    # 1. /var/log
    log_files = run_cmd("find /var/log -type f").splitlines()
    for file in log_files:
        base = os.path.basename(file)
        out = os.path.join(folder, base + ".txt")
        run_cmd(f"sudo cp '{file}' '{out}'")

    # 2. Sysmon logs (if installed)
    sysmon_path = "/var/log/sysmon/"
    if os.path.exists(sysmon_path):
        shutil.copytree(sysmon_path, os.path.join(folder, "Sysmon"), dirs_exist_ok=True)

    # 3. Browser logs
    collect_browser_logs_linux(folder)

    print("[✔] LINUX LOG COLLECTION COMPLETED")


# ====================================
#   MAIN PROGRAM
# ====================================

def main():
    print("========================================")
    print("     UNIVERSAL LOG + BROWSER COLLECTOR   ")
    print("========================================\n")

    os_type = platform.system().lower()

    if "windows" in os_type:
        collect_windows_logs()

    elif "linux" in os_type:
        print("[!] Requires sudo")
        collect_linux_logs()

    else:
        print("Unsupported OS")


if __name__ == "__main__":
    main()