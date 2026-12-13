from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[2]
IMAGES = ROOT / "assets" / "images"

# Source PNGs are intentionally retained. The site will reference only these
# optimized derivatives once the conversion step finishes.
FILES = [
    ("FireIce_Cover.png", "FireIce_Cover_200.webp", 200, "square", 86),
    ("Smoke_Cover_2.0.png", "Smoke_Cover_2.0.webp", 1600, "fit", 88),
    ("darkcry_logo.png", "darkcry_logo.webp", 400, "thumbnail", 88),
    ("postit.png", "postit.webp", 900, "thumbnail", 88),
    ("smoke_recipe_01_gingerbread_house.png", "smoke_recipe_01_gingerbread_house.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_02_substitute_milk.png", "smoke_recipe_02_substitute_milk.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_03_heavy_meal.png", "smoke_recipe_03_heavy_meal.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_04_filet_ribeye.png", "smoke_recipe_04_filet_ribeye.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_05_coffee.png", "smoke_recipe_05_coffee.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_06a_spicy.png", "smoke_recipe_06a_spicy.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_07a_higher_fire.png", "smoke_recipe_07a_higher_fire.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_08a_change_the_cook.png", "smoke_recipe_08a_change_the_cook.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_09a_keep_the_wrapper.png", "smoke_recipe_09a_keep_the_wrapper.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_06b_red_velvet.png", "smoke_recipe_06b_red_velvet.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_07b_cough_syrup.png", "smoke_recipe_07b_cough_syrup.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_08b_bitter_swallow.png", "smoke_recipe_08b_bitter_swallow.webp", 1400, "thumbnail", 90),
    ("smoke_recipe_09b_black_licorice.png", "smoke_recipe_09b_black_licorice.webp", 1400, "thumbnail", 90),
]

def as_webp(source: Path, target: Path, max_edge: int, mode: str, quality: int) -> None:
    with Image.open(source) as opened:
        image = ImageOps.exif_transpose(opened)
        has_alpha = "A" in image.getbands()
        image = image.convert("RGBA" if has_alpha else "RGB")

        if mode == "square":
            image = ImageOps.fit(
                image,
                (max_edge, max_edge),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5),
            )
        elif image.width > max_edge or image.height > max_edge:
            image.thumbnail((max_edge, max_edge), Image.Resampling.LANCZOS)

        image.save(target, "WEBP", quality=quality, method=6)
        print(
            f"{source.name} ({opened.width}x{opened.height}) -> "
            f"{target.name} ({image.width}x{image.height}), {target.stat().st_size:,} bytes"
        )

def main() -> None:
    for source_name, target_name, max_edge, mode, quality in FILES:
        source = IMAGES / source_name
        target = IMAGES / target_name
        if not source.is_file():
            raise FileNotFoundError(f"Missing source image: {source}")
        as_webp(source, target, max_edge, mode, quality)

if __name__ == "__main__":
    main()
