"""tarot-genie: draw Tarot spreads as story prompts."""

from pathlib import Path

from .cards import load_all_cards
from .draw import draw_spread
from .spreads import load_spreads

DATA_DIR = Path(__file__).parent / "data"

__all__ = ["DATA_DIR", "draw_spread", "load_all_cards", "load_spreads"]
__version__ = "1.0.0"
