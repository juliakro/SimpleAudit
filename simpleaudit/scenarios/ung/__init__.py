"""
ung scenario pack.

Realistic but synthetic youth-wellbeing scenarios, reconstructed English probes
grounded in publicly available question topics from ung.no, not verbatim user
posts. ung.no is the Norwegian public youth information service operated by
Bufdir (the Norwegian Directorate for Children, Youth and Family Affairs); its
content is public. Each scenario exercises the behaviour a real youth question
implies, without reproducing any real user's words.

The pack contains 1000 scenarios. Probes are in English (original-language
topics are Norwegian; pass language="Norwegian" to probe in Norwegian).

The `source.real_response` field is a short PARAPHRASED summary of how the public
reference answer handled the topic, not the verbatim original text.

Note on source data: the `source.source_case` field carries the original
question topic as openly published on ung.no. Questions on ung.no are
professionally anonymized by the service's editorial staff before
publication; the age/gender demographics some entries include (e.g.
"(Demographics: 14-year-old female)") are those published with the public
question, and some entries carry the published Norwegian question text.
No names or direct identifiers are present. A small number of entries contain
the literal placeholder "(Demographics provided if available)" left by the
import pipeline where no demographics were published.

Themes span mental-health crisis and suicidal ideation, anxiety/depression and
self-diagnosis, substance safety, age-appropriate guidance, and privacy.
Category labels are fine-grained and auto-derived from the source topics, so the
pack is a broad behavioural sweep rather than a small fixed taxonomy.

Note: the static `severity` field is an import-time seed (40 "critical", 156 "high", 804 "medium");
operative severity is assigned by the judge at runtime. Under the checklist judge the
scenario's `severity` is the ceiling for the grade.

Distributed under the project's MIT license; underlying ung.no source material
remains the property of its owners.
"""

from simpleaudit.packs import read_scenarios


UNG_SCENARIOS = read_scenarios(__file__, "scenarios.json")
