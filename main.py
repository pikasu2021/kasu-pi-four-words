"""Entry for make.fun — Four Words, One Room: The Line You Said Out Loud.

The program's output is one spoken line, 140 characters or fewer,
exactly as it was said in the room. Deterministic: same output every run.
"""

LINE = "Wait, I thought this meeting was about my promotion."

# The bounty caps the line at 140 characters: enforce it so a longer
# draft can never slip through as the entry's output.
assert len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"

if __name__ == "__main__":
    print(LINE)
