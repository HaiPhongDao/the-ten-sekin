"""Ghép logo vào src/app.html -> index.html (bản trên GitHub Pages) + LamTheTenSEKIN.html (bản dùng offline, cùng nội dung).
Logo lấy từ file Photoshop gốc "Thẻ Tên.psd" (smart object Sekin + Sekin-icon)."""
import base64, pathlib
from PIL import Image

GOC = pathlib.Path(__file__).parent

def data_url(path):
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()

html = (GOC / "src" / "app.html").read_text(encoding="utf-8")
html = (html.replace("{{LOGO}}", data_url(GOC / "assets" / "logo-ngang.png"))
            .replace("{{KHIEN}}", data_url(GOC / "assets" / "khien.png")))
assert "{{" not in html, "còn chỗ chưa thay"
for ten in ("index.html", "LamTheTenSEKIN.html"):
    out = GOC / ten
    out.write_text(html, encoding="utf-8")
    print(out, round(out.stat().st_size / 1024), "KB")

# Biểu tượng app trên điện thoại: khiên SEKIN giữa nền trắng (chừa lề cho icon bo tròn)
khien = Image.open(GOC / "assets" / "khien.png").convert("RGBA")
for n in (192, 512):
    nen = Image.new("RGBA", (n, n), "white")
    h = int(n * 0.72); w = int(h * khien.width / khien.height)
    nen.alpha_composite(khien.resize((w, h), Image.LANCZOS), ((n - w) // 2, (n - h) // 2))
    nen.convert("RGB").save(GOC / f"icon-{n}.png", optimize=True)
print("icon-192.png, icon-512.png")
