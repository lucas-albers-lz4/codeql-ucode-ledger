# OpenWrt rc.3 pilot and upstream ucode extraction gate

Reviewed December 24, 2026. The hosted runs below are retained observations.
The December 24 comparison rechecked downloaded output against pinned
inputs and oracles. It did not dispatch a new OpenWrt scan.

## Released OpenWrt 25.12 pilot

The consumer checkout was clean at
`4cc67009e29cc565e9f3c4603ccff73b98b5ec78`. Its release lock selects
immutable `v0.1.0-rc.3` from producer
`2d1ea89316c3ead8729a4810c5a2aae26b648b8d` and CodeQL CLI 2.27.7.
The base source projection pins OpenWrt
`3ba977cd0d0f2e1e0ae835c467bbc6f7f8f7b9c5`, tree
`3a310d4ffeaafad808c3cadbd27583454e1feaf4`.
[Consumer integration](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/326) ·
[Release lock](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/4cc67009e29cc565e9f3c4603ccff73b98b5ec78/docs/r3-release-lock.json) ·
[Tagged build](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/50654812772) ·
[Immutable release](https://github.com/lucas-albers-lz4/codeql-ucode/releases/tag/v0.1.0-rc.3)

| Hosted run | Run wall time | Observation |
| --- | ---: | --- |
| [Standard base](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657740628) | 65 s | 45 expected paths extracted once each, four source exclusions, zero extraction diagnostics and zero SARIF results. |
| [Opt-in base](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657889352) | 82 s | Same extraction and default suite. The optional inventory matches all 36 pinned site tuples, split 18 each for `ubus` and `model.ubus`. |
| [Historical regression](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657743431) | 137 s | One `ucode/m4/direct-rpc-shell-word` result at `usr/share/rpcd/ucode/luci.openvpn.uc:71:115–132` on the pinned positive and zero on the fixed input. |
| [Native APK qualification](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50658054336) | 227 s | Four signed package inventories. 155 staged regular members, 37 successful extractions, 118 excluded routes, nine markup-inconclusive routes within the 37, zero extraction errors, and zero SARIF results. |

Both base manifests and release identities were compared with the consumer
lock and receipts. The opt-in result was also checked against the pinned
site oracle and the rc.3 source query digest. Both decoded base success and diagnostic tables matched the routes and
receipts. The package comparison used the checked-in native APK oracles, including their package metadata members.
It checked the path and digest map, each route, exact successful extraction
rows, diagnostics and SARIF result arrays. The package archives were
authenticated and staged by the hosted job. This offline comparison used
its outputs. The SHA-256 of the checked-in consumer release lock was
`18b7e9952037795fae8cf769117bb44d9501180f3609a1673e9a4ffed14cf828`.
The native fixture lock was
`24b52668e645b4dc8fa4a6dd31598c27827d9bcb5ddac6504f83a285ae9c8b1e`.
[Base profile](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/4cc67009e29cc565e9f3c4603ccff73b98b5ec78/docs/openwrt-base-25-12-source-profile.json) ·
[Site oracle](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/4cc67009e29cc565e9f3c4603ccff73b98b5ec78/docs/openwrt-base-25-12-ubus-oracle.json) ·
[Historical oracle](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/4cc67009e29cc565e9f3c4603ccff73b98b5ec78/docs/r3-openvpn-source-oracle.json) ·
[Native fixture lock](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/4cc67009e29cc565e9f3c4603ccff73b98b5ec78/evidence/native-apk-25-12/lock.json)

| Native APK | Members | Successfully extracted | Markup inconclusive |
| --- | ---: | ---: | ---: |
| `luci-app-adblock-fast` | 10 | 1 | 0 |
| `luci-base` | 79 | 18 | 8 |
| `luci-mod-status` | 34 | 1 | 1 |
| `wifi-scripts` | 32 | 17 | 0 |

The hosted default-suite analysis took 9.476 s and 8.271 s on the
standard and opt-in base runs. The additional inventory query and decode
took 6.773 s and 0.468 s, with 798,908,416 bytes peak memory for the
query. Package indexing took 0.936–1.155 s per package and analysis took
10.461–11.580 s per package. These phase times describe the retained
runs and do not measure human triage cost.

## Producer compatibility gate

[PR #208](https://github.com/lucas-albers-lz4/codeql-ucode/pull/208) merged as
`506b77e26eb285240164f4703ca2cafd438a603e`. The reviewed head
`022fafd302ac6331f3aaa55e6894ceca4706391d`, the hosted merge checkout
`5b2e61e14824a1618039d7e7b7d81fe58ae15e17`, and the merged commit all
have tree `56bbee36ca0c2b3a52b1ab4ff87d168f9135ae7a`.
The upstream fixture pin is `c26214c683b6b1ff3d2b1ec1a37a4796b456d7db`,
tree `fb99b660fdcaa4021c546f4f20171010ad45e070`. The fixture guide and
manifest enumerate the exact blobs, stage paths and byte digests.
[Fixture manifest](https://github.com/lucas-albers-lz4/codeql-ucode/blob/506b77e26eb285240164f4703ca2cafd438a603e/tests/fixtures/upstream-ucode/manifest.json) ·
[Hosted Linux gate](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/51459947945/job/159022454987)

The hosted compatibility step passed with CodeQL 2.27.7 in 17 s.
The artifact and independent review matched all 11 source-derived routes
and byte identities, with five plain and six markup-inconclusive routes.
Ten distinct files extracted once each. Only the intentionally unterminated
template comment lacked a success row. It produced two diagnostic entities,
the expected closing-symbol parse error and the missing close-field error.
The upstream runner's default template mode and the explicit raw argument
were checked from source. The gate extracts the selected bodies from the
pinned blobs. Its scope is routing and diagnostic outcomes for those bodies.
Phase peak memory was unavailable.

The follow-up [PR #209](https://github.com/lucas-albers-lz4/codeql-ucode/pull/209)
adds both template cases from `tests/custom/00_syntax/24_null_coalesce`.
The local CodeQL 2.27.7 run matched 13 routes, 12 successful identities
and the original two diagnostic entities. The two new cases each had
one successful row. Deleting the second expected ordinal failed stage
preparation. Deleting its matching successful row failed output
verification. The reviewed head `5ab55df1ce7edbefbaabd20689295887532b0080` took
7.38 s locally, including 0.580 s indexing, 1.080 s finalization and
3.701 s for both queries and decodes. All phases exited zero.
Independent review found two boundary defects in earlier drafts.
The corrected parser uses the same marker boundaries for validation
and slicing, including padded terminators, and rejects unsupported
mode arguments and compact support-file markers. The three controls
run inside the hosted compatibility step. The
extractor and QL dependencies were copied from the matching #208
build into fresh run-owned paths. The hosted Linux compatibility step
passed in 12 s and reproduced all 13 route decisions, 12 exact
successful-file rows and both diagnostic locations, labels and severities.
The ZIP preflight names the hosted checkout
`24bf298c2431f48f38e94616b746bd84231ea3de`, which has the reviewed head
and current base as parents and the reviewed tree
`5929ce8a3a0b731b0dfd8e943cd86c3305357acb`.
[Follow-up Linux gate](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/51672376034/job/159727657764)

## Artifact identities

Each archive was downloaded with
`gh api repos/lucas-albers-lz4/REPOSITORY/actions/artifacts/ID/zip`
and checked with `shasum -a 256`. All six downloads matched the digest
published by GitHub. Artifact links can expire. This record retains the
digests, input identities and comparison results.

| Artifact | ZIP SHA-256 |
| --- | --- |
| [Standard base 17378534187](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657740628/artifacts/17378534187) | `6557ff9a961a8565334a0fcf4ff7725d9f93a98d51d9bd7c4ea1e4c3318c532c` |
| [Opt-in base 17378034356](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657889352/artifacts/17378034356) | `b775a0ff62b418a0caae915b17c502c6e60870c9f5008c3beb9e72bbb74fabd9` |
| [Historical 17379151897](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50657743431/artifacts/17379151897) | `86ebd493f5118a50af13e046ddcee634fdb5fe74f87e0265b5f47d80ef57ca3e` |
| [Native APK 17378433436](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/50658054336/artifacts/17378433436) | `7284867560d1ee4a02124fcefaa2baaa0a6f661f6664ea85c14217d90c7de4c1` |
| [Compatibility 17716402819](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/51459947945/artifacts/17716402819) | `7eded04b5535c595113f614befe7d87fa57d7f116e7c933049c76f2e340bb65f` |
| [Two-case compatibility 17803752907](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/51672376034/artifacts/17803752907) | `97da73feb6a6db15f1114433aa6e49b589adc371de48fe033cd66044c3fada48` |

## Reuse for the component pilot

[Ledger #29](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/issues/29)
asks whether a small public-fix baseline is useful to maintainers. Use
the released OpenWrt artifacts as the LuCI runner reference, including
the installed-path convention for extensionless handlers. Count the
existing historical regression as a known regression check. Select the
LuCI evaluation case independently and freeze its expected locations
before inspecting results.

The first comparison needs one targeted `uhttpd` C database and one
small LuCI ucode slice, with separate case denominators and a fixed
baseline suite for each language. Track exact extraction identities,
actionable results, misses, extraction failures, unknown overlap and
operator time. This evidence packet leaves both case comparisons and
human triage cost pending. Keep `rpcd` behind the pilot's stop or expand
decision and keep dispatch manual under the existing
[automation decision](https://github.com/lucas-albers-lz4/codeql-openwrt/issues/272).
