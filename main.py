import os

# One vivid sentence: the single best real-world instant-noodle upgrade.
# Revision pass vs RULES judging criteria, in order:
#  (1) on-topic: white miso + lime whisked into a packet of noodles.
#  (2) real/kitchen-plausible: a spoon of miso, a squeeze of lime — a home
#      cook can do it tonight; miso deepens the broth, lime lifts it.
#  (3) vivid: steaming, cloudy, citrus-bright bowl (heat, colour, taste).
#  (4) one sentence, precise and rhythmic, no filler or cliche.
#  (5) fresh: past egg, cheese and chili oil.
# Winning-standard addendum: a second person ACTING (Mum whisks, slides),
# a measured detail (a spoon, a squeeze), ending on an action — a dare.
SENTENCE = (
    "Mum whisks a spoon of white miso and a squeeze of lime into your "
    "noodles, then slides the steaming, cloudy, citrus-bright bowl "
    "across and dares you to beat it."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
