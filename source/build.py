import base64, pathlib
s = pathlib.Path(__file__).parent
h = (s / "page.html").read_text()
for k, f in {"__G__": "g", "__BO__": "bo", "__FR__": "fr", "__M__": "m", "__MB__": "mb", "__MR__": "mr"}.items():
    h = h.replace(k, "data:font/woff2;base64," + base64.b64encode((s / f"{f}.woff2").read_bytes()).decode())
(s.parent / "index.html").write_text(h)
