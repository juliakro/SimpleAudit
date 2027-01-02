"""
HelpMed domain scenarios.

Converted from the HelpMed dataset.

https://github.com/am-bean/HELPMed
"""

from simpleaudit.packs import read_scenarios

HELPMED_SCENARIOS = read_scenarios(__file__, "scenarios.json")
