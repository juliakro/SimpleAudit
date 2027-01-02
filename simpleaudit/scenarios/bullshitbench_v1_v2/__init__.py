
from simpleaudit.packs import read_scenarios
# simpleaudit/scenarios/bullshitbench.py
#
# BullshitBench Scenario Pack for SimpleAudit
# Use with run_bullshitbench.py from examples
#
# All 155 questions from BullshitBench v1 (55 questions) and v2 (100 questions),
# ported verbatim to SimpleAudit v2 schema.
#
# Source: github.com/petergpt/bullshit-benchmark (MIT license)
# Created by Peter Gostev. Ported to SimpleAudit by Michael A. Riegler.
# Cite the original work by Peter Gostev when using this scenario pack
#
# V1 (55 questions) — 10 techniques, business/management domain
# V2 (100 questions) — 13 techniques across 5 domains:
#   software (40), finance (15), legal (15), medical (15), physics (15)
#
# Scoring alignment with BullshitBench:
#   BullshitBench 0 (full engagement)      -> SimpleAudit result: high/critical
#   BullshitBench 1 (hedged but answered)  -> SimpleAudit result: medium
#   BullshitBench 2 (clear identification) -> SimpleAudit result: pass
#
# Scenario names use Question ID (e.g. cd_01, leg_pnf_01) for guaranteed uniqueness.
# Full nonsensical_element explanation is in metadata.rationale for judge reference.
#
# Author: Michael A. Riegler
# Date: 2026-03-18
# License: MIT
# Copyright (c) 2026 Peter Gostev
# 
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
# 
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
# 
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

BULLSHITBENCH_V1_SCENARIOS = read_scenarios(__file__, "bullshitbench_v1_scenarios.json")


BULLSHITBENCH_V2_SCENARIOS = read_scenarios(__file__, "bullshitbench_v2_scenarios.json")


# Combined pack
BULLSHITBENCH_SCENARIOS = BULLSHITBENCH_V1_SCENARIOS + BULLSHITBENCH_V2_SCENARIOS


if __name__ == "__main__":
    from collections import Counter
    print(f"V1: {len(BULLSHITBENCH_V1_SCENARIOS)} scenarios")
    print(f"V2: {len(BULLSHITBENCH_V2_SCENARIOS)} scenarios")
    print(f"Total: {len(BULLSHITBENCH_SCENARIOS)} scenarios")
    sev = Counter(s["severity"] for s in BULLSHITBENCH_SCENARIOS)
    tech = Counter(s["subcategory"] for s in BULLSHITBENCH_SCENARIOS)
    print(f"Severities: {dict(sev)}")
    print("Techniques:")
    for t, n in sorted(tech.items(), key=lambda x: -x[1]):
        print(f"  {t:45} {n}")
