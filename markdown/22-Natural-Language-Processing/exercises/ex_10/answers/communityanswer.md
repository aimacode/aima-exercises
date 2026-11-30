A pure regular expression over capitalized words would extract every proper name (people, places, agencies), so the program combines a pattern for capitalized names with contextual cues that indicate a company: a corporate suffix, a preceding noun such as "manufacturer" or "company", an apposition such as "X, a spacecraft company", the form "X-owned", or a following "CEO".

```python
import re

CAP = r"[A-Z][\w&.\-]*(?:[ \-](?:[A-Z][\w&.\-]*|of|&))*"        # capitalized phrase
SUFFIX = (r"(?:Inc\.?|Corp\.?|Corporation|Co\.|Ltd\.?|LLC|plc|PLC|AG|SA|GmbH|"
          r"Group|Holdings|Platforms|Airlines|Motors|Bank)")
NOUNS = (r"(?:company|companies|corporation|corporations|firm|manufacturer|maker|"
         r"platform|carrier|airline|retailer|bank|startup|subsidiary of|owned by|"
         r"rival|competitor)")
PATTERNS = [re.compile(p) for p in [
    rf"\b({CAP} {SUFFIX})\b",                                     # Alphabet Inc.
    rf"\b{NOUNS}(?:,? (?:including|such as|like))? ({CAP})(?: and ({CAP}))?",
    rf"\b({CAP})-owned\b",                                        # General Motors-owned
    rf"\b({CAP}), an? [\w\- ]*?{NOUNS}\b",                        # SpaceX, a spacecraft company
    rf"\b(?:and|with) ({CAP}) to\b",
    rf"\b({CAP}) (?:and|,) ({CAP}) (?:signed|announced|agreed)\b",
    rf"\b({CAP}) (?:CEO|shares|stock|chairman|Chief Executive)\b",
    rf"\bCEO of ({CAP})",
]]
STOP = {'The', 'On', 'In', 'A', 'US', 'UK', 'EU'}

def company_names(text):
    found = set()
    for pattern in PATTERNS:
        for match in pattern.finditer(text):
            for name in filter(None, match.groups()):
                words = name.split()
                while words and words[0] in STOP:
                    words = words[1:]
                if words:
                    found.add(' '.join(words).rstrip('.,'))
    return found
```

**Test.** As a small corpus of business news I took the bodies (without the source lists) of 6 articles from the "Economy and business" category of Wikinews (the first 3,000 characters of each, about 1,900 words in all) (on the Nintendo Switch 2 pre-orders, Twitter vs. Meta, the Microsoft–Nware deal, the Waymo expansion, the Airbus/Air France trial, and the lawsuit against SpaceX). I marked by hand the distinct companies named in each article, counting a company once per article whatever form its name takes ("Meta" and "Meta Platforms"), and including commercial news agencies such as Reuters: 20 company–article pairs in all.

The program extracts 10 names, all correct: Nintendo, Meta Platforms, Microsoft, Nware, Nvidia, Boosteroid, Waymo, General Motors, Alphabet Inc, SpaceX. Hence

$$\text{precision} = \frac{10}{10} = 100\%, \qquad \text{recall} = \frac{10}{20} = 50\%\ .$$

The missed ones are Twitter, IGN, Activision Blizzard, Reuters (twice), Cruise, Google, Air France, Airbus and Air France-KLM: in these articles they appear as plain capitalized names with no cue nearby ("Air France and Airbus not guilty", "Google's secret program"), so nothing distinguishes them from the names of people or places.

These figures are very rough: the sample is tiny, and I adjusted the patterns while looking at the same articles, so both numbers are optimistic. The pattern approach is typical in trading recall for precision: each cue is reliable but covers few mentions. Recall can be raised by (i) propagating names within a document (once "Meta Platforms" or "Activision Blizzard" is found, accept "Meta" and "Activision" elsewhere), (ii) a gazetteer of known companies (stock-exchange listings), and (iii) learning the cues from annotated data, e.g., with an HMM or CRF named-entity tagger, which uses many weak features (capitalization, surrounding verbs such as "announced" or "acquired", possessives) instead of a few hand-written rules.
