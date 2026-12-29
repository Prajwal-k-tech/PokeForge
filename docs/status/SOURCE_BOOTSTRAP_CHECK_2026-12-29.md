# Source bootstrap check — 29 December 2026

On Linux in an isolated checkout, `python3 scripts/bootstrap_sources.py` fetched the pinned Showdown, FoulPlay and Metamon sources. A second invocation verified all three clean checkouts and their origins. This does not install agent runtimes or inference data.

For Showdown revision `a5df8274e85b0889bf2a9b3422a08b39732374fc`, Node 26.13.1 ran `npm ci --omit=dev --ignore-scripts` and `node build` successfully. Omitting optional packages fails because esbuild needs its platform binary. npm reported 20 audit findings on this installed dependency set (2 low, 4 moderate, 12 high, 2 critical); they have not been individually assessed. Do not expose this local test server publicly. Do not run `npm audit fix` and claim the resulting environment is pinned without a separate review.

The existing baseline runners still expect the legacy Showdown path. Source checkout success does not establish a working server, agent environments, legal team, or battle reproduction.

`npm audit --omit=dev --json` identified direct dependency findings in `mysql2`, `nodemailer`, `probe-image-size`, `sockjs`, and `sqlite3`. The two critical entries were transitive `tar` and `websocket-driver`; several suggested fixes require major version changes. These are package-audit results, not an assessment that a particular code path is exploitable. The audit is time-dependent and should be rerun when reproducing. No dependency update was applied.

The Minikazam epoch-40 checkpoint was fetched from the pinned Hugging Face revision on 29 December 2026. Its SHA-256 matched `dda9cf7752d68343992987319a96db0a4c87f011ae6fedbb0521e46f0385cc88`, including a direct invocation of the runner's verifier. The checkpoint was not committed. The four historical FoulPlay cache files matched their locked hashes in the original local workspace, but three direct source URL requests returned HTTP 403 in this environment; no public recovery or redistribution permission is established.
