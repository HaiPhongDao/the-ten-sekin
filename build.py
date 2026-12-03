"""Ghép logo vào src/app.html -> index.html (bản trên GitHub Pages) + LamTheTenSEKIN.html (bản dùng offline, cùng nội dung)."""
import base64, io, pathlib
from PIL import Image, ImageOps

GOC = pathlib.Path(__file__).parent
LOGO = GOC / "assets" / "logo-sekin.jpg"

def data_url(im, fmt="PNG", **kw):
    b = io.BytesIO(); im.save(b, fmt, **kw)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(b.getvalue()).decode()

def cat_chu(im, box):
    c = im.crop(box)
    bb = ImageOps.invert(c.convert("L")).point(lambda v: 255 if v > 40 else 0).getbbox()
    return c.crop(bb)  # nền trắng, vẽ lên vùng trắng của thẻ nên không cần trong suốt

logo = Image.open(LOGO).convert("RGB")
html = (GOC / "src" / "app.html").read_text(encoding="utf-8")
html = (html.replace("{{LOGO}}", data_url(logo, "JPEG", quality=92))
            .replace("{{W_SEKIN}}", data_url(cat_chu(logo, (145, 160, 485, 258))))
            .replace("{{W_SECURITY}}", data_url(cat_chu(logo, (85, 312, 405, 365)))))
for ten in ("index.html", "LamTheTenSEKIN.html"):
    out = GOC / ten
    out.write_text(html, encoding="utf-8")
    print(out, round(out.stat().st_size / 1024), "KB")
