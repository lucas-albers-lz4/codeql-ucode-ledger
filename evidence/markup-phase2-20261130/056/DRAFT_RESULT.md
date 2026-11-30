# Claim 056 — template-arg-untrusted: Phase 2 re-discharge (DRAFT for principal)

PROPOSED TRANSITION: Blocked -> Partial (argument-flow edge unobservable on real shapes; residuals itemized).
Pins: luci b2e0be4b46ec0fd43394c081fa7c50657af14011; producer 9f486b40e5c54ad12d7de5c407858afaaf83a49f
(PR #189 merge; ancestry verified); extractor binary sha256 8204f818a7d8c6b6443c24b377f7ce45cfd89c538a252f39b66ad39661c93a22;
pack dbscheme a32b8f63d4545439bc632b4afd0d58ad64aa2a634736bcd341fba68b7690ad2b; aligned DB dbscheme
d4a9ef5db2dd934c94ddf59141331ded3531d4ec79d86702d8f75afc361fc9fd. Model: qwen4-max-preview.

## Proposed result text (claim-style)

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

## Residual gaps (why Partial, not Demonstrated)

R1. Extensionless paths + runtime `.ut` append (runtime.uc:119) unmodeled => 0/2 render + 0/40 include
    resolution; renderScopeName/includeScopeJoin starved of resolved roots.
R2. Real render dispatch shapes (cross-file, 3/4-arg, `scope ?? {}` coalesce) outside renderCall model.
R3. rpcCallFn FunctionExpression-only: 58 docker arrow methods + 7 tailscale assignment methods invisible.
R4. 5 extensionless rpcd backends unextracted (shebang accept rule); luci.dashboard outside brief binding.
R5. Shorthand scope AST representation in includeScopeJoin unverified (moot: resolution fails first).
R6. No real-corpus positive argument-edge instance exists at this pin (census-backed).

## Receipts
oracle.json (2/2 loads, 4/4 inconclusive byte-verified; render/request-args/method/include inventories;
reconciliations; runtime.uc:119 bytes), controls.json (3 controls + census), evidence/*.csv (11 decoded
CSVs), fixture-evidence/*.csv (3), run_pipeline.sh (idempotent re-run gate), census/*.json (regenerable).
All path:line from nl -ba over `git show <pin>` bytes. No runtime/exploit verdicts; no path_found; no gate lifts.
