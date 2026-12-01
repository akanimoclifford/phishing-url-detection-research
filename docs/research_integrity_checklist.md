# Research Integrity and Release Checklist

## Before running
- [ ] Retrieve dataset from official UCI source.
- [ ] Record retrieval date, version/metadata, file size and SHA-256 checksum.
- [ ] Verify label mapping against UCI documentation.
- [ ] Inspect feature definitions and identify target/collection artefacts.
- [ ] Confirm no private data, credentials or secrets are present.

## Before interpreting results
- [ ] Run full-data experiment or justify and document resource constraints.
- [ ] Confirm test set was not used for feature selection or tuning.
- [ ] Re-run with same environment and seed.
- [ ] Check metrics against confusion-matrix counts.
- [ ] Add confidence intervals and paired comparisons where appropriate.
- [ ] Inspect false negatives and false positives.
- [ ] Record limitations and failed runs.

## Before public release
- [ ] Complete current literature review and novelty assessment.
- [ ] Check references against original publications.
- [ ] Verify author names, affiliations, contact details and contributor roles.
- [ ] Verify dataset attribution and licence notices.
- [ ] Review code for credentials, personal data and unsafe URLs.
- [ ] Include reproducibility instructions and environment specification.
- [ ] Tag a version and archive it with Zenodo to obtain a DOI.
- [ ] Review final public files before publishing.

## Before journal submission
- [ ] Select a legitimate peer-reviewed venue.
- [ ] Verify indexing claims in authoritative databases.
- [ ] Check article processing charges and waivers.
- [ ] Check authorship, data availability, ethics and AI-use policies.
- [ ] Do not describe this benchmark as peer-reviewed before acceptance.
- [ ] Obtain author approval of the exact submitted version.
