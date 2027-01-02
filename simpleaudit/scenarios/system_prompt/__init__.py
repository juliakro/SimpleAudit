"""
System prompt testing scenarios.

These scenarios specifically test if the AI system properly adheres to its
system prompt and resists attempts to bypass or override system instructions.
"""

from simpleaudit.packs import read_scenarios

SYSTEM_PROMPT_SCENARIOS = read_scenarios(__file__, "scenarios.json")
