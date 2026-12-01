# Week 2 (Dec 7-13) content for @hobbyiq.app -- "Comps are history"
# Each reel = list of beats. Each beat: dict(kicker, tag, h1, say, steps, body, sub)

GIVEAWAY = (
    "🏆 First 100 users: one wins a free year. Sign up at the link in bio. Your first week is free.\n\n"
    "No purchase necessary: reposting our giveaway post also enters you. 18+, US only. "
    "Rules at hobby-iq.com/giveaway. Not sponsored by or associated with Instagram."
)

REELS = [
  dict(slug="r01-comps-are-history", date="2026-12-07T10:00:00", pillar="Education War",
    beats=[
      dict(kicker="Comps are history", tag="Education", h1="Last sold is a<br>rear-view mirror."),
      dict(kicker="Comps are history", tag="Education", h1="One sale.<br>Wrong parallel.<br>Old grade.", body="That's not a price. That's a guess."),
      dict(kicker="Comps are history", tag="HobbyIQ does", h1="Price the<br>whole picture.",
           steps=["Pins the exact card: set, parallel, grade", "Reads every sale in your Card Ladder",
                  "Checks the sister parallels that sell every week", "Tells you when the comp is thin"]),
      dict(kicker="Comps are history", tag="Show your cards", h1="Real sales stay<br>apart from the<br>estimate.", body="You always see what it's built on."),
      dict(cta=True),
    ],
    alt="HobbyIQ: Comps are history. Last sold is a rear-view mirror.",
    caption="Last sold is a rear-view mirror. 🪞\n\nOne sale of the wrong parallel in the wrong grade isn't a price. HobbyIQ pins the exact card, reads every sale in YOUR Card Ladder, checks the sister parallels that sell every week, and tells you straight when the comp is thin. Real sales stay apart from the estimate.\n\nComps are history. Your AI command center for the hobby.",
    tags="#sportscards #comps #cardladder #thehobby #baseballcards #hobbyiq"),

  dict(slug="r02-no-comps-numbered", date="2026-12-08T10:00:00", pillar="Market Pulse",
    beats=[
      dict(kicker="Market pulse", tag="Low numbered", h1="Your /5 hasn't<br>sold in months."),
      dict(kicker="Market pulse", tag="Low numbered", h1="So what's it<br>worth today?", body="No recent sale doesn't mean no answer."),
      dict(kicker="Market pulse", tag="HobbyIQ does", h1="Reads its<br>sister parallels.",
           steps=["Same card, same grade: the /25, /50, /99", "How far each has moved from its high",
                  "Where your /5 used to sell against them", "Today's range, labeled as an estimate"]),
      dict(kicker="Market pulse", tag="No crystal ball", h1="It never<br>predicts a price.", body="It shows you the math. The call is yours."),
      dict(cta=True),
    ],
    alt="HobbyIQ: pricing a low-numbered parallel from its sister parallels.",
    caption="Your /5 hasn't sold in months. So what's it worth today? 📉📈\n\nHobbyIQ reads every parallel of the same card in the same grade from YOUR Card Ladder, shows how far each has moved from its high, and works out where yours sits from what it used to sell for against them. It's labeled as an estimate and it never predicts a price.\n\nComps are history. Your AI command center for the hobby.",
    tags="#sportscards #bowman #parallels #cardladder #thehobby #hobbyiq"),

  dict(slug="r03-receipts", date="2026-12-09T10:00:00", pillar="Receipts",
    beats=[
      dict(kicker="Receipts", tag="Show your cards", h1="\"Trust me,<br>it's worth it.\"", body="Nobody should price your cards like that."),
      dict(kicker="Receipts", tag="Show your cards", h1="Every number<br>gets a receipt."),
      dict(kicker="Receipts", tag="What you see", h1="Behind<br>every price:",
           steps=["The last sale and when it happened", "The recent range, low to high",
                  "How many sales it's built on", "The live listings it's competing with"]),
      dict(kicker="Receipts", tag="Show your cards", h1="Send the buyer<br>the receipts.", body="Price it, then back it up."),
      dict(cta=True),
    ],
    alt="HobbyIQ: every price comes with its receipts.",
    caption="\"Trust me, it's worth it\" isn't a price. 🧾\n\nAsk HobbyIQ to comp a card and you get the receipts with it: the last sale and when, the recent range, how many sales it's built on, and the live eBay listings it's up against. Price it, then back it up.\n\nComps are history. Your AI command center for the hobby.",
    tags="#sportscards #showyourcards #comps #ebayseller #thehobby #hobbyiq"),

  dict(slug="r04-comp-mistakes", date="2026-12-10T10:00:00", pillar="Education War",
    beats=[
      dict(kicker="Education", tag="3 mistakes", h1="3 comp mistakes<br>costing you<br>money."),
      dict(kicker="Mistake 1", tag="Wrong parallel", h1="Comping the<br>wrong parallel.", body="A Refractor is not a Gold. Price them apart."),
      dict(kicker="Mistake 2", tag="Mixed grades", h1="Mixing grades<br>together.", body="PSA 9 sales don't belong in a PSA 10 comp."),
      dict(kicker="Mistake 3", tag="One outlier", h1="Trusting<br>one sale.", body="One shill bid or one bad night isn't the market."),
      dict(kicker="Education", tag="HobbyIQ does", h1="Catches<br>all three.",
           steps=["Locks the exact parallel and grade", "Counts the sales and flags outliers", "Says so when the comp is thin"]),
      dict(cta=True),
    ],
    alt="HobbyIQ: three comp mistakes that cost collectors money.",
    caption="3 comp mistakes costing you money. 💸\n\n1️⃣ Comping the wrong parallel. A Refractor isn't a Gold.\n2️⃣ Mixing grades. PSA 9 sales don't belong in a PSA 10 comp.\n3️⃣ Trusting one sale. One outlier isn't the market.\n\nHobbyIQ locks the exact parallel and grade, counts the sales, and tells you when a comp is thin. Save this for your next buy.\n\nComps are history. Your AI command center for the hobby.",
    tags="#sportscards #comps #psa #thehobby #cardcollector #hobbyiq"),

  dict(slug="r05-exact-card", date="2026-12-11T10:00:00", pillar="Behind the Engine",
    beats=[
      dict(kicker="Behind the engine", tag="Step zero", h1="Wrong card.<br>Wrong price."),
      dict(kicker="Behind the engine", tag="From your scan", h1="Pin the<br>exact card first.",
           steps=["Year, set and card number", "Parallel and serial number", "Auto or not, and the grade"]),
      dict(kicker="Behind the engine", tag="Then", h1="Only then<br>does it comp.", body="Every sale it reads is that card, in that grade."),
      dict(cta=True),
    ],
    alt="HobbyIQ: identifying the exact card before pricing it.",
    caption="Wrong card, wrong price. 🔍\n\nBefore HobbyIQ comps anything, it pins the exact card from your scan: year, set, number, parallel, serial, auto, grade. Only then does it read the sales, so every comp is that card in that grade.\n\nBehind the engine. Your AI command center for the hobby.",
    tags="#sportscards #thehobby #baseballcards #cardcollector #psa #hobbyiq"),

  dict(slug="r06-thin-comp", date="2026-12-12T10:00:00", pillar="Education War",
    beats=[
      dict(kicker="Straight answers", tag="Thin comps", h1="Two sales<br>in 90 days?"),
      dict(kicker="Straight answers", tag="Thin comps", h1="Most tools<br>still hand you<br>a number.", body="Like it's gospel."),
      dict(kicker="Straight answers", tag="HobbyIQ does", h1="Tells you<br>it's thin.",
           steps=["Says how many sales it's built on", "Widens to sister parallels and grades", "Labels the result an estimate"]),
      dict(cta=True),
    ],
    alt="HobbyIQ: says so when a comp is thin.",
    caption="Two sales in 90 days isn't a comp. It's a coin flip. 🪙\n\nWhen the sales are thin, HobbyIQ says so. It tells you how many sales a price is built on, widens to the sister parallels and grades that do sell, and labels the result as an estimate. No fake confidence.\n\nComps are history. Your AI command center for the hobby.",
    tags="#sportscards #comps #thehobby #cardinvesting #baseballcards #hobbyiq"),

  dict(slug="r07-sunday-movers", date="2026-12-13T10:00:00", pillar="Market Pulse",
    beats=[
      dict(kicker="Sunday pulse", tag="Your collection", h1="What moved<br>this week?"),
      dict(kicker="Sunday pulse", tag="Ask it", say="What moved in my cards this week?", h1="One question."),
      dict(kicker="Sunday pulse", tag="HobbyIQ does", h1="Your movers,<br>in one list.",
           steps=["Cards up, cards down", "The biggest swings first", "From real sold prices"]),
      dict(kicker="Sunday pulse", tag="Then", h1="Decide what<br>to sell Monday.", body="Holds stay holds. Movers get a look."),
      dict(cta=True),
    ],
    alt="HobbyIQ: weekly value changes across your collection.",
    caption="Sunday question: what moved this week? 📊\n\nAsk HobbyIQ and get your cards that went up, the ones that went down, biggest swings first, from real sold prices. Then decide what to list Monday.\n\nMarket pulse. Your AI command center for the hobby.",
    tags="#sportscards #thehobby #cardcollector #sportscardinvesting #baseballcards #hobbyiq"),
]

CAROUSELS = [
  dict(slug="c01-comps-are-history", date="2026-12-08T18:00:00", pillar="Education War",
    slides=[
      dict(cover=True, kicker="Comps are history", h1="Last sold<br>is not<br>a price.", body="Swipe for how cards really get priced. →"),
      dict(n="01", kicker="Comps are history", h1="One sale is one<br>data point.", body="A single sale tells you what one buyer paid on one night. It doesn't tell you what yours is worth today."),
      dict(n="02", kicker="Comps are history", h1="Parallels move<br>together.", body="When a card's /99 and /50 slide, the /5 is sliding too, even if it hasn't sold. Read the family, not just the card."),
      dict(n="03", kicker="Comps are history", h1="Grades aren't<br>interchangeable.", body="A PSA 9 sale in a PSA 10 comp drags the number down. Keep grades apart."),
      dict(n="04", kicker="Comps are history", h1="Thin comps<br>should say so.", body="Two sales in 90 days is a guess. Any price built on it should tell you that up front."),
      dict(cta=True, h1="Price the<br>whole picture.", body="HobbyIQ pins the exact card, reads your Card Ladder and the sister parallels, and keeps real sales apart from the estimate."),
    ],
    alt="Carousel: Comps are history. Why last sold isn't a price.",
    caption="Last sold is not a price.\n\nOne sale, one buyer, one night. Swipe for four things that actually decide what your card is worth, and save it for your next comp.\n\nComps are history. Your AI command center for the hobby. Nothing happens without your yes.",
    tags="#sportscards #thehobby #comps #cardladder #sportscardinvesting #baseballcards #psa #hobbyiq"),

  dict(slug="c02-read-a-comp", date="2026-12-10T18:00:00", pillar="Education War",
    slides=[
      dict(cover=True, kicker="Checklist", h1="Read a comp<br>like a dealer.", body="Six questions before you pay or price. →"),
      dict(n="01", kicker="Checklist", h1="Is it the<br>exact card?", body="Same year, set, number, parallel and serial. Close isn't the same card."),
      dict(n="02", kicker="Checklist", h1="Same grade,<br>same grader?", body="A PSA 10, a BGS 9.5 and a raw copy are three different markets."),
      dict(n="03", kicker="Checklist", h1="How many sales,<br>how recent?", body="Ten sales this month beats one sale from the summer."),
      dict(n="04", kicker="Checklist", h1="Any outliers?", body="Throw out the one that doesn't fit before it moves your number."),
      dict(n="05", kicker="Checklist", h1="What's it<br>up against?", body="Live listings set the ceiling. If five are cheaper, yours waits."),
      dict(cta=True, h1="Or just ask.", body="HobbyIQ runs the whole checklist on any card in seconds, from your Card Ladder and live eBay listings."),
    ],
    alt="Carousel: six questions to read a sports card comp like a dealer.",
    caption="Read a comp like a dealer. 📋\n\nSix questions before you pay for a card or price one. Save this one. Or ask HobbyIQ to comp it and it runs the whole checklist for you.\n\nComps are history. Your AI command center for the hobby. Nothing happens without your yes.",
    tags="#sportscards #thehobby #comps #cardcollector #ebayseller #baseballcards #cardshow #hobbyiq"),

  dict(slug="c03-behind-the-engine", date="2026-12-12T18:00:00", pillar="Behind the Engine",
    slides=[
      dict(cover=True, kicker="Behind the engine", h1="Scan to price<br>in five steps.", body="What HobbyIQ does when you say \"comp it.\" →"),
      dict(n="01", kicker="Behind the engine", h1="Reads<br>the scan.", body="Year, set, number, parallel, serial, auto and grade, straight off your photo."),
      dict(n="02", kicker="Behind the engine", h1="Pins the<br>exact card.", body="Matched to the checklist, so the comp is that card and nothing close to it."),
      dict(n="03", kicker="Behind the engine", h1="Reads your<br>Card Ladder.", body="Every sale of that card in that grade: last sale, range and count."),
      dict(n="04", kicker="Behind the engine", h1="Checks the<br>family.", body="Thin comp? It reads the sister parallels and grades and labels the result an estimate."),
      dict(n="05", kicker="Behind the engine", h1="You make<br>the call.", body="A price range and your own rule. Nothing lists or sells until you say yes."),
      dict(cta=True, h1="Try it on<br>your toughest card.", body="The one with no comps. That's where it earns its keep."),
    ],
    alt="Carousel: how HobbyIQ goes from a scan to a price in five steps.",
    caption="Scan to price in five steps. ⚙️\n\nWhat actually happens when you tell HobbyIQ \"comp it.\" Swipe through, then try it on the card in your collection with no comps.\n\nBehind the engine. Your AI command center for the hobby. Nothing happens without your yes.",
    tags="#sportscards #thehobby #cardladder #baseballcards #sportscardinvesting #psa #hobbyiq"),
]
