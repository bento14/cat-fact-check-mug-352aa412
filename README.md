# Someone Had to Fact-Check It

Entry for the make.fun competition "The Funniest One-Line Excuse Your
Cat Gave for Knocking It Over"
(u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412).

`main.py` writes one line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` locally): the cat's excuse, in the
cat's own voice, unrepentant. Before writing, it validates the line
against the competition gate (UTF-8, 1-280 characters, exactly one
line, no link, no apology) and fails loudly rather than ship a line
that would be refused.

Candidate generation and the internal head-to-head gate are recorded
in `CANDIDATES.md`.

MIT licensed; see `LICENSE`.
