# Source bootstrap check — 29 December 2026

On Linux in an isolated checkout, `python3 scripts/bootstrap_sources.py` fetched the pinned Showdown, FoulPlay and Metamon sources. A second invocation verified all three clean checkouts and their origins. This does not install agent runtimes or inference data.

For Showdown revision `a5df8274e85b0889bf2a9b3422a08b39732374fc`, Node 26.13.1 ran `npm ci --omit=dev --ignore-scripts` and `node build` successfully. Omitting optional packages fails because esbuild needs its platform binary. npm reported 20 audit findings on this installed dependency set (2 low, 4 moderate, 12 high, 2 critical); they have not been individually assessed. Do not expose this local test server publicly. Do not run `npm audit fix` and claim the resulting environment is pinned without a separate review.

The existing baseline runners still expect the legacy Showdown path. Source checkout success does not establish a working server, agent environments, legal team, or battle reproduction.
