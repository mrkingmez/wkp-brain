"""Logic grid story themes for the books. Category 0 is always the ordered category (time, day, place).
Every category phrase names a PERSON, so the generic clue 'A is B' always reads as a sentence.
Sentence templates (before, next, notnext) take {A} and {B}. A question template takes {item}, an item
of category 0; its answer is the matching item of category 1 (always the people category).

COZY: Book 1, Thistle and Quill. All cases happen in one village, Thistlecombe, with the same villagers
turning up again and again, so the book reads as one place.
KIDS: Book 2, Tin Whistle. The Tin Whistle Detective Club and their friends.
Plain words only. No brand names, no real people. Text drafted by software-director, see the build
log for the writing room pass."""

_SEQ = {"before": "{A} came earlier in the order than {B}.",
        "next": "{A} and {B} are next to each other in the order.",
        "notnext": "{A} and {B} are not next to each other in the order."}

COZY = {
    "The Missing Teapot": {
        "intro": "At the Thistlecombe summer fete, the silver teapot vanished from the tea tent. Each helper took one turn minding the tent and also ran one stall.",
        "question": "The teapot went missing during the {item} turn. Who was minding the tent?",
        "cats": [
            {"name": "Turn", "items": ["9 am", "10 am", "11 am", "noon", "1 pm"], "phrase": "the {} helper", "ordered": True,
             "sentences": {"before": "{A} minded the tent earlier than {B}.",
                           "next": "{A} and {B} minded the tent one straight after the other.",
                           "notnext": "{A} and {B} did not mind the tent one straight after the other."}},
            {"name": "Helper", "items": ["Edith", "Arthur", "Mabel", "Rupert", "Hattie"], "phrase": "{}"},
            {"name": "Stall", "items": ["cake", "jam", "book", "plant", "raffle"], "phrase": "the helper from the {} stall"},
            {"name": "Apron", "items": ["green", "striped", "floral", "blue", "yellow"], "phrase": "the helper in the {} apron"},
        ]},
    "The Open Allotment Gate": {
        "intro": "Someone left the allotment gate open, and the vicar's goats got into the cabbages. Each gardener visited on a different day this week.",
        "question": "The gate was left open on {item}. Which gardener visited that day?",
        "cats": [
            {"name": "Day", "items": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "phrase": "the {} visitor", "ordered": True,
             "sentences": {"before": "{A} visited earlier in the week than {B}.",
                           "next": "{A} and {B} visited on days next to each other.",
                           "notnext": "{A} and {B} did not visit on days next to each other."}},
            {"name": "Gardener", "items": ["Wilfred", "Clara", "Agnes", "Bertie", "Nell"], "phrase": "{}"},
            {"name": "Crop", "items": ["marrows", "beans", "leeks", "onions", "rhubarb"], "phrase": "the one growing {}"},
            {"name": "Tool", "items": ["hoe", "rake", "trowel", "spade", "shears"], "phrase": "the one who brought the {}"},
        ]},
    "The Bell Ringers' Muddle": {
        "intro": "On Sunday morning the church bells rang out in the wrong order. Each ringer arrived at the tower at a different time and pulls a different bell.",
        "question": "The ringer who arrived at {item} started too early. Who was it?",
        "cats": [
            {"name": "Arrived", "items": ["8:00", "8:05", "8:10", "8:15", "8:20"], "phrase": "the ringer who arrived at {}", "ordered": True,
             "sentences": {"before": "{A} arrived earlier than {B}.",
                           "next": "{A} and {B} arrived five minutes apart.",
                           "notnext": "{A} and {B} did not arrive five minutes apart."}},
            {"name": "Ringer", "items": ["Cyril", "Florence", "Ivo", "Rosalind", "Edith"], "phrase": "{}"},
            {"name": "Bell", "items": ["treble", "second", "third", "fourth", "tenor"], "phrase": "the one on the {} bell"},
            {"name": "Scarf", "items": ["red", "grey", "tartan", "white", "brown"], "phrase": "the ringer in the {} scarf"},
        ]},
    "The Late Library Books": {
        "intro": "A pile of overdue books came back to the Thistlecombe library on one busy afternoon. One held a note that was never meant to be found.",
        "question": "The note was tucked inside the book that came back {item}. Who returned it?",
        "cats": [
            {"name": "Returned", "items": ["first", "second", "third", "fourth", "fifth"], "phrase": "the reader who came {}", "ordered": True,
             "sentences": {"before": "{A} returned a book earlier than {B}.",
                           "next": "{A} and {B} returned their books one straight after the other.",
                           "notnext": "{A} and {B} did not return their books one straight after the other."}},
            {"name": "Reader", "items": ["Mabel", "Rupert", "Hattie", "Arthur", "Nell"], "phrase": "{}"},
            {"name": "Book", "items": ["cookbook", "atlas", "poetry book", "bird guide", "novel"], "phrase": "the one who borrowed the {}"},
            {"name": "Bookmark", "items": ["ribbon", "feather", "bus ticket", "postcard", "leaf"], "phrase": "the one using a {} as a bookmark"},
        ]},
    "Salt in the Sponge": {
        "intro": "At the village bake-off, the judges took one bite of a cake and reached for the water jug. Somebody's sugar jar was full of salt. The bakes were judged one at a time.",
        "question": "The salty bake was judged {item}. Whose bake was it?",
        "cats": [
            {"name": "Judged", "items": ["first", "second", "third", "fourth", "fifth"], "phrase": "the baker judged {}", "ordered": True,
             "sentences": {"before": "{A} was judged earlier than {B}.",
                           "next": "{A} and {B} were judged one straight after the other.",
                           "notnext": "{A} and {B} were not judged one straight after the other."}},
            {"name": "Baker", "items": ["Agnes", "Wilfred", "Clara", "Bertie", "Hattie"], "phrase": "{}"},
            {"name": "Bake", "items": ["scones", "sponge", "flapjacks", "tart", "loaf"], "phrase": "the one who baked the {}"},
            {"name": "Tin", "items": ["blue", "red", "tartan", "cream", "green"], "phrase": "the baker with the {} tin"},
        ]},
    "Mud on the Inn Floor": {
        "intro": "Muddy boot prints crossed the freshly scrubbed floor of the Quill inn. Each guest came in from a walk at a different hour and ordered one drink by the fire.",
        "question": "The muddy prints were made at {item}. Which guest made them?",
        "cats": [
            {"name": "Came in", "items": ["4 pm", "5 pm", "6 pm", "7 pm", "8 pm"], "phrase": "the guest who came in at {}", "ordered": True,
             "sentences": {"before": "{A} came in earlier than {B}.",
                           "next": "{A} and {B} came in an hour apart.",
                           "notnext": "{A} and {B} did not come in an hour apart."}},
            {"name": "Guest", "items": ["Rupert", "Florence", "Ivo", "Mabel", "Cyril"], "phrase": "{}"},
            {"name": "Walk", "items": ["river", "woods", "hill", "mill", "farm"], "phrase": "the guest who walked to the {}"},
            {"name": "Drink", "items": ["cocoa", "cider", "tea", "coffee", "lemonade"], "phrase": "the guest who ordered {}"},
        ]},
    "The Wrong Parcel": {
        "intro": "A parcel for the vicar went home with the wrong person from the village post office. Each villager called in at a different time this morning.",
        "question": "The vicar's parcel was handed over at {item}. Who took it home?",
        "cats": [
            {"name": "Called", "items": ["9:00", "9:15", "9:30", "9:45", "10:00"], "phrase": "the villager who called at {}", "ordered": True,
             "sentences": {"before": "{A} called in earlier than {B}.",
                           "next": "{A} and {B} called in fifteen minutes apart.",
                           "notnext": "{A} and {B} did not call in fifteen minutes apart."}},
            {"name": "Villager", "items": ["Nell", "Arthur", "Rosalind", "Bertie", "Agnes"], "phrase": "{}"},
            {"name": "Errand", "items": ["stamps", "a letter", "a postcard", "a newspaper", "seeds"], "phrase": "the one who came for {}"},
            {"name": "Dog", "items": ["spaniel", "terrier", "collie", "poodle", "beagle"], "phrase": "the owner of the {}"},
        ]},
    "The Flower Show Ribbon": {
        "intro": "The first prize ribbon at the flower show turned up under the wrong table. Each gardener stood at one numbered table and showed one type of flower.",
        "question": "The ribbon was found under Table {item}. Whose table was it?",
        "cats": [
            {"name": "Table", "items": ["1", "2", "3", "4", "5"], "phrase": "the gardener at Table {}", "ordered": True,
             "sentences": {"before": "{A} stood at a lower numbered table than {B}.",
                           "next": "{A} and {B} stood at tables next to each other.",
                           "notnext": "{A} and {B} did not stand at tables next to each other."}},
            {"name": "Gardener", "items": ["Hattie", "Cyril", "Edith", "Wilfred", "Florence"], "phrase": "{}"},
            {"name": "Flower", "items": ["roses", "dahlias", "sweet peas", "pansies", "lilies"], "phrase": "the one showing {}"},
            {"name": "Vase", "items": ["glass", "jug", "tin", "china", "jam jar"], "phrase": "the one using the {} vase"},
        ]},
}

KIDS = {
    "The Swapped Sign": {
        "intro": "Somebody swapped the sign on the clubhouse door. Each club member arrived on a different day this week.",
        "question": "The sign was swapped on {item}. Who arrived that day?",
        "cats": [
            {"name": "Day", "items": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "phrase": "the {} visitor", "ordered": True,
             "sentences": {"before": "{A} came earlier in the week than {B}.",
                           "next": "{A} and {B} came on days next to each other.",
                           "notnext": "{A} and {B} did not come on days next to each other."}},
            {"name": "Member", "items": ["Pip", "Rosa", "Theo", "June", "Milo"], "phrase": "{}"},
            {"name": "Snack", "items": ["apples", "crackers", "grapes", "popcorn", "carrots"], "phrase": "the one who brought {}"},
        ]},
    "The Pet Parade": {
        "intro": "Children walked their pets in the town parade. One pet slipped its lead and ran off with the judge's hat.",
        "question": "The hat thief walked {item} in line. Whose pet was it?",
        "cats": [
            {"name": "Place", "items": ["1st", "2nd", "3rd", "4th", "5th"], "phrase": "the child who walked {} in line", "ordered": True,
             "sentences": {"before": "{A} walked ahead of {B}.",
                           "next": "{A} and {B} walked next to each other in line.",
                           "notnext": "{A} and {B} did not walk next to each other in line."}},
            {"name": "Child", "items": ["Noah", "Ella", "Sam", "Zoe", "Max"], "phrase": "{}"},
            {"name": "Pet", "items": ["cat", "dog", "goat", "rabbit", "pony"], "phrase": "the child with the {}"},
        ]},
    "Lost at Space Camp": {
        "intro": "At space camp, a model rocket went missing from the launch table. Each camper had a turn at the table on a different day.",
        "question": "The rocket vanished on {item}. Which camper had a turn that day?",
        "cats": [
            {"name": "Day", "items": ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5"], "phrase": "the camper on {}", "ordered": True,
             "sentences": {"before": "{A} had a turn earlier than {B}.",
                           "next": "{A} and {B} had turns on days next to each other.",
                           "notnext": "{A} and {B} did not have turns on days next to each other."}},
            {"name": "Camper", "items": ["Rhea", "Jonas", "Priya", "Eli", "Tess"], "phrase": "{}"},
            {"name": "Planet", "items": ["Mars", "Venus", "Saturn", "Jupiter", "Neptune"], "phrase": "the camper who painted {}"},
        ]},
    "The Missing Trophy": {
        "intro": "The spelling bee trophy vanished from the school hall. Each child practiced on the stage at a different time on Saturday.",
        "question": "The trophy vanished during the {item} practice. Who was on stage?",
        "cats": [
            {"name": "Practice", "items": ["9 am", "10 am", "11 am", "noon", "1 pm"], "phrase": "the child who practiced at {}", "ordered": True,
             "sentences": {"before": "{A} practiced earlier than {B}.",
                           "next": "{A} and {B} practiced an hour apart.",
                           "notnext": "{A} and {B} did not practice an hour apart."}},
            {"name": "Child", "items": ["Lucy", "Omar", "Bea", "Finn", "Iris"], "phrase": "{}"},
            {"name": "Word", "items": ["rhythm", "island", "castle", "knight", "yacht"], "phrase": "the one who spelled {}"},
        ]},
    "The Muddy Soccer Ball": {
        "intro": "A muddy soccer ball smashed a flowerpot by the school gate. Each player kicked a ball against the wall at a different time after school.",
        "question": "The pot broke at {item}. Who was kicking the ball then?",
        "cats": [
            {"name": "Time", "items": ["3:00", "3:10", "3:20", "3:30", "3:40"], "phrase": "the player at {}", "ordered": True,
             "sentences": {"before": "{A} played earlier than {B}.",
                           "next": "{A} and {B} played ten minutes apart.",
                           "notnext": "{A} and {B} did not play ten minutes apart."}},
            {"name": "Player", "items": ["Ada", "Leo", "Kit", "Nia", "Ravi"], "phrase": "{}"},
            {"name": "Shirt", "items": ["red", "blue", "green", "orange", "white"], "phrase": "the player in the {} shirt"},
        ]},
}
