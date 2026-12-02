# Dec 15-31 for @hobbyiq.app. Dec 14 Reel = existing Whatnot books Reel (moved).
# Week 3: run the business (consignment, Whatnot, shows). Week 4: holidays. Week 5: year-end + giveaway close.
from content import GIVEAWAY

def R(slug, date, beats, alt, caption, tags):
    return dict(slug=slug, date=date, beats=beats + [dict(cta=True)], alt=alt, caption=caption, tags=tags)

def C(slug, date, slides, alt, caption, tags):
    return dict(slug=slug, date=date, slides=slides, alt=alt, caption=caption, tags=tags)

REELS = [
  R("r08-consignment", "2026-12-15T10:00:00", [
      dict(kicker="Consignment", tag="Selling for friends", h1="Selling cards<br>for friends?"),
      dict(kicker="Consignment", tag="The mess", h1="Whose card<br>sold? Who's<br>owed what?", body="The notes app can't keep up."),
      dict(kicker="Consignment", tag="HobbyIQ does", h1="Every consigner,<br>kept straight.",
           steps=["Tags each card to its owner", "Tracks what sold and where", "Works out what you owe each one", "A clean statement to send them"]),
      dict(kicker="Consignment", tag="Whatnot too", h1="Works on<br>Whatnot nights.", body="Show's over, everyone's split is done."),
    ], "HobbyIQ: consignment tracking for selling friends' cards.",
    "Selling cards for friends? Keep it straight. 🤝\n\nHobbyIQ tags each card to its owner, tracks what sold on eBay or Whatnot, works out what you owe each consigner, and gives you a clean statement to send them. No more notes app.\n\nYour AI command center for the hobby.",
    "#whatnot #sportscards #thehobby #consignment #cardseller"),
  R("r09-whatnot-show-load", "2026-12-16T10:00:00", [
      dict(kicker="Whatnot", tag="Show day", h1="Going live<br>tonight?"),
      dict(kicker="Whatnot", tag="You say", say="Load tonight's show with these cards.", h1="One line."),
      dict(kicker="Whatnot", tag="HobbyIQ does", h1="Show built<br>from your books.",
           steps=["Pulls the cards from your inventory", "Builds each Whatnot product", "Consigned cards stay tagged to their owner", "Nothing goes up until you say yes"]),
    ], "HobbyIQ: loading a Whatnot show from inventory.",
    "Going live tonight? Load the show in one line. 🎥\n\nTell HobbyIQ which cards. It pulls them from your inventory, builds the Whatnot products, keeps consigned cards tagged to their owners, and puts nothing up until you say yes.\n\nYour AI command center for the hobby.",
    "#whatnot #sportscards #thehobby #livebreaks #cardseller"),
  R("r10-show-price-sheet", "2026-12-17T10:00:00", [
      dict(kicker="Card show", tag="This weekend", h1="Table this<br>weekend?"),
      dict(kicker="Card show", tag="HobbyIQ does", h1="Your table,<br>priced.",
           steps=["Fresh comps on every card you're bringing", "Table price and your least-you'll-take", "A printable price sheet"]),
      dict(kicker="Card show", tag="At the table", h1="Answers from<br>your phone.", body="Value, price and trade math in one line."),
    ], "HobbyIQ: a priced, printable card show sheet.",
    "Got a table this weekend? Walk in priced. 🗂️\n\nHobbyIQ refreshes comps on every card you're bringing, sets your table price and least-you'll-take by your rule, and prints the sheet. At the table, ask from your phone and get one-line answers.\n\nYour AI command center for the hobby.",
    "#cardshow #sportscards #thehobby #cardseller #baseballcards"),
  R("r11-shipping-day", "2026-12-18T10:00:00", [
      dict(kicker="Holiday rush", tag="Shipping day", h1="Twelve orders.<br>One night."),
      dict(kicker="Holiday rush", tag="You say", say="It's shipping day.", h1="That's it."),
      dict(kicker="Holiday rush", tag="HobbyIQ does", h1="Every order,<br>labeled.",
           steps=["Lists every order waiting to ship", "Live rates, labels on your yes", "Tracking added and marked shipped", "A pick list so nothing's missed"]),
    ], "HobbyIQ: holiday shipping day with every order labeled.",
    "Holiday rush. Twelve orders, one night. 📦\n\nSay \"it's shipping day.\" HobbyIQ lists every order waiting, pulls live rates, buys labels on your yes, adds tracking, marks them shipped and gives you a pick list so nothing gets missed.\n\nYour AI command center for the hobby.",
    "#ebayseller #sportscards #thehobby #cardseller #shippingday"),
  R("r12-trade-math", "2026-12-19T10:00:00", [
      dict(kicker="Trade night", tag="Fair or not", h1="Is this trade<br>actually fair?"),
      dict(kicker="Trade night", tag="HobbyIQ does", h1="Values both<br>sides.",
           steps=["Every card, from sold prices", "Who's ahead and by how much", "The cash that evens it out"]),
      dict(kicker="Trade night", tag="Your call", h1="Trade with<br>receipts.", body="Show them the math. Shake on it."),
    ], "HobbyIQ: trade math from sold prices.",
    "Is this trade actually fair? 🤝\n\nSend HobbyIQ both sides. It values every card from sold prices, says who's ahead and by how much, and the cash that evens it out. Trade with receipts.\n\nYour AI command center for the hobby.",
    "#tradenight #sportscards #thehobby #cardshow #baseballcards"),
  R("r13-dead-money", "2026-12-20T10:00:00", [
      dict(kicker="Sunday pulse", tag="Dead money", h1="Where is your<br>money stuck?"),
      dict(kicker="Sunday pulse", tag="HobbyIQ does", h1="Finds the<br>dead money.",
           steps=["Cards sitting the longest", "What you paid against what they'd sell for", "Which to drop, hold or bundle"]),
      dict(kicker="Sunday pulse", tag="Then", h1="Free it up<br>for 2027.", body="Turn sitting cards into buying money."),
    ], "HobbyIQ: finding cards with money stuck in them.",
    "Where is your money stuck? 💤\n\nAsk HobbyIQ for your dead money: the cards sitting longest, what you paid against what they'd sell for now, and which to drop, hold or bundle. Free it up before 2027.\n\nMarket pulse. Your AI command center for the hobby.",
    "#sportscards #thehobby #ebayseller #sportscardinvesting #cardseller"),

  R("r14-delivery-watch", "2026-12-21T10:00:00", [
      dict(kicker="Holiday rush", tag="Packages", h1="\"Where's my<br>card?\""),
      dict(kicker="Holiday rush", tag="HobbyIQ does", h1="Know before<br>they ask.",
           steps=["Reads tracking on everything out", "Flags anything stuck or late", "Drafts the note to your buyer"]),
    ], "HobbyIQ: delivery watch on outgoing packages.",
    "\"Where's my card?\" Know before they ask. 🚚\n\nHobbyIQ reads tracking on everything you've shipped, flags what's stuck or late during the holiday rush, and drafts the note to your buyer for you to send.\n\nYour AI command center for the hobby.",
    "#ebayseller #sportscards #thehobby #cardseller #shipping"),
  R("r15-buy-list", "2026-12-22T10:00:00", [
      dict(kicker="Gift money", tag="Buy list", h1="Gift money<br>is coming."),
      dict(kicker="Gift money", tag="Have a plan", h1="Spend it<br>on targets.", body="Not on whatever pops up at midnight."),
      dict(kicker="Gift money", tag="HobbyIQ does", h1="Watches your<br>buy list.",
           steps=["Your targets and the most you'll pay", "Checks live eBay listings against them", "Tells you when one is under your number"]),
    ], "HobbyIQ: a buy list checked against live eBay listings.",
    "Gift money is coming. Spend it on targets. 🎯\n\nTell HobbyIQ the cards you want and the most you'll pay. It checks live eBay listings against your list and tells you when one comes in under your number.\n\nYour AI command center for the hobby.",
    "#sportscards #thehobby #ebay #sportscardinvesting #baseballcards"),
  R("r16-break-check", "2026-12-23T10:00:00", [
      dict(kicker="Breaks", tag="Before you buy", h1="Is that break<br>spot worth it?"),
      dict(kicker="Breaks", tag="HobbyIQ does", h1="Prices the<br>spot.",
           steps=["What the spot is likely to return", "Against buying the singles instead", "Then books your hits after"]),
      dict(kicker="Breaks", tag="Your call", h1="Rip with<br>your eyes open.", body="The math, then the fun."),
    ], "HobbyIQ: checking whether a break spot is worth the price.",
    "Is that break spot worth it? 🎲\n\nBefore you buy, HobbyIQ prices the spot against what it's likely to return and against just buying the singles. Rip with your eyes open, then send a photo of the hits and they're booked.\n\nYour AI command center for the hobby.",
    "#breaks #sportscards #thehobby #whatnot #baseballcards"),
  R("r17-insurance", "2026-12-24T10:00:00", [
      dict(kicker="Christmas Eve", tag="Peace of mind", h1="What's it<br>all worth?"),
      dict(kicker="Christmas Eve", tag="HobbyIQ does", h1="Your collection,<br>on paper.",
           steps=["Every card that matters, valued", "Cert numbers and where it's kept", "A dated list for your insurer"]),
    ], "HobbyIQ: a dated insurance list for a card collection.",
    "What's it all worth, on paper? 🎄\n\nHobbyIQ builds a dated list of every card that matters with cert number, value and where it's kept. The thing your insurer asks for, ready before you need it.\n\nYour AI command center for the hobby.",
    "#sportscards #thehobby #cardcollector #psa #cardcollection"),
  R("r18-christmas-pulls", "2026-12-25T10:00:00", [
      dict(kicker="Merry Christmas", tag="From HobbyIQ", h1="Ripped packs<br>this morning?"),
      dict(kicker="Merry Christmas", tag="You say", say="Here's what we pulled.", h1="Send a photo."),
      dict(kicker="Merry Christmas", tag="HobbyIQ does", h1="Every card,<br>booked.",
           steps=["Reads each card from the photo", "Values the ones that matter", "Adds them to your collection"]),
    ], "HobbyIQ: booking Christmas pulls from a photo.",
    "Merry Christmas from HobbyIQ. 🎁\n\nRipped packs this morning? Send a photo of what you pulled. HobbyIQ reads each card, values the ones that matter and adds them to your collection. Then get back to the family.\n\nYour AI command center for the hobby.",
    "#sportscards #thehobby #packripping #cardcollector #baseballcards"),
  R("r19-auction-plan", "2026-12-26T10:00:00", [
      dict(kicker="After Christmas", tag="Auctions", h1="Chasing an<br>auction?"),
      dict(kicker="After Christmas", tag="HobbyIQ does", h1="One max bid.<br>One time.",
           steps=["Finds the auctions on your targets", "Comps each card", "Sets your max bid and when to place it"]),
      dict(kicker="After Christmas", tag="No tilt", h1="Never overbid<br>at :59 again."),
    ], "HobbyIQ: an auction plan with one max bid per card.",
    "Chasing an auction? Set one max bid. 🔨\n\nHobbyIQ finds the auctions ending on your targets, comps each card, and sets one max bid and the time to place it. No tilt in the last seconds.\n\nYour AI command center for the hobby.",
    "#ebay #sportscards #thehobby #sportscardinvesting #baseballcards"),
  R("r20-profit-by-card", "2026-12-27T10:00:00", [
      dict(kicker="Sunday pulse", tag="Your year", h1="What actually<br>made money<br>in 2026?"),
      dict(kicker="Sunday pulse", tag="HobbyIQ does", h1="Profit,<br>card by card.",
           steps=["What you paid, fees and shipping in", "What it sold for", "Which plays and channels won"]),
      dict(kicker="Sunday pulse", tag="Then", h1="Do more of<br>what worked.", body="Sales aren't profit. Now you know the difference."),
    ], "HobbyIQ: profit by card for the year.",
    "What actually made money in 2026? 📊\n\nHobbyIQ shows profit card by card: what you paid, fees and shipping, what it sold for, and which plays and channels won. Sales aren't profit. Do more of what worked.\n\nMarket pulse. Your AI command center for the hobby.",
    "#sportscards #thehobby #cardbusiness #ebayseller #sidehustle"),

  R("r21-tax-pack", "2026-12-28T10:00:00", [
      dict(kicker="Year end", tag="Taxes", h1="Your accountant<br>wants numbers."),
      dict(kicker="Year end", tag="HobbyIQ does", h1="The year,<br>in one pack.",
           steps=["Sales and cost of cards sold", "Fees and expenses", "From your books, eBay and PayPal"]),
      dict(kicker="Year end", tag="Not advice", h1="Hand it over.<br>Done.", body="Your accountant does the taxes. You bring the numbers."),
    ], "HobbyIQ: a year-end tax pack for a card business.",
    "Your accountant wants numbers. 🧾\n\nHobbyIQ pulls the year's sales, cost of cards sold, fees and expenses from your books, eBay and PayPal into one pack you can hand over. Your accountant does the taxes. You bring the numbers.\n\nYour AI command center for the hobby.",
    "#cardbusiness #sportscards #thehobby #ebayseller #sidehustle"),
  R("r22-1099k", "2026-12-29T10:00:00", [
      dict(kicker="Year end", tag="1099-K", h1="Will eBay's<br>number match<br>yours?"),
      dict(kicker="Year end", tag="HobbyIQ does", h1="Checks it<br>before January.",
           steps=["Your sales by platform this year", "Against what's in your books", "Flags the gaps to fix now"]),
    ], "HobbyIQ: checking platform sales against the books before 1099-K season.",
    "Will eBay's number match yours? 🔍\n\nBefore the 1099-K shows up, HobbyIQ lines up your sales by platform against your own books and flags the gaps while there's still time to fix them.\n\nYour AI command center for the hobby.",
    "#ebayseller #sportscards #thehobby #cardbusiness #sidehustle"),
  R("r23-exit-plans", "2026-12-30T10:00:00", [
      dict(kicker="2027 plan", tag="Holds", h1="Holding cards<br>with no exit?"),
      dict(kicker="2027 plan", tag="HobbyIQ does", h1="Every hold<br>gets an exit.",
           steps=["A sell trigger for each card", "A price and a date", "Checked against what actually happens"]),
      dict(kicker="2027 plan", tag="Then", h1="Hold on<br>purpose.", body="Not out of habit."),
    ], "HobbyIQ: exit plans for every card held.",
    "Holding cards with no exit? 🚪\n\nGo into 2027 with a plan. HobbyIQ writes a sell trigger, a price and a date for each hold, and checks them against what actually happens. Hold on purpose, not out of habit.\n\nYour AI command center for the hobby.",
    "#sportscardinvesting #sportscards #thehobby #cardcollector #baseballcards"),
  R("r24-year-closed", "2026-12-31T10:00:00", [
      dict(kicker="New Year's Eve", tag="Close the year", h1="2026,<br>closed."),
      dict(kicker="New Year's Eve", tag="HobbyIQ does", h1="Books that<br>actually match.",
           steps=["Every payout tied to your ledger", "Profit, card money and inventory", "The exceptions, listed"]),
      dict(kicker="New Year's Eve", tag="Last call", h1="Giveaway ends<br>tonight.", body="One of the first 100 users wins a free year."),
    ], "HobbyIQ: closing the year's books, and the giveaway's last day.",
    "2026, closed. 🥂\n\nHobbyIQ ties every payout to your ledger and shows profit, card money and inventory, with the exceptions listed. Start 2027 clean.\n\nLast call: the giveaway ends tonight. Sign up at the link in bio. Your first week is free.\n\nYour AI command center for the hobby.",
    "#sportscards #thehobby #cardbusiness #ebayseller #cardcollector"),
]

CAROUSELS = [
  C("c04-consignment", "2026-12-15T18:00:00", [
      dict(cover=True, kicker="Consignment", h1="Selling for<br>friends, done<br>right.", body="Five rules so nobody's owed a surprise. →"),
      dict(n="01", kicker="Consignment", h1="Agree the split<br>up front.", body="Percent, fees and who pays shipping. In writing, before the first card sells."),
      dict(n="02", kicker="Consignment", h1="Tag every card<br>to its owner.", body="The moment it's in your hands, it's theirs on paper."),
      dict(n="03", kicker="Consignment", h1="Track where<br>it sold.", body="eBay, Whatnot or the show table. Each has its own fees."),
      dict(n="04", kicker="Consignment", h1="Pay from the<br>real payout.", body="Not a guessed fee rate. The actual money that landed."),
      dict(n="05", kicker="Consignment", h1="Send a<br>statement.", body="What sold, for how much, fees, and their cut. Every time."),
      dict(cta=True, h1="HobbyIQ keeps<br>it straight.", body="Every consigner, every card, every payout. Works on Whatnot nights too."),
    ], "Carousel: five rules for selling cards on consignment for friends.",
    "Selling cards for friends, done right. 🤝\n\nFive rules so nobody's owed a surprise. Save this before your next Whatnot night.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#whatnot #sportscards #thehobby #consignment #cardseller"),
  C("c05-card-show-checklist", "2026-12-17T18:00:00", [
      dict(cover=True, kicker="Card show", h1="The card show<br>checklist.", body="Before, during and after the table. →"),
      dict(n="01", kicker="Before", h1="Fresh comps<br>on everything.", body="Last month's price is last month's price."),
      dict(n="02", kicker="Before", h1="Set your floor.", body="Table price and least-you'll-take, decided at home, not under pressure."),
      dict(n="03", kicker="During", h1="Book sales<br>as they happen.", body="Cash, Venmo, trades. Ten minutes later you won't remember."),
      dict(n="04", kicker="During", h1="Trade with math.", body="Both sides from sold prices before you shake."),
      dict(n="05", kicker="After", h1="One number<br>for the show.", body="Table fee, travel, sales, buys. Did it pay?"),
      dict(cta=True, h1="Show mode,<br>on your phone.", body="HobbyIQ prices the table, books every sale and gives you the recap."),
    ], "Carousel: a card show checklist for before, during and after.",
    "The card show checklist. 🗂️\n\nBefore, during and after the table. Save it for your next show.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#cardshow #sportscards #thehobby #cardseller #tradenight"),
  C("c06-whatnot-week", "2026-12-19T12:00:00", [
      dict(cover=True, kicker="Whatnot", h1="A Whatnot<br>seller's week,<br>handled.", body="Swipe for what HobbyIQ takes off your plate. →"),
      dict(n="01", kicker="Before the show", h1="Load the show.", body="Products built from your inventory, on your yes."),
      dict(n="02", kicker="Breaks", h1="Base pays<br>for the spot.", body="Hits comped, spot cost split, base made into one product."),
      dict(n="03", kicker="After the show", h1="Books done<br>in a minute.", body="Every order matched and booked. Fees from your real payout."),
      dict(n="04", kicker="Consigners", h1="Everyone's<br>split, done.", body="Consigned cards stay tagged, statements ready to send."),
      dict(n="05", kicker="Shipping", h1="Whatnot labels,<br>tracked.", body="Know what's out and what's late."),
      dict(cta=True, h1="Go live.<br>Skip the admin.", body="HobbyIQ handles the bookkeeping. You handle the show."),
    ], "Carousel: what HobbyIQ handles across a Whatnot seller's week.",
    "A Whatnot seller's week, handled. 🎥\n\nShow loading, breaks, books, consigners and shipping. Swipe through, then go live and skip the admin.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#whatnot #sportscards #thehobby #livebreaks #cardseller"),

  C("c07-holiday-shipping", "2026-12-22T18:00:00", [
      dict(cover=True, kicker="Holiday rush", h1="Shipping cards<br>in December.", body="Five habits that save you a case. →"),
      dict(n="01", kicker="Holiday rush", h1="Ship the<br>next day.", body="Carriers are slow this month. Don't add your own delay."),
      dict(n="02", kicker="Holiday rush", h1="Tracking on<br>everything.", body="Even the cheap ones. No tracking, no proof."),
      dict(n="03", kicker="Holiday rush", h1="Pack for<br>a rough trip.", body="Penny sleeve, toploader, team bag, rigid mailer."),
      dict(n="04", kicker="Holiday rush", h1="Watch what's<br>stuck.", body="Message the buyer before they message you."),
      dict(n="05", kicker="Holiday rush", h1="Know your<br>insurance.", body="Big cards get coverage that fits what they're worth."),
      dict(cta=True, h1="Shipping day,<br>handled.", body="HobbyIQ labels every order on your yes and flags anything stuck."),
    ], "Carousel: five habits for shipping sports cards in December.",
    "Shipping cards in December. 📦\n\nFive habits that save you an eBay case. Save it and share it with a seller friend.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#ebayseller #sportscards #thehobby #cardseller #shipping"),
  C("c08-insurance-list", "2026-12-24T12:00:00", [
      dict(cover=True, kicker="Collection", h1="What's your<br>collection<br>worth?", body="Four steps to a list your insurer will take. →"),
      dict(n="01", kicker="Collection", h1="List the cards<br>that matter.", body="Not every base card. The ones you'd miss."),
      dict(n="02", kicker="Collection", h1="Cert numbers<br>and photos.", body="Proof of what it is and what shape it's in."),
      dict(n="03", kicker="Collection", h1="Value from<br>sold prices.", body="Dated, so you know how old the number is."),
      dict(n="04", kicker="Collection", h1="Where it's kept.", body="Home, safe, vault or at PSA."),
      dict(cta=True, h1="Or just ask.", body="HobbyIQ builds the dated list from your books. Merry Christmas from all of us."),
    ], "Carousel: four steps to a card collection insurance list.",
    "What's your collection worth, on paper? 🎄\n\nFour steps to a list your insurer will take. Merry Christmas Eve from HobbyIQ.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#sportscards #thehobby #cardcollector #psa #cardcollection"),
  C("c09-gift-money-rules", "2026-12-26T12:00:00", [
      dict(cover=True, kicker="Gift money", h1="Spending gift<br>money on cards?", body="Five rules before you hit buy. →"),
      dict(n="01", kicker="Gift money", h1="Know your<br>number.", body="Decide the most you'll pay before you look."),
      dict(n="02", kicker="Gift money", h1="Comp the<br>exact card.", body="Same parallel, same grade. Close isn't the same."),
      dict(n="03", kicker="Gift money", h1="Check the photos.", body="Centering and corners before you pay graded prices for raw."),
      dict(n="04", kicker="Gift money", h1="Check the seller.", body="Feedback and returns, especially on big cards."),
      dict(n="05", kicker="Gift money", h1="Sleep on<br>the big ones.", body="If it's still a good buy tomorrow, it's a good buy."),
      dict(cta=True, h1="Get a<br>straight read.", body="Send HobbyIQ the listing. Buy, offer or pass, with the most to pay."),
    ], "Carousel: five rules for spending gift money on cards.",
    "Spending gift money on cards? 🎁\n\nFive rules before you hit buy. Save this one for the week after Christmas.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#sportscards #thehobby #ebay #sportscardinvesting #baseballcards"),

  C("c10-year-end-checklist", "2026-12-29T18:00:00", [
      dict(cover=True, kicker="Year end", h1="Year-end<br>checklist for<br>card sellers.", body="Six things before January 1. →"),
      dict(n="01", kicker="Year end", h1="Book every sale.", body="eBay, Whatnot, shows, private. All of it."),
      dict(n="02", kicker="Year end", h1="Match the<br>payouts.", body="What landed should match what you booked."),
      dict(n="03", kicker="Year end", h1="Count the<br>costs.", body="What you paid for every card you sold."),
      dict(n="04", kicker="Year end", h1="Gather<br>expenses.", body="Supplies, grading, shipping, show tables, mileage."),
      dict(n="05", kicker="Year end", h1="Clear dead<br>money.", body="Decide on the cards that sat all year."),
      dict(n="06", kicker="Year end", h1="Set 2027 exits.", body="A trigger, price and date for every hold."),
      dict(cta=True, h1="Your books,<br>closed.", body="HobbyIQ does the matching. You check the list. Not tax advice."),
    ], "Carousel: six year-end tasks for card sellers.",
    "Year-end checklist for card sellers. ✅\n\nSix things before January 1. Save it and work down the list this week.\n\nYour AI command center for the hobby. Nothing happens without your yes.",
    "#cardbusiness #sportscards #thehobby #ebayseller #sidehustle"),
  C("c11-giveaway-last-call", "2026-12-31T12:00:00", [
      dict(cover=True, kicker="Giveaway", h1="Last call.<br>Ends tonight.", body="One of the first 100 users wins a free year. →"),
      dict(n="01", kicker="How to enter", h1="Follow<br>@hobbyiq.app", body="That's step one."),
      dict(n="02", kicker="How to enter", h1="Sign up at the<br>link in bio.", body="Your first week is free."),
      dict(n="03", kicker="Free entry", h1="Or repost our<br>giveaway post.", body="No purchase necessary. Rules at hobby-iq.com/giveaway."),
      dict(cta=True, h1="Happy<br>New Year.", body="Thanks for a great first month. Here's to a 2027 of better comps."),
    ], "Carousel: last call for the HobbyIQ free-year giveaway.",
    "Last call: the giveaway ends tonight. 🏆\n\nOne of the first 100 users wins a free year of HobbyIQ. Follow @hobbyiq.app and sign up at the link in bio. Your first week is free. Happy New Year.",
    "#giveaway #sportscards #thehobby #cardcollector #baseballcards"),
]

STORIES = [
  dict(slug="s01-giveaway-tomorrow", date="2026-12-30T19:00:00", kicker="Giveaway", tag="Ends tomorrow",
       h1="One day left.", body="One of the first 100 users wins a free year of HobbyIQ. Sign up at the link in bio. First week free.",
       alt="HobbyIQ giveaway ends tomorrow."),
  dict(slug="s02-giveaway-today", date="2026-12-31T12:00:00", kicker="Giveaway", tag="Last day",
       h1="Ends<br>tonight.", body="Last chance at a free year of HobbyIQ. Link in bio. Rules at hobby-iq.com/giveaway.",
       alt="HobbyIQ giveaway ends tonight."),
  dict(slug="s03-new-year", date="2026-12-31T19:00:00", kicker="Happy New Year", tag="2027",
       h1="Comps are<br>history.", body="See you in 2027. New Reels every morning at 10.",
       alt="Happy New Year from HobbyIQ."),
]

# giveaway block goes on every caption except the last-call ones, which already carry it
for x in REELS + CAROUSELS:
    LEGAL = "No purchase necessary: reposting our giveaway post also enters you. 18+, US only. Rules at hobby-iq.com/giveaway. Not sponsored by or associated with Instagram."
    extra = LEGAL if x["slug"] in ("r24-year-closed", "c11-giveaway-last-call") else GIVEAWAY
    x["full"] = x["caption"] + "\n\n" + extra + "\n\n" + x["tags"]
    assert len(x["tags"].split()) == 5, x["slug"]
