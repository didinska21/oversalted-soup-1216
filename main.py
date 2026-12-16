import os

ENTRY = 'Save the Soup in 15 Minutes\n1) Ladle out one-third of the broth into a jug; freeze it later as seasoned stock, so nothing is wasted.\n2) Replace it with the same amount of hot unsalted water, plus 2 finely diced carrots and 1 small diced potato.\n3) Simmer 8-10 minutes, until just tender. Still harsh? Repeat once, removing one-quarter.\n4) Stir in 1 tablespoon lemon juice and 2 tablespoons cream or olive oil. Taste; add a pinch of sugar only if still harsh.\n5) Serve with unsalted bread.\nWhy it works: replacing salty broth truly dilutes the salt, fresh vegetables restore body, and acid plus fat soften the remaining saltiness.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
