#!/usr/bin/env python
"""Build main.tex and export the deliverables.

    python build.py            # PDF + 1200 dpi PNG
    python build.py --pdf      # PDF only

Outputs
    main.pdf                                  vector, A4
    zeonic_offer_letter_UC0076_1200dpi_latex.png   1200 dpi raster

The PNG keeps a pHYs chunk at 1200 dpi so the image opens at its true
A4 physical size in Photoshop / InDesign instead of as a 96 dpi bitmap.
"""
import os
import struct
import subprocess
import sys
import zlib

BASE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(BASE, "main.pdf")
PNG = os.path.join(BASE, "zeonic_offer_letter_UC0076_1200dpi_latex.png")
DPI = 1200


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=BASE, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def build_pdf():
    for _ in range(2):                     # second pass settles the overlays
        run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"])
    for ext in (".aux", ".log", ".out"):
        p = os.path.join(BASE, "main" + ext)
        if os.path.exists(p):
            os.remove(p)
    print("PDF  ->", PDF)


def set_png_dpi(path, dpi):
    """Insert a pHYs chunk right after IHDR (pixels per metre)."""
    data = open(path, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos, chunks = 8, []
    while pos < len(data):
        ln = struct.unpack(">I", data[pos:pos + 4])[0]
        chunks.append((data[pos + 4:pos + 8], data[pos:pos + 12 + ln]))
        pos += 12 + ln
    ppm = round(dpi / 0.0254)
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    for typ, raw in chunks:
        if typ == b"pHYs":
            continue
        out += raw
        if typ == b"IHDR":
            body = struct.pack(">IIB", ppm, ppm, 1)
            out += (struct.pack(">I", 9) + b"pHYs" + body
                    + struct.pack(">I", zlib.crc32(b"pHYs" + body) & 0xFFFFFFFF))
    open(path, "wb").write(bytes(out))


def build_png():
    import fitz
    doc = fitz.open(PDF)
    page = doc[0]
    zoom = DPI / 72.0
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False,
                          colorspace=fitz.csRGB)
    pix.save(PNG)
    doc.close()
    set_png_dpi(PNG, DPI)
    from PIL import Image
    im = Image.open(PNG)
    print("PNG  ->", PNG)
    print("       %d x %d px  (%.1f x %.1f mm)" %
          (im.width, im.height, im.width / DPI * 25.4, im.height / DPI * 25.4))


if __name__ == "__main__":
    build_pdf()
    if "--pdf" not in sys.argv:
        build_png()
