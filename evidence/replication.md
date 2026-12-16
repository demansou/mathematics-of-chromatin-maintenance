# Does another cohort reproduce the muscle findings?

**No direct independent replication of C1 or S1 was established in this screen.** A closely related study found impaired regeneration in muscle stem cells. The distinction between stem cells and mature fibers changes how to interpret the apparent difference in fiber size. Two chapters remain unresolved. Absence of a verified match is not evidence of failed replication.

[Decisions for 60 records](screen.csv) · [Europe PMC query and results](search.json) · [Original claims](claims.json) · [UH publication overlap](dissertation.md)

## What would count?

We retained the criteria from the [initial title screen](https://github.com/demansou/mathematics-of-chromatin-maintenance/blob/134f7b6/evidence/replication.md). A direct replication requires a separately documented cohort and comparable exposure, tissue, time and readout. Different authors alone cannot establish independence. A comparable study with an opposite or null result would still qualify as a replication attempt.

- **C1, cardiac.** [Valenzuela et al. (2016), Fig. 4E and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833330/) report at least 80% lower MnSOD signal and at most 10% scar volume in the sampled region. Seek another cardiomyocyte-specific Hira loss comparison in mice with affected right ventricular tissue, comparable stage, quantitative MnSOD and scar estimates in the same region. Distinguish tissue volume from protein contribution. The authors’ negative bulk ROS comparison in Fig. 4F is a separate endpoint.
- **S1, skeletal.** [Valenzuela et al. (2017), abstract](https://pubmed.ncbi.nlm.nih.gov/28600325/) report early transcriptional changes without overt pathology at six weeks and hypertrophy, sarcolemmal perforation and oxidative damage at six months. Seek comparable mature skeletal myofiber Hira loss with both age windows and structural and oxidative readouts. A single endpoint may provide partial evidence without testing the entire sequence.

## Closest skeletal evidence

**A distinct biological question.** [Esteves de Lima et al. (2021), Fig. 3 and Mouse lines](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187366/) studied adult mouse satellite cells in the Pax7 lineage. In injured tibialis anterior muscle, the authors reported impaired regeneration and failure to produce large fibers at 28 days. The cross-sectional area comparison in panels j–k used three mice per group. This study appeared in the topic search outside the 36 citation neighbors.

The 2017 study describes enlargement of existing fibers. The 2021 comparison concerns the production of new fibers after injury. The two outcomes can coexist. A single model of muscle size would need to distinguish fiber growth from regenerative output before transferring predictions. Cell lineage, injury and timing all differ, so these data do not isolate any one of them.

**Shared data across papers.** [Zoglio et al. (2025), cell lines, data availability and reference 23](https://pmc.ncbi.nlm.nih.gov/articles/PMC12355108/) identify a previously described Hira knockout cell line and earlier data in GSE161056. The [2021 paper’s data availability statement](https://pmc.ncbi.nlm.nih.gov/articles/PMC8187366/) lists that accession. The 2025 paper also reports new datasets GSE277345–GSE277347. Count the shared material once. This is evidence of overlap between these two later publications only. Neither supplies a repeat of the mature-fiber age comparison.

**Related mechanisms.** [Masuzawa et al. (2024), Fig. 5 and reference 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC11401410/) examine aging and H3.3 expression, with the Valenzuela phenotype discussed as prior work. [Yang et al. (2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5007640/) and [Yang et al. (2011)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3017208/) concern regulation during myogenic differentiation. None supplies the C1 or S1 tissue and endpoint combination.

## Closest cardiac evidence

| Study and locator | Comparison | Interpretation |
|---|---|---|
| [Dilg et al. (2016), Fig. 1, Table 1 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4982693/) | All 12 assessed Mesp1-lineage mutant embryos had ventricular septal defects at E15.5. The authors report no phenotype with the Mef2c driver in their comparison. | Preserves a developmental contrast with C3. Lineage and timing differ from cardiomyocyte-specific loss. Neither contrast measures regional adult MnSOD. |
| [Saleh et al. (2018), Methods and Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6156767/) | HIRA-dependent transcription and H3.3 deposition during mouse embryonic stem cell differentiation. | Several authors overlap with Dilg et al. This is an in vitro comparison with a different endpoint. |
| [Ju et al. (2016), Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5072250/) | Lower HIRA transcript levels in right ventricular outflow tract tissue from 39 children with tetralogy of Fallot versus four controls. | Human association. HIRA abundance and MnSOD signal are different measurements. |
| [Putotto et al. (online 2022, issue 2023), abstract](https://pubmed.ncbi.nlm.nih.gov/36404488/) | Echocardiography in 22q11.2 deletion syndrome without congenital heart disease. | A multigene deletion and left ventricular function cannot identify a Hira-specific regional antioxidant effect. |

[Ward et al. (2017), references 27–31](https://pmc.ncbi.nlm.nih.gov/articles/PMC5504418/) cite the cardiac study in a discussion of mouse lesion terminology. This motivates checking the histological definition of a scar when comparing studies. It does not establish a misdiagnosis or supply new measurements of C1.

## Reproducible search and limits

1. On 2026-12-16 we retained all 36 distinct OpenAlex records whose indexed references include either seed in [the frozen graph](../atlas/works.json). We did not refresh the atlas. The seed S1 itself cites the cardiac paper.
2. A separate Europe PMC title and abstract search paired HIRA with muscle or cardiac terms and chromatin or related syndrome terms. [The complete query](search.json) returned 29 records, including both seeds. We kept dissertations, preprints and null findings eligible. Five normalized DOIs overlapped with the 36, leaving **60 records including two seeds**. These are publications or records, never a count of independent experiments.
3. [The screening log](screen.csv) gives both retrieval IDs when applicable, a source link, the strongest material consulted, a classification and the limiting reason. We inspected relevant full-text sections for 13 records, abstracts for 33, metadata for 10 and titles alone for four. Metadata includes publication type. Abstracts came from the indexed records or PubMed. Screening depth varies. Only the closest comparisons received detailed cohort review.
4. Two broad book chapters remain unresolved. [Dilg’s UCL dissertation abstract](https://europepmc.org/article/ETH/790506) describes embryonic Mesp1-lineage phenotypes and troponin expression, as does the Dilg paper. Do not count these as two independent cohorts without sample provenance. The topic query can miss papers lacking these terms in their title or abstract. The search is bounded and was conducted by a single reviewer.

**Citation audit.** The frozen graph indexes W2507601502 (Dilg) as citing W2292591922. We found no Valenzuela entry or cardiac DOI in the [PMC bibliography](https://pmc.ncbi.nlm.nih.gov/articles/PMC4982693/) or the [Crossref reference list](https://api.crossref.org/works/10.1371/journal.pone.0161096), each containing 46 entries. Treat the edge as unverified. The study independently enters the topic query. We preserve the indexed edge for reproducibility.

Run `python3 -m unittest discover -s tests -p test_screen.py -v` from the repository root to reconstruct membership and verify the log offline. Under a refresh ticket, `python3 tools/search.py` compares the live Europe PMC response to the frozen IDs without writing files. Review index drift separately from new scientific evidence.
