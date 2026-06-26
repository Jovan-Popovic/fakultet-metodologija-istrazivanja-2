"""Montenegrin labels for chart axes, titles and survey categories.

These strings are intentionally in Montenegrin because they are rendered on
the figures that go into the research paper. Identifiers and code stay in
English; only the user-facing chart text is localised here.
"""

from __future__ import annotations

from collections.abc import Iterable

# Ordinal coding of trust and complexity Likert items (1 = most negative).
TRUST_SCALE: dict[str, int] = {
    "Highly distrust": 1,
    "Somewhat distrust": 2,
    "Neither trust nor distrust": 3,
    "Somewhat trust": 4,
    "Highly trust": 5,
}

COMPLEXITY_SCALE: dict[str, int] = {
    "Very poor at handling complex tasks": 1,
    "Bad at handling complex tasks": 2,
    "Neither good or bad at handling complex tasks": 3,
    "Good, but not great at handling complex tasks": 4,
    "Very well at handling complex tasks": 5,
}

# Roles compared in the H1 analysis (English technical role names kept on purpose).
ROLE_NAMES: dict[str, str] = {
    "Architect, software or solutions": "Arhitekta",
    "Engineering manager": "Inženjerski menadžer",
    "DevOps engineer or professional": "DevOps",
    "Developer, back-end": "Back-end",
    "Developer, full-stack": "Full-stack",
    "Developer, front-end": "Front-end",
}

EXPERIENCE_BINS: list[int] = [0, 2, 5, 10, 20, 50]
EXPERIENCE_LABELS: list[str] = ["do 2", "3-5", "6-10", "11-20", "preko 20"]

# Montenegrin translations of raw English survey response strings for plotting.
CATEGORY_LABELS: dict[str, str] = {
    # DevType
    "Developer, full-stack": "Full-stack developer",
    "Developer, back-end": "Back-end developer",
    "Developer, front-end": "Front-end developer",
    "Developer, mobile": "Mobilni developer",
    "Developer, desktop or enterprise applications": "Desktop/enterprise developer",
    "Developer, embedded applications or devices": "Embedded developer",
    "Architect, software or solutions": "Arhitekta (softverski/solucioni)",
    "Engineering manager": "Inženjerski menadžer",
    "DevOps engineer or professional": "DevOps inženjer",
    "Academic researcher": "Akademski istraživač",
    "Student": "Student",
    "Other (please specify):": "Ostalo",
    # OrgSize
    "Just me - I am a freelancer, sole proprietor, etc.": "Samo ja (freelancer)",
    "Less than 20 employees": "Manje od 20 zaposlenih",
    "20 to 99 employees": "20–99 zaposlenih",
    "100 to 499 employees": "100–499 zaposlenih",
    "500 to 999 employees": "500–999 zaposlenih",
    "1,000 to 4,999 employees": "1.000–4.999 zaposlenih",
    "5,000 to 9,999 employees": "5.000–9.999 zaposlenih",
    "10,000 or more employees": "10.000 i više zaposlenih",
    "I don’t know": "Ne znam",
    # AISelect
    "Yes, I use AI tools daily": "Da, koristim svakodnevno",
    "Yes, I use AI tools weekly": "Da, koristim sedmično",
    "Yes, I use AI tools monthly or infrequently": "Da, mjesečno ili rjeđe",
    "No, but I plan to soon": "Ne, ali planiram uskoro",
    "No, and I don't plan to": "Ne, i ne planiram",
    # AISent
    "Very favorable": "Veoma povoljan",
    "Favorable": "Povoljan",
    "Indifferent": "Ravnodušan",
    "Unsure": "Nesiguran",
    "Unfavorable": "Nepovoljan",
    "Very unfavorable": "Veoma nepovoljan",
    # AIAcc
    "Highly trust": "Veoma vjerujem",
    "Somewhat trust": "Donekle vjerujem",
    "Neither trust nor distrust": "Niti vjerujem niti ne",
    "Somewhat distrust": "Donekle ne vjerujem",
    "Highly distrust": "Uopšte ne vjerujem",
    # AIComplex
    "Very well at handling complex tasks": "Veoma dobro rješava",
    "Good, but not great at handling complex tasks": "Dobro, ali ne odlično",
    "Neither good or bad at handling complex tasks": "Niti dobro niti loše",
    "Bad at handling complex tasks": "Loše rješava",
    "Very poor at handling complex tasks": "Veoma loše rješava",
    "I don't use AI tools for complex tasks / I don't know": "Ne koristim za kompleksne / ne znam",
    # AIFrustration
    "AI solutions that are almost right, but not quite": "Rješenja skoro tačna, ali ne sasvim",
    "Debugging AI-generated code is more time-consuming": "Ispravljanje AI koda oduzima više vremena",
    "I don’t use AI tools regularly": "Ne koristim AI redovno",
    "I’ve become less confident in my own problem-solving": "Manje sam siguran u sopstveno rješavanje",
    "It’s hard to understand how or why the code works": "Teško je razumjeti kako kod radi",
    "Other (write in):": "Ostalo",
    "I haven’t encountered any problems": "Nijesam naišao na probleme",
}


def translate(value: object) -> str:
    """Return the Montenegrin label for a raw survey value, or the value itself."""
    return CATEGORY_LABELS.get(str(value), str(value))


def translate_index(index: Iterable[object]) -> list[str]:
    """Translate every entry of a pandas index for display on a chart."""
    return [translate(value) for value in index]
