# Reviewed target.mk linked OpenWrt scan — 2026-12-01

## Decision

Determine whether the source-staged OpenWrt tip that failed scheduled
admission on `include/target.mk` reaches the pinned released CodeQL suite
after an exact source review. This is a **manual replay of the failed
scheduled pair**, not an automatic scheduled success.

The original [scheduled scan 46505446139](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46505446139)
used source `1887aaf81978cca4972659635b80b5ce4c227eb5` (tree
`06d148f650b642b4620218906d6a87099139100c`) and first-parent control
`2e0be1910d781f2ac62bc036595a208556b882c1` (tree
`dab8b8d66429fe8d12a6d98b4fa7c7eb221ef9e4`). It failed before
CodeQL because `include/target.mk` differed from the frozen policy.
[Consumer PR #282](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/282)
reviewed the complete eight-byte upstream recipe change and merged the
exact-entry admission as consumer
`2331e625bb0fc1eecb4a41c8127d4f3b52ce93c8`. The upstream addition
is `ustp` in `DEFAULT_PACKAGES.router`, not a selected ucode source.

Fresh [linked run 46732340371](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46732340371)
used the same discovery predecessor `46283508809` and current scheduled
discovery `46504987995` with exact decision digests
`dbc4a52b8a6c0190a3884d3ac4ed03b15b46815c9945f7919a764935bf840b38`
and `aa9ade9d141914d3fd9882e44457aeff4f8246c8c2ce5bb1a8671ad441ae7c45`,
and gap digest
`848895267afaa2f2b50325050368146c76c7b0c8cb3bfb01b3994828f44d6dae`.
Its linked-input contract, canonical source oracle, immutable release check,
actual extraction, default suite and consumer triage all passed.

## Independent artifact and source comparison

The raw [artifact 15532859560](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46732340371/artifacts/15532859560)
ZIP SHA-256 was
`82ea13cd6f2269735b686dc07abf8fe325f683c8fbc82eb3e6fb6a9f1a673e4e`,
equal to GitHub's artifact API digest. The ZIP and extracted raw files
remain under ignored `work/wave-next-20261201/openwrt-success*`.
The validated manifest pinned companion LuCI
`b2e0be4b46ec0fd43394c081fa7c50657af14011` (tree
`34b39b1f15d8a68898d84cab7f48e87f1ba80ac6`) and packages
`07e0d16305d2b5903b37ad7913e33e18795f81a4` (tree
`a6b0fc0935cbfeedb810e6e991b6940f71548ea7`).

Disposable source repositories at those three exact pins were inspected
with `git ls-tree -rz FETCH_HEAD` and `git cat-file --batch`. Every
selected and excluded path's source SHA-256 matched the fresh Git blob bytes;
selected Git blob IDs and any recorded modes also matched. Excluded symlinks
were compared as blobs, not followed.

| Repo | Selected | Excluded | Source identity/hash mismatches |
| --- | ---: | ---: | ---: |
| LuCI | 65 | 4 | 0 |
| OpenWrt | 51 | 1 | 0 |
| packages | 12 | 8 | 0 |
| **Total** | **128** | **13** | **0** |

Exact proposed installed-path multisets from validated manifest, coverage,
producer receipt, consumer triage and SARIF successful-file notifications
matched: 128 unique paths, each once. Routing reported 93 plain and 35
markup-inconclusive inputs, with no duplicates or uncertain routes.
Extraction errors were zero. SARIF 2.1.0 had 128 artifacts and zero alerts;
its SHA-256 matched triage, which reported `clean_scan`. The local audit
compared structure and exact identities, not the full JSON schema.
Hosted consumer acceptance used the actual SARIF.

The run pinned producer prerelease `v0.1.0-rc.1` at
`131605a726b7a79eb926886d07bf44eb721fe450` and CodeQL 2.27.4.
All 165 recorded commands exited zero. Their wall-time sum was 46.849
seconds, including 21.975 for `analyze`, 3.860 for successful-file query,
3.041 for extraction-error query and 0.056 for triage; maximum per-command
peak RSS was 639,811,584 bytes. The hosted scan job ran 19:58:41–20:01:51
UTC, 190 seconds. The command-time sum is not the whole-job duration.

## Boundary and next check

The reviewed tip now completes a real released producer-to-consumer handoff.
It is source-staged only; it does not establish installed package bytes,
runtime behavior, full markup analysis, broad security coverage or absence
of vulnerabilities. A subsequent **automatic** scheduled discovery-to-scan
run is still required to close the open parent CI observation in
codeql-openwrt #272. A new upstream recipe or candidate change may correctly
fail closed again.
