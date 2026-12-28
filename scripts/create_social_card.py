from PIL import Image, ImageDraw, ImageFont
from pathlib import Path


WIDTH = 1200
HEIGHT = 627
OUTPUT = Path(__file__).resolve().parent.parent / "images" / "social_card.png"


def font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


image = Image.new("RGB", (WIDTH, HEIGHT), "#2e3141")
draw = ImageDraw.Draw(image)

draw.rectangle((0, 0, 24, HEIGHT), fill="#4c5c96")
draw.rectangle((24, 0, 31, HEIGHT), fill="#ffffff")

name_font = font(82, bold=True)
role_font = font(49, bold=True)
stack_font = font(34)

draw.text((90, 145), "Sunny Patel", fill="#ffffff", font=name_font)
draw.text((90, 260), "Data and Analytics Engineering", fill="#dfe5ff", font=role_font)
draw.text((90, 375), "dbt  ·  Snowflake  ·  SQL  ·  Python  ·  Power BI", fill="#ffffff", font=stack_font)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
image.save(OUTPUT, format="PNG", optimize=True)
print(OUTPUT)
