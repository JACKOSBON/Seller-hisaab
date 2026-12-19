#!/usr/bin/env python3
"""src/app.html + QR decoder parts ko jod kar index.html aur www/index.html banata hai.
Repo me index.html seedha isliye nahi hai kyunki wo 176KB hai aur upload limit se bada hai;
build ke time ye script poori app ek file me jod deti hai — final app bilkul wahi hai."""
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
app = (root / "src/app.html").read_text(encoding="utf-8")
decoder = (root / "src/qr-decoder.part1.js").read_text(encoding="utf-8") + \
          (root / "src/qr-decoder.part2.js").read_text(encoding="utf-8")
block = ("<script>/* jsQR — QR decoder, Apache License 2.0, app ke andar hi hai "
         "taaki offline chale */\n" + decoder + "\n</script>")
assert "<!--QR_DECODER-->" in app
html = app.replace("<!--QR_DECODER-->", block)
(root / "index.html").write_text(html, encoding="utf-8")
www = root / "www"; www.mkdir(exist_ok=True)
(www / "index.html").write_text(html, encoding="utf-8")
print(f"index.html tayyar: {len(html)} bytes")
