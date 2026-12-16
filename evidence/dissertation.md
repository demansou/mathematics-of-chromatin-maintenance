# Nicolas Valenzuela’s HIRA research at the University of Houston

**Institutional work identified.** Nicolas Valenzuela, *A Role for the Histone Chaperone Hira in Muscle Hypertrophy, Cellular Stress Responses, and Developmental Gene Expression*. University of Houston, Department of Biology and Biochemistry, December 2016. [Persistent handle 10657/1938](https://hdl.handle.net/10657/1938) · [UH Libraries record](https://uh.primo.exlibrisgroup.com/discovery/fulldisplay?docid=alma991034008967705701&context=L&vid=01UHO_INST:UHMAIN) · [Catalog metadata](https://uh.primo.exlibrisgroup.com/primaws/rest/pub/pnxs?vid=01UHO_INST:UHMAIN&tab=Everything&scope=UHMAIN_Everything&lang=en&limit=50&offset=0&inst=01UHO_INST&pcAvailability=true&q=any,contains,10657%2F1938)

## Why this is the right author

The UH record identifies the department, names Nicolas Valenzuela and explicitly links portions of the work to [Valenzuela et al. (2016)](https://doi.org/10.1242/dmm.022889). The DOI is a stronger identity check than a name match. The catalog abstract also describes the same cardiac and skeletal muscle research program. The [other 2016 dissertation in the replication search](https://europepmc.org/article/ETH/790506) is by D. J. H. Dilg at University College London.

## What overlaps

| Comparison | Evidence from the UH record | Counting decision |
|---|---|---|
| Cardiac study, C1–C3 | The identifier field names the paper and DOI. The abstract describes cardiomyocyte Hira loss, hypertrophy, focal replacement fibrosis and altered cardiac function. | Explicit publication overlap. Do not count this document as another cohort or as independent confirmation of the MnSOD estimates. |
| [Skeletal study, S1](https://doi.org/10.1242/jcs.200642) | The abstract describes Hira loss in differentiated skeletal myofibers, hypertrophy, membrane damage and altered stress responses. The identifier field does not name the 2017 DOI. | Strong subject overlap. Chapter mapping, sample reuse and exact age comparisons remain unverified. Treat the evidence as potentially dependent. |

The catalog summary also reports greater grip strength and endurance alongside skeletal muscle abnormalities. This matters for [H1](../hypotheses/README.md). A latent damage score cannot automatically stand in for performance. The summary does not establish matched ages, normalization by body mass or individual-level correlations. Keep structural and functional outcomes distinct.

## Limits and audit trail

On 2026-12-16, searches in the [UH Libraries catalog](https://libraries.uh.edu/) by creator, by title and by handle converged on one record. To reproduce, search for `10657/1938` or the full title. In the linked JSON, check the matching document under `docs[].pnx`.

- `control.recordid` is `alma991034008967705701`. The original DSpace identifier is `oai:uh-ir.tdl.org:10657/1938`. The [Handle registry](https://hdl.handle.net/api/handles/10657/1938) confirms the repository target.
- `display` supplies creator, title, date, identifiers, description and contributors. The type is a generic text resource. December 2016 is the catalog date. A degree award date, degree designation and supervisor role are not specified.
- The contributor list includes Robert J. Schwartz, M. David Stewart, Preethi H. Gunaratne, Bradley K. McConnell and Dan E. Wells. The order does not establish who chaired or supervised the work.
- The repository landing page and OAI request returned HTTP 403 here. The title page and chapters were unavailable. Confirmation of the formal thesis or dissertation type, degree, advisor and chapter boundaries requires a title page or explicit institutional fields. No PDF or abstract is redistributed.

On 2026-12-16 the University of Houston institutional repository returned HTTP 403 for its [discovery endpoint](https://uh-ir.tdl.org/server/api/discover/search/objects?query=%22Nicolas%20Valenzuela%22). The [OpenAlex dissertation search](https://api.openalex.org/works?filter=type:dissertation,title.search:HIRA&per_page=100) returned 96 records without a matching Valenzuela attribution. [DataCite creator results](https://api.datacite.org/dois?query=creators.name:%22Valenzuela,%20Nicolas%22) did not establish the target degree.
