# Footstrap include targets and scope arguments

[Producer #194](https://github.com/lucas-albers-lz4/codeql-ucode/issues/194)
tracks the markup bridge. This pass asks what the current bridge observes
for one Footstrap header and the two partials it includes. The three files
match the [manual luci-dec07 profile](https://github.com/lucas-albers-lz4/codeql-openwrt/blob/9c6ec7473ad389483fe29f0573fe5148df73f5e4/docs/openwrt-luci-dec07-source-manifest.json)
byte for byte. The observation distinguishes literal target lookup, the
scope keys supplied at each call, and the bridge's same-name identifier
join. Each is relevant when interpreting a markup path in a scan artifact.

## Pins and pre-output oracle

- Producer `8f98ae6f5f336f4fc06a40ee7f83335a5c6c02c5` and consumer
  `9c6ec7473ad389483fe29f0573fe5148df73f5e4`, both clean.
- The clean OpenWrt 25.12.7 LuCI feed source was
  `4574ce50db23612dffab7edd4ea2c3ac4bdc72c6`, tree
  `c124e62f8ee07b359e46d59839cab5c20304f33d`. The consumer profile
  pins `20ec61d6bb3d980e03b498a9546a682ee8e8e280`. All three Git
  blob identities and SHA-256s matched that profile, whose manifest
  digest is
  `0d77f7cbbb98b06b42acc1360c52768e5dc10d2a4133d22bef223f5acf22d62f`.
- CodeQL CLI 2.27.7, launcher SHA-256
  `4cc0b30cb027a9e162bb7b2ae71a8de688ba5cb71b06fa46e5903d538e5e119c`.
  The macOS extractor binary SHA-256 is
  `4196e8204f5abb22741ce1f3090818db72f41c9495aed1f4438fe073590045ad`.
  The build came from the upstream compatibility preflight at
  `022fafd302ac6331f3aaa55e6894ceca4706391d`. Its extractor source,
  Cargo lock, build scripts and both QL packs matched the current
  producer tree. The lockfile SHA-256 is
  `bce2891940f09fcac3337b250707047ba9fd06d307abdbc7cb42c2ed193751a3`.

Pinned [LuCI runtime source](https://github.com/openwrt/luci/blob/4574ce50db23612dffab7edd4ea2c3ac4bdc72c6/modules/luci-base/ucode/runtime.uc)
defines the template root, appends `.ut` to the literal names, and forwards
`include` to `render_any`. Before running the probes, the
[source-derived oracle](oracle.json) recorded all four real call locations,
their expected root-relative targets, and the 12 scope fields. It predicts
two same-name joins for the shorthand fields of the `head` call. The real
`notice` calls pass literals and translation expressions, which do not
supply same-named identifiers for this predicate.

Two valid controls were included in the same database. An exact copy of
`notice.ut` under `themes/near-miss/` tests duplicate-basename selection.
The [identity control](scope-identity-control.ut) calls the same canonical
partial with `title: title` and `text: other`, so literal target and field
lookups still apply to both keys and the same-name join applies only to
`title`.

## Results

All five files routed to markup with `ut_markup_extension` and
`markup_not_modeled`, extracted exactly once, and emitted zero extraction
diagnostics. The source hashes and exact decoded output matched the
pre-output oracle with multiplicity.

| Observation | Real header calls | Identity control |
| --- | ---: | ---: |
| Distinct include calls with one canonical target each | 4 | 1 |
| Supplied scope fields | 12 | 2 |
| Same-name parent/child/name join tuples | 2 | 1 |

The three real `notice` calls each targeted the canonical partial. Their
ten supplied fields remained visible in the syntax inventory. The
duplicate basename appeared in extraction and received zero target rows.
The identity control contributed one `title` scope join and zero
`text` scope joins. The full [receipt](receipt.json) retains all
five invocation tuples, all 14 field identities by call and key, and the
three scope joins. Independent review matched the source oracle, both
controls and the raw outputs. The queries include AST entities before projecting
their stable source tuples.

## Reproduction

Copy the [three temporary QL probes](queries/) into the candidate query
pack's `testing` directory. The run used a fresh installed-path-shaped
stage under `CODEQL_UCODE_STAGED_ROOT`, run-owned HOME, TMPDIR, cache,
database and intermediate BQRS paths. The copied extractor and pack
dependencies came from the verified local build.

```sh
codeql database init DB --language=ucode --source-root=STAGE \
  --search-path=EXTRACTOR_PACK --common-caches=CACHE
codeql database index-files DB --language=ucode '--include=**/*' \
  --working-dir=STAGE --common-caches=CACHE
codeql database finalize DB --common-caches=CACHE
codeql query run QUERY --database=DB --search-path=PACK_SEARCH_PATH \
  --common-caches=CACHE --no-default-compilation-cache \
  --compilation-cache=COMPILE_CACHE --threads=1 --ram=2048 --output=BQRS
codeql bqrs decode BQRS --format=json --entities=id,url,string --output=JSON
```

Retain the routing receipt after indexing, then run
`SuccessfullyExtractedFiles.ql`, `ExtractionErrors.ql` and the three probes
as separate query/decode pairs. Each phase exited zero. Database init,
indexing and finalization totaled 2.42 s. Extraction queries and decode
took 4.04 s. The three focused probes and decode took 7.89 s. Peak memory
was unavailable. Paths above are normalized and the receipt links raw
output digests to stable path and tuple identities.

These are local static observations for selected source-staged templates.
The released routing status remains inconclusive for this markup. Runtime
scope propagation, target dispatch, sanitizer behavior and general
data-flow coverage remain outside the measured contract.
