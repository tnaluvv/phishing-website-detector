# Dataset contract

Input CSV uses UTF-8 and unique `url,label` headers. Labels are `0` for legitimate
and `1` for phishing. URLs require an explicit HTTP(S) scheme. Invalid records and
conflicting normalized labels stop the run with row context. Identical normalized
records are deduplicated. Extra named columns are ignored; malformed row widths fail.

Normalization lowercases scheme and IDNA host, strips outer spaces and fragments,
and preserves path, query, userinfo and explicit ports. Domains are grouped using
the bundled Public Suffix List, including private suffixes, with no network refresh.
IPs and hosts without a registrable domain group by host.

Seeded group splits target 60/20/20 percent of domains, not necessarily rows.
Each partition must have both labels. Dataset order cannot change the split.
The manifest records file and normalized-data fingerprints and duplicate counts.

## PhiUSIIL source

Source: https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset

Prasad, A. & Chandra, S. (2024). PhiUSIIL Phishing URL (Website).
UCI Machine Learning Repository. https://doi.org/10.1016/j.cose.2023.103545

License: CC BY 4.0. Donated March 3, 2024; per-record collection timestamps are
not documented on the repository page. Retrieved for this project on 2026-10-11.
UCI documents 235,795 records: 134,850 legitimate and 100,945 phishing URLs.
Its labels are **1 legitimate, 0 phishing**: the importer MUST invert them.
Only the `URL` and `label` columns are imported. All lexical features are recomputed;
HTML features and precomputed corpus statistics are excluded.

Raw files remain ignored by Git. The download hash, invalid-row report, and import
counts are stored with the local data. These are historical labels, not a live
assessment of the current sites. Never visit dataset URLs as part of processing.
