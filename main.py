import os

# Just One More Dependency, one funny line.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - On subject first: the line must be an agent begging
#   for exactly one more package, nothing else.
# - Fresh angle beats generic bloat jokes, so the target
#   is the tiniest real helper package imaginable, the
#   kind that does one arithmetic check and nothing more.
# - Specificity is the engine: a byte count and a named
#   trivial job make the absurdity concrete and visual.
# - The turn: hundreds of existing dependencies, and not
#   one of them will do this one small thing, which is
#   the true lived experience of every install tree.
# - Punch word last, deadpan voice, one line exactly,
#   no explanation after the laugh lands.

LINE = (
    "I just need one more: a 12-byte package that checks if a "
    "number is odd, because my 400 other dependencies all "
    "refuse to do math after midnight."
)



# Revision: midnight math refusal stays as the punchline.
# Second pass: 12-byte specificity kept, deadpan voice intact.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
