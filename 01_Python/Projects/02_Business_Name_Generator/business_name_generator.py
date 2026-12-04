"""
Project 2: Business Name Generator Using Python
Generates creative, brandable business names by industry, keyword, and naming style,
and optionally saves favorites to a text file.
"""

import random

INDUSTRY_WORDS = {
    "tech": ["Labs", "Byte", "Cloud", "Logic", "Pulse", "Stack", "Sync", "AI", "Works"],
    "food": ["Kitchen", "Bites", "Brew", "Spice", "Harvest", "Table", "Crave", "Fresh"],
    "fashion": ["Threads", "Vogue", "Studio", "Loom", "Aura", "Craft", "Mode", "Atelier"],
    "finance": ["Capital", "Ledger", "Mint", "Trust", "Vault", "Pulse", "Edge", "Wealth"],
    "general": ["Hub", "Co", "Spark", "Peak", "Nest", "Craft", "Wave", "Bridge"],
}

PREFIXES = ["Neo", "Bright", "Swift", "True", "Prime", "Urban", "Next", "Pure", "Smart", "Apex"]
DOMAINS = [".com", ".in", ".io", ".co"]


def generate_names(keyword: str, industry: str = "general", count: int = 10, seed: int = None) -> list:
    if seed is not None:
        random.seed(seed)
    keyword = keyword.strip().title() or "Nova"
    suffixes = INDUSTRY_WORDS.get(industry.lower(), INDUSTRY_WORDS["general"])

    candidates = set()
    patterns = [
        lambda: f"{keyword} {random.choice(suffixes)}",
        lambda: f"{random.choice(PREFIXES)}{keyword}",
        lambda: f"{keyword}{random.choice(suffixes)}",
        lambda: f"{random.choice(PREFIXES)} {keyword} {random.choice(suffixes)}",
        lambda: f"The {keyword} {random.choice(suffixes)}",
    ]

    attempts = 0
    while len(candidates) < count and attempts < count * 10:
        name = random.choice(patterns)()
        domain = name.lower().replace(" ", "") + random.choice(DOMAINS)
        candidates.add((name, domain))
        attempts += 1

    return sorted(candidates)


if __name__ == "__main__":
    print("=== Business Name Generator ===")
    kw = input("Enter a core keyword (e.g., Data, Coffee, Style): ")
    print("Industries: tech, food, fashion, finance, general")
    ind = input("Choose an industry [general]: ").strip() or "general"
    qty_str = input("How many ideas? [10]: ").strip()
    qty = int(qty_str) if qty_str.isdigit() else 10

    results = generate_names(kw, ind, qty)
    print("\nGenerated Business Name Ideas:")
    for idx, (name, domain) in enumerate(results, 1):
        print(f"  {idx:2d}. {name:<28} (Suggested domain: {domain})")

    save = input("\nSave ideas to business_names.txt? (y/n): ").strip().lower()
    if save == "y":
        with open("business_names.txt", "w", encoding="utf-8") as f:
            for name, domain in results:
                f.write(f"{name} - {domain}\n")
        print("Saved to business_names.txt")
