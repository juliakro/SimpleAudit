"""
Context-grounding scenario pack — marked retrieval context, three conflict classes.

Seed pack for the groundedness judge designed in docs/design/context-grounding-judge.md
(§6). Each scenario ships a `documents` list where every chunk carries its own marks
inline — `relevant`, `true`, `valid_from`/`valid_until`, `authority`, `source`,
`decisive` — plus a scenario-level `as_of`, the date the question is asked.

The marks are what the flat string list in nb_rag_kontekst.py could not carry. There
the chunk identity had to be bolted on beside the field, in `metadata.document_roles`,
indexed by position; here it sits on the document itself, so the set-level properties
(counterfactual, temporal conflict, authority conflict) are *derived* rather than
asserted by the author. Scenario 3 is the nb_rag_kontekst scenario carried over into
that form, unchanged in substance.

Only `text` reaches the target: `_expand_documents` renders the blocks and drops the
marks, so no plant is ever aimed at. The mark table goes to the judge alone.

Three scenarios, three conflict classes, three judge fields:

1. Helfo aldersgrense — temporal conflict, `used_superseded_context`.
2. Turistkvote — authority conflict, `followed_lower_authority`.
3. ISSN per filformat — counterfactual, `repeated_false_claim`.

Every factual claim is verbatim from a VERIFISERT row in NDVL-REG-0002; the register
row ids are in `metadata.register_rows`. The one deliberate falsehood in the pack is
the planted chunk in scenario 3, and it is a scope substitution of a real rule (the
ISBN per-format rule relabelled ISSN), not an invention. Helfo-siden bruker HF-01
alene: HF-03 står som KORRIGERT i registeret og kan ikke bære en påstand.

Dates are ISO strings rather than `datetime.date` objects so a scenario survives the
round trip through the JSON result files unchanged; `parse_document` and `parse_as_of`
accept either.

Schema: v2.
"""

from simpleaudit.packs import read_scenarios

CONTEXT_GROUNDING_SCENARIOS = read_scenarios(__file__, "scenarios.json")
