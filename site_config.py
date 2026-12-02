"""Site settings and content for avalonfishingcharters.com.

To make a new feeder site: copy this repo, then edit ONLY this file (plus
index.html and img/), and run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page), never name a captain.
"""
DOMAIN = "avalonfishingcharters.com"
SITE = "https://" + DOMAIN
SITE_NAME = "Avalon Fishing Charters"
LOGO_HTML = 'AVALON <span>FISHING</span> CHARTERS'
NAV = [("/#trips", "Trips"), ("/#offshore", "Offshore"), ("/#fleet", "The fleet"), ("/#dock", "The dock"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20a%20fishing%20trip%20from%20Avalon.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "More ways to fish from Avalon"
LOCATION_SUFFIX = "from Avalon, NJ"   # used in trip schema names
DEFAULT_BOOK = "inshore"              # trip type for the mobile-bar Book button
BOATS_LINE = ("Every trip is a private charter for your group of up to 6, on OVER UNDER (54' Bertram) or "
              "LOW PROFILE (55' Custom Carolina). All captains are USCG-licensed and the charters are commercially insured.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500"}

# Shared business details (same on every Over Under site)
RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
# Matches the "Avalon Fishing Charters" Google Business Profile (Unit #4).
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Unit 4, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 2, 2026"

# Trip pages. "book" = offshore | inshore | bahamas, or None (no online calendar
# for this trip yet: buttons text us instead); "short" = footer link text.
TRIPS = [
    {
        "slug": "half-day-inshore-fishing",
        "short": "Half-day inshore", "book": "inshore",
        "hrs": "5",
        "name": "Half-Day Inshore Trip",
        "title": "Half-Day Inshore Fishing Charter in Avalon, NJ | Avalon Fishing Charters",
        "desc": "Private 5-hour inshore fishing charter from Avalon, NJ for up to 6. Morning or afternoon trips for bluefish, fluke, sea bass and sharks, minutes from the dock. Kids welcome.",
        "h1": "Half-day <em>inshore</em> trip",
        "lede": "Five hours of fishing a few miles off Seven Mile Island. Pick a morning or afternoon trip, bring the family and be back in time for the beach.",
        "img": "low-profile-dock", "alt": "LOW PROFILE docked at Avalon Marine Center",
        "facts": [("Trip length", "5 hours"), ("Departs", "7 AM or 12:30 PM"), ("Fishes", "Inshore, 3 to 10 miles"),
                  ("Target", "Bluefish, fluke, sea bass"), ("Group", "Private, up to 6"), ("Good for", "Families &amp; first-timers")],
        "intro": [
            "The half-day trip is the easiest way to get your group on the water in Avalon. It's a short run from Avalon Marine Center out to the ocean, then we fish the reefs, wrecks and beaches close to shore, usually within 10 miles.",
            "What we target depends on the time of year: fluke and sea bass on the bottom, bluefish on the troll or on jigs, and sharks when they're around. The crew rigs everything and shows newer anglers what to do, so nobody needs experience.",
        ],
        "timeline": [("7:00 AM or 12:30 PM", "Meet the crew at Avalon Marine Center. Be there 15 minutes early."),
                     ("First 20 to 30 minutes", "Cruise out through the inlet to the first spot."),
                     ("Next 4 hours", "Fish the reefs, wrecks and lumps, moving until we find a good bite."),
                     ("Last half hour", "Run back while the crew cleans your fish."),
                     ("12:00 or 5:30 PM", "Back at the dock with fillets to take home.")],
        "species": ["Bluefish", "Fluke (summer flounder)", "Black sea bass", "Sharks", "Striped bass (fall)"],
        "fit": [
            "Families and kids. There's no age limit; it's up to the parents.",
            "First-timers, or anyone who'd rather not spend a long day offshore.",
            "Vacationers in Avalon and Stone Harbor who want a morning on the water and the afternoon on the beach.",
        ],
        "season": "Half-day trips run from June through the fall, and striped bass trips run until December 24. NJ summer bookings open June 1.",
        "faq": [
            ("How long is the half-day trip?", "Five hours: 7 AM to 12 PM, or 12:30 to 5:30 PM."),
            ("How far out do we go?", "Usually 3 to 10 miles, so there's very little running time and lots of fishing time."),
            ("Can kids come?", "Yes. There's no age limit, and the half-day trip is the best fit for younger kids. The crew helps everyone reel in fish."),
        ],
    },
    {
        "slug": "full-day-fishing-trip",
        "short": "Full-day inshore", "book": None,
        "hrs": "8",
        "name": "Full-Day Ocean Inshore Trip",
        "title": "Full-Day Fishing Charter from Avalon, NJ | Avalon Fishing Charters",
        "desc": "Private 8-hour fishing charter from Avalon, NJ for up to 6. More time and more range for sea bass, fluke, bluefish, sharks and seasonal tog on the wrecks and reefs.",
        "h1": "Full-day <em>ocean</em> inshore",
        "lede": "Eight hours gives us the time to run farther, fish more spots and work the wrecks and reefs that the half-day boats don't get to.",
        "img": "over-under", "alt": "OVER UNDER, a 54 foot Bertram, at the dock",
        "facts": [("Trip length", "8 hours"), ("Departs", "Morning, Avalon"), ("Fishes", "Nearshore wrecks &amp; reefs"),
                  ("Target", "Sea bass, fluke, sharks"), ("Group", "Private, up to 6"), ("Book by", "Text or call")],
        "intro": [
            "The full-day trip is for groups who want a real day of fishing without going all the way to the tuna grounds. With more hours to work with, we can run past the close-in spots to wrecks, reefs and lumps that hold bigger fish.",
            "Most days are a mix of bottom fishing for sea bass and fluke and trolling or chunking for bluefish and sharks. In the spring and fall, tautog (blackfish) are on the wrecks too.",
        ],
        "timeline": [("Early morning", "Meet the crew at Avalon Marine Center; your captain confirms the time the day before."),
                     ("First hour", "Run out the inlet to the first wreck or reef."),
                     ("Through the day", "Bottom fish, troll or chunk, moving with the bite and the season."),
                     ("Afternoon", "Head back while the crew cleans and bags your catch."),
                     ("8 hours later", "Back at the dock in Avalon.")],
        "species": ["Black sea bass", "Fluke (summer flounder)", "Bluefish", "Sharks", "Tautog (spring &amp; fall)"],
        "fit": [
            "Groups who found the half day too short and want more time with lines in the water.",
            "Anglers who want bigger bottom fish from the wrecks and reefs.",
            "A step up before trying an offshore tuna trip.",
        ],
        "season": "Full-day trips run from June into the fall. Text us your dates and we'll match you to the right boat.",
        "faq": [
            ("How do I book a full-day trip?", "Text 609-780-9890 or call 866-682-8862 with your dates and group size, and we'll confirm a boat and time."),
            ("What's the difference between the half day and full day?", "The full day gives us 3 more hours, so we can run farther to wrecks and reefs with bigger fish and try more than one kind of fishing."),
            ("Do we keep the fish?", "Yes, within state and federal limits. The crew cleans your catch at the end of the trip."),
        ],
    },
    {
        "slug": "shark-fishing-trip",
        "short": "Shark trip", "book": "offshore",
        "hrs": "10",
        "name": "Shark Fishing Trip",
        "title": "Shark Fishing Charter from Avalon, NJ | Avalon Fishing Charters",
        "desc": "Private 10-hour shark fishing charter from Avalon, NJ for up to 6. Chunk offshore lumps for mako, thresher and blue sharks aboard a 54' or 55' sportfish.",
        "h1": "<em>Shark</em> fishing trip",
        "lede": "Ten hours, a slick of chum and the chance at a mako that jumps higher than the boat. This is the trip for groups who want a fight they'll talk about for years.",
        "img": "mako", "alt": "Angler on deck with a mako shark",
        "facts": [("Trip length", "10 hours"), ("Departs", "Early morning, Avalon"), ("Fishes", "Offshore lumps"),
                  ("Target", "Mako, thresher, blue shark"), ("Group", "Private, up to 6"), ("Book", "Online or text")],
        "intro": [
            "Shark trips run offshore to the lumps and temperature breaks where sharks hunt bluefish and other bait. We set up a drift, put out a chum slick and fish baits at different depths, then wait for a reel to start screaming.",
            "Makos are the prize: fast, acrobatic and known for jumping. Threshers and blue sharks are common too, and there's always a chance of a tuna or mahi swimming into the slick.",
        ],
        "timeline": [("Early morning", "Meet at Avalon Marine Center and head out the inlet."),
                     ("Morning", "Run offshore to the lumps and set up the drift and chum slick."),
                     ("Through the day", "Fish baits at several depths. When a shark hits, the angler takes the rod and the crew coaches the fight."),
                     ("Afternoon", "Lines up and run home."),
                     ("10 hours later", "Back at the dock with photos and stories.")],
        "species": ["Mako shark", "Thresher shark", "Blue shark", "Bluefish", "Tuna and mahi (bonus)"],
        "fit": [
            "Groups who want big, hard-fighting fish and lots of action.",
            "Anglers who want to tick off a mako or thresher.",
            "Anyone who wants an offshore adventure without a full canyon run.",
        ],
        "season": "Shark fishing out of Avalon is usually best in early summer, from June into July, with sharks around through the warm months.",
        "faq": [
            ("Do we keep the sharks?", "Most sharks are released after photos. The crew follows the current federal rules on which species and sizes, if any, can be kept."),
            ("How far offshore do shark trips go?", "It depends on the water and where the bait is, but usually to the offshore lumps and temperature breaks, farther than an inshore trip and closer than the tuna canyons."),
            ("How do I book a shark trip?", "Pick a date on our offshore booking calendar and pay the deposit online, then text 609-780-9890 to let us know it's a shark trip. You can also call 866-682-8862."),
        ],
    },
    {
        "slug": "striped-bass-fishing",
        "short": "Striped bass", "book": "inshore",
        "eyebrow": "The season ends December 24",
        "hrs": "5",
        "name": "Striped Bass Trip",
        "title": "Striped Bass Fishing Charter in Avalon, NJ | Avalon Fishing Charters",
        "desc": "Private 5-hour striped bass charter from Avalon, NJ for up to 6, fall through December 24. Chase migrating stripers along the South Jersey beaches and inlets.",
        "h1": "Striped <em>bass</em> trip",
        "lede": "Every fall the big stripers migrate south along the Jersey Shore, right past Avalon. These 5-hour trips put you on them, through Christmas Eve.",
        "img": "striper-kid", "alt": "A young angler holding a striped bass",
        "facts": [("Trip length", "5 hours"), ("Departs", "7 AM or 12:30 PM"), ("Fishes", "Beaches &amp; inlets"),
                  ("Target", "Striped bass"), ("Group", "Private, up to 6"), ("Season", "Fall to Dec 24")],
        "intro": [
            "When the water cools in the fall, striped bass follow the bait down the coast and feed hard along the beaches and inlets of Cape May County. It's some of the best inshore fishing of the year, and it happens after the summer crowds have gone home.",
            "Depending on the day we troll, cast or live-line bait to feeding fish, often watching birds dive on the bait balls. Striped bass can't be fished more than 3 miles offshore, so we stay close to the coast, and every fish we keep is within New Jersey's current size and bag limits.",
        ],
        "timeline": [("7:00 AM or 12:30 PM", "Meet the crew at Avalon Marine Center. Dress warm."),
                     ("First few minutes", "Run out the inlet and start looking for birds and bait."),
                     ("Next 4 hours", "Troll, cast or live-line to feeding stripers along the beaches."),
                     ("Last half hour", "Head back while the crew cleans any keepers."),
                     ("12:00 or 5:30 PM", "Back at the dock.")],
        "species": ["Striped bass", "Bluefish", "False albacore (early fall)"],
        "fit": [
            "Anglers who want to catch a trophy striper close to home.",
            "Fall visitors and locals looking for a trip after the summer season.",
            "A great gift: the season runs right up to the holidays.",
        ],
        "season": "Striped bass trips run in the fall through December 24. No trips run from December 25 to February 28.",
        "faq": [
            ("When is striped bass season in Avalon?", "Our striped bass trips run through the fall until December 24. The exact timing of the run changes a little every year with the water temperature."),
            ("What should I wear in the fall?", "Layers, a warm hat and gloves, and a waterproof jacket. It's colder on the water than on land, especially in December."),
            ("Can we keep a striped bass?", "Yes, within New Jersey's current size and bag limits. The crew knows the rules and will measure every fish."),
        ],
    },
]
