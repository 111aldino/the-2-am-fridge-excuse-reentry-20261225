import os

ENTRY = "I auto-ordered snacks; your card declined. At 2 a.m., I'm chilling one heroic pickle."


def main():
    assert 1 <= len(ENTRY) <= 100
    assert len(ENTRY.split()) <= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
