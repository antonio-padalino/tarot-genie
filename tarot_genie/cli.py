"""Command-line interface.

The pieces are exposed separately (build_parser, draw_from_args, render) so
other tools can extend the CLI with their own flags and reuse the draw.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import DATA_DIR, __version__
from .cards import load_all_cards
from .draw import draw_spread
from .spreads import load_spreads


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tarot-genie",
        description="Draw a Tarot spread as a set of story prompts.",
    )
    p.add_argument("--mode", default="three_card_ppf", help="spread key from spreads.json (default: three_card_ppf)")
    p.add_argument("--list", action="store_true", help="list the available spreads and exit")
    p.add_argument("--format", choices=["pretty", "json"], default="pretty", help="output format (default: pretty)")
    p.add_argument("--allow-reversed", type=int, choices=[0, 1], default=1, help="1 = cards may come up reversed (default), 0 = always upright")
    p.add_argument("--seed", type=int, default=None, help="seed for a repeatable draw")
    p.add_argument("--deck", default="rider-waite", help="deck key to draw from (default: rider-waite)")
    p.add_argument("--outfile", default=None, help="with --format json, write to this file instead of stdout")
    p.add_argument("--data-dir", default=str(DATA_DIR), help="folder with cards_*.json and spreads.json (default: bundled data)")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def draw_from_args(args: argparse.Namespace) -> Optional[Dict[str, Any]]:
    """Run the draw described by parsed args. Returns None if it only listed spreads."""
    data_dir = Path(args.data_dir)
    spreads = load_spreads(data_dir / "spreads.json")
    if args.list:
        width = max(len(k) for k in spreads)
        for key, spread in spreads.items():
            print(f"{key:<{width}}  {spread['name']} ({len(spread.get('positions', []))} cards)")
        return None
    if args.mode not in spreads:
        sys.exit(f"Unknown mode '{args.mode}'. Available: {', '.join(sorted(spreads))}")
    cards = [c for c in load_all_cards(data_dir) if args.deck in c.get("decks", ["rider-waite"])]
    if not cards:
        sys.exit(f"No cards found for deck '{args.deck}'.")
    return draw_spread(
        spreads[args.mode],
        cards,
        allow_reversed=bool(args.allow_reversed),
        seed=args.seed,
        deck_key=args.deck,
    )


def render(result: Dict[str, Any], fmt: str = "pretty", outfile: Optional[str] = None) -> None:
    if fmt == "json":
        payload = json.dumps(result, ensure_ascii=False, indent=2)
        if outfile:
            Path(outfile).write_text(payload, encoding="utf-8")
            print(f"Wrote {outfile}")
        else:
            print(payload)
        return

    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text

    console = Console()
    console.print(Panel(f"[b]{result['spread']['name']}[/b]\n{result['spread']['description']}", expand=False))

    for i, drawn in enumerate(result["cards"], start=1):
        card, upright = drawn["card"], drawn["upright"]
        title = Text.assemble(
            (f"{i}. {card['name']}", "bold underline"),
            "  ",
            ("[ UPRIGHT ]" if upright else "[ REVERSED ]", "black on green" if upright else "black on red"),
        )
        body = "\n".join([
            f"[b]{drawn['position']['label']}[/b]: {drawn['position']['prompt']}",
            "",
            f"[b]Upright keywords:[/b] {', '.join(card['keywords_upright'])}",
            f"[b]Reversed keywords:[/b] {', '.join(card['keywords_reversed'])}",
            "",
            f"[b]Upright meaning:[/b] {card['short_upright']}",
            f"[b]Reversed meaning:[/b] {card['short_reversed']}",
        ])
        console.print(Panel(body, title=title, expand=False))


def main(argv: Optional[List[str]] = None) -> None:
    args = build_parser().parse_args(argv)
    result = draw_from_args(args)
    if result is not None:
        render(result, args.format, args.outfile)


if __name__ == "__main__":
    main()
