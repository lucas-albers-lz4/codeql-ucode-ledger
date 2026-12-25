# First component pilot baseline

[Ledger #29](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/issues/29)
compares existing-rule output with known fixes. This pass scores three
public `uhttpd` C cases and checks one independent LuCI application
case against the released ucode suite. The
[extraction record](README.md) gives the source and dependency pins.
No new detection rule was evaluated.

## C baseline

CodeQL CLI 2.27.7 used the C/C++ pack `codeql/cpp-queries@1.10.2`
from the [official 2.27.7 C++ bundle](https://github.com/github/codeql-action/releases/tag/codeql-bundle-v2.27.7).
The bundle SHA-256 was
`2488602f8d85350466e1ba7744d58ebde46ea23703ff8945fff2ac59d826a10e`.
The selected `cpp-code-scanning.qls` SHA-256 was
`5a86509d584dff204cf22024284b84cdba2ca0d81f50d6104d8bb48f09982721`.
It resolved 61 query files. The
[baseline receipt](baseline-receipt.json) retains those paths and the
SARIF rule IDs for both languages.

The [case oracle](cpp-case-oracle.json) was frozen before either
baseline query run. It records source hashes and function spans from
the public fixes mapped into the exact 25.12.6 and 25.12.7 package
source revisions. Case identities follow the [25.12.7 release notes](https://github.com/openwrt/openwrt/releases/tag/v25.12.7).
The two traced translation units, `client.c` and `ubus.c`, were
present once each in each run's success notifications. Each run also
reported four headers and summarized its scope as six of 20 expected
C/C++ files. The comparison is scoped to those two units and their
extracted headers.

| Public case | Previous source | Fixed source | Score |
| --- | --- | --- | --- |
| GHSA-788h-w5m4-j5xv | 0 matching alerts | 0 matching alerts | Miss |
| GHSA-8m22-f4hp-hpp4 | 0 matching alerts | 0 matching alerts | Miss |
| GHSA-p2hf-3hpj-hfpc | 0 matching alerts | 0 matching alerts | Miss |

Three distinct cases were scored. There were zero hits and three
misses. Both SARIF result arrays were empty. This is an observation
of the selected suite and extraction scope. It supplies no estimate
for other queries, builds, release cases, or runtime behavior.

```sh
codeql resolve queries --search-path=PACKS --format=json SUITE
codeql database analyze DB SUITE --search-path=PACKS --threads=2 --ram=4096 \
  --format=sarifv2.1.0 --output=RESULT --common-caches=CACHE
```

Commands use normalized paths. The package source and source archives
were rechecked against the pinned inputs and the two databases were
analyzed serially in separate writable copies. Both analysis commands
exited zero.

## LuCI ucode baseline

The independently selected [Dockerman server-side fix](https://github.com/openwrt/luci/commit/ed11e49cf3edb3ad87ad5058d1ff027e418f198a)
changes a plain ucode RPC backend. The run compared
`903af348552febb2d2467a72b8f1bc15b76c58b5` and
`ed11e49cf3edb3ad87ad5058d1ff027e418f198a` as an upstream branch pair.
The 25.12.7 feed's file blob differs from both. The frozen source
oracle covered `run_ttyd` at lines 289–325 and 289–336, respectively.
The changed function uses `system` while the only alerting rule in the
released suite, `ucode/m4/direct-rpc-shell-word`, models a direct
imported `fs.popen` sink. The case was classified outside that rule's
scope before running the suite.

Both runs used the query and library bytes from the verified
[v0.1.0-rc.3 archive](https://github.com/lucas-albers-lz4/codeql-ucode/releases/tag/v0.1.0-rc.3)
and the compatible macOS extractor recorded in the extraction
preflight. Release archive SHA-256
`724ee4743b3dd0cbafa28a8349aaa4e54d710d1ac466e24d135c644f7c8e0289`.
Suite SHA-256
`6d343f93e37c309b8461da9fafcf67d089737980d7ac42a5409e75df3bd442e5`.
Each run staged the exact `usr/share/rpcd/ucode/docker_rpc.uc` Git blob.
It routed plain under installed RPC raw mode and extracted once,
with zero extraction errors and zero SARIF alerts on both revisions.
One case was evaluated for applicability and left unscored. This is a
documented model boundary. The historical OpenVPN regression and the
markup-inconclusive BMX7 observation remain separate evidence.

The serial commands were `database init`, `database index-files`,
`database finalize`, the two extraction diagnostics queries and their
decodes, then `database analyze` with the bundled `code-scanning.qls`.
All phases exited zero. The [baseline receipt](baseline-receipt.json)
records both exact staged identities, digests and SARIF observations.

## Cost and decision

| Lane | Previous | Fixed |
| --- | ---: | ---: |
| C traced database creation | 3.27 s | 3.24 s |
| C suite analysis | 6.37 s | 6.44 s |
| LuCI init, indexing and finalization | 2.91 s | 1.96 s |
| LuCI diagnostics queries and decode | 3.80 s | 3.75 s |
| LuCI suite analysis | 3.89 s | 3.92 s |

The four SARIF artifacts yielded zero alerts or duplicate alert rows.
The mechanical comparisons took 0.06 s. Human triage time, practical
false-positive burden, overlap with OpenWrt Coverity or LuCI
JavaScript scanning, and compatible version update cost remain
unknown. These times exclude initial tool acquisition and preparation.
No GitHub or upstream CI workflow was modified.

**Decision: hold expansion to `rpcd`.** The runs establish an
inexpensive, reproducible baseline for this scope. The current case
set gives maintainers no actionable alert to review. Expanding to a
new component would add work without testing a specific additional
benefit identified by this pass. Keep #29 open for the owner's
decision about the evidence and human triage. No findings were
posted upstream.
