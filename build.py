#!/usr/bin/env python3
"""Inline vendor libraries into a single self-contained index.html."""
import pathlib, sys
here = pathlib.Path(__file__).parent
src = (here / "src/page.html").read_text()
vendor = here / "vendor"
parts = []
for name in ["gsap.min.js", "ScrollTrigger.min.js", "SplitText.min.js", "lenis.min.js"]:
    js = (vendor / name).read_text()
    assert "</script" not in js.lower(), name
    parts.append(f"<script>/* {name} */\n{js}\n</script>")
out = src.replace("<!-- VENDOR -->", "\n".join(parts))
(here / "index.html").write_text(out)
print("index.html", len(out) // 1024, "KB")
