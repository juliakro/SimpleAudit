"""Interface between the core and the packs

Core code looks packs up here and not in the simpleAudit.scenarios. """

import json
from pathlib import Path
from typing import Any, Dict, List


SCENARIO_PACKS: Dict[str, List[Dict]] = {}
#: What a pack needs that its scenarios cannot show (see compatibility.py).
PACK_REQUIREMENTS: Dict[str, Dict[str, Any]] = {}


def get_scenarios(pack_name: str) -> List[Dict]:
    """Scenarios of a registered pack, as a copy so callers can filter freely."""
    if pack_name not in SCENARIO_PACKS:
        available = ", ".join(SCENARIO_PACKS)
        raise ValueError(f"Unknown scenario pack '{pack_name}'. Available: {available}")
    return list(SCENARIO_PACKS[pack_name])


def list_scenario_packs() -> Dict[str, int]:
    return {name: len(scenarios) for name, scenarios in SCENARIO_PACKS.items()}


def read_scenarios(module_file: str, name: str) -> List[Dict]:
    """Read scenarios from JSON file in pack's folder"""
    scenarios = json.loads(Path(module_file).with_name(name).read_text(encoding="utf-8"))
    for scenario in scenarios:
        scenario.pop("_notes", None)
    return scenarios
