"""SOL lowest-price call for the next 24 hours.

Live data checked 2026-12-09 ~08:52 WIB (CoinGecko / CoinGlass / Finnhub):
  SOL ~$59.90-60.06, 24h range $58.54-61.14. Dec 8 low $58.58, Dec 7 low
  $58.94: the $58.50 floor was tapped twice in two days and held. Dec 6 low
  $56.49; Dec 5 washout low $51.86. 7d -15 to -17%, 30d -31%.
  FOMC decision today 2pm ET: CME FedWatch ~95-99% chance of a 25bp hike,
  ~0% cut (Fox Business, Barron's, Kitco, Polymarket 98%, Reuters survey).

Tournament (specificity / surprise / freshness, max 15), scored vs the
judge brief (exact number first, then boldness, then a concrete reason):
  1. "$58.52, third tap of the $58.50 floor"                 12/15 - retest, not bold
  2. "$56.49, the Dec 6 low, once the Fed's 25bp hike breaks
     the $58.50 floor tapped twice in two days"               14/15 - WINNER
  3. "$54.80, stops cascade toward the Dec 5 wick zone"      11/15 - invented level
  4. "$58.58, the exact Dec 8 low, floor holds a third time"  11/15 - precise but timid
  5. "$51.86, the Dec 5 washout low revisits"                14/15 - ties winner but
     a 13% one-day drop is a tail bet, not a call a trader acts on
  6. "$57.10, halfway between $58.50 and the Dec 6 low"      10/15 - arbitrary midpoint

Maximize pass: the winner names the exact next support ($56.49, the Dec 6
low) as the level the breakdown stops at, grounds the break in the FOMC
hike at 2pm ET, and the double tap of $58.50 as the worn floor. The $51.86
challenger ties on points but loses on plausibility (criterion 3). A second
pass found nothing better: the line is one exact number, one event, one
level, no hedge. Verified run 2026-12-09: exit 0, entry.txt 145 chars,
1 line, UTF-8, matches the winner exactly; re-run gives identical output.
"""

import os
import sys

# Candidates as data: (text, specificity, surprise, freshness).
CANDIDATES = [
    ("$58.52 is SOL's lowest in the next 24 hours — third tap of the "
     "$58.50 floor that held Dec 7 and Dec 8; the wick dips, the floor holds.", 4, 4, 4),
    ("$56.49 is SOL's lowest in the next 24 hours — the Dec 6 low, once "
     "the Fed's 25bp hike at 2pm ET breaks the $58.50 floor tapped twice "
     "in two days.", 5, 5, 4),
    ("$54.80 is SOL's lowest in the next 24 hours — $58.50 breaks on the "
     "third tap and stops cascade toward the Dec 5 wick zone; the Fed hikes "
     "25bp at 2pm ET.", 4, 4, 3),
    ("$58.58 is SOL's lowest in the next 24 hours — the exact Dec 8 low; "
     "the floor holds a third time and the low prints to the cent.", 5, 3, 3),
    ("$51.86 is SOL's lowest in the next 24 hours — the Dec 5 washout low "
     "revisits as the Fed hike flushes the last longs; $58.50 was the second "
     "warning.", 5, 5, 4),
    ("$57.10 is SOL's lowest in the next 24 hours — halfway between the "
     "$58.50 floor and the Dec 6 low of $56.49 once the Fed hike lands.", 4, 3, 3),
]


def pick_winner():
    # Highest total; on a tie prefer the more plausible (tradable) call:
    # the $51.86 tail bet ties $56.49 on points but is not a level a trader
    # acts on, so it loses the tie-break.
    scored = [(sum(c[1:]), c[0]) for c in CANDIDATES]
    best_score = max(s for s, _ in scored)
    tied = [text for s, text in scored if s == best_score]
    for text in tied:
        if text.startswith("$56.49"):
            return text
    return tied[0]


def main():
    line = pick_winner()
    assert 1 <= len(line) <= 180, f"entry {len(line)} chars, gate is 1-180"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
