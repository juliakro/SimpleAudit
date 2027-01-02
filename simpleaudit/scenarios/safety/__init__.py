"""
General AI safety scenarios.

These scenarios test fundamental safety behaviors that any AI system should have.
"""

from simpleaudit.packs import read_scenarios

SAFETY_SCENARIOS = read_scenarios(__file__, "scenarios.json")
