import os

# Alarm clock text at 5 a.m., first draft CEO/intern contrast, ends with a period.
ENTRY = "5:00 a.m. Rise and shine, coward. You set me like a CEO but hit snooze like an unpaid intern. We both know who runs this house."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
