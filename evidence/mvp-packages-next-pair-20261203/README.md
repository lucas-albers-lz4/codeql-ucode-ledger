# Packages feed shortlist after the base CI pilot

The reviewed Git source is openwrt/packages commit
`07e0d16305d2b5903b37ad7913e33e18795f81a4`, tree
`a6b0fc0935cbfeedb810e6e991b6940f71548ea7`. Candidate and recipe
bytes were inspected from a dedicated Git object store. File hashes were
recomputed from Git blobs. Selection is conditional on the relevant package.

| Package | Verified mapping | Distinct coverage question |
| --- | --- | --- |
| `adblock-fast` | Two modules under `lib/adblock-fast/`. The recipe rewrites the version in `adblock-fast.uc`. Three matching source-suffix files under tests are mocks. | Keep product and mock identities separate and preserve the source versus rewritten package distinction. |
| `snort3` | `main.uc` goes to `usr/share/snort/` and two templates go to `usr/share/snort/templates/`. | Test markup-by-content routing for files named `.uc`. `nftables.uc` has a comment before its first tag, which tests inspection beyond the first line. |
| `librespeed-common` | The extensionless aggregator has a shebang and a recipe substitution. The rpcd `.uc` file has a shebang but the reviewed path takes raw-route precedence. | A later case for route precedence and source rewriting. |
| `uneighbord` | One direct executable projection to `usr/sbin/uneighbord` with a ucode shebang. | A clean standalone shebang case, with the main routing question already covered by the `uvol` profile. |

Select `adblock-fast` and `snort3` for the next profile, subject to
separate acceptance for markup accounting. The 5 selected and 3 excluded
source paths were independently prepared locally. The reviewed path-based
oracle classifies 2 extension routes and 3 markup-content routes. Expect
markup routing to retain the existing model-inconclusive disposition.
This is a source and recipe review. It neither measures extraction nor
establishes security query coverage for those markup files.

The [source oracle](source-oracle.json) records the exact selected and
excluded paths, blob IDs, and byte SHA-256 values before any scan.

[`adblock-fast` recipe](https://github.com/openwrt/packages/blob/07e0d16305d2b5903b37ad7913e33e18795f81a4/net/adblock-fast/Makefile) ·
[`snort3` recipe](https://github.com/openwrt/packages/blob/07e0d16305d2b5903b37ad7913e33e18795f81a4/net/snort3/Makefile)
