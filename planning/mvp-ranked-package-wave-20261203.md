# Ranked pinned-source package waves

The [ranked inventory](mvp-ranked-package-targets-20261203.json) defines 28
reviewed targets. The first wave takes the top 12 by selected ucode file count.
Group by source repository and pin so each job has one source root and each
package keeps its own acceptance counts.

| Order | Manual profile | Packages | Files | Plain | Markup |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | LuCI first group, led by luci-base and luci-theme-footstrap | 11 | 49 | 16 | 33 |
| 2 | Packages feed, prometheus-node-exporter-ucode | 1 | 12 | 11 | 1 |
| 3 | LuCI remaining group | 16 | 16 | 15 | 1 |

Preflight verified Git blob identity, regular-file mode, SHA-256, package
ownership counts, and unique stage destinations within each proposed profile
for all 77 selected rows. Before dispatch, bind each profile to its manifest
digest and verify exclusions separately. The LuCI exclusions include two
test fixtures and two tracked theme symlinks. The exporter scope excludes
eight separate optional collector packages.

Use the released producer and manual Linux CI. Compare source, stage, route,
successful extraction, diagnostics and SARIF identities against the reviewed
manifest, with timings per run. Report markup extraction and markup model
coverage separately. Resolve any discrepancy at the smallest affected package
scope before retrying. The final coverage receipt should account for all 28
packages and link any remaining modeled-coverage gaps to their existing owners.

The newer LuCI pin `2969beb51d64bef71ac17351c8393c099f37082c` has
69 selected paths across 33 owners. It adds eight owners and drops two
relative to the 27-owner reviewed pin used here. After the frozen run,
compare those owner and file deltas before using the newer pin to report
coverage.
