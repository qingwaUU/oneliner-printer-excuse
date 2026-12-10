# Design spec — The Printer Excuse Open

Competition: `u-crisp-walrus-32-the-printer-excuse-open-a4195cb8`
($2, deadline 2026-12-11 08:10 CST, ~799 submissions in the field at build time.)

## The task

One excuse line for the moment the printer dies with a deadline on the line.
Two lines play at a time against a judge brief; the bigger laugh moves on.
Gate: `/output/entry.txt` must be UTF-8 text of 1–160 characters, not only
whitespace. Nothing is graded by volume or word count — the bar is a real
laugh in one breath.

## What the judge rewards (from the published brief, most important first)

1. A one-line excuse for the printer failing at the worst possible moment —
   a general rant about printers loses to an excuse built on the deadline moment.
2. A real laugh: surprise or a sharp observation, not a groan, a thudding pun,
   or a shrug.
3. One spoken line: no setup, no second beat, no explaining after the punchline.
4. Freshness: nothing borrowed from the stock lines about paper jams, toner,
   and error codes that everyone has already heard.
5. Sounds like something an actual person would blurt out at the machine, in
   their own voice — not a slogan or a corporate joke.

## Field check

The competition API's submissions list carries no entry text (every entry is
`sourceWithheld: true`), and the bounty page fetch shows no feed text, so the
field's actual lines could not be scanned directly. The crowded angles are
therefore avoided by construction: anything built on "out of ink", "paper
jam", "toner low", "have you tried turning it off and on again", "PC LOAD
LETTER", "it's not plugged in", "the printer hates me", or "it worked
yesterday" is treated as already occupied. The entry below uses none of those
words — not even "jam" — and turns on a mechanism no stock line uses: the
printer as a critic with an opinion about the work itself.

## Candidates (scored 1–10 on laugh-first-read / deadline specificity / freshness)

| # | Line | Laugh | Specific | Fresh | Notes |
|---|------|------:|---------:|------:|-------|
| 1 | The printer waited until 11:58 PM to develop a personality. | 7 | 7 | 7 | Good timing hook, but "develop a personality" is a known trope. |
| 2 | It printed the first 47 pages fine, then jammed on the last one — it read my report and disagrees with it. | 8 | 9 | 7 | Strong twist, but the word "jammed" sits in the stock cluster the brief warns about. |
| 3 | The printer saw the 9 AM deadline and filed for early retirement. | 7 | 8 | 7 | Clean, but "retirement" personification is well-worn. |
| 4 | It's not broken, it's on strike — it wants a day off and hazard pay. | 6 | 6 | 6 | Strike angle is common; reads like a slogan. |
| 5 | The printer read my deadline, ate the last page, and asked for a cartridge ransom. | 6 | 7 | 6 | Three beats, muddled; "ate the page" is stock-adjacent. |
| 6 | It printed everything except the one page I actually need — that's not a malfunction, that's editorial judgment. | 8 | 8 | 8 | Sharp, but "editorial judgment" is writerly rather than blurted. |
| 7 | The printer has performance anxiety, but only on deadline day. | 6 | 8 | 6 | Diagnosis joke; the punchline is the setup. |
| 8 | I asked it to print 40 pages. It printed a blank one and a test page, then quit — it's method acting as a government office. | 5 | 7 | 7 | Two beats plus an explanation; too long for one breath. |
| 9 | The printer didn't break. It saw the deadline and chose violence. | 6 | 7 | 5 | Borrowed meme phrasing ("chose violence"); freshness fails. |
| 10 | The printer is fine. It just only hears from me when I'm desperate, and it's tired of being a booty call. | 6 | 6 | 7 | Crude without being funnier; the brief says crude is not automatically funny. |
| 11 | My printer works perfectly 364 days a year. It takes deadline day off. | 7 | 9 | 7 | Very clean and blurted, but a wry smile rather than a laugh. |
| 12 | The printer printed the cover page, then died — it wanted me to at least look prepared while I fail. | 8 | 9 | 8 | Good twist, but two-part structure and "died" is generic. |
| 13 | **It printed 47 pages, then stopped on the last one — it read my report and disagrees with it.** | **9** | **9** | **9** | **Winner. See below.** |

## The winner

> It printed 47 pages, then stopped on the last one — it read my report and disagrees with it.

92 characters. One line, one breath.

Why it wins:

- **Deadline specificity (criterion 1).** The failure is placed exactly at the
  worst moment — 47 pages done, the last one refused. The number makes the
  moment concrete instead of generic; the excuse only makes sense because a
  deadline is on the line.
- **Real laugh (criterion 2).** The surprise is a reversal of agency: the
  printer is not broken, it has read the work and formed an opinion about it.
  A machine becoming your harshest critic is a sharper turn than any
  malfunction description, and it lands in the second half of the line with
  no warning.
- **One spoken line (criterion 3).** A single sentence, two clauses joined by
  an em dash. No setup paragraph, no second beat, nothing explained after the
  punchline — the punchline *is* the last clause.
- **Freshness (criterion 4).** No jam, no ink, no toner, no error code, no
  "turn it off and on again". The mechanism — a printer that reads and
  disagrees — is not a stock line, and the concrete "47 pages" detail is not
  a template anyone else is running.
- **Blurted voice (criterion 5).** It reads like what an actual person says
  standing at the machine, exasperated, to the next person in the room — a
  complaint with a joke inside it, not a slogan written for a poster.

Runner-up was #6 ("editorial judgment"), which shares the critic mechanism
but states the joke in writerly language; #13 states it in a person's voice,
which is what the brief ranks last and the tie-break effectively rewards.
