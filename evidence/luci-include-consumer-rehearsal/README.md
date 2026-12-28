# LuCI include inventory consumer rehearsal

[OpenWrt draft PR #328](https://github.com/lucas-albers-lz4/codeql-openwrt/pull/328)
adds an opt-in include report for `luci-dec07`. The source oracle
from the [producer inventory](../luci-include-target-inventory/README.md)
governs exact source positions, staged targets and tuple multiplicity.
The pinned LuCI source includes a literal Lua fallback with no staged
ucode target and two theme includes with nonliteral paths.

The local replay used a fresh macOS database, the QL files and workspace
manifest from the verified [Linux candidate bundle](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/52173658967),
and a copied macOS extractor from unchanged source and grammar. After
77 exact path and route matches, eight source exclusions and zero
extraction errors, the candidate query and adapter produced 35 exact
site rows with unique call entities. The sidecar has 32 resolved staged
targets, two nonliteral paths and one unresolved literal. Independent
review reproduced the comparison against the pre-output source oracle
and verified the sidecar and rejection controls. The route receipt
contains 51 plain and 26 markup-inconclusive files.

Extraction took 8.41 s across database initialization, indexing and
finalization. The include query and decode took 3.66 s and 0.49 s.
Query, decode, validation and sidecar write together took 4.18 s.
The [receipt](receipt.json) gives exit statuses, phase peak RSS,
source and artifact hashes and the seven rejection outcomes. It
normalizes the disposable run, earlier run, consumer, producer, LuCI
checkout and CLI executable paths to `$RUN`, `$FIRST_RUN`,
`$CONSUMER`, `$PRODUCER`, `$LUCI` and `$CODEQL`. Artifact digests
are for the original bytes. The first local attempt stopped at a
diagnostic query because its archive projection omitted the root
CodeQL workspace manifest. The retry verified and included that
manifest before starting a new database.

The [hosted consumer contract](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/52348131945/job/161908470319)
passed 50 tests on a merge checkout with the same tree as the draft
head. The local rehearsal resolved the three default queries and
exercised the real include writer. The contract tests exercise default
and ubus option routing with mocks. The released workflow skipped its
scan job. The rc.3 asset manifest lacks the query, which its
capability check rejected. A new versioned bundle and a live Linux
consumer run are required before enabling this option in the manual
workflow. The result covers static template lookup in the selected
source stage.
