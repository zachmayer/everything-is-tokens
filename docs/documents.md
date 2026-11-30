# Documents

About 50 full-length documents per domain, first published in the month and openly licensed where possible. `make collect MONTH=YYYY-MM` runs every module in `src/blackbox_bpb/sources/`; each module says what it keeps and skips (translations, reposts, revisions of older text, disclosed AI writing). Run it once the month is over: listings and pages keep changing, so the committed `inputs/documents/` is the reproducible input, not a later rerun. Raw downloads are cached in `.cache/`; clear a source's folder to refetch.

| Domain | Source module | Sources |
| --- | --- | --- |
| code | `github` | Files added by merged pull requests in mature open-source repositories |
| math, science | `arxiv` | arXiv papers (v1 that month, CC licensed), from arXiv's HTML |
| biomed | `europepmc` | Open-access case reports and research articles (CC BY), JATS full text |
| social | `social` | Humanities and social-science articles (Europe PMC, arXiv econ, Nature HSSC) |
| law | `law` | US courts of appeals opinions; Federal Register rules |
| finance | `econ` | Federal Reserve speeches and notes; CRS reports; Monthly Labor Review |
| reference, multilingual | `wikipedia` | New Wikipedia articles: English; French, German, Spanish, Japanese, Chinese |
| news | `news` | Global Voices, The Conversation, ProPublica, 360info |
| dialogue | `dialogue` | UK committee evidence and Hansard; US Congressional Record |
| fiction | `fiction` | SCP Wiki, Backrooms wiki, Wanderers' Library |
| specs | `specs` | IETF -00 Internet-Drafts; open-source design proposals (KEPs, PEPs, RFCs) |

## Format

`inputs/documents/<domain>_<source>_<hash>.md`: a front-matter block (URL, first publication, source, domain, license), then `# Title` and the full text as Markdown, with no author line. The front matter isn't scored; the title is. Collection checks that each document was first published in the month and is 4–256 KB, and that no images, internal links or HTML survive outside code and math.
