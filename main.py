# Cat Name One-Liner: one original cat name and the reason behind it, written to entry.txt.
import os

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    text = "Mothball: named because he sleeps exclusively inside the grandfather clock, emerging at dusk covered in yellow dust and ticking with the movement."
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
