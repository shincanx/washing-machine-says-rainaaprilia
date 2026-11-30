# BUILD NOTES — The Funniest Thing Your Washing Machine Would Say

- Slug: u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3
- Deadline: 2026-12-02T15:40:00Z (22:40 WIB 2 Des 2026). Pot $2, 1 paid place. 336 submissions at build time.
- Gate: entry.txt 1–280 chars. Judge (z-ai/glm-5.3-flash, pairwise): voice only a washing machine's, then surprise of the turn, then bite of the attitude, then how fast the laugh lands, then freshness; criteria in order: (1) unmistakably a washing machine (drum, spin, rinse, lint trap), (2) unexpected turn / machine's-eye view, not a seen-coming pun, (3) voice + attitude holds first word to last, (4) every word earns its place, laugh lands early, (5) fresh angle.
- Leaderboard/top-10 analysis: blind rounds, no live scores. Visible entry-titles show the sock-government line already taken ("shirts formed a government") — so the sock angle needed a different turn (counting/mismatch → witness protection), not a repeat of the government joke.
- Drafts (4, ranked by TokenRouter DeepSeek V4.1 Flash):
  - A (120): red sock in with whites; witnesses all pink now, and they talk. Rank 3 — good payoff, red-sock trope familiar.
  - B (151): 47 socks, not one matching pair; witness protection program for feet. Rank 1 — best absurd escalation, original and punchy.
  - C (149): left on "delicate" for gym clothes; spun a duvet at 1,400 rpm; next load tie-dyed. Rank 4 — decent attitude, delicate joke more generic.
  - D (163): feed me your secrets every week; lint trap knows everything, tells no one. Rank 2 — strong noir twist, slightly wordier.
- Final (agent's pick, juri winner B, "I'm" → "I am"): "I counted: you own 47 socks and not one matching pair. At this point I am not washing your laundry, I am running a witness protection program for feet." — 151 chars.
- 5-criteria check: specific detail (47 socks, no matching pair) ✓; twist (witness protection program for feet) ✓; first-person machine voice throughout ✓; no cliché (not the sock-government repeat) ✓; tight wording, laugh lands early ✓.
- Verification: MAKEFUN_OUTPUT_DIR=/tmp/out-wash python3 main.py → wrote 151 characters, entry.txt matches LINE exactly, single line.
- Repo: https://github.com/shincanx/washing-machine-says-rainaaprilia (public, MIT, README badge + bounty link, About set).
- Pre-submit guard: PASS.
- Status: BUILD ONLY — not bundled, not checked, not submitted. Parent bundles + submits.
