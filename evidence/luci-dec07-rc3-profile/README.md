# LuCI dec07 profile on rc.3

December 27, 2026. This wave tested the existing manual
`luci-dec07` profile on rc.3 and repeated a bounded Footstrap markup
observation in the exact full source stage.
[Producer #194](https://github.com/lucas-albers-lz4/codeql-ucode/issues/194) ·
[Previous selected-template evidence](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/pull/34)

## Pins and oracle

The clean consumer checkout was
`9c6ec7473ad389483fe29f0573fe5148df73f5e4`. Its
[profile manifest](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/9c6ec7473ad389483fe29f0573fe5148df73f5e4/docs/openwrt-luci-dec07-source-manifest.json)
pins LuCI `20ec61d6bb3d980e03b498a9546a682ee8e8e280`, tree
`34a21921435c66d4297d3d2dfeddd6cb18f05105`. Before dispatch, the
clean LuCI checkout was checked against the manifest for the exact
Git mode, blob, path and SHA-256 of all 85 source identities. The stage
contains 77 unique destinations. The eight exclusions are six
test files and two tracked theme symlinks. The source-first oracle
records 51 plain routes and 26 markup routes, the latter retaining
`markup_not_modeled`. Each staged path was expected to extract once.

The installed Footstrap header and its two partials match the three
reviewed blobs in #34. That work staged the separate 25.12.7 LuCI pin.
This wave used the actual profile revision and staged the full set.
The oracle carries the four exact include target rows, 12 supplied
scope fields and two same-name join tuples for the real header. The
three real `notice` calls supply fields while producing zero same-name
joins for their literal or translation-expression values.

## Released manual profile

```sh
gh workflow run base-openwrt-ucode.yml \
  -R lucas-albers-lz4/codeql-openwrt --ref main \
  -f profile=luci-dec07 -f ubus_inventory=false
```

[Hosted run 52151506753](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/52151506753)
completed successfully on the pinned consumer head in 71 s of run
wall time. The downloaded
[artifact 17992886991](https://github.com/lucas-albers-lz4/codeql-openwrt/actions/runs/52151506753/artifacts/17992886991)
matched the GitHub ZIP digest recorded in the [receipt](receipt.json).
The [release lock](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/9c6ec7473ad389483fe29f0573fe5148df73f5e4/docs/r3-release-lock.json)
selects producer `2d1ea89316c3ead8729a4810c5a2aae26b648b8d`,
the immutable rc.3 bundle and CodeQL 2.27.7.

The actual coverage report, route receipt, stage digests and raw
successful-file path multiset matched all 77 staged identities.
Eight exclusions matched the manifest. There were 26 inconclusive
markup routes and zero extraction errors. The three default queries
matched the release lock. SARIF contained zero results from the
single alerting rule. The hosted decoded success table retains path
identity. The separate local decoded success table also retains
entity IDs.

Database init, indexing and finalization took 4.927 s combined.
The extraction diagnostics and decodes took 7.614 s. Suite analysis
took 8.201 s and reported 487,672 KB peak RSS. All recorded producer
commands exited zero. The run staged source Git blobs under their
installed paths. It exercised the released producer and existing
coverage consumer.

## Separate local model observation

The local replay used current producer
`8f98ae6f5f336f4fc06a40ee7f83335a5c6c02c5`, CodeQL 2.27.7 and the
same qualified macOS extractor pack and three temporary QL probes
used in #34. It staged exactly the 77 source files in a fresh owned
database and cache. The underlying producer checkout and source
remained clean. The selected source identities, all 77 route tuples,
all 77 successful identities and zero diagnostics matched the oracle.

The comparisons scoped the three probes to the Footstrap header and
matched all four target tuples, 12 scope-field tuples and two same-name
join tuples. Each invocation still resolved to its canonical target
with the rest of the manual profile present. The `notice` calls
retained ten scope fields and zero same-name joins. Exact tuples,
multiplicity and raw output digests are in the
[normalized receipt](receipt.json).

The local phases were `database init`, `database index-files`,
`database finalize`, and `query run` with `bqrs decode` for the
two diagnostics and the three explicit probes. All phases exited
zero. Database setup and extraction took 8.36 s, diagnostic queries
and decode took 6.71 s, and the three probe query/decode pairs took
12.28 s. Local peak RSS was unavailable. Rows outside the named
Footstrap caller were outside this comparison.

Independent review matched the source identities, both extraction receipts,
and the focused Footstrap tuples against the raw artifacts. The Footstrap
probes ran locally. The released workflow supplied
default-suite results and continues to report the selected markup
routes as inconclusive. The evidence supports this named static
lookup and scope observation alongside the released profile.
