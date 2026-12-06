#!/usr/bin/env python3
"""Deal fresh ingredients for a /brosplain scene.

Every /brosplain call gets a new set: a normal moment from daily life where
you (the bro) and your friend (the user) are together, doing something.
Left to itself, a model picks the same place and opens the same way every
time, so this script rolls real dice and prints ingredients (not lines):

- three candidate sets, so the model can pick the one whose everyday life
  best holds the idea (the set should help explain it, not get in the way);
- two ways to open, and the layout of the opening (what comes first on screen,
  and whether the 💡 line comes now or later), so the conversation doesn't
  fall into one template.

No real places: no city, neighborhood, street, train line or business name.

Usage: python3 set_the_scene.py
"""
import random

SETS = [
    {
        "where": "a laundromat on the corner, rows of machines humming",
        "when": ["Tuesday evening", "Sunday morning", "a rainy Thursday night"],
        "together": "waiting for your clothes; your machines are side by side",
        "around": ["a dryer full of someone's red socks spinning", "an old TV on the wall showing a cooking show",
                   "a kid doing homework on the folding table", "the change machine eating someone's coins"],
        "props": ["🧦 a pile of socks to sort", "🧺 clean clothes to sort into piles", "🧾 the back of the machine's receipt",
                  "📱 your phone"],
        "start": ["trying to fold a fitted sheet and losing", "feeding coins into the dryer",
                  "sitting on the washing machine because all chairs are taken"],
    },
    {
        "where": "a small apartment kitchen, one pot already on the stove",
        "when": ["Friday evening", "Sunday afternoon", "a weeknight, 8pm"],
        "together": "cooking dinner together; your friend is in charge of the salad",
        "around": ["the pasta water starting to boil", "a playlist on a tiny speaker",
                   "the window fogging up from the steam", "the neighbor's dog barking at nothing"],
        "props": ["🧅 vegetables on the cutting board", "🍝 a bag of dry pasta", "🧂 salt and pepper shakers",
                  "📝 the back of a grocery list"],
        "start": ["crying from cutting onions", "tasting the sauce and burning your tongue",
                  "looking for a lid that fits the pot"],
    },
    {
        "where": "a supermarket, the aisles busy",
        "when": ["Saturday morning", "a weekday after work", "late Sunday afternoon"],
        "together": "doing the weekly shopping; you're pushing the cart",
        "around": ["a cart with one wheel that won't go straight", "a store worker stacking oranges into a pyramid",
                   "a toddler negotiating for cookies", "music from the speakers that nobody chose"],
        "props": ["🧾 the shopping list", "🛒 things in the cart", "🍎 a pile of fruit",
                  "🏷️ the price labels on the shelf"],
        "start": ["comparing two almost identical jars of peanut butter", "trying to pull a cart free from the line",
                  "reading the back of a cereal box very seriously"],
    },
    {
        "where": "a car, stuck in slow traffic on the highway",
        "when": ["Friday, 6pm", "early Saturday morning", "Sunday evening, coming home from a trip"],
        "together": "driving somewhere together; you're driving, your friend has the snacks",
        "around": ["a long line of red brake lights", "a radio station losing signal",
                   "a truck next to you full of chickens", "rain starting on the windshield"],
        "props": ["🥨 pretzels to line up on the dashboard", "🗺️ the map app on the phone", "🌫️ the fogged-up side window to draw on",
                  "🧾 a parking ticket from the glovebox"],
        "start": ["arguing with the map app out loud", "trying to open a bag of chips with one hand",
                  "drumming on the steering wheel to a song"],
    },
    {
        "where": "a city park on a big lawn",
        "when": ["a sunny Sunday, around four", "Saturday, just after lunch", "a warm evening after work"],
        "together": "walking your dog together; the dog decides where you go",
        "around": ["kids flying a kite that won't fly", "a man doing yoga in jeans",
                   "two old friends playing chess on a bench", "an ice cream cart ringing a bell"],
        "props": ["🍂 leaves and stones to line up on a bench", "✏️ a stick to draw in the dirt",
                  "📱 your phone", "🦴 the dog's treats to count out"],
        "start": ["being pulled by the dog toward a squirrel", "throwing the ball, and the dog ignoring it",
                  "picking up after the dog, with dignity"],
    },
    {
        "where": "a gym, between sets, near the water fountain",
        "when": ["Monday, 7am", "Wednesday evening", "Saturday morning"],
        "together": "working out together; you're each other's spotter",
        "around": ["someone grunting very loudly at the squat rack", "a TV with the sound off",
                   "a trainer shouting 'one more!'", "a guy taking mirror selfies"],
        "props": ["🏋️ weight plates to stack", "📋 the workout card and a pen", "📱 your phone",
                  "🖊️ the whiteboard by the front desk"],
        "start": ["lying on the bench, too tired to get up", "refilling the water bottle very slowly",
                  "counting reps out loud and losing count"],
    },
    {
        "where": "a living room covered in cardboard and tiny screws",
        "when": ["Saturday afternoon", "Sunday morning", "a weeknight that is going long"],
        "together": "building a flat-pack bookshelf together",
        "around": ["instructions with drawings and no words", "one screw that seems to be extra",
                   "a cat sitting in the empty box", "pizza on the way"],
        "props": ["📄 the instruction sheet", "🔩 the bag of screws", "📦 the cardboard box",
                  "🖍️ a marker for writing on cardboard"],
        "start": ["holding a shelf that is upside down", "looking for the little key tool",
                  "reading step 7 for the fourth time"],
    },
    {
        "where": "a long bus ride, two seats in the back",
        "when": ["Monday morning", "Thursday evening, the commute home", "a Saturday trip out of town"],
        "together": "riding the bus together to the same place",
        "around": ["a baby smiling at everyone", "the driver braking a bit too hard",
                   "someone eating a very strong-smelling sandwich", "rain sliding down the windows"],
        "props": ["🌫️ the fogged window to draw on", "🎫 the bus ticket", "📱 the phone screen",
                  "🧾 an old receipt from a pocket"],
        "start": ["trying to share one pair of earbuds", "grabbing the pole as the bus turns",
                  "half asleep against the window"],
    },
    {
        "where": "a small balcony with two plastic chairs",
        "when": ["Friday evening, sunset", "a hot summer night", "Sunday afternoon"],
        "together": "sitting outside with a drink after a long week",
        "around": ["neighbors' TVs flickering in the windows across", "a plant that badly needs water",
                   "music from a party somewhere", "the sky turning orange"],
        "props": ["🍉 watermelon seeds to line up on the plate", "🥜 a bowl of nuts", "📱 your phone",
                  "🧾 a receipt from your pocket and a pen"],
        "start": ["fighting a folding chair that won't open", "watering the plant, too late",
                  "pointing at a strange bird on the railing"],
    },
    {
        "where": "a barbershop, two chairs waiting in line",
        "when": ["Saturday morning", "Thursday after work", "a Friday before a wedding"],
        "together": "waiting together for your haircuts",
        "around": ["the buzz of clippers", "the barber telling a long story to a customer",
                   "old magazines nobody reads", "a wall of faded haircut photos", "a little kid getting his first haircut, very brave"],
        "props": ["📰 an old magazine", "📋 the price list on the wall", "📱 the phone",
                  "🧾 the back of the numbered waiting ticket"],
        "start": ["reading a magazine from many years ago", "looking at haircut photos on the wall",
                  "checking hair in the mirror, nervous"],
    },
    {
        "where": "a friend's new apartment, half painted",
        "when": ["Saturday, all day", "Sunday morning", "a long weekday evening"],
        "together": "painting the walls together; you're on the ladder",
        "around": ["plastic sheets over everything", "a radio covered in paint spots",
                   "the smell of fresh paint", "a sandwich lunch on a paint can"],
        "props": ["🎨 the paint color samples", "🖌️ the brush and a wall to draw on", "📦 a moving box",
                  "🧻 masking tape you can write on"],
        "start": ["with paint on your nose and no idea", "taping the edges very carefully",
                  "arguing about whether the color is 'warm white' or 'sad white'"],
    },
    {
        "where": "a quiet lake, on a small wooden dock",
        "when": ["early Saturday morning", "a cool Sunday afternoon", "the first warm day of spring"],
        "together": "fishing together and catching nothing",
        "around": ["ducks watching you like they know something", "fog lifting from the water",
                   "a boat far away", "a thermos of coffee getting cold"],
        "props": ["🎣 the tackle box with its little boxes", "🪨 small stones to line up on the dock", "📱 your phone",
                  "📝 a napkin and a pen"],
        "start": ["untangling the fishing line", "putting a worm on a hook and apologizing to it",
                  "pouring coffee from the thermos"],
    },
    {
        "where": "a pizza place counter, waiting for the order",
        "when": ["late Friday night", "Saturday lunch", "a rainy weeknight"],
        "together": "waiting for a pizza to take home",
        "around": ["the pizza maker throwing dough in the air", "a TV showing a game nobody is watching",
                   "the oven door opening with a wave of heat", "a delivery guy shaking off the rain"],
        "props": ["🍕 the pizza box", "🧾 the order receipt", "🧂 the shakers of chili flakes",
                  "📝 a paper napkin and a pen"],
        "start": ["changing the order for the third time", "watching the dough spin, amazed",
                  "eating a free garlic knot"],
    },
    {
        "where": "a children's playground, on a bench",
        "when": ["Sunday morning", "a weekday afternoon", "a warm evening"],
        "together": "watching your little nephew play",
        "around": ["kids fighting over the swing", "a parent pushing two strollers at once",
                   "a sandbox full of plastic shovels", "an ice cream truck song somewhere"],
        "props": ["✏️ a stick and the sand", "🪣 sand toys to line up", "🖍️ chalk on the ground",
                  "📱 the phone"],
        "start": ["pushing the swing and getting tired first", "fixing a broken sand castle",
                  "holding a very sticky juice box"],
    },
    {
        "where": "a busy café with mismatched chairs and lots of plants",
        "when": ["Sunday, around four", "a slow Wednesday morning", "Saturday, just after lunch"],
        "together": "having coffee together at a small window table",
        "around": ["a big espresso machine hissing", "a record player behind the counter",
                   "a sleepy café cat on the windowsill", "people working on laptops"],
        "props": ["📝 a paper napkin and a pen", "☕ sugar packets on the table", "🧾 the back of a receipt",
                  "🪧 the chalkboard menu"],
        "start": ["sketching the person at the next table", "losing an argument with the barista about a song",
                  "saving a pastry that fell apart"],
    },
    {
        "where": "an airport gate, the flight just delayed",
        "when": ["early Monday morning", "Friday night", "the start of a holiday"],
        "together": "waiting for the same delayed flight",
        "around": ["the announcement voice nobody can understand", "people sleeping across three chairs",
                   "a plane being refueled outside the window", "a long line at the coffee stand"],
        "props": ["🎫 the back of the boarding pass", "🖥️ the departures screen", "📱 the flight app",
                  "📝 the airline napkin and a pen"],
        "start": ["trying to find a free power plug", "eating a very expensive sandwich",
                  "reading the delay sign again, hoping it changed"],
    },
]

OPENINGS = [
    "the problem first: something right here goes wrong, or is hard, in the same way as the problem "
    "the idea solves. Start from that; the idea comes out of it",
    "a question about their life: ask about something from everyday life that this idea explains, "
    "then answer it yourself with the first piece of the idea",
    "the surprise first: open with the most surprising fact or result, then explain why it's true",
    "a small story: something that happened to you this week that is the idea in miniature",
    "show it first: you're already writing, drawing or lining something up when the moment starts; "
    "your first words explain what's in front of you",
    "what you used to think: say what you believed about this until recently, and what changed your mind",
    "a guess: ask them to guess a number, a winner or an outcome, then give the answer and why",
    "already talking: you're in the middle of talking about something here, and it reminds you of the idea",
]

FIRST_ON_SCREEN = [
    "your voice: the very first line is you talking, mid-thought; the 📍 line that places you comes after",
    "an action: the first line is a 🤙 line, you doing something; then your voice, then one 📍 line",
    "the place: one 📍 line that says when and where, then straight into your voice (not a second 📍 line)",
]

KEY_LINE = [
    "in this reply, as the punchline of the first idea",
    "not yet: keep the 💡 line for a later reply, when the idea has fully clicked",
]

CAST = "just you (the bro) and your friend (the user); strangers stay in the background; never give your friend a name"


def deal(s: dict, label: str) -> None:
    print(f"set {label}")
    print(f"  where:             {s['where']}")
    print(f"  when:              {random.choice(s['when'])}")
    print(f"  the two of you:    {s['together']}")
    print(f"  around you:        {', '.join(random.sample(s['around'], 2))}")
    print(f"  you, at the start: {random.choice(s['start'])}")
    print(f"  things at hand:    {', '.join(random.sample(s['props'], 2))}")
    print()


def main() -> None:
    print("Three sets. Pick the one where this idea already happens in front of you,")
    print("so the place itself becomes your first example.")
    print()
    for label, s in zip("ABC", random.sample(SETS, 3)):
        deal(s, label)
    print("Two ways to open. Pick the one that fits this idea better:")
    for i, o in enumerate(random.sample(OPENINGS, 2), 1):
        print(f"  {i}. {o}")
    print()
    print("The layout of the opening (dealt, so it doesn't look like last time):")
    print(f"  first on screen: {random.choice(FIRST_ON_SCREEN)}")
    print(f"  the 💡 line:      {random.choice(KEY_LINE)}")
    print()
    print(f"cast:     {CAST}")
    print("reminder: ingredients, not lines. Use things for what they really are. No real places. Simple words.")


if __name__ == "__main__":
    main()
