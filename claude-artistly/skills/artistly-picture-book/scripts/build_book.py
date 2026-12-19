#!/usr/bin/env python3
"""Build KDP picture-book files from a book.json and Artistly images.

Outputs, in the build folder:
  interior.pdf           paperback/hardcover interior, single pages, with bleed
  cover-paperback.pdf    wrap cover: back, spine, front, with bleed
  cover-hardcover.pdf    wrap cover from the KDP cover calculator's dimensions
  ebook/0001.jpg ...     Kindle Create page images, text included, no bleed
  ebook-cover.jpg        1600 x 2560 eBook cover
  review.pdf             client review copy: picture, heading, text and status per page
  reading.pdf            the book to read on screen or print at home: trim size, no bleed, covers included
  print-interior.pdf     for another printer: bleed on every side (book.json "print" settings)
  print-cover.pdf        wrap cover for another printer, spine from print.spine_in
  report.txt             page count, spine and cover sizes, image resolution, warnings

The browser version, book-builder.html beside this script, needs nothing installed and also
writes the Kindle EPUB with alt text and the Word file; this script is for users who have Python.

Needs Python 3.8+ and Pillow. Every page is rendered as one flattened image at
300 DPI (text included), so the PDFs have no fonts to embed and nothing to flatten.

Usage:
  python build_book.py book.json                 build everything book.json asks for
  python build_book.py book.json --check         report only, write nothing but report.txt
  python build_book.py book.json --only review   one output (paperback, hardcover, ebook, review, reading, print)
  python build_book.py book.json --lang fr      a translated edition (book.json "languages")

KDP figures (December 2026) are in the KDP dict below; reference: references/kdp.md.
"""
import argparse
import io
import json
import os
import re
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageStat
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required: pip install Pillow")

DPI = 300

KDP = {
    "bleed": 0.125,                     # trimmed from top, bottom and outside edge
    "min_pages": {"paperback": 24, "hardcover": 75},
    "gutter": [(150, 0.375), (300, 0.5), (500, 0.625), (700, 0.75), (828, 0.875)],
    "outside_margin_bleed": 0.375,      # minimum from trim, outside/top/bottom, with bleed
    "spine_per_page": {"premium-color": 0.002347, "standard-color": 0.002252,
                       "white": 0.002252, "cream": 0.0025},
    "spine_text_min_pages": 79,
    "spine_text_inset": 0.0625,
    "cover_safe": 0.25,                 # paperback: text from trim
    "barcode": (2.0, 1.2),              # width, height, lower right of the back cover
    "barcode_inset": 0.25,
    "hc_wrap": 0.51,                    # hardcover: art past each board edge
    "hc_safe": 0.635,                   # hardcover: text from the book edge
    "hc_hinge": 0.4,                    # hardcover: gap between spine and safe area
    "ebook_cover": (1600, 2560),
}

# Picture-book trims (width, height): which formats KDP offers, and paperback max pages
# for premium colour. Source: KDP help "Set Trim Size, Bleed, and Margins".
TRIMS = {
    (8.5, 8.5): {"paperback": 590},
    (8.25, 8.25): {"paperback": 800},
    (8.0, 10.0): {"paperback": 828},
    (8.5, 11.0): {"paperback": 590},
    (8.25, 6.0): {"paperback": 800},
    (7.0, 10.0): {"paperback": 828, "hardcover": 550},
    (8.25, 11.0): {"hardcover": 550},
    (6.0, 9.0): {"paperback": 828, "hardcover": 550},
    (5.5, 8.5): {"paperback": 828, "hardcover": 550},
}

FONT_FALLBACKS = [
    "C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/arial.ttf",
    "/System/Library/Fonts/Supplemental/Georgia.ttf", "/Library/Fonts/Georgia.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/dejavu/DejaVuSerif.ttf",
]


def px(inches):
    return int(round(inches * DPI))


class Report:
    def __init__(self):
        self.lines, self.warnings = [], []

        self.quiet = False

    def add(self, text):
        if not self.quiet:
            self.lines.append(text)

    def warn(self, text):
        if text not in self.warnings:
            self.warnings.append(text)

    def text(self):
        out = list(self.lines)
        out.append("")
        out.append("Warnings:" if self.warnings else "Warnings: none")
        out.extend("  - " + w for w in self.warnings)
        return "\n".join(out) + "\n"


# ---------------------------------------------------------------- fonts and text

_font_cache = {}
_font_base = ""  # the book folder: relative font paths are read from there, like image paths


def load_font(spec, size_pt, report):
    path = (spec or {}).get("file")
    candidates = [path] if path else FONT_FALLBACKS
    for cand in candidates:
        if cand and not os.path.isabs(cand) and _font_base:
            cand = os.path.join(_font_base, cand)
        if cand and os.path.isfile(cand):
            key = (cand, size_pt)
            if key not in _font_cache:
                _font_cache[key] = ImageFont.truetype(cand, max(1, int(round(size_pt * DPI / 72))))
            return _font_cache[key]
    if path:
        report.warn("font file not found: %s; using a fallback" % path)
        return load_font(None, size_pt, report)
    report.warn("no font file given or found; using Pillow's built-in font (set font.file)")
    return ImageFont.load_default(size=int(round(size_pt * DPI / 72)))


def bold_variant(path):
    """Guess the bold file beside a regular font (georgia.ttf -> georgiab.ttf, X-Regular -> X-Bold)."""
    if not path:
        return None
    stem, ext = os.path.splitext(path)
    for cand in (stem + "b" + ext, stem + "bd" + ext, stem.replace("Regular", "Bold") + ext,
                 stem + "-Bold" + ext, stem + " Bold" + ext):
        if cand != path and os.path.isfile(cand):
            return cand
    return None


def fonts_for(spec, size_pt, report, heading_pt=None, heading_spec=None):
    """Regular, bold and heading fonts for one text block."""
    spec = spec or {}
    regular = load_font(spec, size_pt, report)
    bold_file = spec.get("bold_file") or bold_variant(spec.get("file"))
    bold = load_font({"file": bold_file}, size_pt, report) if bold_file else regular
    hspec = heading_spec or ({"file": bold_file} if bold_file else spec)
    heading = load_font(hspec, heading_pt or size_pt * 1.35, report)
    return {"regular": regular, "bold": bold, "heading": heading}


def colour(value, default):
    value = value or default
    if isinstance(value, str) and value.startswith("#") and len(value) == 9:
        v = value[1:]
        return tuple(int(v[i:i + 2], 16) for i in (0, 2, 4, 6))
    return value


def parse_paragraphs(text):
    """Split text into paragraphs. Markup: '- ' or '* ' bullets, '1. ' numbered steps,
    **bold** runs, a blank line for extra space. Returns [(kind, prefix, runs)]."""
    import re
    out = []
    for raw in str(text).split("\n"):
        line = raw.rstrip()
        if not line.strip():
            out.append(("gap", None, []))
            continue
        kind, prefix = "para", None
        m = re.match(r"^\s*([-*•])\s+(.*)$", line)
        n = re.match(r"^\s*(\d+[.)])\s+(.*)$", line)
        if m:
            kind, prefix, line = "item", "•", m.group(2)
        elif n:
            kind, prefix, line = "item", n.group(1), n.group(2)
        runs = []
        for i, seg in enumerate(line.split("**")):
            if seg:
                runs.append((seg, i % 2 == 1))
        out.append((kind, prefix, runs))
    return out


def layout_text(draw, text, fonts, width, line_h, heading=None):
    """Lay out heading and body into lines: [(y_offset, indent, [(x, word, font)], width)]."""
    lines, y = [], 0
    space = {k: draw.textlength(" ", font=f) for k, f in fonts.items()}

    def flow(words, indent, first_prefix, lh):
        nonlocal y
        line, x = [], indent
        if first_prefix:
            pfont, ptext = first_prefix
            line.append((0, ptext, pfont))
        for word, font, key in words:
            w = draw.textlength(word, font=font)
            if x > indent and x + w > width:
                lines.append((y, indent, line, x - space[key]))
                y += lh
                line, x = [], indent
            line.append((x, word, font))
            x += w + space[key]
        if line:
            lines.append((y, indent, line, x))
            y += lh

    if heading:
        hf = fonts["heading"]
        asc, desc = hf.getmetrics()
        flow([(w, hf, "heading") for w in str(heading).split()], 0, None, int((asc + desc) * 1.2))
        y += int(line_h * 0.45)
    prev = None
    for kind, prefix, runs in parse_paragraphs(text):
        if kind == "gap":
            y += int(line_h * 0.6)
            prev = kind
            continue
        if prev is not None and prev != "gap":
            y += int(line_h * (0.08 if (kind == "item" and prev == "item") else 0.35))
        words = []
        for seg, bold in runs:
            key = "bold" if bold else "regular"
            words += [(w, fonts[key], key) for w in seg.split()]
        if kind == "item":
            indent = draw.textlength("00. ", font=fonts["regular"])
            flow(words, indent, (fonts["regular"], prefix), line_h)
        else:
            flow(words, 0, None, line_h)
        prev = kind
    return lines, y


def draw_text_block(img, box, text, font, opts, report, where):
    """Draw text (with optional heading) inside box (x0, y0, x1, y1), anchored by opts['text_box'].
    `font` is a font or a dict from fonts_for()."""
    heading = opts.get("heading")
    if not text and not heading:
        return
    anchor = opts.get("text_box", "top")
    if anchor == "none":
        return
    fonts = font if isinstance(font, dict) else {"regular": font, "bold": font, "heading": font}
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    if anchor in ("left", "right"):
        if anchor == "left":
            x1 = x0 + (x1 - x0) * 0.45
        else:
            x0 = x1 - (x1 - x0) * 0.45
    elif "left" in anchor:
        x1 = x0 + (x1 - x0) * 0.55
    elif "right" in anchor:
        x0 = x1 - (x1 - x0) * 0.55
    asc, desc = fonts["regular"].getmetrics()
    line_h = int((asc + desc) * float(opts.get("line_spacing", 1.3)))
    lines, block_h = layout_text(draw, text or "", fonts, x1 - x0, line_h, heading)
    if block_h > (y1 - y0):
        report.warn("%s: text does not fit its area; shorten it or lower the size" % where)
    if anchor.startswith("top"):
        ty = y0
    elif anchor.startswith("bottom"):
        ty = y1 - block_h
    else:
        ty = y0 + ((y1 - y0) - block_h) // 2
    align = opts.get("align", "center")
    # A centred block with list items is centred as one block, its lines left-aligned.
    block_w = max((w for _, _, _, w in lines), default=0)
    has_list = any(indent > 0 for _, indent, _, _ in lines)

    def line_x(width):
        if align == "center" and has_list:
            return x0 + ((x1 - x0) - block_w) / 2
        if align == "left":
            return x0
        if align == "right":
            return x1 - width
        return x0 + ((x1 - x0) - width) / 2

    if opts.get("band") and lines:
        pad = px(0.15)
        xs = [line_x(w) for _, _, _, w in lines]
        bx0 = min(xs) - pad
        bx1 = max(x + w for x, (_, _, _, w) in zip(xs, lines)) + pad
        band = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(band).rounded_rectangle([bx0, ty - pad, bx1, ty + block_h + pad], radius=px(0.12),
                                               fill=colour(opts.get("band_color"), "#FFFFFFC8"))
        base = img.convert("RGBA")
        base.alpha_composite(band)
        img.paste(base.convert("RGB"))
        draw = ImageDraw.Draw(img)
    fill = colour(opts.get("text_color"), "#1f1f1f")
    hfill = colour(opts.get("heading_color"), fill)
    stroke = int(opts.get("stroke_px", 0))
    sfill = colour(opts.get("stroke_color"), "#000000")
    if opts.get("glow") and lines:
        # glow: a soft, feathered halo that follows the letters, lighter on the art than a band.
        gpx = px(float(opts.get("glow_in", 0.12)))
        mask = Image.new("L", img.size, 0)
        md = ImageDraw.Draw(mask)
        for ly, indent, items, width in lines:
            lx = line_x(width)
            for x, word, f in items:
                md.text((lx + x, ty + ly), word, font=f, fill=255, stroke_width=gpx, stroke_fill=255)
        mask = mask.filter(ImageFilter.GaussianBlur(gpx * 0.9))
        gcol = colour(opts.get("glow_color"), "#FBF6EAD9")
        gcol = gcol if isinstance(gcol, tuple) else (255, 255, 255, 220)
        alpha = mask.point(lambda v: int(v * (gcol[3] if len(gcol) > 3 else 255) / 255))
        layer = Image.new("RGBA", img.size, gcol[:3] + (0,))
        layer.putalpha(alpha)
        base = img.convert("RGBA")
        base.alpha_composite(layer)
        img.paste(base.convert("RGB"))
        draw = ImageDraw.Draw(img)
    for ly, indent, items, width in lines:
        lx = line_x(width)
        for x, word, f in items:
            draw.text((lx + x, ty + ly), word, font=f, fill=hfill if f is fonts["heading"] and heading else fill,
                      stroke_width=stroke, stroke_fill=sfill)
    return ty, block_h


# ---------------------------------------------------------------- images

def open_image(path, base, report, where):
    full = path if os.path.isabs(path) else os.path.join(base, path)
    if not os.path.isfile(full):
        report.warn("%s: image not found: %s" % (where, path))
        return None
    img = Image.open(full)
    img.load()
    # Flatten any transparency onto white (PNG exports from the Artistly editor have
    # see-through edge pixels); a plain convert("RGB") would keep their dark colour.
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        flat = Image.new("RGB", rgba.size, (255, 255, 255))
        flat.paste(rgba, mask=rgba.getchannel("A"))
        return flat
    return img.convert("RGB")


def cover_fit(img, size, report, where, sharpen=True):
    """Scale to fill size (w, h) and centre-crop; report effective DPI before upscaling."""
    tw, th = size
    sw, sh = img.size
    scale = max(tw / sw, th / sh)
    eff = DPI / scale
    report.add("  %-34s %5dx%-5d -> %5dx%-5d  %3d DPI before resampling%s" % (
        where, sw, sh, tw, th, eff, "" if eff >= 150 else "  (soft)"))
    if eff < 100:
        report.warn("%s: only %d DPI before resampling; it will print soft" % (where, eff))
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    out = img.resize((nw, nh), Image.LANCZOS)
    if sharpen and scale > 1.3:
        out = out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    left, top = (nw - tw) // 2, (nh - th) // 2
    return out.crop((left, top, left + tw, top + th))


def edge_colour(img, side="left"):
    w, h = img.size
    strip = img.crop((0, 0, max(1, w // 20), h)) if side == "left" else img.crop((w - max(1, w // 20), 0, w, h))
    return tuple(int(c) for c in ImageStat.Stat(strip).mean[:3])


# ---------------------------------------------------------------- PDF writer

class PdfWriter:
    """Minimal PDF: one full-page JPEG per page, exact MediaBox, one page in memory."""

    def __init__(self, path):
        self.f = open(path, "wb")
        self.offsets, self.pages = [], []
        self.f.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        self._reserve = 2  # 1 catalog, 2 pages tree

    def _obj(self, num, body):
        while len(self.offsets) < num:
            self.offsets.append(0)
        self.offsets[num - 1] = self.f.tell()
        self.f.write(b"%d 0 obj\n" % num)
        self.f.write(body)
        self.f.write(b"\nendobj\n")

    def add_page(self, img, width_in, height_in, quality=92, cmyk=False):
        buf = io.BytesIO()
        if cmyk:
            img.convert("CMYK").save(buf, "JPEG", quality=quality, dpi=(DPI, DPI))
        else:
            img.save(buf, "JPEG", quality=quality, dpi=(DPI, DPI), subsampling=0)
        data = buf.getvalue()
        n = self._reserve + len(self.pages) * 3
        img_n, content_n, page_n = n + 1, n + 2, n + 3
        w_pt, h_pt = width_in * 72, height_in * 72
        cs = b"/DeviceCMYK /Decode [1 0 1 0 1 0 1 0]" if cmyk else b"/DeviceRGB"
        self._obj(img_n, b"<< /Type /XObject /Subtype /Image /Width %d /Height %d "
                         b"/ColorSpace %s /BitsPerComponent 8 /Filter /DCTDecode /Length %d >>\nstream\n"
                  % (img.size[0], img.size[1], cs, len(data)) + data + b"\nendstream")
        content = b"q %.4f 0 0 %.4f 0 0 cm /Im0 Do Q" % (w_pt, h_pt)
        self._obj(content_n, b"<< /Length %d >>\nstream\n" % len(content) + content + b"\nendstream")
        self._obj(page_n, b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.4f %.4f] "
                          b"/Resources << /XObject << /Im0 %d 0 R >> >> /Contents %d 0 R >>"
                  % (w_pt, h_pt, img_n, content_n))
        self.pages.append(page_n)

    def close(self):
        kids = b" ".join(b"%d 0 R" % p for p in self.pages)
        self._obj(2, b"<< /Type /Pages /Kids [%s] /Count %d >>" % (kids, len(self.pages)))
        self._obj(1, b"<< /Type /Catalog /Pages 2 0 R >>")
        xref = self.f.tell()
        self.f.write(b"xref\n0 %d\n0000000000 65535 f \n" % (len(self.offsets) + 1))
        for off in self.offsets:
            self.f.write(b"%010d 00000 n \n" % off)
        self.f.write(b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n"
                     % (len(self.offsets) + 1, xref))
        self.f.close()


# ---------------------------------------------------------------- the book

class Book:
    def __init__(self, cfg, base, report, sharpen=True):
        self.cfg, self.base, self.report, self.sharpen = cfg, base, report, sharpen
        self.tw, self.th = (float(v) for v in cfg["trim"])
        self.font_spec = cfg.get("font", {})
        self.pages = self._expand_pages()
        self.all_bleed, self.pb = False, KDP["bleed"]   # print-shop pages: bleed on every side

    def _expand_pages(self):
        """Flatten the page list: a spread becomes two printed pages."""
        out = []
        for i, p in enumerate(self.cfg.get("pages", [])):
            kind = p.get("kind", "image")
            if kind == "spread":
                if (len(out) + 1) % 2 == 1:
                    self.report.warn("page list entry %d: a spread must start on a left (even) page, "
                                     "but it falls on page %d; add or remove a page before it"
                                     % (i + 1, len(out) + 1))
                out.append(dict(p, _half="left", _entry=i))
                out.append(dict(p, _half="right", _entry=i))
            else:
                out.append(dict(p, _entry=i))
        if len(out) % 2:
            self.report.warn("odd page count (%d): a blank page was added at the end; "
                             "plan an even count instead" % len(out))
            out.append({"kind": "blank", "_entry": None})
        return out

    @property
    def count(self):
        return len(self.pages)

    def gutter(self):
        for limit, g in KDP["gutter"]:
            if self.count <= limit:
                return g
        return KDP["gutter"][-1][1]

    # page geometry (pixels), for printed page n (1-based)
    def page_size(self):
        if self.all_bleed:
            return px(self.tw + 2 * self.pb), px(self.th + 2 * self.pb)
        return px(self.tw + KDP["bleed"]), px(self.th + 2 * KDP["bleed"])

    def trim_box(self, n):
        if self.all_bleed:
            b = px(self.pb)
            return b, b, b + px(self.tw), b + px(self.th)
        x = 0 if n % 2 == 1 else px(KDP["bleed"])
        y = px(KDP["bleed"])
        return x, y, x + px(self.tw), y + px(self.th)

    def text_box(self, n):
        tx0, ty0, tx1, ty1 = self.trim_box(n)
        m = max(float(self.cfg.get("text_margin_in", 0.5)), KDP["outside_margin_bleed"])
        g = max(self.gutter(), m)
        inside, outside = px(g), px(m)
        if n % 2 == 1:   # right page: gutter on the left
            return tx0 + inside, ty0 + px(m), tx1 - outside, ty1 - px(m)
        return tx0 + outside, ty0 + px(m), tx1 - inside, ty1 - px(m)

    def render_page(self, n, cache):
        p = self.pages[n - 1]
        kind = p.get("kind", "image")
        size = self.page_size()
        bg = colour(p.get("background"), "#FFFFFF")
        img = Image.new("RGB", size, bg[:3] if isinstance(bg, tuple) else bg)
        where = "page %d" % n
        if kind == "image" and p.get("image"):
            src = open_image(p["image"], self.base, self.report, where)
            if src:
                img = cover_fit(src, size, self.report, where + " " + os.path.basename(p["image"]), self.sharpen)
        elif kind == "spread" and p.get("image"):
            key = ("spread", p["_entry"])
            if key not in cache:
                src = open_image(p["image"], self.base, self.report, where)
                spread_size = (2 * px(self.tw) + 2 * px(self.pb if self.all_bleed else KDP["bleed"]), size[1])
                cache[key] = cover_fit(src, spread_size, self.report,
                                       "pages %d-%d %s" % (n, n + 1, os.path.basename(p["image"])),
                                       self.sharpen) if src else None
            full = cache[key]
            if full:
                half_w = size[0]
                img = full.crop((0, 0, half_w, size[1])) if p["_half"] == "left" \
                    else full.crop((full.size[0] - half_w, 0, full.size[0], size[1]))
        text_area = self.text_box(n)
        if p.get("text_area_y"):
            # text_area_y [from, to]: centre the text between two heights, as fractions of the trim height
            # (0 = top edge, 1 = bottom), to sit it in the plain area the picture left for it.
            ax0, _, ax1, _ = text_area
            ty_trim = self.trim_box(n)[1]
            fa, fb = (float(v) for v in p["text_area_y"])
            text_area = (ax0, ty_trim + int(fa * px(self.th)), ax1, ty_trim + int(fb * px(self.th)))
            p = dict(p, text_box="middle")
        if kind in ("split", "spot") and p.get("image"):
            # Picture and text on one page: the picture in one part of the live area
            # (image_side top, bottom, left or right; image_frac of that side), text in the rest.
            src = open_image(p["image"], self.base, self.report, where)
            x0, y0, x1, y1 = text_area
            side = p.get("image_side", p.get("image_box", "top"))
            frac = float(p.get("image_frac", p.get("image_height", 0.55 if kind == "spot" else 0.5)))
            gap = px(float(p.get("gap_in", 0.3)))
            if side in ("left", "right"):
                cut = int((x1 - x0) * frac)
                ibox = (x0, y0, x0 + cut, y1) if side == "left" else (x1 - cut, y0, x1, y1)
                text_area = (x0 + cut + gap, y0, x1, y1) if side == "left" else (x0, y0, x1 - cut - gap, y1)
            else:
                cut = int((y1 - y0) * frac)
                ibox = (x0, y0, x1, y0 + cut) if side == "top" else (x0, y1 - cut, x1, y1)
                text_area = (x0, y0 + cut + gap, x1, y1) if side == "top" else (x0, y0, x1, y1 - cut - gap)
            if src:
                bw, bh = ibox[2] - ibox[0], ibox[3] - ibox[1]
                if p.get("image_fit", "contain") == "cover":
                    pic = cover_fit(src, (bw, bh), self.report, where + " " + os.path.basename(p["image"]),
                                    self.sharpen)
                else:
                    s = min(bw / src.size[0], bh / src.size[1])
                    pic = cover_fit(src, (int(src.size[0] * s), int(src.size[1] * s)), self.report,
                                    where + " " + os.path.basename(p["image"]), self.sharpen)
                if side in ("left", "right"):
                    pos = (ibox[0] + (bw - pic.size[0]) // 2 if side == "left" else ibox[2] - pic.size[0],
                           ibox[1] + (bh - pic.size[1]) // 2)
                else:
                    pos = (ibox[0] + (bw - pic.size[0]) // 2, ibox[1] if side == "top" else ibox[3] - pic.size[1])
                img.paste(pic, pos)
            p = dict(p, text_box=p.get("text_box", "top"),
                     align=p.get("align", "left" if side in ("left", "right") else "center"))
        text = p.get("text")
        if (text or p.get("heading")) and not (kind == "spread" and p.get("text_half", "left") != p["_half"]):
            size_pt = float(p.get("size_pt", self.font_spec.get("size_pt", 20)))
            fonts = fonts_for(p.get("font", self.font_spec), size_pt, self.report,
                              heading_pt=p.get("heading_size_pt", self.font_spec.get("heading_size_pt")),
                              heading_spec=self.cfg.get("heading_font"))
            opts = dict(self.font_spec, **{k: v for k, v in p.items() if not k.startswith("_")})
            draw_text_block(img, text_area, text, fonts, opts, self.report, where)
        return img

    # ------------------------------------------------------------ outputs

    def build_interior(self, path, quality):
        writer = PdfWriter(path)
        cache = {}
        w_in, h_in = self.tw + KDP["bleed"], self.th + 2 * KDP["bleed"]
        for n in range(1, self.count + 1):
            writer.add_page(self.render_page(n, cache), w_in, h_in, quality)
        writer.close()

    REVIEW_STATUS = {
        "approved": ("APPROVED / LOCKED", "#2E6B3A"),
        "current": ("CURRENT REVIEW POINT", "#B4690E"),
        "awaiting": ("AWAITING FINAL REVIEW", "#6B6B6B"),
        "changes": ("CHANGES REQUESTED", "#A12A2A"),
    }

    def build_review(self, path, quality):
        """Client review copy: one landscape sheet per cover or page entry, picture on the left,
        heading and text on the right, status at the top. Not for upload."""
        W_in, H_in = 11.0, 8.5
        W, H = px(W_in), px(H_in)
        rv = self.cfg.get("review", {})
        footer = rv.get("footer", "Current illustration and manuscript review - Not for publication")
        sheets = []
        c = self.cfg.get("cover", {})
        if c.get("front"):
            sheets.append({"label": "FRONT COVER", "image": c["front"], "status": c.get("status", "awaiting"),
                           "heading": self.cfg.get("title"), "text": "by " + self.cfg.get("author", "")})
        printed = 0
        for entry in self.cfg.get("pages", []):
            kind = entry.get("kind", "image")
            printed += 1
            label = entry.get("label") or ("PAGES %02d-%02d" % (printed, printed + 1) if kind == "spread"
                                           else "PAGE %02d" % printed)
            if kind == "spread":
                printed += 1
            if kind == "blank" or entry.get("review") is False:
                continue
            sheets.append(dict(entry, label=label))
        if c.get("back") or c.get("blurb"):
            sheets.append({"label": "BACK COVER", "image": c.get("back"), "status": c.get("back_status", c.get("status", "awaiting")),
                           "heading": "Back cover", "text": c.get("blurb", "")})
        hfonts = fonts_for(self.font_spec, 10, self.report)
        body_pt = float(rv.get("size_pt", 12))
        writer = PdfWriter(path)
        paper = colour(rv.get("paper_color"), "#FAF8F3")
        for i, sh in enumerate(sheets, 1):
            img = Image.new("RGB", (W, H), paper)
            d = ImageDraw.Draw(img)
            m = px(0.45)
            status, scol = self.REVIEW_STATUS.get(sh.get("status", "awaiting"), (str(sh.get("status")).upper(), "#6B6B6B"))
            d.text((m, m), sh["label"], font=hfonts["bold"], fill="#1f3d2b")
            sw = d.textlength(status, font=hfonts["bold"])
            d.text((W - m - sw, m), status, font=hfonts["bold"], fill=scol)
            top = m + px(0.3)
            d.line([(m, top), (W - m, top)], fill="#D8D2C4", width=3)
            bottom = H - m - px(0.3)
            d.line([(m, bottom), (W - m, bottom)], fill="#D8D2C4", width=2)
            small = load_font(self.font_spec, 8, self.report)
            d.text((m, bottom + px(0.08)), footer, font=small, fill="#777777")
            pg = "%d of %d" % (i, len(sheets))
            d.text((W - m - d.textlength(pg, font=small), bottom + px(0.08)), pg, font=small, fill="#777777")
            area = (m, top + px(0.25), W - m, bottom - px(0.25))
            text_area = area
            if sh.get("image"):
                src = open_image(sh["image"], self.base, self.report, sh["label"])
                if src:
                    bw, bh = int((area[2] - area[0]) * 0.47), area[3] - area[1]
                    s = min(bw / src.size[0], bh / src.size[1])
                    pic = src.resize((int(src.size[0] * s), int(src.size[1] * s)), Image.LANCZOS)
                    img.paste(pic, (area[0] + (bw - pic.size[0]) // 2, area[1] + (bh - pic.size[1]) // 2))
                    divider = area[0] + bw + px(0.25)
                    d.line([(divider, area[1]), (divider, area[3])], fill="#E2DCCF", width=2)
                    text_area = (divider + px(0.3), area[1], area[2], area[3])
            fonts = fonts_for(self.font_spec, body_pt, self.report, heading_pt=body_pt * 1.4,
                              heading_spec=self.cfg.get("heading_font"))
            if sh.get("text") or sh.get("heading"):
                draw_text_block(img, text_area, sh.get("text", ""), fonts,
                                {"heading": sh.get("heading"), "text_box": "top", "align": "left",
                                 "text_color": "#222222", "heading_color": rv.get("heading_color", "#1f4d2e"),
                                 "line_spacing": 1.35}, self.report, sh["label"] + " (review)")
            if sh.get("note"):
                nfont = load_font(self.font_spec, 9, self.report)
                d.text((text_area[0], area[3] - px(0.3)), "Note: " + sh["note"], font=nfont, fill=scol)
            writer.add_page(img, W_in, H_in, quality)
        writer.close()
        self.report.add("Review copy: %d sheets" % len(sheets))

    def build_ebook(self, folder, cover_path, quality):
        os.makedirs(folder, exist_ok=True)
        long_side = int(self.cfg.get("ebook", {}).get("long_side_px", 2560))
        cache = {}
        printed = any(n.startswith("interior") and n.endswith(".pdf") for n in os.listdir(os.path.dirname(folder) or "."))
        self.report.quiet = printed  # image lines were already reported for the print pages
        for n in range(1, self.count + 1):
            p = self.pages[n - 1]
            if p.get("kind") == "blank" or p.get("ebook") is False:
                continue
            page = self.render_page(n, cache).crop(self.trim_box(n))
            s = long_side / max(page.size)
            page = page.resize((int(page.size[0] * s), int(page.size[1] * s)), Image.LANCZOS)
            page.save(os.path.join(folder, "%04d.jpg" % n), "JPEG", quality=quality)
        self.report.quiet = False
        self.build_ebook_cover(cover_path, quality)

    def front_art(self):
        c = self.cfg.get("cover", {})
        return open_image(c["front"], self.base, self.report, "front cover") if c.get("front") else None

    def draw_cover_text(self, img, box, title=True):
        c = self.cfg.get("cover", {})
        x0, y0, x1, y1 = box
        tfont = load_font(c.get("title_font", self.font_spec), float(c.get("title_size_pt", 54)), self.report)
        afont = load_font(c.get("author_font", c.get("title_font", self.font_spec)),
                          float(c.get("author_size_pt", 24)), self.report)
        base = {"text_color": c.get("title_color", "#FFFFFF"), "stroke_px": c.get("title_stroke_px", 0),
                "stroke_color": c.get("title_stroke_color", "#000000"), "line_spacing": 1.15,
                "band": c.get("title_band", False), "band_color": c.get("title_band_color"),
                "glow": c.get("title_glow", False), "glow_color": c.get("title_glow_color"),
                "glow_in": c.get("title_glow_in", 0.12)}
        placed = None
        if title:
            placed = draw_text_block(img, box, self.cfg.get("title", ""), tfont,
                                     dict(base, text_box=c.get("title_box", "top")), self.report, "front cover title")
        abox, apos = box, c.get("author_box", "bottom")
        if apos == "under_title" and placed:
            # author_box under_title: the author line sits just below the title block.
            abox = (x0, placed[0] + placed[1] + px(float(c.get("author_gap_in", 0.12))), x1, y1)
            apos = "top"
        draw_text_block(img, abox, self.cfg.get("author", ""), afont,
                        dict(base, text_box=apos, align=c.get("author_align", "center"),
                             text_color=c.get("author_color", c.get("title_color", "#FFFFFF"))),
                        self.report, "front cover author")

    def build_paperback_cover(self, path, quality, cmyk):
        c = self.cfg.get("cover", {})
        paper = self.cfg.get("paper", "premium-color")
        spine = self.count * KDP["spine_per_page"][paper]
        b = KDP["bleed"]
        w_in, h_in = 2 * b + 2 * self.tw + spine, 2 * b + self.th
        if c.get("override"):
            w_in, h_in = float(c["override"]["width_in"]), float(c["override"]["height_in"])
            spine = w_in - 2 * b - 2 * self.tw
            self.report.add("Paperback cover: using override from the KDP cover calculator")
        self.report.add("Paperback cover: %.4f x %.4f in, spine %.4f in (%d pages, %s)" % (
            w_in, h_in, spine, self.count, paper))
        self._wrap_cover(path, quality, cmyk, w_in, h_in, spine, edge=b, safe=b + KDP["cover_safe"],
                         hinge=0.0, spine_text=self.count >= KDP["spine_text_min_pages"])

    def build_hardcover_cover(self, path, quality, cmyk):
        hc = self.cfg.get("cover", {}).get("hardcover")
        if not hc:
            self.report.warn("hardcover cover skipped: enter the KDP cover calculator's width_in, height_in "
                             "and spine_in under cover.hardcover in book.json")
            return
        w_in, h_in, spine = float(hc["width_in"]), float(hc["height_in"]), float(hc["spine_in"])
        self.report.add("Hardcover cover: %.4f x %.4f in, spine %.4f in (from the KDP cover calculator)"
                        % (w_in, h_in, spine))
        self._wrap_cover(path, quality, cmyk, w_in, h_in, spine, edge=KDP["hc_wrap"],
                         safe=KDP["hc_wrap"] + KDP["hc_safe"], hinge=KDP["hc_hinge"],
                         spine_text=self.count >= KDP["spine_text_min_pages"])

    def _wrap_cover(self, path, quality, cmyk, w_in, h_in, spine, edge, safe, hinge, spine_text):
        c = self.cfg.get("cover", {})
        W, H = px(w_in), px(h_in)
        sx0, sx1 = px((w_in - spine) / 2), px((w_in + spine) / 2)
        img = Image.new("RGB", (W, H), "#FFFFFF")
        front = self.front_art()
        if front:
            img.paste(cover_fit(front, (W - sx1, H), self.report, "front cover", self.sharpen), (sx1, 0))
        if c.get("back"):
            back = open_image(c["back"], self.base, self.report, "back cover")
            if back:
                img.paste(cover_fit(back, (sx0, H), self.report, "back cover", self.sharpen), (0, 0))
        else:
            back_col = c.get("back_color") or (edge_colour(front, "left") if front else "#FFFFFF")
            ImageDraw.Draw(img).rectangle([0, 0, sx0, H], fill=colour(back_col, "#FFFFFF"))
        spine_col = c.get("spine_color") or (edge_colour(front, "left") if front else "#FFFFFF")
        ImageDraw.Draw(img).rectangle([sx0, 0, sx1, H], fill=colour(spine_col, "#FFFFFF"))
        # front text inside its safe area
        fbox = (sx1 + px(hinge + (0 if hinge else KDP["cover_safe"])), px(safe), W - px(safe), H - px(safe))
        self.draw_cover_text(img, fbox)
        # back blurb above the barcode area
        bw, bh = KDP["barcode"]
        bbox = (px(safe), px(safe), sx0 - px(hinge + (0 if hinge else KDP["cover_safe"])),
                H - px(safe) - px(bh + KDP["barcode_inset"]) - px(0.2))
        placed = None
        if c.get("blurb"):
            bfont = load_font(c.get("blurb_font", self.font_spec), float(c.get("blurb_size_pt", 14)), self.report)
            placed = draw_text_block(img, bbox, c["blurb"], bfont,
                                     {"text_box": "top", "align": c.get("blurb_align", "left"),
                                      "text_color": c.get("blurb_color", "#1f1f1f"), "line_spacing": 1.35,
                                      "band": c.get("blurb_band", False), "band_color": c.get("blurb_band_color")},
                                     self.report, "back cover blurb")
        if c.get("back_thumb"):
            self.draw_back_thumb(img, bbox, placed, H - px(safe))
        if spine_text and (sx1 - sx0) > px(2 * KDP["spine_text_inset"] + 0.1):
            strip_h = (sx1 - sx0) - px(2 * KDP["spine_text_inset"])
            label = "%s   %s" % (self.cfg.get("title", ""), self.cfg.get("author", ""))
            sfont = load_font(c.get("title_font", self.font_spec), strip_h * 0.6 * 72 / DPI, self.report)
            strip = Image.new("RGB", (H - 2 * px(safe), strip_h), colour(spine_col, "#FFFFFF"))
            d = ImageDraw.Draw(strip)
            tw = d.textlength(label, font=sfont)
            d.text(((strip.size[0] - tw) / 2, 0), label, font=sfont,
                   fill=colour(c.get("spine_text_color"), "#1f1f1f"))
            strip = strip.rotate(-90, expand=True)
            img.paste(strip, (sx0 + px(KDP["spine_text_inset"]), px(safe)))
        elif not spine_text:
            self.report.add("Spine: plain colour (spine text needs %d pages or more)" % KDP["spine_text_min_pages"])
        if path:
            writer = PdfWriter(path)
            writer.add_page(img, w_in, h_in, quality, cmyk)
            writer.close()
        return img


    def cover_panels(self):
        """The front and back covers cut to the trim, from the paperback wrap (title, blurb and thumbnail set in)."""
        paper = self.cfg.get("paper", "premium-color")
        spine = self.count * KDP["spine_per_page"].get(paper, 0.002347)
        b = KDP["bleed"]
        quiet, self.report.quiet = self.report.quiet, True
        wrap = self._wrap_cover(None, 92, False, 2 * b + 2 * self.tw + spine, 2 * b + self.th, spine, edge=b,
                                safe=b + KDP["cover_safe"], hinge=0.0, spine_text=self.count >= KDP["spine_text_min_pages"])
        self.report.quiet = quiet
        w, h, bp = px(self.tw), px(self.th), px(b)
        return (wrap.crop((wrap.size[0] - bp - w, bp, wrap.size[0] - bp, bp + h)), wrap.crop((bp, bp, bp + w, bp + h)))

    def build_reading(self, path, quality):
        """One PDF to read on screen or print at home: trim-size pages, no bleed, covers included, blank pages left out."""
        front, back = self.cover_panels()
        writer, cache, n2 = PdfWriter(path), {}, 0
        writer.add_page(front, self.tw, self.th, quality)
        for n in range(1, self.count + 1):
            if self.pages[n - 1].get("kind") == "blank":
                continue
            writer.add_page(self.render_page(n, cache).crop(self.trim_box(n)), self.tw, self.th, quality)
            n2 += 1
        writer.add_page(back, self.tw, self.th, quality)
        writer.close()
        self.report.add("Reading PDF: %d pages at %g x %g in (covers included, no bleed, blank pages left out)"
                        % (n2 + 2, self.tw, self.th))

    def build_print(self, interior_path, cover_path, quality, cmyk):
        """Print-shop files: bleed on every side and the spine from the printer's own specs (book.json "print")."""
        pr = self.cfg.get("print", {})
        pb = float(pr.get("bleed_in", 0.125))
        self.all_bleed, self.pb = True, pb
        w_in, h_in = self.tw + 2 * pb, self.th + 2 * pb
        try:
            writer, cache = PdfWriter(interior_path), {}
            for n in range(1, self.count + 1):
                writer.add_page(self.render_page(n, cache), w_in, h_in, quality)
            writer.close()
        finally:
            self.all_bleed, self.pb = False, KDP["bleed"]
        self.report.add("Print-shop interior: %d pages at %.3f x %.3f in (trim %g x %g plus %g in bleed on every side)"
                        % (self.count, w_in, h_in, self.tw, self.th, pb))
        paper = self.cfg.get("paper", "premium-color")
        spine = float(pr["spine_in"]) if "spine_in" in pr else self.count * KDP["spine_per_page"].get(paper, 0.002347)
        if pr.get("cover", True) is not False:
            cw, ch = 2 * self.tw + spine + 2 * pb, self.th + 2 * pb
            spine_text = bool(pr["spine_text"]) if "spine_text" in pr else self.count >= KDP["spine_text_min_pages"]
            self._wrap_cover(cover_path, quality, cmyk, cw, ch, spine, edge=pb, safe=pb + KDP["cover_safe"],
                             hinge=0.0, spine_text=spine_text)
            self.report.add("Print-shop cover: %.4f x %.4f in, spine %.4f in %s" % (
                cw, ch, spine, "(from print.spine_in)" if "spine_in" in pr
                else "(estimated from KDP's paper; set print.spine_in from the printer's calculator)"))
        if "spine_in" not in pr or "bleed_in" not in pr:
            self.report.warn("print-shop files: check the bleed and spine width against the printer's own "
                             "specifications and set print.bleed_in and print.spine_in in book.json")

    def draw_back_thumb(self, img, bbox, placed, bottom):
        """A small picture on the back cover (a page from inside or a vignette), fitted whole, never cropped.
        back_thumb_box: "under_blurb" (default, centred below the blurb), "middle" (centred in the space
        below the blurb) or "bottom-left" (level with the barcode, which sits at the lower right)."""
        c = self.cfg.get("cover", {})
        thumb = open_image(c["back_thumb"], self.base, self.report, "back cover thumbnail")
        if not thumb:
            return
        x0, y0, x1, y1 = bbox
        gap, pos = px(0.3), c.get("back_thumb_box", "under_blurb")
        top = placed[0] + placed[1] + gap if placed else y0
        aspect = thumb.size[0] / thumb.size[1]
        max_w, max_h = x1 - x0, (bottom if pos == "bottom-left" else y1) - top
        if pos == "bottom-left":
            max_w = min(max_w, x1 - x0 - px(KDP["barcode"][0] + 0.25))
        w = px(float(c["back_thumb_width_in"])) if c.get("back_thumb_width_in") else round(max_w * 0.6)
        w = min(w, max_w, round(max_h * aspect))
        h = round(w / aspect)
        if w < px(1) or h < px(1):
            self.report.warn("back cover thumbnail skipped: no room below the blurb "
                             "(shorten the blurb or set back_thumb_width_in)")
            return
        x, y = round(x0 + (x1 - x0 - w) / 2), top
        if pos == "middle":
            y = round(top + (y1 - top - h) / 2)
        if pos == "bottom-left":
            x, y = x0, bottom - h
        pic = cover_fit(thumb, (w, h), self.report, "back cover thumbnail", self.sharpen)
        if c.get("back_thumb_border_color"):
            bw = px(0.04)
            ImageDraw.Draw(img).rectangle([x - bw, y - bw, x + w + bw - 1, y + h + bw - 1],
                                          fill=colour(c["back_thumb_border_color"], "#FFFFFF"))
        img.paste(pic, (x, y))

    def build_ebook_cover(self, path, quality):
        c = self.cfg.get("cover", {})
        W, H = KDP["ebook_cover"]
        src_path = self.cfg.get("ebook", {}).get("cover")
        art = open_image(src_path, self.base, self.report, "ebook cover") if src_path else self.front_art()
        if not art:
            self.report.warn("eBook cover skipped: no cover.front or ebook.cover image")
            return
        aspect = art.size[0] / art.size[1]
        if src_path or abs(aspect - W / H) / (W / H) < 0.12:
            img = cover_fit(art, (W, H), self.report, "ebook cover", self.sharpen)
            self.report.add("eBook cover: art cropped to 1600 x 2560")
        else:
            band_col = c.get("ebook_band_color") or edge_colour(art, "left")
            img = Image.new("RGB", (W, H), colour(band_col, "#FFFFFF"))
            fit_h = int(W / aspect)
            fitted = cover_fit(art, (W, min(H, fit_h)), self.report, "ebook cover art", self.sharpen)
            img.paste(fitted, (0, H - fitted.size[1]))
            self.report.add("eBook cover: art placed at the bottom with a colour band above for the title "
                            "(or set ebook.cover to a 9:16 image, e.g. made with Smart Expand)")
        # Same title size relative to the cover width as in print.
        margin = int(W * 0.08)
        scale = W / px(self.tw)
        saved = self.cfg.get("cover")
        self.cfg["cover"] = dict(c, title_size_pt=float(c.get("title_size_pt", 54)) * scale,
                                 author_size_pt=float(c.get("ebook_author_size_pt", c.get("author_size_pt", 24))) * scale,
                                 author_box=c.get("ebook_author_box", c.get("author_box", "bottom")),
                                 author_align=c.get("ebook_author_align", c.get("author_align", "center")))
        try:
            self.draw_cover_text(img, (margin, margin, W - margin, H - margin))
        finally:
            self.cfg["cover"] = saved
        img.save(path, "JPEG", quality=quality)


# ---------------------------------------------------------------- main

def validate(cfg, book, report, formats=None):
    formats = formats or cfg.get("formats", ["paperback", "ebook"])
    trim = (book.tw, book.th)
    offered = TRIMS.get(trim)
    report.add("Book: %s by %s" % (cfg.get("title", "?"), cfg.get("author", "?")))
    report.add("Trim: %g x %g in, printed page with bleed %.3f x %.3f in, %d pages, gutter margin %.3f in"
               % (book.tw, book.th, book.tw + KDP["bleed"], book.th + 2 * KDP["bleed"], book.count, book.gutter()))
    for fmt in ("paperback", "hardcover"):
        if fmt not in formats:
            continue
        if offered is None:
            report.warn("%g x %g is not a picture-book trim this script knows; check KDP's list" % trim)
        elif fmt not in offered:
            report.warn("KDP doesn't offer %s at %g x %g (see references/kdp.md)" % (fmt, book.tw, book.th))
        elif book.count > offered[fmt]:
            report.warn("%d pages is over KDP's %s maximum of %d for this trim" % (book.count, fmt, offered[fmt]))
        if book.count < KDP["min_pages"][fmt]:
            report.warn("%d pages is under KDP's %s minimum of %d" % (book.count, fmt, KDP["min_pages"][fmt]))
    if cfg.get("paper", "premium-color") not in KDP["spine_per_page"]:
        report.warn("unknown paper '%s'; use one of %s" % (cfg.get("paper"), ", ".join(KDP["spine_per_page"])))
    blanks = sum(1 for p in book.pages if p.get("kind") == "blank")
    if blanks > 2:
        report.warn("%d blank pages: KDP can fail books with excessive blank pages" % blanks)
    return formats


# KDP's supported languages (kdp.amazon.com/help/topic/G200673300, December 2026) and the formats each allows.
KDP_LANGS_ALL = {"af", "gsw", "eu", "nb", "br", "ca", "kw", "co", "da", "nl", "frs", "en", "fi", "fr", "fy", "gl", "de",
                 "is", "ga", "it", "la", "lb", "gv", "frr", "no", "nn", "pt", "pro", "rm", "sco", "gd", "es", "sv",
                 "cy", "he"}
KDP_LANGS_EBOOK_ONLY = {"ar", "zh", "gu", "hi", "ml", "mr", "fa", "ta"}
KDP_LANGS_PRINT_ONLY = {"pl", "uk", "yi"}
RTL_LANGS = {"ar", "he", "fa", "yi"}


def check_kdp_language(lang, formats, report):
    code = (lang or "en").split("-")[0].lower()
    if code in RTL_LANGS:
        report.warn("%s is written right to left; this builder lays out left-to-right books only" % lang)
    kdp = [f for f in ("paperback", "hardcover", "ebook") if f in formats]
    if not kdp:
        return
    known = KDP_LANGS_ALL | KDP_LANGS_EBOOK_ONLY | KDP_LANGS_PRINT_ONLY | {"ja"}
    if code not in known:
        report.warn("KDP doesn't list %s as a supported language (references/kdp.md, Languages)" % lang)
        return
    for f in kdp:
        if f == "ebook" and code in KDP_LANGS_PRINT_ONLY:
            report.warn("KDP publishes %s as paperback and hardcover only, not as a Kindle eBook" % lang)
        elif f in ("paperback", "hardcover") and code in KDP_LANGS_EBOOK_ONLY:
            report.warn("KDP publishes %s as a Kindle eBook only, not in print" % lang)
        elif f == "hardcover" and code == "ja":
            report.warn("KDP doesn't offer hardcover in Japanese")
    if code == "zh" and "ebook" in kdp and not re.search(r"(?i)-(hant|tw|hk|mo)($|-)", lang or ""):
        report.warn("KDP supports Chinese eBooks in Traditional Chinese only")


TEXT_KEYS = {"title", "subtitle", "text", "heading", "alt", "alt_continued", "blurb", "back_alt", "toc"}


def book_languages(cfg):
    src = cfg.get("language") or "en"
    langs = list(cfg.get("languages") or [src])
    if src not in langs:
        langs.insert(0, src)
    return langs


def localise(cfg, lang, report):
    """Translated editions: any value in book.json may be a map keyed by language ("en", "fr") listed in
    "languages". Pick one language throughout, so the rest of the builder sees plain values."""
    src = cfg.get("language") or "en"
    langs, missing = set(book_languages(cfg)), []

    def is_map(v):
        return isinstance(v, dict) and v and all(k in langs for k in v)

    def walk(v, path):
        if isinstance(v, list):
            return [walk(x, "%s[%d]" % (path, i)) for i, x in enumerate(v)]
        if is_map(v):
            if v.get(lang) not in (None, ""):
                return v[lang]
            if lang != src:
                missing.append(path)
            return v[src] if src in v else next(iter(v.values()))
        if isinstance(v, dict):
            return {k: (x if k == "languages" else walk(x, "%s.%s" % (path, k) if path else k)) for k, x in v.items()}
        if lang != src and isinstance(v, str) and v.strip() and re.sub(r"\[\d+\]$", "", path.split(".")[-1]) in TEXT_KEYS:
            missing.append(path)
        return v

    out = walk(cfg, "")
    out["language"], out["source_language"] = lang, src
    rc = cfg.get("cover", {})
    if lang != src and (rc.get("title_box") or "top") == "none":
        for key, v in (("cover.front", rc.get("front")), ("ebook.cover", cfg.get("ebook", {}).get("cover"))):
            if v and not (is_map(v) and v.get(lang)):
                missing.append("%s (the title is lettered into the art: make a %s cover)" % (key, lang))
    if missing:
        report.warn("%s: no translation for %d item(s), %s used instead: %s%s" % (
            lang, len(missing), src, ", ".join(missing[:12]), ", ..." if len(missing) > 12 else ""))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book", help="path to book.json")
    ap.add_argument("--out", help="build folder (default: build/ beside book.json)")
    ap.add_argument("--only", help="comma list: paperback, hardcover, ebook, review, reading, print")
    ap.add_argument("--check", action="store_true", help="report only")
    ap.add_argument("--cmyk-cover", action="store_true", help="write print covers in CMYK")
    ap.add_argument("--no-sharpen", action="store_true", help="no sharpening after upscaling")
    ap.add_argument("--quality", type=int, default=92, help="JPEG quality inside the PDFs (default 92)")
    ap.add_argument("--lang", help="edition language from book.json's languages (default: its language)")
    args = ap.parse_args(argv)

    with open(args.book, encoding="utf-8") as f:
        raw = json.load(f)
    base = os.path.dirname(os.path.abspath(args.book))
    global _font_base
    _font_base = base
    out = args.out or os.path.join(base, "build")
    os.makedirs(out, exist_ok=True)
    report = Report()
    src_lang = raw.get("language") or "en"
    lang = args.lang or src_lang
    if lang not in book_languages(raw):
        ap.error('language "%s" is not in book.json\'s languages' % lang)
    cfg = localise(raw, lang, report)
    sfx = "" if lang == src_lang else "-" + lang

    def nm(name):
        stem, ext = os.path.splitext(name)
        return stem + sfx + ext

    if len(book_languages(raw)) > 1:
        report.add("Language: %s%s" % (lang, " (translated edition; files end in %s)" % sfx if sfx else " (the source language)"))
    book = Book(cfg, base, report, sharpen=not args.no_sharpen)
    only = [f.strip() for f in args.only.split(",")] if args.only else None
    formats = validate(cfg, book, report, only)
    check_kdp_language(lang, formats, report)

    if args.check:
        paper = cfg.get("paper", "premium-color")
        spine = book.count * KDP["spine_per_page"].get(paper, 0.002347)
        report.add("Paperback cover would be %.4f x %.4f in (spine %.4f in)" % (
            2 * KDP["bleed"] + 2 * book.tw + spine, 2 * KDP["bleed"] + book.th, spine))
        missing = [p["image"] for p in cfg.get("pages", []) if p.get("image")
                   and not os.path.isfile(os.path.join(base, p["image"]))]
        for m in missing:
            report.warn("image not found yet: %s" % m)
    else:
        report.add("")
        report.add("Images (resolution before resampling to 300 DPI):")
        if "paperback" in formats or "hardcover" in formats:
            book.build_interior(os.path.join(out, nm("interior.pdf")), args.quality)
            report.add("Interior: " + nm("interior.pdf"))
        if "paperback" in formats:
            book.build_paperback_cover(os.path.join(out, nm("cover-paperback.pdf")), args.quality, args.cmyk_cover)
        if "hardcover" in formats:
            book.build_hardcover_cover(os.path.join(out, nm("cover-hardcover.pdf")), args.quality, args.cmyk_cover)
        if "reading" in formats:
            book.build_reading(os.path.join(out, nm("reading.pdf")), args.quality)
        if "print" in formats:
            book.build_print(os.path.join(out, nm("print-interior.pdf")), os.path.join(out, nm("print-cover.pdf")),
                             args.quality, args.cmyk_cover)
        if "review" in formats:
            book.report.quiet = True
            book.build_review(os.path.join(out, nm("review.pdf")), min(args.quality, 85))
            book.report.quiet = False
            report.add("Review copy: %s (for the client's sign-off; not for upload)" % nm("review.pdf"))
        if "ebook" in formats:
            book.build_ebook(os.path.join(out, "ebook" + sfx), os.path.join(out, nm("ebook-cover.jpg")), args.quality)
            report.add("eBook: ebook%s/ pages and %s" % (sfx, nm("ebook-cover.jpg")))
        report.add("")
        if any(f in formats for f in ("paperback", "hardcover", "ebook")):
            report.add("Before upload: check the cover size against https://kdp.amazon.com/en_US/cover-calculator "
                       "and look at every page in KDP's Previewer.")

    text = report.text()
    with open(os.path.join(out, nm("report.txt")), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    return 1 if any("not found" in w for w in report.warnings) and not args.check else 0


if __name__ == "__main__":
    sys.exit(main())
