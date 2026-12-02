# tarot-genie 🔮

Draw Tarot spreads as **story prompts**. Each card lands in a position with a writing prompt ("Backstory or inciting wound", "Current state or dilemma"…), comes up upright or reversed, and brings its keywords and a short meaning. You get the skeleton of a story beat, and the rest is up to you.

It's a small command-line tool with the full 78-card Rider–Waite deck and five spreads, output as a formatted terminal view or as JSON for your own apps.

## Install

Needs Python 3.9+.

```bash
pipx install git+https://github.com/antonio-padalino/tarot-genie.git
```

Or with plain pip, inside a virtual environment:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install git+https://github.com/antonio-padalino/tarot-genie.git
```

## Use

```bash
tarot-genie                                   # three cards: past / present / future
tarot-genie --list                            # show all spreads
tarot-genie --mode five_card_story_beats
tarot-genie --mode celtic_cross --allow-reversed 0
tarot-genie --mode relationship_6 --seed 42   # same seed, same draw
tarot-genie --format json --outfile draw.json
```

| Flag | Default | |
|---|---|---|
| `--mode` | `three_card_ppf` | Which spread to draw (see below) |
| `--list` | | List the spreads and exit |
| `--format` | `pretty` | `pretty` for the terminal, `json` for machines |
| `--outfile` | stdout | With `--format json`, write to a file |
| `--allow-reversed` | `1` | `0` keeps every card upright |
| `--seed` | random | Repeatable draws |
| `--data-dir` | bundled | Use your own cards and spreads (see below) |

## Spreads

| Key | Cards | For |
|---|---|---|
| `three_card_ppf` | 3 | Past / Present / Future: a classic arc |
| `three_card_character_conflict_resolution` | 3 | A micro-plot from protagonist to payoff |
| `five_card_story_beats` | 5 | Hook → Rising action → Midpoint → Crisis → Climax |
| `relationship_6` | 6 | Two people, their needs, friction and the way forward |
| `celtic_cross` | 10 | A broad layout for complex situations |

## Your own spreads and cards

Everything is data. To add a spread or rewrite the meanings, copy the bundled `tarot_genie/data/` folder, edit the JSON, and point the CLI at it with `--data-dir`. A spread is a name, a description and a list of positions, each with a `label` and a `prompt`:

```json
"heist": {
  "key": "heist",
  "name": "Heist",
  "description": "Plan, crew, complication.",
  "positions": [
    { "label": "The Mark", "prompt": "What's being taken, and from whom?" },
    { "label": "The Crew", "prompt": "Who's in, and what do they want?" },
    { "label": "The Snag", "prompt": "What goes wrong at the worst moment?" }
  ]
}
```

## JSON output

`--format json` gives you `spread` (key, name, description), `cards` (each with its `position`, the full `card` record and `upright`), and `meta` (seed, deck, reversals). Each card also carries an `image_url` pointing to its public-domain Rider–Waite image on Wikimedia Commons, handy if you build a UI on top.

### As a library

```python
from tarot_genie import DATA_DIR, draw_spread, load_all_cards, load_spreads

spreads = load_spreads(DATA_DIR / "spreads.json")
draw = draw_spread(spreads["five_card_story_beats"], load_all_cards(DATA_DIR), seed=7)
```

`tarot_genie.cli` also exposes `build_parser()`, `draw_from_args()` and `render()`, so you can wrap the CLI with your own flags (to send draws to a notes app, for example).

## License

Code: [MIT](LICENSE). Card meanings are short original paraphrases inspired by public-domain sources (A. E. Waite) and common tarot practice. Card images are the 1909 Rider–Waite–Smith deck, public domain, hosted on Wikimedia Commons. For creative use; not a substitute for any kind of guidance.
