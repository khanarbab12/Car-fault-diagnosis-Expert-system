# References and knowledge sources

The rules in this project encode general automotive troubleshooting knowledge. Before quoting a
specific figure (for example a voltage or a service interval) in your report, check it against the
manual for your target vehicle. The numbers used in the questions are typical values.

## Automotive knowledge (numbers 1-4 are cited in `data/rule_catalog.csv`)

1. Halderman, J. D. *Automotive Technology: Principles, Diagnosis, and Service.* Pearson (several editions).
2. Robert Bosch GmbH. *Bosch Automotive Handbook.* Bosch / Wiley (several editions).
3. Haynes Publishing. *Haynes Owners' Workshop Manuals* (vehicle-specific titles).
4. SAE International. *SAE J2012: Diagnostic Trouble Code Definitions* (meaning of OBD-II P-codes such as P0171, P0300, P0420).

## Expert-system theory and tools

5. Giarratano, J. and Riley, G. *Expert Systems: Principles and Programming.* Course Technology.
6. Shortliffe, E. H. and Buchanan, B. G. (1975). "A model of inexact reasoning in medicine." *Mathematical Biosciences*, 23, 351-379. (Certainty factors, used for combining rule confidences.)
7. Python documentation for `tkinter`, `csv`, `argparse`, `dataclasses` and the standard library: https://docs.python.org/3/
8. Streamlit documentation (optional web interface): https://docs.streamlit.io/

## How to use these in your report

- Cite 1-3 for the fault patterns and repair advice.
- Cite 4 where a rule uses a diagnostic trouble code.
- Cite 5-7 for the rule-based architecture, heuristic score-combination background, and Python implementation tools. The local matcher itself is project code, not a third-party library.
