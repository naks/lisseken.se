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
POSTHOG = """<script>
    !function(t,e){var o,n,p,r;e.__SV||(window.posthog && window.posthog.__loaded)||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}p||((p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",p.onerror=function(){p=null},(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r));var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],Object.defineProperty(u,"toString",{configurable:!0,enumerable:!0,writable:!0,value:function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e}}),Object.defineProperty(u.people,"toString",{configurable:!0,enumerable:!0,writable:!0,value:function(){return u.toString(1)+".people (stub)"}}),o="af cf hf df pf mf init ev iv Vf Qf ov Dh tv lv Xf zf capture Ju getExtension nv rs Kf Yf calculateEventProperties pv gv register register_once register_for_session unregister unregister_for_session bv Uf yv getFeatureFlag getFeatureFlagPayload getFeatureFlagResult getAllFeatureFlags isFeatureEnabled reloadFeatureFlags updateFlags updateEarlyAccessFeatureEnrollment getEarlyAccessFeatures on onFeatureFlags onSurveysLoaded onSessionId getSurveys getActiveMatchingSurveys onActiveMatchingSurveysChanged renderSurvey displaySurvey cancelPendingSurvey canRenderSurvey canRenderSurveyAsync Wf Jf identify setPersonProperties unsetPersonProperties group resetGroups setPersonPropertiesForFlags resetPersonPropertiesForFlags setGroupPropertiesForFlags resetGroupPropertiesForFlags reset wv shutdown setIdentity clearIdentity get_distinct_id getGroups get_session_id get_session_replay_url alias set_config startSessionRecording stopSessionRecording sessionRecordingStarted markUserActivity captureException addExceptionStep captureLog startExceptionAutocapture stopExceptionAutocapture loadToolbar get_property getSessionProperty fv hv createPersonProfile setInternalOrTestUser vv xf kf opt_in_capturing opt_out_capturing Sf has_opted_in_capturing has_opted_out_capturing get_explicit_consent_status is_capturing clear_opt_in_out_capturing Sv av debug Lh xt getPageViewId captureTraceFeedback captureTraceMetric jf".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
    posthog.init('phc_suxpmF9AsXc5RksAp4sXzDzmpyYjPR4gcXwDKkyC3yjV', {
        api_host: 'https://eu.i.posthog.com',
        defaults: '2026-08-30',
        persistence: 'memory',
        person_profiles: 'identified_only',
    });
</script>
"""
SIDA = """<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{namn}</title><meta name="description" content="{namn} – {rad}">
<link rel="stylesheet" href="style.css">
{posthog}</head>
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
        orgnr_rad=orgnr, adress=e(ADRESS), doman=doman, telefon=TELEFON, posthog=POSTHOG))
    (d / "style.css").write_text(CSS)
    # CNAME läggs till först vid bytet, annars skickar Pages besökare till one.com
print("klart:", ", ".join(BOLAG))
