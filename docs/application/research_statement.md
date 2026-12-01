# Proposed MSc Research Statement

## Working title
**Robust Machine Learning for Phishing URL Detection Under Domain and Temporal Distribution Shift**

## Research motivation

Phishing websites and malicious URLs change rapidly. A classifier that performs well on a static benchmark may not retain its performance when attackers change URL structures, register new domains, alter webpage content or imitate legitimate services. This creates a practical gap between high benchmark scores and reliable detection in changing environments.

My interest in this problem developed through my 2023 B.Sc. Computer Science project at Akwa Ibom State University, where I explored a phishing-detection system using K-Nearest Neighbours, Random Forest, ensemble classification, URL/domain features and social-media engagement indicators. I have since developed a reproducible Python pipeline using the UCI PhiUSIIL Phishing URL (Website) benchmark. A 30,000-row pilot comparing five classifier configurations has been completed. The pilot generated near-ceiling benchmark results, which I regard as preliminary because the study has not yet completed feature-provenance review, temporal evaluation or independent cross-dataset validation.

## Proposed research problem

How can machine-learning phishing URL detectors be evaluated and improved so that their performance is more reliable when tested on previously unseen domains and data collected at later points in time?

## Proposed objectives

1. Establish a reproducible baseline using URL and webpage-derived features from publicly available phishing datasets.
2. Examine the effects of domain overlap, time-based splitting, class imbalance and dataset shift on reported detection performance.
3. Compare conventional classifiers and suitable ensemble or adaptation methods using phishing-specific metrics.
4. Investigate calibration, threshold selection and explanation stability to understand false positives and false negatives.
5. Evaluate cross-dataset transfer where compatible datasets and lawful access are available.
6. Develop recommendations for transparent evaluation of phishing-detection systems.

## Proposed methodology

The research would begin with a documented baseline using public, appropriately licensed datasets. Feature definitions and collection provenance would be recorded, and variables unavailable at the intended time of prediction would be excluded from operational feature sets. Evaluation would compare random, domain-grouped and time-separated splits, with independent dataset testing where feasible. Models would include interpretable baselines and tree-based methods, with additional approaches selected in consultation with the supervisor. Performance would be reported using precision, recall, F1, balanced accuracy, ROC-AUC, precision-recall AUC, calibration measures and uncertainty intervals. Error analysis would examine false positives, false negatives and performance changes across domains and time periods.

The research design would be refined with the supervisor to match available datasets, research expertise, ethics requirements and the MSc thesis scope.

## Preparation and fit

I hold a B.Sc. in Computer Science from Akwa Ibom State University with a final CGPA of 3.75/5.00. My undergraduate project provided an initial foundation in machine-learning-based phishing detection. The current reproducible research repository demonstrates continued work with Python, scikit-learn, GitHub and Google Colab, including versioned code, test scripts, model outputs and run metadata. My wider experience in training and community initiatives has also strengthened my communication, teamwork and leadership skills.

## Expected contribution

The intended contribution is a careful, reproducible evaluation of how phishing-detection performance changes under more realistic domain and temporal testing conditions, together with practical guidance on feature provenance, calibration and model reliability. The proposal does not assume that the preliminary pilot results will generalise; testing that assumption is central to the proposed research.

## Fit with the University of Lethbridge

The University of Lethbridge MSc in Computer Science is thesis-based and includes research areas such as artificial intelligence, data mining, computational intelligence and software engineering. I am seeking a supervisor whose current research interests and capacity align with machine learning, data science, algorithms or applied AI. The project scope would be adapted in collaboration with the selected supervisor.
