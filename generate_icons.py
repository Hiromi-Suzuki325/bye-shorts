from PIL import Image, ImageDraw


SIZES = (16, 48, 128)
BASE = 1024
SCALE = BASE / 128


def scaled_box(box):
    return tuple(round(v * SCALE) for v in box)


def draw_icon(size):
    image = Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    card = scaled_box((35, 14, 93, 114))
    radius = round(20 * SCALE)
    draw.rounded_rectangle(card, radius=radius, fill=(255, 23, 68, 255))

    overlay = Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    overlay_draw.rounded_rectangle(card, radius=radius, fill=(0, 0, 0, 30))
    mask = Image.new("L", (BASE, BASE), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rectangle(scaled_box((35, 64, 93, 114)), fill=255)
    image.alpha_composite(Image.composite(overlay, Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0)), mask))

    play = [scaled_box((57, 49))[0:2], scaled_box((57, 79))[0:2], scaled_box((83, 64))[0:2]]
    draw.polygon(play, fill=(255, 255, 255, 255))

    start = scaled_box((40, 27))[0:2]
    end = scaled_box((88, 101))[0:2]
    draw.line((start, end), fill=(17, 24, 39, 255), width=round(15 * SCALE))
    draw.line((start, end), fill=(255, 255, 255, 235), width=round(7 * SCALE))

    return image.resize((size, size), Image.Resampling.LANCZOS)


for icon_size in SIZES:
    draw_icon(icon_size).save(f"icon{icon_size}.png")
