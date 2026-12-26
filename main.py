import os

TEXT = (
    "Simmer pork bones, ginger and garlic for 8 hours; season with soy tare "
    "and black garlic oil, add fresh noodles cooked 90 seconds, top with "
    "chashu, ajitama egg, scallions and nori, and serve hot."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
