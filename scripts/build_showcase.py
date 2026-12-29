"""Build a standalone exploratory evidence page from committed aggregate data."""
import html
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
result = json.loads((root / "results/m1_pilot_aggregate.json").read_text())
if result["classification"] != "exploratory":
    raise SystemExit("Unexpected pilot classification")
esc = lambda value: html.escape(str(value))
limitations = "".join(f"<li>{esc(item)}</li>" for item in result["limitations"])
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PokeForge — evidence</title><style>
body{{font:17px/1.6 system-ui,sans-serif;max-width:55rem;margin:2rem auto;padding:0 1.2rem;color:#152238;background:#f6f8fc}}
article{{background:white;border:1px solid #d4dce8;border-radius:12px;padding:1.4rem;margin:1rem 0}}
a{{color:#1450a1}} footer{{font-size:.9rem}} .tag{{color:#7a3900;font-weight:bold}}
</style></head><body><header><h1>PokeForge</h1><p>A Gen 9 OU research testbed for evaluating Pokémon battle agents.</p></header>
<article><h2>Exploratory baseline pilot</h2><p class="tag">Exploratory · {esc(result['games'])} games · not a strength claim</p>
<p>FoulPlay {esc(result['foulplay_wins'])} wins; Metamon {esc(result['metamon_wins'])} win. Metamon had {esc(result['metamon_invalid_selections'])} invalid selection handled by upstream fallback.</p>
<p>Descriptive Wilson interval for FoulPlay: {100*result['foulplay_wilson_95'][0]:.1f}%–{100*result['foulplay_wilson_95'][1]:.1f}%. {esc(result['interval_caveat'])}</p><ul>{limitations}</ul>
<p><a href="../results/m1_pilot_aggregate.json">Aggregate data</a> · <a href="../docs/research/GEN9OU_RESEARCH_PLAN.md">Research plan</a></p></article>
<article><h2>Work in progress</h2><p>Replay viewer, controlled benchmark, conformance dashboard and fresh-clone reproduction are not yet available.</p></article>
<footer>Independent fan research project; not affiliated with or endorsed by Nintendo, Game Freak, The Pokémon Company or Pokémon Showdown.</footer></body></html>'''
out = root / "site/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8")
print(out)
