import base64, pathlib
s = pathlib.Path(__file__).parent
m = s.parent / "media"
h = (s / "page.html").read_text()
n = lambda d: str(len(list((m / d).glob("*.webp"))) or 1)
for k, v in {"__CRMCSS__": (s / "crm.css").read_text(), "__CRMJS__": (s / "crm.js").read_text(), "__PARSE__": (s / "parse.js").read_text(), "__ND__": n("d"), "__NM__": n("m"),
             "__FR__": "data:font/woff2;base64," + base64.b64encode((s / "fr.woff2").read_bytes()).decode()}.items():
    h = h.replace(k, v)
(s.parent / "index.html").write_text(h)
