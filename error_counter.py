error_count = 0

with open("logs/sample.log", "r") as file:
    for line_no, line in enumerate(file, start=1):
        if "ERROR" in line:
            error_count += 1
            print(f"Line {line_no}: {line.strip()}")

print(f"\nTotal Errors: {error_count}")