import os

def print_precise_failures():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-393.log"
    if not os.path.exists(log_path):
        print(f"Log path does not exist: {log_path}")
        return

    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Split by failures
    failures = content.split("___ FAILURES ___")[1] if "___ FAILURES ___" in content else content
    if "=== FAILURES ===" in content:
        failures = content.split("=== FAILURES ===")[1]
    
    sections = failures.split("_____________________________")
    for section in sections:
        if "test_checkout_valid_flow" in section:
            print("=== test_checkout_valid_flow Traceback ===")
            print("\n".join(section.splitlines()[:40]))
        elif "test_add_single_product_to_cart" in section:
            print("=== test_add_single_product_to_cart Traceback ===")
            print("\n".join(section.splitlines()[:40]))
        elif "test_cancel_checkout_step_two" in section:
            print("=== test_cancel_checkout_step_two Traceback ===")
            print("\n".join(section.splitlines()[:40]))

if __name__ == "__main__":
    print_precise_failures()
