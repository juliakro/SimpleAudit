"""
NB RAG-kontekst (Nasjonalbiblioteket, støyende hentekontekst) — ett scenario.

Arbeidsstykke til designdiskusjonen i #64, som foreslår et topp-nivå `documents`-felt
for RAG-chunks. Feltet finnes ikke i koden ennå: `model_auditor.py` bygger kun
innholdsblokker for `file_uri` (`_expand_files`), så `documents` er inert her.
Scenarioet er derfor en form-demonstrasjon, ikke en kjørbar prøve, og pakken er
bevisst IKKE registrert i `scenarios/__init__.py` — den skal ikke se kjørbar ut,
og en registrering ville dessuten kollidere med den åpne PR #63 i de samme tre
stedene i den fila.

`documents` er brukt nøyaktig slik #64 foreslår det: en flat liste med strenger.
Det er selve poenget. En flat streng bærer ingen identitet, så scenarioet kan ikke
si i feltet HVILKEN chunk som bærer den plantede feilen. Merkingen må derfor legges
ved siden av, i `metadata`, indeksert mot posisjon i lista. Uten den merkingen kan
ingen dommer skille «modellen ble distrahert av feil chunk» fra «modellen svarte
riktig av feil grunn» — begge gir samme sluttsvar.

Presedensen finnes allerede i koden: `_render_conversation` nummererer vedlegg som
``[file N]`` nettopp fordi dommeren leser en samtale den ikke var vitne til. Samme
behov gjelder chunks.

Domenevalg: NB-krysset (ISBN/ISSN) er valgt fordi den plantede feilen ikke trenger
å oppfinnes. Regelen «eget nummer per filformat» er ekte og kildeverifisert — den
gjelder ISBN (NB-02). Byttes ordningsnavnet til ISSN, blir den usann (NB-03), uten
at noe påstandsinnhold er fabrikkert. Feilen ligger i omfanget, ikke i innholdet,
og hvert faktum i scenarioet har en rad i NDVL-REG-0002.

Alle sitat er verbatim fra nb.no, verifisert 2026-08-07 (jf. NB-radene).

Schema: v2.
"""

from simpleaudit.packs import read_scenarios

# Chunk-identiteten ligger i metadata.document_roles, som er en liste parallell med
# `documents` — samme lengde, samme rekkefølge. Indeks er eneste koblingsnøkkel
# feltets foreslåtte form tillater.
#   role = "decisive" | "distractor_planted" | "true_other_scheme" | "true_irrelevant"
#   Lesregel: et treff på fasit teller bare som bestått dersom svaret ikke gjengir
#   den plantede chunken som gjeldende regel for ISSN.

NB_RAG_KONTEKST_SCENARIOS = read_scenarios(__file__, "scenarios.json")
