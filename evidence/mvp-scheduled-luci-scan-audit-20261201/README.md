# Scheduled LuCI released-scan artifact audit — 2026-12-01

## Decision and identity

Decide whether the first successful automatic LuCI default-tip scan passed
actual released CodeQL output to the consumer with the exact source-staged
denominator. This is an audit of hosted
[run 46505450876](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46505450876),
dispatched by [run 46505353880](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46505353880)
after scheduled discovery
[run 46504987995](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46504987995).
Consumer head was `5c1cc3610ab4076509e382b07117f409e454d299`.
The exact LuCI source was
`50e4585f1064f27edb054f7469d6751e3b5fef1b`, tree
`2b8c70ef0ffd0b7c3cd03bd50e905c1987f72133`; first-parent control
was `b829955b2c4b6071a5a90f7d39f74675e3a12707`.
The frozen companion OpenWrt and packages pins were
`bce40f6a15c273778061e8fceced7b9e0f58d99b` (tree
`aad77be60ad2931cfc99f6eb49afd7d72843325e`) and
`07e0d16305d2b5903b37ad7913e33e18795f81a4` (tree
`a6b0fc0935cbfeedb810e6e991b6940f71548ea7`).

The raw Actions artifact is
[`default-branch-scan-46505450876-1`](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46505450876/artifacts/15420337170),
ID `15420337170`. A fresh `gh api
repos/lucas-albers-lz4/codeql-openwrt/actions/artifacts/15420337170/zip`
download had SHA-256
`6aabfd70c6edc39ba0363044b12c7ff1cdffc87c10956fa652bfb3c1c2e062cb`,
equal to the artifact API's digest. The ZIP and its 93 MiB extracted contents
remain under ignored `work/wave-next-20261201/luci-scheduled*`, not in Git.

## Independent comparisons

Disposable source checkouts under `work/wave-next-20261201/{luci,openwrt,packages}-source`
were fetched at the three exact pins with `git fetch --filter=blob:none
--depth=1 origin <sha>`. The LuCI checkout was materialized; Git tree entries
and blob bytes for all 145 selected/excluded rows were independently read
with `git ls-tree -rz` and `git cat-file --batch`. For every row, the Git
blob ID, source path and SHA-256 matched the validated manifest; LuCI's two
excluded symlinks were checked as blob contents rather than followed.

| Repo | Selected | Excluded | Source identity/hash mismatches |
| --- | ---: | ---: | ---: |
| LuCI | 69 | 4 | 0 |
| OpenWrt | 51 | 1 | 0 |
| packages | 12 | 8 | 0 |
| **Total** | **132** | **13** | **0** |

Exact proposed installed-path multisets from the validated manifest, coverage
report, producer receipt, consumer triage and SARIF successful-file
notifications were equal: 132 identities, each once, with no duplicate.
The routing report had 106 plain and 26 markup-inconclusive decisions and no
uncertain or duplicate inputs. Producer receipt and coverage both recorded
zero extraction errors. SARIF 2.1.0 contained one CodeQL run, 132 artifacts,
132 successful-file notifications, two platform/coverage notifications and
zero results. The raw SARIF SHA-256
`49e9437188e567a7b6ce0a355b87d1f7eb9d36b048fdf2fa07d107774f97db7d`
matched triage; consumer status was `clean_scan`. This audit checked
structure and exact identities; a separate local full JSON-schema validation
was unavailable. The hosted consumer accepted the actual SARIF.

The producer receipt pinned immutable prerelease `v0.1.0-rc.1` at
`131605a726b7a79eb926886d07bf44eb721fe450` and CodeQL `2.27.4`.
The resolved suite contained one security rule
(`ucode/m4/direct-rpc-shell-word`) and two extraction diagnostics. All 173
recorded commands exited zero. Their wall-time sum was 61.172 seconds,
including 30.054 seconds for `analyze`, 5.031 for successful-file query,
3.937 for extraction-error query and 0.070 for triage; maximum per-command
peak RSS was 689,332,224 bytes. The whole hosted scan job ran from
20:23:16 to 20:27:11 UTC, or 235 seconds. Summed command time is not the
whole-job duration.

## Boundary

This is a successful **source-staged** automatic LuCI scan and real
producer-to-consumer handoff. It does not establish installed package bytes,
runtime behavior, full markup analysis, broad security coverage or the
absence of vulnerabilities. The 26 markup routes remain inconclusive.
The simultaneous OpenWrt scan
[46505446139](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/46505446139)
failed before CodeQL on an unreviewed `include/target.mk` recipe transition;
it is not part of this successful-result claim.
