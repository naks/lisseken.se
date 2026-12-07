"""Bygger tre enkla företagssidor. Kör: python3 scripts/foretag.py"""
import pathlib, html
BOLAG = {
  "lisseken.se": dict(namn="Lisseken AB", orgnr="556609-1756", rad="Företags- och verksamhetsutveckling.",
      text="Lisseken utvecklar företag och verksamheter, med fokus på bostads- och byggprojekt."),
  "ekenhus.se": dict(namn="Ekenhus", orgnr=None, rad="Radhus och villor med mervärden.",
      text="Ekenhus projekterar, designar, säljer och låter bygga radhus och villor, och hjälper till att projektera större tomter till attraktiva bostadsområden. Ekenhus drivs av Lisseken AB (556609-1756)."),  # GISSNING: inte eget bolag
  "nackastadbygg.se": dict(namn="Nacka Stad Bygg AB", orgnr="559120-0125", rad="Bygg, projektledning och verksamhetsutveckling.",
      text="Nacka Stad Bygg (NSB) utför verksamhet med anknytning till byggnation, såsom produktion, projektledning och verksamhetsutveckling."),
}
ADRESS = "Solstigen 59, 131 46 Nacka"
TELEFON = "070-428 41 41"
CSS = """:root{--fg:#1d2a26;--muted:#5f6b66;--accent:#2f5d50;--bg:#f6f4ef}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;display:grid;place-items:center;background:var(--bg);color:var(--fg);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:34rem;padding:2.5rem 1.5rem}
h1{font-size:2.2rem;margin:0 0 .25rem;letter-spacing:-.01em}
.rad{color:var(--accent);font-weight:600;margin:0 0 1.5rem}
dl{display:grid;grid-template-columns:auto 1fr;gap:.35rem 1.25rem;margin:1.75rem 0 0;padding-top:1.25rem;border-top:1px solid #d9d5cb}
dt{color:var(--muted)}dd{margin:0}a{color:var(--accent)}
footer{margin-top:2.5rem;color:var(--muted);font-size:.8rem}"""
SIDA = """<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{namn}</title><meta name="description" content="{namn} – {rad}">
<link rel="stylesheet" href="style.css"></head>
<body><main>
<h1>{namn}</h1>
<p class="rad">{rad}</p>
<p>{text}</p>
<dl>
{orgnr_rad}<dt>Adress</dt><dd>{adress}</dd>
<dt>E-post</dt><dd><a class="mejl" data-u="info" data-d="{doman}" href="#">info (at) {doman}</a></dd>
<dt>Telefon</dt><dd><a href="tel:+46704284141">{telefon}</a></dd>
</dl>
<footer>© {namn}</footer>
</main>
<script>document.querySelectorAll('.mejl').forEach(a=>{{const m=a.dataset.u+'@'+a.dataset.d;a.href='mailto:'+m;a.textContent=m;}});</script>
</body></html>
"""
ut = pathlib.Path(__file__).resolve().parent.parent / "foretag"
e = html.escape
for doman, b in BOLAG.items():
    d = ut / doman; d.mkdir(parents=True, exist_ok=True)
    orgnr = f"<dt>Org.nr</dt><dd>{b['orgnr']}</dd>\n" if b["orgnr"] else ""
    (d / "index.html").write_text(SIDA.format(namn=e(b["namn"]), rad=e(b["rad"]), text=e(b["text"]),
        orgnr_rad=orgnr, adress=e(ADRESS), doman=doman, telefon=TELEFON))
    (d / "style.css").write_text(CSS)
    # CNAME läggs till först vid bytet, annars skickar Pages besökare till one.com
print("klart:", ", ".join(BOLAG))
