import os

def parse_checkout_error():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-393.log"
    if not os.path.exists(log_path):
        print(f"Log path does not exist: {log_path}")
        return

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Split into sections based on failures/errors
    if "=== ERRORS ===" in content:
        errors_section = content.split("=== ERRORS ===")[1]
        print("=== ERRORS ===")
        print(errors_section[:4000])

    if "=== FAILURES ===" in content:
        failures_section = content.split("=== FAILURES ===")[1]
        print("=== FAILURES ===")
        print(failures_section[:4000])

if __name__ == "__main__":
    parse_checkout_error()
