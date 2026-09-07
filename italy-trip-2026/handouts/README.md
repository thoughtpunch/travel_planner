# Printable handouts

Two PDFs for Kei and the teens, built to work when a phone is dead or lost.

| File | What it is | How to print |
|---|---|---|
| `italy-2026-emergency-card.pdf` | Two identical pocket cards on one A4 sheet | Print 3 sheets, cut in half, one card per person |
| `italy-2026-family-pack.pdf` | 5 pages — lodging, transport, emergencies, consulates | Print 2–3 copies; one lives in Kei's bag |

Data sources: lodging and transport come from the production trip database
(`wiki_stay`, `wiki_leg`, `wiki_itinerary_item`) plus the door-level detail from
the confirmation emails. Emergency and consulate numbers were verified against
official sources in September 2026.

## Regenerating

Edit the HTML, then:

    cd italy-trip-2026/handouts
    CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    for f in emergency-card family-pack; do
      "$CHROME" --headless --disable-gpu --no-pdf-header-footer \
        --print-to-pdf="$PWD/italy-2026-$f.pdf" "file://$PWD/$f.html"
    done

Check the page counts afterwards — the card must stay at 1 page and the pack at
5. Both layouts are tuned to fill their pages, so adding a block will silently
push content onto a mostly-empty extra page.
