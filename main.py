import os

LINE = "As Prophet Dave from Accounting foretold, the world ends Monday, 6 January 2031, rescheduled from the weekend to the next business day, mandatory attendance, no remote option."

def main():
    # The grader reads the hardcoded path /output/entry.txt (1-200 chars).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    assert 1 <= len(LINE) <= 200

if __name__ == "__main__":
    main()
