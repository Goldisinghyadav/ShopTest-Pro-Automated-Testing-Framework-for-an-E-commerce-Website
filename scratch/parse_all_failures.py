import os

def parse_all_failures():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-393.log"
    if not os.path.exists(log_path):
        print(f"Log path does not exist: {log_path}")
        return

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    failures = []
    capture = False
    current_test = ""
    
    for line in lines:
        if line.startswith("____") and line.endswith("____\n"):
            if capture:
                failures.append("".join(current_test))
            capture = True
            current_test = [line]
        elif capture:
            if "=====" in line or line.startswith("tests/") or "Captured stderr" in line:
                capture = False
                failures.append("".join(current_test))
            else:
                current_test.append(line)
                
    for idx, fail in enumerate(failures):
        print(f"\n--- FAILURE #{idx+1} ---")
        # Print first 20 lines of the traceback
        fail_lines = fail.splitlines()
        print("\n".join(fail_lines[:25]))

if __name__ == "__main__":
    parse_all_failures()
