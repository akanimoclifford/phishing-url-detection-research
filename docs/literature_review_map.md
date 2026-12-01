# Literature review map (initial, not exhaustive)

Every source below must be checked against the original publication before its claims are used in a submitted manuscript.

## Dataset source and original framework

- Prasad, A. & Chandra, S. (2024). “PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning.” *Computers & Security*, 136, 103545. DOI: https://doi.org/10.1016/j.cose.2023.103545. Original framework and dataset source; reports 235,795 URLs and URL/HTML-derived features.
- UCI Machine Learning Repository, dataset 967, PhiUSIIL Phishing URL (Website). Documentation specifies 235,795 records, 134,850 legitimate and 100,945 phishing, labels 1=legitimate and 0=phishing, CC BY 4.0.

## Generalisation and dataset quality

- “Phishing URL detection generalisation using Unsupervised Domain Adaptation” (2024), *Computer Networks*, 245, 110398. DOI: https://doi.org/10.1016/j.comnet.2024.110398. Studies domain adaptation and cross-dataset shifts.
- “Rethinking Phishing Detection: How Dataset Quality Affects Model Generalization” (2025), IEEE 15th International Conference on Advanced Computer Information Technologies. DOI: https://doi.org/10.1109/ACIT65614.2025.11185656. Highlights duplicates, inconsistent labels, overlap and domain overrepresentation as evaluation risks.
- “Machine Learning and Neural Networks for Phishing Detection: A Systematic Review (2017–2024)” (2025), *Electronics*, 14(18), 3744. Discusses dataset quality, leakage, random versus temporal validation and reporting.
- Tian, Y., Yu, Y., Sun, J., & Wang, Y. (2025). “From past to present: A survey of malicious URL detection techniques, datasets and code repositories.” *Computer Science Review*, 58, 100810. DOI: https://doi.org/10.1016/j.cosrev.2025.100810.

## Implications

A simple algorithm comparison on a random PhiUSIIL split is unlikely to support a strong novelty claim. Exact-domain-held-out evaluation and feature-ablation sensitivity are useful additions but do not replace time-based validation, independent cross-dataset evaluation, feature-level leakage review, or a clear comparison against the original PhiUSIIL work and subsequent studies. Do not claim this is the first or novel without a systematic search.
