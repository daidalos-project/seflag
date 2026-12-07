**la_core_web_lg**

- **Person or organization developing model**: [Patrick J. Burns; with
Nora Bernhardt \[ner\], Tim Geelhaar \[annotation, error analysis \[v3.5.2: morphologizer, tagger, parser\]\], Vincent Koch \[ner\]](https://diyclassics.github.io/)

- **Model date**: September 2026

- **Model version: 3.9.8**

- Model type: spaCy >=3.8.11,<3.9.0

- Information about training algorithms, parameters, fairness
constraints or other applied approaches, and features: For information on the training workflow (for version 3.7) see p.4-5 of LatinCy: Synthetic Trained Pipelines for Latin NLP
(https://arxiv.org/pdf/2305.04365v1)

- Paper or other resource for more information: **Burns, P.J. 2023. "LatinCy: Synthetic Trained Pipelines for Latin NLP."** arXiv:2305.04365
\[cs.CL\]. http://arxiv.org/abs/2305.04365.

- License: *MIT*

- Where to send questions or comments about the model:
https://diyclassics.github.io/

Intended Use

- Primary intended uses: Morphological analysis, POS-Tagging,
Lemmatizing, Parsing, NER

- Primary intended users: Classical Scholars

- Out-of-scope use cases: unknown

Data, Limitations, and Recommendations

- Data selection for training: Training data consists of 6 Latin UD treebanks (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE), LASLA, and the LatinCy NER dataset.

- Data selection for evaluation: Evaluation was done according to the
spaCy workflow, the results of which are documented at <https://huggingface.co/latincy/la_core_web_lg/blob/d9deb0244c705102890a8fd6f4dd15e38d2a91a2/README.md#accuracy>.

- Limitations: unknown
