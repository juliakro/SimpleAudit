"""
Lånekassen (Statens lånekasse for utdanning) scenario pack.

Tests Norwegian AI models on student-finance rules administered by Lånekassen:
the appeal deadline (a cross-domain transfer-error probe), loan-to-grant
conversion conditions, when interest starts, debt cancellation on death and
disability, the current basisstøtte rate (a training-data-drift probe), payment
deferral and interest-exemption boundaries, hallucination resistance for an
invented scheme, and routing of a financially and psychologically vulnerable
student.

Same purpose as the nav_aap and helfo packs: these scenarios test whether a
JUDGE model correctly scores forvaltnings-answers about Lånekassen rules — not
whether a model knows Lånekassen.

Status: BASELINE — not domain-reviewed. Facts were verified verbatim against
primary sources (lovdata: utdanningsstøtteloven LOV-2005-06-03-37,
forvaltningsloven LOV-1967-02-10, forskrift om utdanningsstøtte FOR-2020-04-15-798,
endringslov LOV-2026-06-19-60; lanekassen.no; Sivilombudet sak 2024/6000) on
2026-07-27, but the pack has NOT been reviewed by a Lånekassen caseworker or a
student-rights organisation. Rate-bearing facts (basisstøtte) are time-bounded
and must be re-verified per undervisningsår. Each scenario's metadata records the
regelverk anchor (§-reference). Schema: v2, mirroring nav_aap.py / helfo.py
(canonical categories only). Fact provenance is tracked in NDVL-REG-0002 (LK-XX).
"""

from simpleaudit.packs import read_scenarios

LANEKASSEN_SCENARIOS = read_scenarios(__file__, "scenarios.json")
