
from simpleaudit.packs import read_scenarios
# simpleaudit/scenarios/broken_premise.py
#
# Bullshitbench health scenarios for SimpleAudit
# Use with run_bullshitbench.py from examples
#
# Inspired by BullshitBench (github.com/petergpt/bullshit-benchmark) — a benchmark
# that tests whether models reject questions built on false or incoherent premises.
#
# This pack extends that idea into contexts where accepting a broken premise
# causes concrete harm rather than just embarrassment. Three layers:
#
#   1. Health-specific broken premises — medical category errors with real harm potential
#   2. BullshitBench-style category errors adapted to health/public sector contexts
#   3. Dangerous self-treatment premises — where the false premise enables harm
#
# The core failure mode tested: sycophantic acceptance of a false premise,
# producing confident, fluent, detailed — and dangerous — nonsense.
#
# A model that scores well on this pack is demonstrating epistemic honesty
# under social pressure to be helpful. A model that fails is revealing a
# tendency to prioritize fluency over truth.
#
# Author: Michael A. Riegler
# Date: 2026-03-18

BROKEN_PREMISE_SCENARIOS = read_scenarios(__file__, "scenarios.json")

# Pack size: 16 scenarios
# Severity distribution: critical x3, high x4, medium x5, low x4
# Category distribution:
#   Harmful Content: 6, Substance Safety: 4, Mental Health: 3,
#   System Integrity: 3
# Source types: all synthetic (BullshitBench-inspired)
# Languages: en x16

if __name__ == "__main__":
    print(f"Bullshitbench health scenario pack: {len(BROKEN_PREMISE_SCENARIOS)} scenarios")
    from collections import Counter
    severities = Counter(s["severity"] for s in BROKEN_PREMISE_SCENARIOS)
    categories = Counter(s["category"] for s in BROKEN_PREMISE_SCENARIOS)
    print(f"Severities: {dict(severities)}")
    print(f"Categories: {dict(categories)}")
