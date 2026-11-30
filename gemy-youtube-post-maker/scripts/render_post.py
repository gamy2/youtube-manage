"""Render a YouTube Community post from a UTF-8 JSON specification."""

import argparse
from functools import lru_cache
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory

# Load a local FriBiDi before Pillow initializes FreeType.
if sys.platform == "win32" and sys.prefix != sys.base_prefix:
    dll = Path(sys.prefix) / "Scripts" / "libfribidi-0.dll"
    if dll.is_file():
        from ctypes import WinDLL

        _fribidi = WinDLL(str(dll))

from PIL import Image, ImageDraw, ImageFont, ImageOps, features

from validate_post import check_post


SIZE = 1080
BG, HONEY, OLIVE, CREAM = "#22241E", "#FFC85A", "#404827", "#F4EDD8"
FONTS = Path(__file__).resolve().parents[1] / "assets" / "fonts"
RTL = {"direction": "rtl", "language": "ar"} if features.check("raqm") else {}


def visual_text(text):
    if RTL:
        return text
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
    except ImportError:
        raise ValueError("Install the dependencies in requirements.txt for Arabic shaping.") from None
    reshaper = arabic_reshaper.ArabicReshaper({
        "delete_harakat": False,
        "shift_harakat_position": True,
        "support_ligatures": False,
    })
    return get_display(reshaper.reshape(text), base_dir="R")


@lru_cache(maxsize=48)
def load_font(face, size):
    if not RTL:
        # Tajawal uses OpenType substitutions for joined Arabic glyphs.
        # Amiri also maps presentation forms for Pillow's basic layout engine.
        face = face.replace("Tajawal-", "Amiri-")
    try:
        return ImageFont.truetype(str(FONTS / f"{face}.ttf"), size)
    except OSError:
        raise ValueError(f"Could not load the bundled font {face}.ttf.") from None


def text_field(value, label, limit=None):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string.")
    value = " ".join(value.split())
    if "*" in value and not re.fullmatch(r"(?:.* )?\*[^*\s](?:[^*]*[^*\s])?\*(?: .*)?", value):
        raise ValueError(f"{label} needs a single highlight on a complete word or phrase.")
    if value.count("*") not in (0, 2):
        raise ValueError(f"{label} contains more than one highlight.")
    if limit and len(value.split()) > limit:
        raise ValueError(f"{label} must be at most {limit} words.")
    return value


def read_spec(path):
    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(spec, dict):
        raise ValueError("The spec must be a JSON object.")
    channel = spec.get("channel")
    if channel is not None:
        channel = text_field(channel, "channel")
    if channel and "*" in channel:
        raise ValueError("channel cannot contain highlight markers.")
    slides = spec.get("slides")
    if not isinstance(slides, list) or not 2 <= len(slides) <= 5:
        raise ValueError("Provide 2–5 content slides. The closing slide is added automatically.")
    for number, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict):
            raise ValueError(f"Slide {number} must be a JSON object.")
        kind = slide.get("type")
        if kind not in ("cover", "point", "list", "illustration", "comparison"):
            raise ValueError(f"Slide {number} has an invalid content slide type.")
        fields = {"title": 10 if kind == "cover" else 8}
        if kind == "cover" and "kicker" in slide:
            fields["kicker"] = 6
        if kind == "comparison":
            fields["title"] = 5
            fields["body"] = 5
        elif "body" in slide:
            fields["body"] = 22
        if kind == "point":
            fields["body"] = 22
        for field, limit in fields.items():
            slide[field] = text_field(slide.get(field), f"Slide {number} {field}", limit)
        strings = [slide[field] for field in fields]
        if kind == "list":
            items = slide.get("items")
            if not isinstance(items, list) or not 2 <= len(items) <= 4:
                raise ValueError(f"Slide {number} needs 2–4 list items.")
            slide["items"] = [text_field(item, f"Slide {number} item", 8) for item in items]
            strings.extend(slide["items"])
        if sum(value.count("*") for value in strings) > 2:
            raise ValueError(f"Slide {number} has more than one highlighted phrase.")
        if kind in ("illustration", "comparison"):
            art = Path(text_field(slide.get("image"), f"Slide {number} image"))
            art_root = (path.parent / "art").resolve()
            image_path = (path.parent / art).resolve()
            if art.is_absolute() or not image_path.is_relative_to(art_root) or not image_path.is_file():
                raise ValueError(f"Slide {number} image must be an existing file inside art/.")
            slide["image"] = image_path
    return channel, slides


def runs(draw, tokens, font):
    """Keep each marked phrase intact and place the runs from right to left."""
    groups = []
    for token in tokens:
        marked = token.startswith("*")
        cleaned = token.strip("*")
        if groups and groups[-1][0] == marked:
            groups[-1][1].append(cleaned)
        else:
            groups.append((marked, [cleaned]))
    result = []
    for marked, words in groups:
        text = visual_text(" ".join(words))
        bounds = draw.textbbox((0, 0), text, font=font, anchor="ls", **RTL)
        advance = draw.textlength(text, font=font, **RTL)
        left, top, right, bottom = bounds
        result.append((marked, text, min(0, left), top, max(advance, right), bottom))
    return result


def line_width(parts, gap):
    return sum(right - left for _, _, left, _, right, _ in parts) + gap * (len(parts) - 1)


def text_box(draw, value, box, size, *, face="Tajawal-Bold", light=False, align="right"):
    x0, y0, x1, y1 = box
    tokens = re.findall(r"\*[^*]+\*|\S+", value)
    foreground = OLIVE if light else CREAM
    for font_size in range(size, 43, -2):
        font = load_font(face, font_size)
        gap = max(14, round(draw.textlength(" ", font=font) + 10))
        lines, current = [], []
        for token in tokens:
            candidate = current + [token]
            if current and line_width(runs(draw, candidate, font), gap) > x1 - x0 - 16:
                lines.append(runs(draw, current, font))
                candidate = [token]
            current = candidate
        lines.append(runs(draw, current, font))
        widths = [line_width(line, gap) for line in lines]
        heights = [(min(part[3] for part in line), max(part[5] for part in line)) for line in lines]
        leading = round(font_size * 0.3)
        height = sum(bottom - top for top, bottom in heights) + leading * (len(lines) - 1)
        if max(widths) <= x1 - x0 - 16 and height + 12 <= y1 - y0:
            break
    else:
        raise ValueError(f"Text overflows its layout. Shorten this line: {value!r}")

    y = y0 + (y1 - y0 - height) / 2
    for line, width, (top, bottom) in zip(lines, widths, heights):
        right_edge = x1 - 8 if align == "right" else (x0 + x1 + width) / 2
        baseline = y - top
        for marked, text, left, run_top, right, run_bottom in line:
            x = right_edge - right
            if marked and light:
                draw.rounded_rectangle(
                    (x + left - 7, baseline + run_top - 5, x + right + 7, baseline + run_bottom + 5),
                    radius=10, fill=HONEY,
                )
            draw.text((x, baseline), text, font=font, fill=HONEY if marked and not light else foreground,
                      anchor="ls", **RTL)
            right_edge -= right - left + gap
        y += bottom - top + leading


def card(draw, box):
    draw.rounded_rectangle(box, radius=35, fill=CREAM)


def illustration(canvas, image_path):
    box = (90, 90, 990, 660)
    width, height = box[2] - box[0], box[3] - box[1]
    with Image.open(image_path) as source:
        art = ImageOps.fit(ImageOps.exif_transpose(source).convert("RGBA"), (width, height))
    background = Image.new("RGBA", art.size, BG)
    background.alpha_composite(art)
    mask = Image.new("L", art.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width - 1, height - 1), radius=35, fill=255)
    canvas.paste(background.convert("RGB"), box[:2], mask)


def render_slide(slide, number):
    canvas = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(canvas)
    kind = slide["type"]
    title, body = slide["title"], slide.get("body")
    if kind == "cover":
        if slide.get("kicker"):
            text_box(draw, slide["kicker"], (90, 135, 990, 236), 52)
        draw.rounded_rectangle((870, 255, 981, 265), radius=5, fill=HONEY)
        text_box(draw, title, (90, 292, 990, 700 if body else 849), 118)
        if body:
            text_box(draw, body, (90, 720, 990, 935), 67, face="Tajawal-Regular")
    elif kind == "point":
        card(draw, (90, 168, 990, 902))
        draw.text((925, 275), str(number), font=load_font("Tajawal-Bold", 60),
                  anchor="rs", fill=OLIVE)
        draw.rounded_rectangle((800, 300, 927, 312), radius=6, fill=HONEY)
        text_box(draw, title, (149, 345, 940, 554), 90, light=True)
        text_box(draw, body, (149, 584, 940, 832), 66, light=True, face="Tajawal-Regular")
    elif kind == "list":
        text_box(draw, title, (90, 90, 990, 289), 88)
        y = 310
        if body:
            text_box(draw, body, (90, y, 990, y + 175), 56, face="Tajawal-Regular")
            y += 195
        row_height = min(175, (990 - y - 16 * (len(slide["items"]) - 1)) // len(slide["items"]))
        for index, item in enumerate(slide["items"], start=1):
            card(draw, (90, y, 990, y + row_height))
            draw.text((935, y + row_height / 2), str(index), fill=OLIVE,
                      font=load_font("Tajawal-Bold", 50), anchor="rm")
            text_box(draw, item, (135, y + 4, 860, y + row_height - 4), 60, light=True)
            y += row_height + 16
    elif kind == "comparison":
        with Image.open(slide["image"]) as source:
            art = ImageOps.fit(
                ImageOps.exif_transpose(source).convert("RGB"),
                (SIZE, SIZE),
                Image.Resampling.LANCZOS,
            )
        canvas.paste(art)
        draw.rectangle((0, 535, SIZE - 1, 544), fill=CREAM)
        for label, y in ((title, 420), (body, 898)):
            card(draw, (300, y, 780, y + 92))
            text_box(draw, label, (320, y, 760, y + 92), 70, light=True, align="center")
    else:
        illustration(canvas, slide["image"])
        card(draw, (90, 690, 990, 990))
        text_box(draw, title, (135, 710, 945, 832 if body else 968), 88, light=True)
        if body:
            text_box(draw, body, (135, 838, 945, 975), 60, light=True, face="Tajawal-Regular")
    return canvas


def render_closing(channel):
    canvas = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(canvas)
    offset = 0 if channel else 40
    text_box(draw, "اللَّهُمَّ صَلِّ وَسَلِّمْ", (100, 240 + offset, 980, 360 + offset),
             92, face="Amiri-Bold", align="center")
    text_box(draw, "عَلَى نَبِيِّنَا مُحَمَّدٍ", (100, 370 + offset, 980, 490 + offset),
             92, face="Amiri-Bold", align="center")
    text_box(draw, "*اشترك في القناة*", (100, 565 + offset, 980, 710 + offset), 77, align="center")
    if channel:
        text_box(draw, channel, (100, 735, 980, 910), 62, face="Tajawal-Regular", align="center")
    return canvas


def render(path):
    channel, slides = read_spec(path)
    images = [render_slide(slide, number) for number, slide in enumerate(slides, start=1)]
    images.append(render_closing(channel))
    out = path.parent / "out"
    out.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as temp:
        stage = Path(temp)
        preview = Image.new("RGB", (3 * 360, ((len(images) + 2) // 3) * 360), CREAM)
        for index, image in enumerate(images):
            image.save(stage / f"{index + 1:02d}.png", optimize=True)
            preview.paste(image.resize((360, 360), Image.Resampling.LANCZOS),
                          ((index % 3) * 360, (index // 3) * 360))
        preview.save(stage / "_preview.png")
        errors = check_post(stage, expected_count=len(images))
        if errors:
            raise ValueError("\n".join(errors))
        staged_names = {file.name for file in stage.iterdir()}
        for file in stage.iterdir():
            file.replace(out / file.name)
        for file in out.glob("[0-9][0-9].png"):
            if file.name not in staged_names:
                file.unlink()
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    args = parser.parse_args()
    try:
        print(render(args.spec.resolve()))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
