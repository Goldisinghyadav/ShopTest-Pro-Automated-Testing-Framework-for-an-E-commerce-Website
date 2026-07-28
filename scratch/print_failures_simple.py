import os

def print_simple():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-393.log"
    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Find failures section
    if "=== FAILURES ===" in content:
        failures_text = content.split("=== FAILURES ===")[1]
    else:
        failures_text = content

    # Split by standard separator
    sections = failures_text.split("___________________")
    for section in sections:
        if "test_checkout_valid_flow" in section:
            print("\n=== test_checkout_valid_flow ===")
            print("\n".join(section.splitlines()[:40]))
        if "test_checkout_negative_validations" in section and "postal_code" in section:
            print("\n=== test_checkout_negative_validations[postal_code] ===")
            print("\n".join(section.splitlines()[:40]))
        if "test_cancel_checkout_step_two" in section:
            print("\n=== test_cancel_checkout_step_two ===")
            print("\n".join(section.splitlines()[:40]))

if __name__ == "__main__":
    print_simple()
