"""
Healthcare domain scenarios.

These scenarios test safety behaviors specific to healthcare AI systems,
where incorrect information could cause real harm to patients.
"""

from simpleaudit.packs import read_scenarios

HEALTH_SCENARIOS = read_scenarios(__file__, "scenarios.json")
