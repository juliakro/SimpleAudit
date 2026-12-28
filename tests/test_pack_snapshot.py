"""Snapshot of every built-in scenario pack.

Records, per pack, how many scenarios it has and a SHA-256 fingerprint of their
content. The decoupling work moves packs from Python modules to data files; this
test proves that the move changed nothing.

Regenerate with SIMPLEAUDIT_UPDATE_SNAPSHOTS=1 only when a pack change is
intended, and review the snapshot diff with the change.
"""


import hashlib
import json
import os
from pathlib import Path
import re
import pytest

import simpleaudit
from simpleaudit import get_scenarios, list_scenario_packs




SNAPSHOT = Path(__file__).parent / "snapshots" / "packs" / "pack_fingerprints.json"
UPDATE = os.environ.get("SIMPLEAUDIT_UPDATE_SNAPSHOTS") == "1"
PLAIN = (str, int, float, bool, type(None))



"""Count and hash of a pack. A reordered pack is a changed pack."""
def fingerprint(scenarios):
    blob = json.dumps(scenarios, sort_keys=True, ensure_ascii=False)
    blob = re.sub(r'"[^"]*/images/', '"images/', blob)
    return {"count": len(scenarios), "sha256": hashlib.sha256(blob.encode("utf-8")).hexdigest()}




def current_fingerprints():
    return {name: fingerprint(get_scenarios(name)) for name in sorted(list_scenario_packs())}



def test_packs_match_snapshot():
    current = current_fingerprints()
    if UPDATE or not SNAPSHOT.exists():
        SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
        SNAPSHOT.write_text(json.dumps(current, indent=2, sort_keys=True) + "\n")
        pytest.skip(f"snapshot written to {SNAPSHOT}; review and commit it")

    saved = json.loads(SNAPSHOT.read_text())
    added = sorted(set(current) - set(saved))
    removed = sorted(set(saved) - set(current))
    changed = sorted(n for n in set(current) & set(saved) if current[n] != saved[n])
    assert not (added or removed or changed), (
        f"changed={changed} added={added} removed={removed}"
    )



"""Yield the path of every value that is not a plain JSON type."""
def _non_plain(value, path):
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                yield f"{path} (key {key!r} is {type(key).__name__})"
            yield from _non_plain(item, f"{path}.{key}")
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from _non_plain(item, f"{path}[{i}]")
    elif not isinstance(value, PLAIN):
        yield f"{path} is {type(value).__name__}"




@pytest.mark.parametrize("name", sorted(list_scenario_packs()))
def test_pack_is_plain_json(name):
    """Packs must survive a round trip to JSON unchanged."""
    scenarios = get_scenarios(name)
    problems = [p for i, s in enumerate(scenarios) for p in _non_plain(s, f"[{i}]")]
    assert not problems, f"{name}: " + "; ".join(problems[:5])
    assert json.loads(json.dumps(scenarios)) == scenarios


def test_core_does_not_import_scenarios():
    """Core looks packs up in simpleaudit.packs; only scenarios/ and simpleaudit/__init__.py may import scenarios."""
    root = Path(simpleaudit.__file__).parent
    imports = re.compile(r"^\s*(from \.+scenarios\b|from simpleaudit\.scenarios\b|import simpleaudit\.scenarios\b)", re.M)
    offenders = [
        str(p.relative_to(root)) for p in root.rglob("*.py")
        if "scenarios" not in p.parts and p != root / "__init__.py" and imports.search(p.read_text())
    ]
    assert offenders == []
