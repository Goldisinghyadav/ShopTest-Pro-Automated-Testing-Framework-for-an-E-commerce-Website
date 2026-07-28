import re
import os

def parse_failures():
    log_path = r"C:\Users\goldi\.gemini\antigravity\brain\0a4eafbd-e079-4827-8521-c21cf2234fda\.system_generated\tasks\task-393.log"
    with open(log_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Find failures section
    if "=== FAILURES ===" in content:
        failures_section = content.split("=== FAILURES ===")[1]
    else:
        print("FAILURES section not found.")
        return

    # Use regex to find pytest headers, e.g., ____________________ test_name ____________________
    pattern = r"___+ (test_[a-zA-Z0-9_]+(?:\[[^\]]*\])?) ___+"
    matches = list(re.finditer(pattern, failures_section))
    
    for i in range(len(matches)):
        start = matches[i].start()
        end = matches[i+1].start() if i+1 < len(matches) else len(failures_section)
        
        test_name = matches[i].group(1)
        block = failures_section[start:end]
        
        print(f"\n==========================================")
        print(f"TEST FAILURE: {test_name}")
        print(f"==========================================")
        
        # print first 25 lines of the block
        print("\n".join(block.splitlines()[:25]))

if __name__ == "__main__":
    parse_failures()
