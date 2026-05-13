import subprocess
import platform

target = "google.com"

# ANSI colors
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

count_flag = "-n" if platform.system().lower() == "windows" else "-c"

result = subprocess.run(
    ["ping", count_flag, "1", target],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print(f"{GREEN}Success!{RESET} The host is online.")
else:
    print(f"{RED}Failed.{RESET} Could not reach the host.")

input("\nPress Enter to exit...")