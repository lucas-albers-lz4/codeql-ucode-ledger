# Component pilot follow-through

[Ledger #29](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/issues/29)
asks whether existing CodeQL rules add useful evidence at a manageable
cost. This wave qualified the C baseline with a known suite result,
screened public LuCI fixes against the released rule, and repeated the
manual OpenWrt operator path. It builds on the
[first component baseline](../component-pilot-kickoff/baseline.md).

The repository heads at preflight were ledger
`4866a9947cea104618a0fa48671ca2dd3ab50d4a`, OpenWrt consumer
`4cc67009e29cc565e9f3c4603ccff73b98b5ec78`, and ucode producer
`8f98ae6f5f336f4fc06a40ee7f83335a5c6c02c5`.
Independent review of ledger PR #31 matched its source identities,
receipts and timings before it merged as
`59e2264745b851a689d18679809e3de4a4fee275`.
[Baseline PR](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/pull/31)

## C/C++ positive and negative controls

Use the existing
[upstream arithmetic fixture](https://github.com/github/codeql/blob/ddc0325ff08acb437bfaf503904ab96360fb169a/cpp/ql/test/query-tests/Likely%20Bugs/Arithmetic/IntMultToLong/IntMultToLong.cpp)
and its
[checked-in expectation](https://github.com/github/codeql/blob/ddc0325ff08acb437bfaf503904ab96360fb169a/cpp/ql/test/query-tests/Likely%20Bugs/Arithmetic/IntMultToLong/IntMultToLong.expected).
The fixture and oracle came from the source commit for CodeQL 2.27.7.
The pre-output oracle expected line 2, columns 10–14 inclusive, to
emit `cpp/integer-multiplication-cast-to-long`. The promoted operand on
line 3 is an eligible near miss. The source was compiled to an object
and never run.

CodeQL 2.27.7 used the same 61-query `cpp-code-scanning.qls` and
`codeql/cpp-queries@1.10.2` as the first baseline. Homebrew Clang++
23.1.7 targeted x86-64 Linux musl. Commands use normalized paths.

```sh
clang++ --target=x86_64-openwrt-linux-musl -nostdinc -std=c++17 \
  -c STAGE/IntMultToLong.cpp -o OUTPUT/IntMultToLong.o
codeql database create DB --language=cpp --source-root=STAGE \
  --command="/opt/homebrew/bin/bash COMPILE_SCRIPT" --threads=1 \
  --ram=2048 --common-caches=CACHE --keep-trap
codeql database analyze DB SUITE --search-path=PACKS --threads=2 \
  --ram=4096 --format=sarifv2.1.0 --output=RESULT --common-caches=CACHE
```

Both CodeQL commands exited zero. Database creation took 3.22 s and
analysis took 5.24 s. The extractor logged a 25.98 MiB peak RSS.
The archived source bytes and one successful-file identity matched.
The entire suite emitted exactly one result with the expected ID,
path and span, reported in SARIF with exclusive end column 15.
Line 3 emitted zero results. The result qualifies the runner for a
known control. The three public `uhttpd` cases retain their original
miss scores. [Normalized receipt](receipt.json)

## Released LuCI rule applicability

The source screen used the verified rc.3 suite's direct returned-handler
field and named `fs.popen` shape. It found no new eligible case in this
small set.

| Public change | Disposition |
| --- | --- |
| [Dockerman](https://github.com/openwrt/luci/commit/ed11e49cf3edb3ad87ad5058d1ff027e418f198a) | Changed sink is `system`. Previously run and unscored. |
| [LXC](https://github.com/openwrt/luci/commit/fdc8eb01d0ee2d1c62cdecae80908f3d495e3469) | Path and ACL change outside the command-template rule. |
| [Tailscale](https://github.com/openwrt/luci/commit/507ab5e45c304543d4111af9a331db0f03be6bcb) | Nested shape already covered by the [historical ledger observations](../../claims/076-historical-tailscale-baseline.md). |
| [Core package version check](https://github.com/openwrt/luci/commit/89b55a7ae09796d360c64fb930189d0af74ce813) | The changed code is in a named helper, outside the direct returned-handler matcher. |
| [OpenVPN key-type validation](https://github.com/openwrt/luci/commit/f7b76d39701c6320ffb72d9c910911ca80b3ecb8) | The field is read through optional access into a local. The released matcher requires a direct field in the template. This is a distinct fix from the released historical regression. |

For the last row, both the upstream parent
`cd4cf04b328865a50145e22b8f75ba7cf849b429` and fix
`f7b76d39701c6320ffb72d9c910911ca80b3ecb8` supplied exact Git blobs.
This is an upstream pair. Both staged the same installed destination,
`usr/share/rpcd/ucode/luci.openvpn.uc`, routed once to plain rpcd raw
mode, extracted once with zero errors, and emitted zero alerts in the
rc.3 suite. The case remains unscored. Default-suite analysis took
3.69 s on the parent and 3.76 s on the fix. Database creation took
1.78 s and 1.77 s. The two diagnostic queries and decodes took 3.62 s
and 3.61 s. The bounded observation belongs with the existing producer
[application research map](https://github.com/lucas-albers-lz4/codeql-ucode/issues/195).
A source case outside the short list could still qualify.

The extraction fallback tested
[ucode #197](https://github.com/lucas-albers-lz4/codeql-ucode/issues/197)
using two byte-identical copies of the 25.12.7 LuCI extensionless rpcd
backend in one isolated stage. The installed-shaped copy routed plain
and extracted once. The repo-layout copy was excluded with
`no_ucode_route`. The diagnostics were empty. That confirms the
operating convention for the pinned release and exact file.
Compilation, query and runtime behavior of the backend are outside
that control.

These local ucode runs used the verified rc.3 QL and the compatible
macOS extractor from the first preflight. Each used a fresh owned
database and cache. The phase commands were `database init`,
`database index-files`, `database finalize`, diagnostics
`query run` and `bqrs decode`, and `database analyze` for the
OpenVPN pair. All recorded phases exited zero. The exact
routes, multiplicities and stage hashes are in the
[normalized receipt](receipt.json).

## Manual workflow walkthrough

```sh
gh workflow run base-openwrt-ucode.yml \
  -R lucas-albers-lz4/codeql-openwrt --ref main \
  -f profile=base-25-12 -f ubus_inventory=true
```

The [fresh hosted run](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/51834021208)
completed successfully in 80 s wall time on the pinned consumer main.
The [artifact ZIP](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/51834021208/artifacts/17866654522)
matched its GitHub digest. All 45 exact extracted-file identities,
four exclusions, zero extraction errors, three resolved queries, zero
SARIF results and the 36 exact optional syntax tuples matched the
existing rc.3 oracle. Both the raw diagnostic tables and receipt were
checked. The optional syntax inventory is a separate JSON file
inside the run artifact. The same resolved suite supplies SARIF.

[OpenWrt PR #327](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/327)
updated the README's rc.2 examples to rc.3 and added a short command
that exposes exact-once extraction, errors and inconclusive paths
from the existing coverage JSON. The command matched the fresh
artifact. A local mutation with one missing successful-file identity,
one extraction error and an inconclusive reason surfaced all three
changes. This change affects the documentation of the manual pilot.
The underlying formats, workflows and release lock are unchanged.
All 46 local contract tests passed. Independent review matched the
fresh artifact and the documented example. The
[branch contract run](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/51851047311)
passed at `8f854cc08e85d4826ca98d4c746101eb272ee3f8`. Its main-only
scan step skipped by design. The three regular hosted PR jobs also
passed. The documentation merged as
`9c6ec7473ad389483fe29f0573fe5148df73f5e4` on the reviewed tree
`d42686f49699cce391a04c5f5ff52623bab8be61`.

## Disposition

The standard C suite now has a positive runner control. The three
public C cases remain misses and the two separately measured ucode
case pairs remain unscored. The release workflow still has a known
historical positive and a reproducible pinned manual base artifact.
This wave found no actionable maintainer finding in the selected
production cases. Hold `rpcd` expansion and keep automatic dispatch
deferred under
[OpenWrt #272](https://github.com/lucas-albers-lz4/codeql-openwrt/issues/272).
Human triage cost, analysis overlap with existing scanners, and the
benefit of broader scope remain unknown. Keep #29 open for the pilot
owner's disposition. No upstream findings were sent.
