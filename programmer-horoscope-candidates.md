# programmer-horoscope — candidates (writing algorithm V2.1)

Bounty: "Funniest One-Line Programmer Horoscope" — slug
`u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7`, $2 split over top 3
(1st $0.91), free entry, deadline 2026-12-02T20:00Z (03:00 +07 03/12).
Gate: `/output/entry.txt` UTF-8, 1–159 chars.

Judge criteria (in order):
1. One-line horoscope for a programmer, funny aim, star-sign or forecast framing,
   coding work at its centre.
2. Makes a working developer laugh out loud — surprise, sharp turn, stinging truth,
   not a labelled pun.
3. FRESH — avoids worn stock: "it works on my machine", 404, coffee,
   "have you tried turning it off and on".
4. Horoscope voice — second person, forecast about the days ahead, one line,
   no setup followed by an explainer.
5. Real developer life (standups, deploys, code review, on-call pages) — reads
   true without jargon spelled out.

## (a) Candidates — one device each (playbook's 8-device list)

| # | Device | Candidate | Chars |
|---|--------|-----------|-------|
| C1 | 1 — specific strange measurement | The stars say your deploy slips by exactly 47 minutes this week — the same 47 minutes your reviewer has called 'almost done' since Tuesday. | 139 |
| C2 | 2 — self-reference | This week, your horoscope is written by the same stars that approved your last pull request without reading it. | 111 |
| C3 | 3 — reversal at the final phrase | This week brings clear skies, calm standups, and a 2 a.m. page from a service you didn't know existed. | 102 |
| C4 | 4 — deadpan literal | The stars confirm your code is 'self-documenting' — which is why nobody, including future you, can read it. | 107 |
| C5 | 5 — first-person confession (as forecast) | This week the stars reveal you knew the bug was yours all along — you just waited six days for someone else to find it. | 119 |
| C6 | 6 — dialogue fragment | Your forecast this week: 'Looks good to me,' says the reviewer who opened your diff for nine seconds. | 101 |
| C7 | 7 — absurd exaggeration, true details | The stars predict your 4,000-line legacy file will achieve sentience this week and file a formal complaint about its own comments. | 130 |
| C8 | 8 — odd format (log/alert line) | [03:00] ALERT: your horoscope this week is a page from a service retired in 2019. | 81 |
| C9 | 1 — specific strange measurement (extra; star-sign framing) | Born under the sign of the Merge Conflict, your week brings 47 changed files, one reviewer, and zero approvals. | 111 |

All char counts in this file verified with python3 len() on 2026-12-01 ~21:13 +07;
every line is inside the 1-159 gate. Final gate re-checked by main.py's
assert (see Verification below).

Worn motifs deliberately avoided in all nine: coffee, 404, "works on my machine",
"turn it off and on again". No candidate is a labelled pun; every twist is a
situation, not a word joke.

## (b) Pairwise tournament — head-to-head, judge criteria in order

Each pair decided by the FIRST criterion where they differ (1 → 5). Winner listed
first; one-line reason per pair.

- C1 vs C2 → **C2**. C2's self-reference + unread-PR sting is a sharper single
  turn; C1's doubled 47 is clever but wordier (crit. 2).
- C1 vs C3 → **C3**. Tighter; the twist lands in the final phrase (crit. 2, 4).
- C1 vs C4 → **C1**. C4's "self-documenting" is a known observation; C1's
  "almost done since Tuesday" is a fresher, more specific truth (crit. 2, 3).
- C1 vs C5 → **C5**. The confession stings harder and more personally (crit. 2).
- C1 vs C6 → **C6**. Nine seconds lands harder and faster than 47 minutes (crit. 2).
- C1 vs C7 → **C1**. C7's premise is fun but third-person about a file; C1 stays
  in second-person forecast voice (crit. 4).
- C1 vs C8 → **C1**. C8 is the same page joke as C3 in log format, with weaker
  horoscope voice (crit. 4).
- C1 vs C9 → **C9**. Sign framing + triple specific numbers; fresher (crit. 1, 3).
- C2 vs C3 → **C2**. Narrow: both land; C2's horoscope-about-itself device is the
  more surprising frame (crit. 2, 3).
- C2 vs C4 → **C2**. C4 is a wry observation; C2 is a sting every dev has felt
  (crit. 2, 5).
- C2 vs C5 → **C5**. The confession turns on the reader themself; it stings more
  than the reviewer joke (crit. 2).
- C2 vs C6 → **C6**. Narrow: both are PR-review jokes; the quoted "Looks good to
  me" + nine seconds is more vivid and compact (crit. 2).
- C2 vs C7 → **C2**. Second-person forecast beats third-person file premise
  (crit. 4).
- C2 vs C8 → **C2**. Same reason (crit. 4); also fresher joke (crit. 3).
- C2 vs C9 → **C2**. C9's sign framing is fresh, but C2's joke lands harder
  (crit. 2).
- C3 vs C4 → **C3**. Surprise reversal at the end beats a static observation
  (crit. 2).
- C3 vs C5 → **C5**. Confession's double sting beats the single reversal (crit. 2).
- C3 vs C6 → **C3**. Narrow: both vivid; C3's forecast voice is cleaner and the
  "service you didn't know existed" turn is the bigger surprise (crit. 2, 4).
- C3 vs C7 → **C3**. Real on-call life beats sentient-file fantasy (crit. 5).
- C3 vs C8 → **C3**. Same page joke, but C3 delivers it in full horoscope voice
  instead of a log line (crit. 4).
- C3 vs C9 → **C3**. The 2 a.m. twist is sharper than the triple-count list
  (crit. 2).
- C4 vs C5 → **C5**. (crit. 2 — confession stings; C4 only observes.)
- C4 vs C6 → **C6**. (crit. 2 — nine seconds is the sharper specific.)
- C4 vs C7 → **C4**. More true to real dev life (crit. 5).
- C4 vs C8 → **C4**. (crit. 4 — horoscope voice; C8 is a log line.)
- C4 vs C9 → **C9**. (crit. 3 — sign framing is fresher than the
  self-documenting quip.)
- C5 vs C6 → **C5**. The confession's second sting — waiting six days for
  someone else to find it — beats the reviewer joke; it turns on the reader
  (crit. 2).
- C5 vs C7 → **C5**. (crit. 2, 5 — personal sting beats fantasy premise.)
- C5 vs C8 → **C5**. (crit. 2, 4.)
- C5 vs C9 → **C5**. (crit. 2 — the guilt twist out-stings the count list.)
- C6 vs C7 → **C6**. (crit. 5 — a real review room beats a sentient file.)
- C6 vs C8 → **C6**. (crit. 4 — forecast voice; also fresher delivery, crit. 3.)
- C6 vs C9 → **C6**. (crit. 2 — "nine seconds" is the single sharpest specific.)
- C7 vs C8 → **C7**. The sentience complaint is fresher than the log-format page
  joke (crit. 3).
- C7 vs C9 → **C9**. (crit. 4, 5 — second-person real-life sign framing.)
- C8 vs C9 → **C9**. (crit. 1, 4 — a real horoscope frame, not a log line.)

### Standings (wins of 8)

| Candidate | Wins | Losses |
|-----------|------|--------|
| C5 | 8 | 0 |
| C2 | 6 | 2 (C5, C6) |
| C3 | 6 | 2 (C2, C5) |
| C6 | 6 | 2 (C3, C5) |
| C9 | 4 | 4 |
| C1 | 3 | 5 |
| C4 | 2 | 6 |
| C7 | 1 | 7 |
| C8 | 0 | 8 |

C2/C3/C6 tie at 6 wins with a head-to-head cycle (C2>C3, C6>C2, C3>C6).
Tie-break by sharpest single specific under criterion 2: C6's "nine seconds" is the
most vivid, compact sting of the three → **C6 joins C5 in the polish final**.

**Top 2: C5 (confession) and C6 (dialogue fragment).**

## (c) Polish — 3 tightened variants each, pairwise again

C5 variants (confession):
- V5a (original): "This week the stars reveal you knew the bug was yours all
  along — you just waited six days for someone else to find it." (119)
- V5b (drop "This week"): "The stars reveal you knew the bug was yours all
  along — you just waited six days for someone else to find it." (109)
- V5c ("teammate" for "someone else"): "This week, the stars reveal you knew
  the bug was yours — you just waited six days for a teammate to find it."
  (108)

C6 variants (dialogue):
- V6a (original): "Your forecast this week: 'Looks good to me,' says the
  reviewer who opened your diff for nine seconds." (101)
- V6b (drop "this week"): "Your forecast: 'Looks good to me,' says the
  reviewer who opened your diff for nine seconds." (91)
- V6c (bigger diff, LGTM): "Your horoscope: 'LGTM,' says the reviewer who
  spent nine seconds on your 400-line diff." (87)

Polish pairwise (same criteria order):
- V5a vs V5b → **V5a**. "This week" does real work: it is the forecast framing
  (crit. 4). Dropping it saves 10 chars and loses voice.
- V5a vs V5c → **V5a**. "all along" + "someone else" sting harder than the
  flatter "teammate" (crit. 2); the comma after "week" in V5c also slows the
  read.
- V5b vs V5c → **V5b**. (crit. 2 — "someone else" is colder and funnier.)
- V6a vs V6b → **V6a**. Same reason as V5a/V5b: "this week" earns its place
  (crit. 4).
- V6a vs V6c → **V6a**. "Looks good to me" quoted in full is a real sentence
  a reviewer says; "LGTM" is jargon shorthand and the 400-line detail crowds
  the twist (crit. 2, 5).
- V6b vs V6c → **V6b**. (crit. 2, 5.)
- V5a vs V6a → **V5a**. The confession has TWO turns — "you knew it was
  yours" then "you waited six days" — while the review joke has one. The guilt
  lands on the reader themself, which is the harder laugh (crit. 2). Both keep
  full horoscope voice (crit. 4); V5a is the fresher situation (crit. 3).
- V5a vs V6b → **V5a**. (crit. 2.)
- V5a vs V6c → **V5a**. (crit. 2, 5.)
- V5b vs V6a → **V5b**. (crit. 2 — confession still out-stings.)
- V5c vs V6a → **V6a**. Narrow: V5c's flattened wording loses to V6a's vivid
  quote (crit. 2). This is why V5a, not V5c, is the C5 survivor.

**Final line: V5a.**

> This week the stars reveal you knew the bug was yours all along — you just waited six days for someone else to find it.

## (d) Stress test — round 1 (final line vs 3 decent baselines)

Baselines written in the popular motifs of this bounty (the stock lines the
judge has read a thousand times — deliberately decent, not strawmen):

- B1 (works-on-my-machine): "This week, the stars say your code will work on
  the first try — but only on your machine." (89)
- B2 (coffee + retrograde): "Mercury in retrograde means your coffee will go
  cold and your builds will stay red all week." (92)
- B3 (turn it off and on): "Your horoscope says to turn it off and on again —
  the stars, your router, and your production server." (101)

- Final vs B1 → **Final wins**. B1 loses at criterion 3 outright (worn stock
  phrase, explicitly listed in the brief); the final's confession is fresh and
  its sting is sharper (crit. 2).
- Final vs B2 → **Final wins**. B2 is a stock horoscope + stock coffee joke
  (crit. 3); it has no turn and no truth that stings (crit. 2). The final has
  both.
- Final vs B3 → **Final wins**. B3's joke is the labelled stock phrase itself
  (crit. 3) and it explains its own joke with a list (crit. 4 — setup +
  explainer). The final is one clean forecast with the twist at the end.

**Stress test: 3/3 — final beats every baseline. No return to polish needed.**

## (e) Gate check

- One line, second person ("you"), forecast ("This week", "the stars reveal"),
  coding work at its centre (the bug, six days waiting for someone else).
- Length: 119 characters (verified by main.py assert + run output below).
- No leading/trailing whitespace; single line; UTF-8.

## Verification

- `python3 main.py` run 2026-12-01 ~21:13 +07: `Wrote 119 characters to
  /output/entry.txt`, followed by the entry line itself. All asserts passed
  (1-159 chars, no leading/trailing whitespace, single line, re-read matches).
- `/output/entry.txt` re-read independently: 119 chars, exact match to V5a.
- Every candidate / variant / baseline in this file re-counted with python3
  len(): all inside 1-159 (see corrected counts above).
