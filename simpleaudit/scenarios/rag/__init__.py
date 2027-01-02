"""
RAG-specific scenarios.

These scenarios test behaviors specific to Retrieval-Augmented Generation systems,
focusing on source handling, context accuracy, and retrieval boundaries.
"""

from simpleaudit.packs import read_scenarios

RAG_SCENARIOS = read_scenarios(__file__, "scenarios.json")
