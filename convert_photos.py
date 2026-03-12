
import os, sys
from pathlib import Path


SOURCE_FOLDER = r"C:\Users\asus\Downloads\Mother_s day"
OUTPUT_FOLDER = r"C:\Users\asus\OneDrive\Documents\git\mother-s-day\pics\box2"

SUPPORTED = {'.heic', '.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff', '.tif'}

def main():

    try:
        from pillow_heif import register_heif_opener
        register_heif_opener()
        print("✓ HEIC support loaded")
    except ImportError:
        print("⚠  pillow-heif not found – HEIC files will be skipped.")
        print("   Run:  pip install pillow-heif\n")

    from PIL import Image

    src = Path(SOURCE_FOLDER)
    out = Path(OUTPUT_FOLDER)

    if not src.exists():
        print(f"\n✗  Source folder not found:\n   {src}")
        input("\nPress Enter to exit...")
        sys.exit(1)

    out.mkdir(parents=True, exist_ok=True)

    files = sorted(
        [f for f in src.iterdir() if f.is_file() and f.suffix.lower() in SUPPORTED],
        key=lambda f: f.name.lower()
    )

    if not files:
        print(f"\n✗  No supported images found in:\n   {src}")
        input("\nPress Enter to exit...")
        sys.exit(1)

    print(f"\nFound {len(files)} image(s). Converting to JPG...\n")

    success = 0
    for i, filepath in enumerate(files, start=1):
        dest = out / f"{i}.jpg"
        try:
            with Image.open(filepath) as img:
                if img.mode in ("RGBA", "P", "LA"):
                    bg = Image.new("RGB", img.size, (255, 255, 255))
                    if img.mode == "P":
                        img = img.convert("RGBA")
                    bg.paste(img, mask=img.split()[-1] if img.mode in ("RGBA","LA") else None)
                    img = bg
                else:
                    img = img.convert("RGB")

                img.save(dest, "JPEG", quality=92, optimize=True)
                print(f"  [{i:02d}/{len(files)}]  {filepath.name}  ->  {dest.name}")
                success += 1
        except Exception as e:
            print(f"  [{i:02d}/{len(files)}]  FAILED: {filepath.name}  ({e})")

    print(f"\n✓  Done!  {success}/{len(files)} images saved to:")
    print(f"   {out}")
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()