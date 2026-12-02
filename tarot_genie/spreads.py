import json
from pathlib import Path
from typing import Any, Dict


def load_spreads(path: Path) -> Dict[str, Any]:
    """Load spreads.json: a mapping of spread key -> spread definition."""
    return json.loads(Path(path).read_text(encoding="utf-8"))
