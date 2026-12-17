# A local literature graph

Open [index.html](index.html) after downloading it. No server or network is needed for search. Choose a seed, follow incoming or outgoing links, or search the independent curated connections for “aggregation” or “timing”. Select any linked work to navigate beyond the current filter.

The OpenAlex snapshot contains the two seeds, their indexed references and citing works, plus explicitly selected comparison papers. IDs identify works, not people. See [collect.py](../tools/collect.py) for exact filters, paging and fields. OpenAlex metadata is CC0. References outside the displayed subgraph still count toward similarity. Internal directed edges are deduplicated by work pair.

For reference sets A and B the cosine is |A ∩ B| / √(|A| |B|). The two seeds share 17 of their respective 47 and 44 indexed references, giving 0.374. Ties use work ID. Empty lists sort last. No relevance or replication claim follows from rank.

[Transfer links](transfer.json) are manually selected pairs with classification, connection and limitation. They need no citation path. Follow the 2002 H3.3 paper W2169640176 through the 2004 assembly study W1975859486 to the cardiac seed. For a distant comparison, Simpson’s 1951 work motivates checking mixture weights. No reversal of an association has been shown here.

Run `python tools/atlas.py` to regenerate offline. Under a new ticket only, `python tools/collect.py` replaces the snapshot from the live API. Review drift, missing identifiers, duplicate records, updated counts, dated evidence notes and changed ranks before regenerating. This is a bounded sample with uneven indexing and no claim of literature completeness.

The display also includes [MED:34103504](https://pubmed.ncbi.nlm.nih.gov/34103504/) from the frozen [Europe PMC search](../evidence/search.json). It has one curated connection to the 2017 study. Its reference list is unavailable here, so it is unranked. This addition leaves the 111 OpenAlex works and 441 indexed citation edges unchanged.
