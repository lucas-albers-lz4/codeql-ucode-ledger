# Claim 052: Unescaped substitution in bounded markup subset

- Status: Partial
- Program: [Security-40](../planning/security-40-20261124.md), category E
- Producer: `lucas-albers-lz4/codeql-ucode` (historical pin: no .ut routing; see current reconciliation below)
- Producer commit: codeql-ucode 734555a9f56893e89e678cdee63028fc17ea5bc8; luci b2e0be4b46ec0fd43394c081fa7c50657af14011
- Consumer: `lucas-albers-lz4/codeql-openwrt` (file-routing / pack-contract receipts)
- Consumer commit: codeql-openwrt cc5f863021a099437beb8da66f53207712974a47
- Environment: local CodeQL CLI 2.27.4 (`gh codeql`), no CI; host details recorded per run

## Historical anchor

- GHSA-p5pg-wcpc-qg27 (unbound notice)
- GHSA-c6vf-395q-4jv6 (https-dns-proxy resolver_url)

Anchor role: motivation and source-shape specification only. The claim tests
analyzer observability of the shape at pinned sources; it does not assert the
historical vulnerability is present, exploitable, or patched in any build.

## Bounded question

Within the producer’s documented bounded markup CFG subset, which pinned .ut templates contain substitution nodes whose value source is untrusted, and does the graph distinguish escaped vs raw output forms?

## Method

Use only the supported bounded markup graph (clean roots per producer docs); inventory substitution node kinds in a manifested template set; no extractor-gate claim, no rendering semantics.

## Required evidence

- Bounded-subset eligibility receipt
- Node-kind multiset with template provenance
- Producer doc/pack digest defining the subset

## Controls

- Positive: raw-output substitution node in subset
- Near miss: escaped-output form
- Negative: template outside subset (recorded excluded, not analyzed)

## Out of scope

- No markup extractor gate pass
- No rendering/XSS execution claim
- No full markup CFG

## Notes

Producer bounded CFG limits are restated from its docs at execution pin.

## Historical result at 734555a9

Blocked — markup extractor gate; no supported bounded markup graph at the
pins. Security-40 lifts no gate.

- codeql-openwrt `docs/file-routing.md` (clean @cc5f8630): l.14 `.ut` →
  markup classification; l.20 "**Markup** is `markup_not_modeled`;
  classification does not claim a markup extractor."
- `docs/pack-contract.md` l.27 "Do not extract markup in M0–M3"; l.29
  "Markup stays `markup_not_modeled`. The extractor seven-case gate remains
  `codeql-ucode` work and is not claimed."
- Producer codeql-ucode @734555a9 (clean): `extractor.rs` has no `.ut`/markup
  routing; the `ucode_markup` tree-sitter grammar is present but its
  node-types are hidden at init (README l.13); query packs m3 (taint) / m4
  (request-args) contain no markup query. `TemplateSubstitution.qll` /
  `TemplateString.qll` are AST libs for template strings, not a routed `.ut`
  markup graph.
- 33 `.ut` templates exist in pinned luci b2e0be4b (manifestable) but are not
  extracted → substitution-node kinds and escaped-vs-raw forms unobservable.
  Detection gap: GHSA-p5pg-wcpc-qg27 / GHSA-c6vf-395q-4jv6 anchor shapes
  present in source, invisible to the analyzer.
- No node-kind multiset produced (method requires a supported bounded graph +
  producer doc/pack digest defining the subset; neither exists).
- Unblock: codeql-ucode markup extractor seven-case gate pass + `.ut` routing
  + a markup query pack defining the bounded subset; then re-run.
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

**Transition:** Blocked -> Partial. Blocked -> Partial (observability partial; model-shape residuals itemized below).

The #160 gate ("markup production dataflow doesn't exist; .ut unextracted") is SUPERSEDED: all 33 pinned
`.ut` templates extracted with zero ExtractionErrors rows (54 staged blobs, 49 extracted; the 5 drops are
extensionless rpcd blobs without a ucode shebang — extractor accept-rule probe kept in
evidence-corpus/extractor-accept-probe.{sh,out}). The merged m4 machinery runs over the real corpus and its
bounded graph is measurable: 357 expression tags in `.ut` (independent source census agrees exactly),
35 sanitizer-tag rows (22 attribute-safe-barrier, 5 partial-entityencode, 8 striptags-not-barrier), all
35 byte-verified against pinned blobs; every barrier row carries the `true` second argument. 322 tags
carry no sanitizer wrap (raw-strength derived; not sink rows).

MarkupSubstitutionSink.ql returns ZERO rows over the corpus; MarkupInterpolationExec.ql ZERO rows.
These zeros are model-shape results, not absence of the surface: MarkupInconclusive.ql returns 4 rows
(2 non-literal loadfile paths runtime.uc:75/:95; 2 dynamic include paths footer.ut:40, header.ut:7),
all 4 byte-verified. The render-side bridge admits only same-file 2-arg `render(tmpl, scope)` calls whose
loadfile carries `{raw_mode:false}`; the pin's only two such loads are runtime.uc:75/:95, both with
identifier paths built at runtime.uc:119 (`${template_directory}/${path}.ut`) — non-literal, and the
bridge matches literal paths as written (MarkupBridge.qll:106-114), so no render scope resolves
(P2RenderCalls 0 rows). Real taint-bearing backends (ddns, docker_rpc, tailscale, luci.wol: 199
request.args rows) contain no loadfile sites at all; dispatcher.uc's duser/fuser scope (dispatcher.uc:948,
rendered :953/:960) derives from http.formvalue/http.getenv, outside m3 RequestArgsAccess.

Controls: near-miss PASS — the three `entityencode(duser, true)` substitutions (luci-base sysauth.ut:25,
bootstrap sysauth.ut:15, footstrap sysauth.ut:104) are byte-verified barrier exclusions (duser is in the
dispatcher render scope). Negative PASS — bmx7/bmxnodes.ut (21 expression tags, zero loadfile references
in any staged .uc) yields zero rows. Positive FAIL-NO-ELIGIBLE-INSTANCE — census proves no real-corpus
request-args-taintable render site exists at this pin (taint-file set and loadfile-file set are disjoint);
no instance fabricated. Fixture leg on the SAME pack/HEAD: smoke PASS 3/3 core witnesses + D2/D4/exec/
inconclusive controls (SMOKE_EXIT=0), proving the machinery fires on modeled shapes.

Baseline reconciliation (#160: 274 substitutions / 28 entityencode refs, re-measured independently):
entityencode side matches exactly (28 comment-stripped token occurrences = 27 outermost expression-tag
calls + 1 statement-block use at footstrap header.ut:86). The 274 substitution count is NOT reproduced:
357 expression tags measured by two agreeing passes (analyzer + source). Likely #160 counted a narrower
tag class; recorded as discrepancy, not copied.

### Residual gaps (why Partial, not Demonstrated)

R1. Extensionless render/include paths + runtime `.ut` append (runtime.uc:119) unmodeled => 0/2 render
    paths and 0/40 include paths resolve (P2ResolvedIncludes: 40 rows, resolved_roots=0 each).
R2. Real render dispatch is cross-file/3-4-arg (runtime.uc:78/:80, dispatcher.uc 8 sites) — outside
    renderCall's same-file 2-arg declarator shape (MarkupBridge.qll:67).
R3. m3 taint identity = request.args only; dispatcher http.formvalue/http.getenv sources unmodeled.
R4. 5 extensionless rpcd backends silently unextracted (accept rule: extensionless requires
    `#!/usr/bin/ucode`); includes luci-base `luci` (request.args-bearing).
R5. No real-corpus positive sink instance exists (FAIL-NO-ELIGIBLE-INSTANCE with census) — Demonstrated
    requires a real row; none can be produced honestly at this pin.

### Receipts
oracle.json (35/35 sanitizer rows, 4/4 inconclusive, 2/2 loads byte-verified; strength labels; baseline),
controls.json (3 controls + census), evidence/*.csv (10 decoded CSVs), fixture-evidence/*.csv (3),
run_pipeline.sh (idempotent re-run gate). All path:line citations from nl -ba over `git show <pin>` bytes.
No runtime/exploit verdicts; no path_found; no gate lifts proposed.
