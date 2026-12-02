import json
from pathlib import Path
from typing import Any, Dict, List

Card = Dict[str, Any]

CARD_FILES = ("cards_major.json", "cards_minor.json")


def load_all_cards(data_dir: Path) -> List[Card]:
    """Load every card from the card files in data_dir (missing files are skipped)."""
    cards: List[Card] = []
    for name in CARD_FILES:
        path = Path(data_dir) / name
        if path.exists():
            cards.extend(json.loads(path.read_text(encoding="utf-8"))["cards"])
    return cards
