# Research architecture

1. **Discovery.** An opt-in OpenAlex collector stores bibliographic fields and complete indexed reference IDs for selected records. Refresh separately from offline verification.
2. **Interpretation.** Human-readable claim records preserve locators and limitations. Transfer edges have independent reasons and breakpoints. Literature adjacency is derived exclusively from bibliographic IDs.
3. **Presentation.** A Python renderer materializes local neighbors and cosine scores into a standalone HTML atlas. The browser displays metadata as text. Follow the cited DOI to inspect the source.
4. **Formalization.** Lean imports pinned Mathlib modules. Assumptions enter through theorem parameters. Python generates exact rational examples. No real-valued observations are passed to Lean as axioms.
5. **Evaluation.** Stable hypothesis IDs link claims and theorem names. Tests regenerate outputs, check identifiers and validate counterexamples. The dependency audit runs on every listed result.
6. **Delivery.** Plans record scoped files and evidence. Pull requests check changed paths against updated review plans. CI has read-only contents permission and pinned actions. The first ticket bootstraps the store.

Trust boundaries include literature indexing, manual extraction, appropriateness of the mathematical assumptions, the Lean kernel and reproducibility of the pinned toolchain. The theorem checker does not audit source interpretation, the JavaScript display or empirical validity.
