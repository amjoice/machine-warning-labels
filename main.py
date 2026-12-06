"""Machine-Written Warning Labels: one warning-label sentence in an AI's voice."""
import os

ENTRY = "WARNING: This human charges every device it owns except itself, then blames the Wi-Fi for its mood."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
