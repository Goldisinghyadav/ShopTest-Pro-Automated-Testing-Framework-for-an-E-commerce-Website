import os

def parse_verify_cart():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-352.log"
    if not os.path.exists(log_path):
        print(f"Log path does not exist: {log_path}")
        return

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    printing = False
    log_lines = []
    for line in lines:
        if "test_verify_cart" in line and "Starting" in line:
            printing = True
        if printing:
            log_lines.append(line)
        if "tearing down driver session" in line and printing:
            printing = False
            log_lines.append(line)
            log_lines.append("\n=== END OF SESSION ===\n")

    print("".join(log_lines[:150]))

if __name__ == "__main__":
    parse_verify_cart()
