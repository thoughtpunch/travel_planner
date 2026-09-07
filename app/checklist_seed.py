"""Seed the "leaving Costa Rica for two months" checklist.

Every row is keyed by a stable `source_key`, so this runs on every boot without
duplicating rows or un-checking anything Dan has already ticked off. Rows added
through the app carry an empty source_key and are never touched here.

The bias of this list is toward things with a *deadline you cannot see* — the
IDP problem, where the trip was five days out and the only window to fix it was
an 18-hour layover. Each item says why it bites, not just what it is.

Trip shape: SJO Sep 9 -> IAD -> BWI Sep 10 -> Italy Sep 11-Oct 15 ->
Virginia/North Carolina Oct 15-Nov 16 -> home to SJO Nov 17.
House: 2 dogs, 2 cats, live-in housesitters, active construction.
"""

from __future__ import annotations

from sqlalchemy import select

from .db import get_session
from .models import ChecklistItem

CRITICAL = "critical"
HIGH = "high"
NORMAL = "normal"

# (source_key, category, title, detail, owner, due_date, priority, url)
CHECKLIST: list[tuple[str, str, str, str, str, str | None, str, str]] = [
    # ------------------------------------------------------------------
    ("doc-idp", "Paperwork & entry",
     "Two International Driving Permits at AAA during the DC layover",
     "Italy requires a non-EU licence to be accompanied by an IDP (or a sworn Italian "
     "translation). Without one the Dolomites car — Budget ref 02391839US2, VCE Oct 10 -> "
     "MXP Oct 15 — is a police-stop fine and possibly a refused rental. You cannot get a "
     "US IDP from Costa Rica, so the Thu Sep 10 layover is the only window. Both Dan AND "
     "Kei need one if both will drive. Bring: valid licence, TWO passport-style photos "
     "each, about $20 each. Branches are open Thursday; check hours and call ahead.",
     "Dan & Kei", "2026-09-10", CRITICAL, "https://www.aaa.com/vacation/idpf.html"),

    ("doc-passport-audit", "Paperwork & entry",
     "Physically open all six passports and check three things",
     "Not 'I think they're fine'. Check: (1) expiry — Schengen wants 3+ months past your "
     "Oct 15 exit, but you re-enter Costa Rica on Nov 17, so aim for validity into 2027; "
     "(2) issue date — Schengen requires the book to have been issued within the last 10 "
     "years; (3) the name on each passport exactly matches the name on the Avianca and "
     "Icelandair tickets. Kids' books are 5-year books and expire on nobody's schedule.",
     "Dan", "2026-09-07", CRITICAL, ""),

    ("doc-etias-ees", "Paperwork & entry",
     "Confirm ETIAS status and brace for EES biometrics at Malpensa",
     "Check the official EU page for whether ETIAS is required for your Sep 11 entry — it "
     "is a boarding-denial item, not a queue item, so do not take anyone's word for it. "
     "Separately, the EU Entry/Exit System takes fingerprints and a face scan per person "
     "on first Schengen entry. You land MXP at 21:55 with a 9-year-old: budget 60-90 "
     "minutes at passport control, not 20, and warn the Milan host you'll be late.",
     "Dan", "2026-09-08", CRITICAL,
     "https://travel-europe.europa.eu/etias_en"),

    ("doc-cr-residency", "Paperwork & entry",
     "Check Costa Rica re-entry for a 70-day absence",
     "If you're on DIMEX residency, confirm nothing lapses or needs renewing across the "
     "window, and that re-entry on Nov 17 is clean. If you're on tourist status, confirm "
     "the day count works. This is the one nobody checks until the airline agent asks at "
     "the SJO counter on Sep 9.",
     "Dan", "2026-09-08", HIGH, ""),

    ("doc-fare-class", "Paperwork & entry",
     "Baggage allowance on both tickets — CONFIRMED",
     "Confirmed: both AMBVO4 (Icelandair) and AABDA8 (Avianca) include a 10 kg cabin bag "
     "PLUS a personal item, per person. No Light-fare trap, nothing to pre-buy, no gate "
     "charges to pre-empt. Two things this changes: (1) 10 kg is now the binding constraint "
     "instead of the fare class, and Icelandair does weigh at the gate; (2) every person "
     "gets a second small bag, so the personal item can be their daypack rather than "
     "something extra to carry.",
     "Dan", "2026-09-07", NORMAL, ""),

    ("doc-bag-dimensions", "Paperwork & entry",
     "Measure and WEIGH every backpack fully packed",
     "With the fare confirmed, 10 kg per person is the real limit — and Icelandair weighs. A "
     "hiking pack holding five days of clothes plus the Dolomites cold layer gets close, so "
     "weigh it on a bathroom scale before you go, not at the counter. Size still matters: "
     "Avianca allows 55x35x25 cm, Icelandair 55x40x20, so your safe intersection is "
     "55 x 35 x 20 cm. Hiking packs fail on depth, frame height and bulging lid pockets, and "
     "they only bulge once loaded. Measure with straps and hipbelt on, the way it'll sit in "
     "the sizer.",
     "Everyone", "2026-09-08", HIGH, ""),

    ("doc-offline-pack", "Paperwork & entry",
     "Build an offline document pack on BOTH adults' phones",
     "Passport scans, every PNR, all eight lodging addresses with host phones and check-in "
     "windows (Laion's 16:00-20:00 is unforgiving), the car voucher, insurance policy and "
     "the pet/house emergency sheet. Saved offline, not in a cloud folder you can't reach "
     "on airport wifi. Plus one paper copy in a different bag.",
     "Dan", "2026-09-08", HIGH, ""),

    ("doc-2fa", "Paperwork & entry",
     "Save 2FA backup codes offline and give Kei real account access",
     "Not forwarded confirmation emails — actual logins for Booking.com, Airbnb, Trenitalia, "
     "the airlines and the banks. If one phone is lost or stolen in Rome, you must not be "
     "locked out of every booking and every card at once.",
     "Dan", "2026-09-08", HIGH, ""),

    ("doc-insurance", "Paperwork & entry",
     "Travel insurance, and read the exclusions",
     "Four boys, 70 days, sea kayaking, bouldering at Rumbling Bald, mountain biking, cable "
     "cars. Confirm it covers: adventure activities, medical evacuation, rental-car use in "
     "Italy, and disruption across two SEPARATE tickets (Avianca and Icelandair) — that "
     "last one is where self-transfer itineraries get denied. Download the policy and the "
     "emergency number offline.",
     "Dan", "2026-09-08", HIGH, ""),

    # ------------------------------------------------------------------
    ("money-card-expiry", "Money & cards",
     "Check the expiry date on every card with an autopay or trip charge",
     "A card expiring in Oct or Nov kills your Costa Rica utility autopays AND the Booking/"
     "Airbnb charges below, while you're on another continent. This single check prevents "
     "the worst compound failure on the list.",
     "Dan", "2026-09-07", CRITICAL, ""),

    ("money-sep7", "Money & cards",
     "Sep 7: Dolomites lodging EUR 883.44 charges",
     "Booking.com, Visa ..8341 (Chase Sapphire), conf 5740340654. Confirm the card has room "
     "and that Booking isn't holding it for 3-D Secure authentication. Free cancellation "
     "ended Sep 10 — a silent decline here costs you the Laion apartment.",
     "Dan", "2026-09-07", CRITICAL, ""),

    ("money-sep13", "Money & cards",
     "Sep 13: Rome lodging $2,285.24 charges — you'll be in Turin",
     "Airbnb HMHZNB9MW3 via PayPal. A mid-trip PayPal charge from a foreign IP is exactly "
     "the kind of thing that gets held for verification. Make sure PayPal's funding source "
     "is good and that you can clear a challenge from Italy.",
     "Dan", "2026-09-13", CRITICAL, ""),

    ("money-sep18", "Money & cards",
     "Sep 18: Venice/Lido balance $944.05 charges — you'll be in Chiavari",
     "Airbnb HMQTHRTN3R, Visa ..2966. Same risk as Rome. Also Rhys's 18th that day, so it "
     "will not be top of mind.",
     "Dan", "2026-09-18", HIGH, ""),

    ("money-notify", "Money & cards",
     "Travel notices, and a backup card stored separately",
     "One no-FX-fee card as the primary, a second card in a different bag from the first. "
     "In Italy always choose to be charged in EUR — decline 'dynamic currency conversion' "
     "at every terminal and ATM, it's a 5-8% skim.",
     "Dan", "2026-09-08", NORMAL, ""),

    ("money-cash", "Money & cards",
     "Some euros in hand before you land",
     "You arrive MXP at 21:55 on a Friday. Do not plan to find a working ATM with four tired "
     "kids at 22:30. A small amount of cash covers the transfer and day one.",
     "Dan", "2026-09-09", NORMAL, ""),

    ("money-sitter-pay", "Money & cards",
     "Set up how the housesitters and contractor get paid while you're away",
     "70 days is long enough that 'I'll sort it when I'm back' fails. Scheduled transfers, "
     "or someone locally with authority to release payment. Agree the amount and the dates "
     "in writing before you go.",
     "Dan", "2026-09-08", HIGH, ""),

    # ------------------------------------------------------------------
    ("health-meds", "Health & medication",
     "70+ days of every prescription, carried in cabin bags",
     "No pharmacy in Italy or the US fills a Costa Rican prescription. Count the days: Sep 9 "
     "to Nov 17 is 70 days, so pack 80. Keep them in an adult's cabin bag — you have no "
     "checked luggage to lose, but you also have no backup if one pack walks off. Bring the "
     "written prescriptions and a short doctor's letter for anything controlled.",
     "Kei", "2026-09-08", CRITICAL, ""),

    ("health-glasses", "Health & medication",
     "Spare glasses, contacts and 70 days of solution",
     "Anyone who needs corrective lenses needs a spare pair packed separately. A broken pair "
     "on day 4 in Chiavari is a lost week.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("health-kit", "Health & medication",
     "A small family med kit, sized for six",
     "Children's paracetamol/ibuprofen in familiar doses, rehydration salts, motion sickness "
     "(the San Fruttuoso boat and the Dolomites switchbacks will both find someone), "
     "antihistamine, blister care and tape for the kayak and hiking days, thermometer, "
     "tweezers. Italian OTC meds live behind a pharmacy counter, not on a shelf.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("health-ehic", "Health & medication",
     "Know how you actually pay for a doctor in Italy and the US",
     "Italy: pharmacies handle a lot, and a guardia medica visit is cheap. The US half is "
     "the real financial exposure — 32 days with four boys and no domestic coverage. Know "
     "before you need it at 11pm.",
     "Dan", "2026-09-09", NORMAL, ""),

    # ------------------------------------------------------------------
    ("tech-esim", "Tech & connectivity",
     "eSIMs for both countries, bought before you fly",
     "Six phones, two countries, 70 days. Buy and install before departure — activating an "
     "eSIM requires internet, which is the thing you don't have when you land. At least one "
     "plan needs enough data to hotspot a full workday.",
     "Dan", "2026-09-08", HIGH, ""),

    ("tech-wifi-hosts", "Tech & connectivity",
     "Message the Florence, Rome and Lido hosts for a real speed number",
     "These are your three work bases — Florence Sep 21-25, Rome Sep 28-Oct 2, Lido Oct 5-9, "
     "on calls 4-11pm. Ask for an actual speed test screenshot and whether there's a desk. "
     "If any of the three is weak that's a coworking/tethering problem to solve NOW, not "
     "from a Florence kitchen on a Monday afternoon.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("tech-vpn", "Tech & connectivity",
     "Test the work VPN and SSO from a non-US IP before you leave",
     "Corporate SSO and conditional access routinely block foreign IPs, and IT cannot fix it "
     "for you at 4pm Italian time. Test it while you're still somewhere with a fallback.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("tech-adapters", "Tech & connectivity",
     "Two universal adapters with Italian Type L support, plus a power strip",
     "Italy uses Type L sockets that a standard US-to-Schuko adapter will not seat in. And "
     "the real trick: one adapter feeding a power strip charges six devices from the single "
     "outlet these apartments actually have. Bring a multi-port USB-C charger, not six wall "
     "bricks.",
     "Dan", "2026-09-08", HIGH, ""),

    ("tech-powerbank", "Tech & connectivity",
     "Power banks — cabin only, and charged",
     "Lithium banks cannot go in the hold, which is moot for you, but they will be pulled at "
     "security if they're loose in a pack. Keep them accessible.",
     "Dan", "2026-09-08", NORMAL, ""),

    ("tech-downloads", "Tech & connectivity",
     "Download offline entertainment before Sep 9",
     "BWI-KEF is 5h50, KEF-MXP is 6h35, and you do it twice. Offline video, music, audiobooks "
     "and games on every kid's device, plus headphones and a splitter. Do it on home wifi.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("tech-airtags", "Tech & connectivity",
     "An AirTag in each backpack",
     "Six bags, eight bases, four flights and a rental car. Cheap insurance, and it also "
     "finds the bag a 9-year-old left on a train.",
     "Dan", "2026-09-08", NORMAL, ""),

    # ------------------------------------------------------------------
    ("pack-system", "Packing — each person",
     "Pack 5 days of clothes and run a laundry cycle — not 70 days",
     "This is the whole system. One backpack cannot hold two months; it holds five days plus "
     "a laundry habit. Everything below assumes you wash every 4-5 days.",
     "Everyone", "2026-09-08", HIGH, ""),

    ("pack-clothes", "Packing — each person",
     "The clothing list, per person",
     "4-5 tops. 2-3 bottoms. 5 sets of underwear and socks. Sleepwear. Swimsuit (the coast "
     "is still ~22C and there are four nights of it). One packing cube and a laundry bag.",
     "Everyone", "2026-09-08", NORMAL, ""),

    ("pack-cold-layer", "Packing — each person",
     "The Dolomites layer — carried through a Roman heatwave",
     "This is the packing decision people get wrong. Seceda is 2,500 m on Oct 12 and can be "
     "below freezing with wind and possible snow. That means a fleece or midlayer, a "
     "compressible puffy, a packable waterproof shell, a thin base layer, a beanie and "
     "gloves — per person — carried from Sep 9 through 30C in Rome. You cannot buy this in "
     "Italy on the fly for six people at a sane price. It also covers late-October Virginia "
     "and November North Carolina.",
     "Everyone", "2026-09-08", CRITICAL, ""),

    ("pack-shoes", "Packing — each person",
     "One broken-in pair of trail runners, worn on travel days",
     "They have to cover kayaking days, bouldering at Rumbling Bald, the Ortisei bike trail, "
     "Dolomites trails and a month of city pavement. Worn on the plane, because they're the "
     "bulkiest thing you own. Optional ultralight sandals — not a second bulky shoe.",
     "Everyone", "2026-09-08", HIGH, ""),

    ("pack-vatican", "Packing — each person",
     "One pair of long trousers each for the Vatican",
     "Sep 27 is the free final Sunday at the Vatican Museums. Shoulders and knees must be "
     "covered — all six, no exceptions at the door, in September heat. Boys in shorts get "
     "turned away after queueing from 08:00. Long trousers also cover St Peter's, the "
     "Duomo and every other church on the itinerary.",
     "Kei", "2026-09-08", HIGH, ""),

    ("pack-toiletries", "Packing — each person",
     "Minimal toiletries — 100 ml rule, and buy the bulk stuff on arrival",
     "You have no checked bag, so every liquid is 100 ml or less in one clear bag, per "
     "person. Do not carry 70 days of shampoo, sunscreen or toothpaste from San Jose — buy "
     "them at a Milan supermarket on Sep 12 for a fraction of the weight and the money.",
     "Everyone", "2026-09-08", NORMAL, ""),

    ("pack-noknife", "Packing — each person",
     "Cabin-only means no knives, no scissors, no multitool",
     "Easy to forget when a hiking pack is your normal kit. Anything with a blade gets "
     "confiscated at SJO and you have no hold bag to put it in.",
     "Everyone", "2026-09-08", NORMAL, ""),

    # ------------------------------------------------------------------
    ("shared-daypack", "Packing — shared",
     "Use the personal-item allowance as each person's daypack",
     "Both tickets allow a personal item on top of the 10 kg pack, so this is free capacity "
     "you already have — six small bags, not two shared ones. Pack an ultralight daypack or "
     "tote as each person's personal item: it carries the in-flight kit on travel days, then "
     "becomes the bag for a Cinque Terre day or a Bologna day trip once the big pack is "
     "living at the apartment.",
     "Dan", "2026-09-08", HIGH, ""),

    ("shared-laundry", "Packing — shared",
     "Laundry detergent sheets and a travel clothesline",
     "The laundry cycle is now load-bearing infrastructure for this trip. Sheets weigh "
     "nothing and clear security; liquid detergent does not. Also confirm which of the "
     "eight bases actually has a washing machine while you're messaging hosts anyway.",
     "Kei", "2026-09-08", HIGH, ""),

    ("shared-drybag", "Packing — shared",
     "Pack liners or dry bags",
     "One for the kayak day out of Monterosso, and one as a rain liner. Italian October and "
     "Appalachian November will both find you.",
     "Dan", "2026-09-08", NORMAL, ""),

    ("shared-gifts", "Packing — shared",
     "Two birthdays and Halloween, in a carry-on",
     "Rhys turns 18 on Sep 18 (day 7 of the trip) and Grey turns 12 on Oct 12 in the "
     "Dolomites. Decide now what's small enough to pack versus bought in Italy. Then "
     "Halloween on Sat Oct 31 in North Carolina — four costumes, arriving with nothing, so "
     "budget a Forest City or Rutherfordton store run on Oct 29-30.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("shared-kidcards", "Packing — shared",
     "A contact card in every kid's pocket, and a photo of everyone each morning",
     "Card: both parents' names, the eSIM numbers, the current apartment address. Take a "
     "fresh photo of each kid every morning so you have exactly what they're wearing if you "
     "get separated. Agree buddy pairs and a meeting point every single time you enter a "
     "station — Termini and Firenze SMN are where families come apart.",
     "Dan", "2026-09-09", HIGH, ""),

    # ------------------------------------------------------------------
    ("pets-vet-auth", "The animals",
     "Signed vet authorization letter for the sitters — with a spending cap",
     "The pet version of the IDP problem. Without written authority a vet can refuse "
     "treatment for an animal presented by a non-owner, or the sitter personally eats a "
     "large bill. Put in writing: sitter names, all four animals, that they may authorize "
     "treatment, and a limit above which you must be contacted. Leave a card on file at the "
     "clinic. Do this at the vet, not by text.",
     "Kei", "2026-09-08", CRITICAL, ""),

    ("pets-emergency-vet", "The animals",
     "Nearest 24-hour emergency vet, printed and on the fridge",
     "Name, address, phone, and how to get there at 2am. Your regular vet's daytime number "
     "is not the same thing. The sitter will not be able to research this while carrying a "
     "bleeding dog.",
     "Kei", "2026-09-08", CRITICAL, ""),

    ("pets-food-supply", "The animals",
     "70 days of food for two dogs and two cats — buy it or arrange delivery",
     "Do the arithmetic and buy it, or set up a standing delivery and tell the sitter it's "
     "coming. Running out in week six means a sitter switching brands, which means four "
     "animals with GI upset in a house that is already a construction site.",
     "Dan", "2026-09-08", HIGH, ""),

    ("pets-meds-doses", "The animals",
     "Pre-dose flea, tick and heartworm treatments and label them by date",
     "Doses fall due inside a 70-day window and the sitter will not guess right. Lay them "
     "out in a labelled box: animal name, product, date due. Same for any daily medication.",
     "Kei", "2026-09-08", HIGH, ""),

    ("pets-vaccines", "The animals",
     "Check no vaccination lapses during the window, and leave the records out",
     "Rabies and core vaccines that expire while you're away can block emergency boarding or "
     "a vet visit. If anything falls due between Sep 9 and Nov 17, do it now.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("pets-id-tags", "The animals",
     "Tags and microchip details that work while you're unreachable",
     "Your Costa Rican number may be off for two months. Put a temporary tag on each animal "
     "with the SITTER's number, and update the microchip registry contact to include them. "
     "A found dog with a dead phone number is a lost dog.",
     "Dan", "2026-09-08", HIGH, ""),

    ("pets-instructions", "The animals",
     "Written care sheet per animal — not a verbal handover",
     "One page each: food type and amount, feeding times, medication, which animals cannot be "
     "left alone together, who bolts through an open gate, recall words, where the leads and "
     "harnesses live, walk routine, litter box locations and where litter gets dumped. "
     "Verbal instructions given on the day you leave will not survive week three.",
     "Kei", "2026-09-08", HIGH, ""),

    ("pets-construction-safety", "The animals",
     "Decide how the animals and the construction are kept apart",
     "This is the highest injury risk in the whole plan. Nails, screws, offcuts, solvents, "
     "wet concrete, open trenches, unsecured tools, gates propped open by workers carrying "
     "materials. Agree in writing: which areas are sealed off, that the crew closes gates, "
     "and where the animals go during working hours.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("pets-safe-room", "The animals",
     "A quiet safe room for the cats during working hours",
     "Two months of demolition noise and strangers. Cats bolt or stop eating. Pick one room "
     "the crew never enters, with litter, water and hiding places, and tell the sitter to "
     "use it whenever work is happening.",
     "Kei", "2026-09-08", HIGH, ""),

    ("pets-photos", "The animals",
     "Current photos of all four animals in the sitter's packet",
     "For lost posters and for a vet or neighbour to identify them. Take them this week.",
     "Kei", "2026-09-08", NORMAL, ""),

    ("pets-worst-case", "The animals",
     "Agree the hard decision in advance",
     "Four animals over 70 days is long enough that a serious illness or an accident is a "
     "real possibility. Tell the sitter and the vet, in writing, who decides if you cannot "
     "be reached, what your ceiling is, and your wishes on euthanasia. Unpleasant to write "
     "and much worse to improvise from Venice at 3am.",
     "Dan", "2026-09-08", HIGH, ""),

    ("pets-insurance", "The animals",
     "Pet insurance details in the sitter packet, if you have it",
     "Policy number, what's covered, how a claim gets filed by someone who isn't you.",
     "Kei", "2026-09-09", NORMAL, ""),

    # ------------------------------------------------------------------
    ("sit-agreement", "Housesitters",
     "A written agreement with exact dates and the handover plan",
     "Sep 9 through Nov 17 — confirm they understand it is 70 days including the return day, "
     "and that you land back in San Jose on the morning of Nov 17. Cover payment, what's "
     "included, guests, and what happens if they need to leave early.",
     "Dan", "2026-09-07", HIGH, ""),

    ("sit-backup", "Housesitters",
     "Name a backup sitter and introduce them now",
     "Ten weeks is long enough for a family emergency on their side. Having a second name "
     "already briefed, with a key, turns a crisis into a phone call.",
     "Dan", "2026-09-08", HIGH, ""),

    ("sit-manual", "Housesitters",
     "Write the house manual — with photos, not just text",
     "Wifi password. Water shutoff valve. Breaker box. Gas valve. Water pump and tank. "
     "Inverter or generator if you have one. Photograph each one and label it, because "
     "'the valve behind the thing' is useless at 11pm in the rain.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("sit-rainy-season", "Housesitters",
     "Brief them on rainy season specifically",
     "September to November is the wettest stretch of the Costa Rican year, and you are gone "
     "for all of it. Power cuts, water outages, road washouts, landslides, blocked drains. "
     "Tell them what normally floods, where the torch and candles are, how long outages "
     "usually last, and when to actually worry.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("sit-contacts", "Housesitters",
     "The call-list, printed and stuck to the fridge",
     "Plumber, electrician, the contractor, the vet, the emergency vet, a trusted neighbour, "
     "the ISP with the account number, and the landlord if relevant. Names and numbers, on "
     "paper, not in a phone that might be dead.",
     "Dan", "2026-09-08", HIGH, ""),

    ("sit-reach-window", "Housesitters",
     "Tell them when you are actually reachable",
     "Italy is 8 hours ahead of Costa Rica and you're on work calls 4-11pm Italian time. "
     "Give them a clear window, a WhatsApp thread with both you and Kei in it, and an "
     "explicit rule for what counts as 'wake them up anyway'.",
     "Dan", "2026-09-08", HIGH, ""),

    ("sit-trash-mail", "Housesitters",
     "The boring recurring stuff",
     "Trash and recycling days. Mail and packages — where they go, what to do with anything "
     "official-looking. Plant watering. Pool or tank maintenance. Which of these actually "
     "matter if skipped, so they can triage.",
     "Kei", "2026-09-09", NORMAL, ""),

    ("sit-car", "Housesitters",
     "If a vehicle stays behind, settle insurance and the battery",
     "Confirm your policy covers a non-household driver before you hand over keys. If the car "
     "just sits for 70 days the battery will be flat by November — ask someone to run it "
     "weekly, or disconnect it deliberately.",
     "Dan", "2026-09-08", HIGH, ""),

    ("sit-boundaries", "Housesitters",
     "Say plainly what's off-limits and what they may use",
     "Rooms, the pantry, the good knives, your office and work equipment, guests staying "
     "over. Awkward for five minutes now, resentful for ten weeks otherwise.",
     "Kei", "2026-09-09", NORMAL, ""),

    # ------------------------------------------------------------------
    ("con-decision-maker", "Construction",
     "Put in writing that the housesitter is NOT the decision-maker",
     "Tell the contractor and the sitter, in the same message: all decisions, change orders "
     "and extra spend come to Dan, with Kei as backup. Otherwise a well-meaning sitter says "
     "'sure, go ahead' in week four and you find out in November.",
     "Dan", "2026-09-07", CRITICAL, ""),

    ("con-no-change-orders", "Construction",
     "No change orders approved without you — in writing to the contractor",
     "Ten weeks of unsupervised work is where scope and budget quietly move. Require written "
     "approval from you for anything outside the agreed scope, and say what the current "
     "agreed scope is so there's no argument later.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("con-hours-access", "Construction",
     "Agree working hours and access, and tell the sitter who's coming",
     "The sitter must know: which days and hours the crew works, roughly how many people, "
     "their names, and that they have a key or code. A stranger letting himself into the "
     "house at 6:30am is otherwise a genuine emergency from the sitter's point of view. "
     "Agreed hours also protect the dogs from ten weeks of daily panic.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("con-zones", "Construction",
     "Mark the work zone, the dust barrier and what's off-limits",
     "Which rooms are live, where the barrier is, what the sitter must not enter, and where "
     "the animals cannot go. Also confirm the crew re-secures the site at the end of each "
     "day rather than leaving it open overnight.",
     "Dan", "2026-09-08", HIGH, ""),

    ("con-utilities", "Construction",
     "A rule for water and power shutoffs",
     "Crews cut water and power without much notice. Require the contractor to text the "
     "sitter before any shutoff, and tell the sitter this is normal and not a disaster — "
     "otherwise you get a panicked call in the middle of a Florence workday.",
     "Dan", "2026-09-08", NORMAL, ""),

    ("con-photos", "Construction",
     "Weekly photo update, agreed as a condition",
     "Ask the contractor for a set of photos every Friday. Ten weeks of invisible progress "
     "means the first time you see the work is the day you get home and it's too late to "
     "object. Put it in the agreement, not as a favour.",
     "Dan", "2026-09-08", HIGH, ""),

    ("con-deliveries", "Construction",
     "Who receives materials, and where they go",
     "Deliveries will land while you're away. Say who signs, where they're stored, what's "
     "weather-sensitive in rainy season, and that nothing gets stacked where the dogs are.",
     "Dan", "2026-09-09", NORMAL, ""),

    ("con-insurance", "Construction",
     "Tell your insurer: non-owner occupants plus active construction",
     "Many home policies have occupancy clauses and construction exclusions. A house occupied "
     "by housesitters with a building site inside it is exactly the fact pattern insurers "
     "use to deny. One phone call now; confirm the answer in writing. Also confirm the "
     "contractor's own liability cover is current.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("con-security", "Construction",
     "Security, given open doors and strangers with keys",
     "Construction means doors and windows open, tools around, and more people who know the "
     "house is not owner-occupied. Check the cameras work and that you can view them from "
     "Italy on a plan that won't lapse. Confirm whether the alarm can even be armed with the "
     "work in progress, and lock up anything valuable before you go.",
     "Dan", "2026-09-08", HIGH, ""),

    # ------------------------------------------------------------------
    ("house-autopay", "The house",
     "Every standing bill on autopay, on a card that doesn't expire before Nov 17",
     "Electricity, water, internet, insurance, phone. Losing internet in week five because a "
     "card expired takes out the sitter, the cameras and your contact with the house at "
     "once.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("house-fridge", "The house",
     "Clear perishables and defrost anything that will rot",
     "Standard, and standard to forget when the last 48 hours are chaos.",
     "Kei", "2026-09-09", NORMAL, ""),

    ("house-surge", "The house",
     "Unplug or surge-protect electronics before you go",
     "Rainy season lightning plus construction electrical work. Anything you care about comes "
     "off the wall or goes behind a surge protector.",
     "Dan", "2026-09-09", HIGH, ""),

    ("house-drainage", "The house",
     "Clear gutters and drains before the wettest ten weeks of the year",
     "Do it now while you can see the problem, not in November when you can see the damage.",
     "Dan", "2026-09-08", HIGH, ""),

    ("house-gas-water", "The house",
     "Top up propane and check the water tank, pump and filters",
     "A gas bottle that runs out in week three is a sitter problem you can prevent in ten "
     "minutes today.",
     "Dan", "2026-09-08", NORMAL, ""),

    ("house-pest", "The house",
     "Pest treatment before you leave",
     "Ten months of nothing plus rainy season plus an open construction site. Treat now.",
     "Dan", "2026-09-09", NORMAL, ""),

    ("house-valuables", "The house",
     "Secure documents, valuables and spare keys",
     "Passport copies, deeds, anything irreplaceable — locked away or taken. Account for every "
     "spare key: who has one, and does the crew need to hand any back.",
     "Dan", "2026-09-08", NORMAL, ""),

    # ------------------------------------------------------------------
    ("work-coverage", "Work",
     "Tell your team the shape of the next ten weeks",
     "Italy: calls land 4-11pm local, so your evenings are gone and your mornings are free. "
     "US East Coast from Oct 15: the same Pacific hours become a normal 10am-5pm day. Two "
     "PTO blocks — the Turin/coast opener and the Dolomites finale. Say who covers what "
     "during both, in writing, before Sep 9.",
     "Dan", "2026-09-08", HIGH, ""),

    ("work-callspace", "Work",
     "Work out where you actually take a call in a two-bedroom flat with six people",
     "Florence, Rome and the Lido are the work bases. 4-11pm is dinner and bedtime for four "
     "boys in the same apartment. Agree the rule with Kei now — which room, what the kids do "
     "during it — rather than negotiating it live on the first Monday.",
     "Dan & Kei", "2026-09-09", HIGH, ""),

    ("work-headset", "Work",
     "A real headset, and a wired backup",
     "Seven hours a day of calls on laptop speakers in a tiled Italian apartment is misery "
     "for everyone on the call. Pack a proper headset and a cheap wired one for when the "
     "battery dies.",
     "Dan", "2026-09-08", NORMAL, ""),

    # ------------------------------------------------------------------
    ("dep-checkin-avianca", "Departure day",
     "Check in for Avianca SJO->IAD (opens Sep 8 evening)",
     "Departs 19:45 Wed Sep 9, ref AABDA8, one stop, arrives IAD 04:20+1. Check seats — six "
     "people scattered across a cabin with a 9-year-old is a fixable problem 24 hours out "
     "and an unfixable one at the gate.",
     "Dan", "2026-09-08", HIGH, ""),

    ("dep-iad-bwi", "Departure day",
     "Book the IAD -> Amy's -> BWI ground transport for Sep 10",
     "You land IAD 04:20, have about 19 hours, and must be at BWI for FI640 at 23:20. Six "
     "people plus six packs does not fit one UberXL (five passengers max) — that's two "
     "vehicles or one pre-booked van, at 4:20am. Arrange it before you fly, and fit the AAA "
     "run for the IDPs into the same day.",
     "Dan", "2026-09-08", CRITICAL, ""),

    ("dep-bwi-car", "Departure day",
     "Reserve the BWI rental car for the Oct 15 landing",
     "You arrive BWI at 22:15 on Thu Oct 15 and drive ~90 minutes to King George. You need a "
     "minivan or large SUV for six people and six packs, a counter that is genuinely staffed "
     "past 22:15 (several BWI desks shut around midnight), and a decision on the one-way "
     "drop fee if you're returning it in North Carolina on Oct 29-30. Nothing is booked and "
     "it isn't in the budget.",
     "Dan", "2026-09-20", CRITICAL, ""),

    ("dep-nov16", "Departure day",
     "The homebound flight is a Monday night, not a Tuesday",
     "Avianca IAD -> SJO departs 01:30 on Tue Nov 17, which means going to the airport on the "
     "evening of Mon Nov 16. Book the last night, or the last drive, against Nov 16. This is "
     "the easiest date on the whole trip to misread by 24 hours.",
     "Dan", "2026-11-10", HIGH, ""),

    ("dep-goodbye", "Departure day",
     "Final walkthrough with the sitters on Sep 9",
     "Walk the house together: valves, breakers, animals, the work zone, the call list. Hand "
     "over keys and codes. Then leave — the last hour is not the time to remember the "
     "microchip registry.",
     "Dan & Kei", "2026-09-09", HIGH, ""),
]


def seed_checklist() -> None:
    """Insert only missing rows; never overwrite or un-check existing ones."""
    with get_session() as session:
        existing = set(
            session.scalars(
                select(ChecklistItem.source_key).where(ChecklistItem.source_key != "")
            ).all()
        )
        for ordinal, row in enumerate(CHECKLIST):
            source_key, category, title, detail, owner, due_date, priority, url = row
            if source_key in existing:
                continue
            session.add(ChecklistItem(
                source_key=source_key,
                category=category,
                title=title,
                detail=detail,
                owner=owner,
                due_date=due_date,
                priority=priority,
                url=url,
                ordinal=ordinal,
            ))
        session.commit()
