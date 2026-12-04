# Ranked pinned package CI

The [ranked inventory](../../planning/mvp-ranked-package-targets-20261203.json)
sets the reviewed target to 28 packages and 77 ucode source files. This
evidence concerns pinned source bytes staged at reviewed installed paths.
[PR #294](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/294) merged
at `666c7329c255b951ad5bf71b03a34803a8e1d701` after the
[manual hosted contract](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47239202743)
passed on exact candidate `67356d58838f97172d1a3eee5371888e393aa8e0`.

Audits compared the pinned source commit and tree, manifest and ZIP hashes,
exact package-owned stage paths and hashes, exact route dispositions and
extraction identities, diagnostics, and SARIF triage counts. Runs use immutable
ucode release `v0.1.0-rc.1` at
`131605a726b7a79eb926886d07bf44eb721fe450` and CodeQL 2.27.4.

| Profile | Packages | Extracted | Excluded | Markup model inconclusive | Extraction errors | Released alerts | Suite seconds | Peak producer command RSS (KiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [First LuCI group](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47239286525) | 11 | 49 | 2 | 33 | 0 | 0 | 7.583 | 420592 |
| [Prometheus exporter](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47240211684) | 1 | 12 | 8 | 1 | 0 | 0 | 7.341 | 425428 |
| [Remaining LuCI group](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/47240525279) | 16 | 16 | 2 | 1 | 0 | 0 | 7.164 | 603396 |

First LuCI ZIP SHA-256
`b5dd6f5de1aad6e9e73569941782e256f4f27f797a63846e48bdcbb16c61dc4c`.
The producer extracted all 17 luci-base and all 10 luci-theme-footstrap files.
The two tracked theme symlinks were excluded.

Prometheus ZIP SHA-256
`8a0aa5899cc175828dd44c367eae1aabf9806a8d81d77f6209a6699182e3649a`.
All eight optional collector packages were excluded by the pinned profile.

Remaining LuCI ZIP SHA-256
`84118d668fb0a54c2b18cdb25e2dfa61dc6350e59bad6d6a47bb5ab301181940`.
The two excluded paths were test fixtures.

All three manual runs completed successfully. The combined artifact receipts
match the ranked inventory by repository, package, and selected file count.
All 77 files extracted with zero diagnostics and zero released alerts.
The release reported model coverage as inconclusive for 35 markup files.
[Producer markup follow-up](https://github.com/lucas-albers-lz4/codeql-ucode/issues/194).
