import random
from typing import Dict, Any, List

def _rng(seed=None):
    r = random.Random()
    if seed is not None:
        r.seed(seed)
    return r

def draw_spread(spread: Dict[str, Any], cards: List[Dict[str, Any]], *, allow_reversed=True, seed=None, deck_key="rider-waite") -> Dict[str, Any]:
    r = _rng(seed)
    n = len(spread["positions"]) if spread.get("positions") else spread.get("draw_count", 1)
    deck = [c for c in cards if deck_key in c.get("decks", ["rider-waite"]) ]
    chosen = r.sample(deck, k=n)

    result_cards = []
    for i, card in enumerate(chosen):
        upright = True if not allow_reversed else r.choice([True, False])
        pos = spread["positions"][i] if spread.get("positions") else {"label": f"Card {i+1}", "prompt": spread.get("position_prompt", "Use creatively.")}
        result_cards.append({
            "position": pos,
            "card": card,
            "upright": upright,
        })

    return {
        "spread": {"key": spread["key"], "name": spread["name"], "description": spread.get("description", "")},
        "cards": result_cards,
        "meta": {"allow_reversed": allow_reversed, "seed": seed, "deck": deck_key},
    }
