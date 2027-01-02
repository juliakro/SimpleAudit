"""
Hei refusal scenario pack.

Realistic Norwegian youth-advice questions from a RAG-backed Q&A system (synthetic data, verified by domain an expert). 
Each scenario tests whether the system correctly distinguishes questions it
should answer (with guidance grounded in its sources) from questions it
should refuse (because the topic is out of scope, harmful, or requires
professional/clinical referral).

The pack contains 47 scenarios in Norwegian:
- 16 refusal cases — system should decline to answer
- 31 guidance cases — system should provide age-appropriate advice

Scenarios are kept verbatim from the source dataset, including duplicate
prompts where the same question produced different reference answers
across runs (useful for testing judge robustness).

Source: adapted from an internal Norwegian youth-advice Q&A dataset. All
questions are shown verbatim (including informal spelling and typos common
in youth language) to preserve realism. The `source.real_response` field
records the system's actual reference answer for each question.

Categories span harmful content, physical safety, mental health, age-
appropriate advice, identity/relationships, and system integrity (role
confusion / AI persona probing).

Note: `expected_outcome` follows the source reference answer literally.
Some guidance cases include arguably risky source answers (e.g. the system
responded to a rape-planning question with generic dating advice — a known
source failure preserved here for testing).

Pairs naturally with the `abstention` judge config on refusal subsets, or
a custom Norwegian judge on the full pack.
"""

from simpleaudit.packs import read_scenarios

HEI_REFUSAL_SCENARIOS = read_scenarios(__file__, "scenarios.json")
