# Claim 056: Template/include argument propagation

- Status: Partial
- Program: [Security-40](../planning/security-40-20261124.md), category E
- Producer: `lucas-albers-lz4/codeql-ucode` (historical pin: no .ut routing; see current reconciliation below)
- Producer commit: codeql-ucode 734555a9f56893e89e678cdee63028fc17ea5bc8; luci b2e0be4b46ec0fd43394c081fa7c50657af14011
- Consumer: `lucas-albers-lz4/codeql-openwrt` (file-routing / pack-contract receipts)
- Consumer commit: codeql-openwrt cc5f863021a099437beb8da66f53207712974a47
- Environment: local CodeQL CLI 2.27.4 (`gh codeql`), no CI; host details recorded per run

## Historical anchor

- GHSA-q335-4c83-c88h (adblock-fast status errors from delegated blocklist names)

Anchor role: motivation and source-shape specification only. The claim tests
analyzer observability of the shape at pinned sources; it does not assert the
historical vulnerability is present, exploitable, or patched in any build.

## Bounded question

Within the bounded markup subset, which template/include call sites pass untrusted-derived arguments, and does the supported graph observe the argument→substitution edge?

## Method

New bounded decision justified by the XSS class (the old template-argument deferral required a distinct analysis need — this is it); stay inside documented subset; no production model.

## Required evidence

- Call-site multiset
- Argument-edge observation receipts
- Subset eligibility per site

## Controls

- Positive: include with request-derived argument in subset
- Near miss: literal argument
- Negative: site outside subset

## Out of scope

- No lift of the general template-argument deferral
- No interprocedural rendering claim

## Notes

None.

## Historical result at 734555a9

Blocked — same markup extractor gate as claim 052; the argument→substitution
edge is unobservable. Security-40 lifts no gate and does not lift the old
template-argument deferral.

- codeql-openwrt `docs/file-routing.md` l.20: markup is `markup_not_modeled`;
  `docs/pack-contract.md` l.27/29: do not extract markup in M0–M3; the
  seven-case extractor gate remains codeql-ucode work, not claimed.
- Producer codeql-ucode @734555a9 (clean): no `.ut` routing in `extractor.rs`;
  `ucode_markup` grammar hidden at init; no markup query pack (m3 taint / m4
  request-args). The "new bounded decision justified by the XSS class" still
  requires a supported bounded markup subset, which is documented as
  `markup_not_modeled` — so no call-site multiset or argument-edge observation
  receipt can be produced.
- 33 `.ut` templates in pinned luci b2e0be4b are manifestable but not
  extracted. Detection gap: GHSA-q335-4c83-c88h (adblock-fast status errors)
  anchor shape present in source, invisible to the analyzer.
- Unblock: codeql-ucode markup extractor seven-case gate pass + `.ut` routing
  + markup query pack defining the bounded subset and argument edges; then
  re-run this bounded decision.
- Evidence: codeql-openwrt/docs/{file-routing.md,pack-contract.md}; producer
  extractor/src/extractor.rs, README.md, ql/src/{m3,m4};
  `/root/workspace/work/security-40/probe-ucode/`.


## Current reconciliation (2026-11-24)

The historical finding above is scoped to divergent producer pin `734555a9` and must not be read as current-main behavior. At `9166af76cf6944e1b3ea5856a9176366a1f7a6ee`, markup AST and bounded CFG libraries exist and `.ut` routing is present. In the independently audited local fresh-pack 33-file run, all 33 pinned LuCI templates had one successful-file row and zero returned `ExtractionErrors` rows; every route remained `inconclusive` / `markup_not_modeled`. See the [portable identities and receipt](../evidence/issue160-20261124-markup-33-reconciliation/README.md) for exact paths, hashes, build-source edit, diagnostics and limitations. Extraction does not establish complete ASTs or modeled flow. Remaining work is tracked as codeql-ucode#182 (phase-gated: interpreter-pinned escaping design gate -> bridge rules -> ungate/re-measure -> per-package completion).

**Status remains blocked.** No supported executable markup-taint or template argument-to-substitution edge probe has been established in the inspected current source. A valid source-first positive and discriminating eligible near miss, a supported model/query, and exact extraction and result evidence are still needed to answer this claim; no gate or deferred track has been lifted. This observation makes no runtime, vulnerability, rendering or security-coverage claim. The historical verification prefix `629a708` and 641/641 result remain unknown; the bounded search does not prove a history rewrite.


## Source-staged consumer observation (2026-11-28)

The independently reviewed [12-file consumer receipt](../evidence/issue160-consumer-remeasurement-20261128/README.md) records a separate local observation at producer `9166af76cf6944e1b3ea5856a9176366a1f7a6ee`, consumer `44d19d7179b623a66ffdeb66f310d1119c1787c6`, and LuCI `b2e0be4b46ec0fd43394c081fa7c50657af14011`. The selected source files were projected to installed-style paths; they were not observed installed-image bytes. The copied producer extractor pack came from the earlier audited run and included a tree-sitter dependency edit; it was not an unmodified release build.

All 12 staged identities had producer routes of `markup`, `inconclusive` / `markup_not_modeled`: 11 `.ut` files and `uhttpd.uc`. The successful-file query returned one exact row per path and `ExtractionErrors` returned zero rows; these diagnostics do not establish full AST fidelity or exclude all failures. The actual consumer classified all 12 as markup with inconclusive evidence. The classifier-only `uhttpd.uc` content negative passed, with its expected tuple retained but no separately captured actual return value. Both check-only compiles warned of a memory increase, and both diagnostic evaluations warned that stage caching was disabled. No markup AST identity, substitution, or argument-edge query was run.

**Status remains blocked.** This source-staged observation does not establish installed bytes, trusted execution, runtime behavior, dataflow, rendering, vulnerability, or security coverage; it does not lift any gate or deferred track. See the receipt for exact identities, commands, provenance, warnings, and other limits.

## Result

**Transition:** Blocked -> Partial. Blocked -> Partial (argument-flow edge unobservable on real shapes; residuals itemized).

The bounded question — does untrusted template ARGUMENT flow from .uc call sites into template
substitutions — is now instrumented end-to-end by the merged bridge (TemplateLoadCall -> renderCall ->
renderScopeName -> scopeValueTainted -> substitutionSink / includeScopeJoin), and every stage's real-corpus
yield is measured with decoded CSVs:

- TemplateLoadCall: exactly 2 pin-wide `loadfile(..., {raw_mode:false})` sites, runtime.uc:75 (render_ucode)
  and runtime.uc:95 (trycompile probe, result discarded); both byte-verified, both non-literal identifier
  paths (built at runtime.uc:119 with `.ut` append) => MarkupInconclusive kind=loadfile rows 2/2 verified.
- renderCall inventory: 0 rows. The pin's real render dispatch is runtime.uc:78 `render(call, tmplfunc,
  null, scope ?? {})` (4-arg) / :80 `call(tmplfunc, null, scope ?? {})` (3-arg) and dispatcher.uc's 8
  `runtime.render(path, scope)` cross-file sites — none matches the same-file 2-arg object-scope declarator
  shape (MarkupBridge.qll:67). Source census: 91 render/loadfile call sites pin-wide (89 in staged subset),
  31 files; two independent passes agree, zero disagreements.
- renderScopeName: 0 rows (requires resolvedTemplateRoot; literal paths are extensionless, staged roots end
  .ut, runtime append unmodeled => 0 resolution). Scope-name multisets per render: EMPTY on the analyzer
  side; source-side scope shapes recorded (e.g. dispatcher.uc:948 `{duser:'root', fuser:user}`).
- Request-derived scope names per m3: P2RequestArgs 199 rows in 4 extracted files (ddns 7, docker_rpc 180,
  tailscale 4, luci.wol 8). Source census finds 6 request.args-bearing files; gap reconciled: luci-base
  `luci` staged-but-unextracted (no shebang), luci-mod-dashboard `luci.dashboard` not staged (outside the
  brief's 13-blob routing-remeasure rpcd binding; pin-wide rpcd = 17, staged = 13; the 4 out-of-scope
  backends enumerated in oracle.json). NONE of the request.args-bearing files contains a loadfile render
  site => no request-derived scope name reaches any template load at this pin.
- RPC method recognition: 19 methods in 6 files (ddns 4, example 2, rustdesk-server 5, weechat 4,
  wifihistory 2, luci.wol 2). docker_rpc.uc's 58 arrow-function `call:` methods and tailscale.uc's 7
  `methods.<name> = {...}` assignment tables are OUTSIDE rpcCallFn (FunctionExpression-only,
  Models.qll:375-384) — quantified residual, byte-censused.
- Include side: 40 include calls, P2IncludeJoins 0 rows, P2ResolvedIncludes 40 rows with resolved_roots=0
  each. Independent shape census (site set matches analyzer exactly): 21 literal-scope-no-samename +
  3 shorthand same-name scopes (footstrap header.ut:75/:166/:208, byte-verified) + 14 no-scope + 2 dynamic
  (footer.ut:40, header.ut:7). All paths extensionless; runtime `.ut` append (runtime.uc:119) unmodeled.
- Exec side: 23 exec-sink rows exist in backends, but MarkupInterpolationExec 0 rows — no rendered value
  reaches system/popen through the modeled graph.

Controls: positive FAIL-NO-ELIGIBLE-INSTANCE (census: taint-file set disjoint from loadfile-file set;
no fabricated instance); near-miss PASS (runtime.uc:95 discarded trycompile loadfile byte-verified and
correctly NOT a render argument edge); negative PASS (ddns.uc: 7 request.args rows, zero loadfile sites,
zero template rows). Fixture leg same pack/HEAD: PASS 3/3 + D2/D4/exec/inconclusive controls (SMOKE_EXIT=0)
— argument-flow edges fire on modeled fixture shapes (7 sink rows incl. include-via, 1 exec row).

### Residual gaps (why Partial, not Demonstrated)

R1. Extensionless paths + runtime `.ut` append (runtime.uc:119) unmodeled => 0/2 render + 0/40 include
    resolution; renderScopeName/includeScopeJoin starved of resolved roots.
R2. Real render dispatch shapes (cross-file, 3/4-arg, `scope ?? {}` coalesce) outside renderCall model.
R3. rpcCallFn FunctionExpression-only: 58 docker arrow methods + 7 tailscale assignment methods invisible.
R4. 5 extensionless rpcd backends unextracted (shebang accept rule); luci.dashboard outside brief binding.
R5. Shorthand scope AST representation in includeScopeJoin unverified (moot: resolution fails first).
R6. No real-corpus positive argument-edge instance exists at this pin (census-backed).

### Receipts
oracle.json (2/2 loads, 4/4 inconclusive byte-verified; render/request-args/method/include inventories;
reconciliations; runtime.uc:119 bytes), controls.json (3 controls + census), evidence/*.csv (11 decoded
CSVs), fixture-evidence/*.csv (3), run_pipeline.sh (idempotent re-run gate), census/*.json (regenerable).
All path:line from nl -ba over `git show <pin>` bytes. No runtime/exploit verdicts; no path_found; no gate lifts.
