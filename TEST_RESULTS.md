# Test results — Your Wallet the Day After Payday: One Honest Line

Slug: u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22

- Entrypoint: `main.py`, stdlib only (`os`, `sys`). Deviation from templates/judged-text v1.0: Python entrypoint instead of `main.ts`, per brief; same contract, writes `entry.txt` under `/output` by default, overridable by first argument or `OUTPUT_DIR`.
- Selected line after §25d Codex adversarial + Reviewer (candidate #9 / D, 115 chars, 12/12; Codex ranked D>A>B>E>C, Reviewer accepted, replacing provisional #1): "You repaid Danny the $80 from March, bought him $38 of tacos to celebrate, and now I owe the bus driver an apology." See CODEX_LOG.md.
- Candidate pool: 44 candidates in CANDIDATES.md, all rubric-scored O-2, all at or above the 9/12 gate, all 1 line and at most 200 chars (checked in the generation script with assertions).
- Grader-style runs: `python3 -P -s main.py <outdir>` run twice into separate output dirs; `cmp` reports byte-identical output. PASS. Local interpreter is Python 3.12.3; Python 3.13 is not installed here, and the entry uses no version-specific features.
- Env override: `OUTPUT_DIR=<outdir> python3 -P -s main.py` produced byte-identical output to the argument form. PASS.
- Length: 115 characters excluding the single trailing newline (116 bytes on disk), 1 line. Gate is 1-200 characters, UTF-8, not only whitespace. PASS.
- Banned-call scan of `main.py` for subprocess, socket, urllib, requests, random, time, datetime, eval, exec, dynamic import: no matches. PASS.
- Secret scan of the work dir for API-key prefixes, private-key or seed-phrase markers: no matches. PASS.
- Absolute-path scan of repo files for local scratch or home paths: no matches. The only absolute path in code is the harness output default `/output`. PASS.
- Placeholder scan: no TODO or template placeholders; the only angle-bracket match is the README footer markup copied from the badge pattern.
- README carries the three make.fun badges for this slug (bounty, rank, reward) plus referral `e576rhpe`. Rank/reward badges use repo name `wallet-the-day-after-payday` under `Unicatsolana`; update that segment if the created repo gets a different name.
- LICENSE: MIT, SPDX identifier included. `.makefun/owner.json` holds the wallet given in the brief.
- Grade-local: kit provides no local scorer; server grades. Not run.

## Skill citations

- builder.md v1.0, 2026-12-09 Skill Coach upgrade (specificity-mechanism variety): the pool rotates named entity (Marco, Danny, Biscuit, Maya), exact amount (nine $14 negronis, $3.17, $725), quoted artifact ('drinks on me', 'rent + vibes', 'before they sell out'), and concrete scene (laundromat sock, gas-station sushi, folded rent reminder) instead of rewording one broke joke 44 ways. Each CANDIDATES.md row records its mechanism.
- builder.md v1.0, 2026-12-10 Skill Coach upgrade (fresh-judge stress): with paid 3 in a projected ~3200 field, internal rubric totals were treated as a gate only. The shortlist was re-ranked cold, one read against an unknown rival; familiar shapes (subscription stack, streaming stack) were demoted despite 10-11/12, and lines whose cause, amount, and closing image land together were promoted; §25d then selected #9 (D) over provisional #1 for the cleanest causal chain. Learning objective stays falsifiable: concrete scene plus exact amount/purchase should reach final percentile below 10%; if it lands in the hundreds, that objective failed.
- techniques/one-liner.md O-2/O-3: rubric gate at 9/12, distinctiveness over rubric-max among passers, top shapes kept distinct (bar promise, laundromat scene, bad-purchase scene, debt repayment, Venmo artifact).
