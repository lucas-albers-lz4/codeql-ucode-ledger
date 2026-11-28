#181 fail-open audit — pass 3 (2026-11-28)

Read-only citations + one light query on the existing `db2`. Completes acceptance item 1.

## Structural kinds — covered-generic (cited)

The 12 remaining structural kinds are threaded by the **generic evaluation-order machinery**,
not by kind-specific rules:

- `ControlFlowGraphImpl.qll:8` imports `codeql.controlflow.Cfg` (shared CFG framework;
  source of `StandardPostOrderTree`).
- `EvaluationTree` (`ControlFlowGraphImpl.qll:853-913`) is the catch-all: its
  `getChildNode` traverses **every** real child (`result = this.getAChild()`, `:900`)
  in post-order, excluding only `TExpression`/`TPrimaryExpression` wrappers, function
  bodies, declarator *names*, and assignment *targets* (`:901-912`).
  `EvaluationTree` roots cover declarations, expression statements, and every control
  root (if/while/for/for-in/switch selector+case-test/return/export — `:861-878`).
  → covers `arguments`, `computed_property_name`, `switch_body`, `default`,
  `else_clause`, `else_alt_clause`, `empty_statement`, and expression-tree internals.
- Call-argument → parameter binding: `DataFlowPrivate.qll:344`
  (`this.getExpr() = call.getCall().getArgument(i)`).
- Import/export plumbing: `ExportStatementTree extends StandardPostOrderTree` (`:521`);
  import/export specifier kinds are non-value children under the same traversal —
  classification: **intentionally-transparent** (module structure has no runtime
  value flow to lose).

## 16 no-node substitutions — localized, two hypotheses (Phase 1 will disambiguate)

All 16 sit in `applications/luci-app-dockerman/.../docker_rpc.uc` (lines 346-494):
13 Identifier occurrences (`scr_name`, `sig`, `obj`, `obj_name`, `method_name`, `e`),
2 CallExpressions, 1 SubscriptExpression. Since 77/93 substitution children DO get
value nodes via the generic traversal, these 16 are not a template-boundary artifact.
Hypotheses: (a) per-occurrence read nodes require variable linkage the traversal
doesn't establish for that occurrence (`DataFlowPrivate.qll:616` same-file identifier
resolution), or (b) they occur only in template position whose immediate child chain
drops a wrapper. Disambiguation is a Phase 1 witness question (the bridge reads exactly
these positions); recorded there rather than guessed here. Query: `q-nosub-nodes.ql`.

## Verdict summary (acceptance item 1 — COMPLETE)

- 29 census audit kinds: **6 kind-rule-referenced** (pass 1) + **13 covered-generic /
  intentionally-transparent with citations** + **`template_string`/`template_substitution`
  = intentional documented+tested boundary** + remaining leaves/comments = documented.
- Net genuine fail-open asks: **one** — the interpolation-boundary diagnostic (pass 2),
  plus the 16-occurrence anomaly (pass 3, folded into Phase 1 witnesses).
  The "29 silent FN" worst case is disproven: the audit set collapses to one design
  boundary and one localization question.

## Status

- Item 1: done (all 29 kinds have verdict + citation or an explicit open anomaly).
- Items 2-4: the fail-open deliverable reduces to the boundary diagnostic + witnesses —
  executed inside Phase 1 (#182) so the markup bridge and the diagnostic share the same
  DB runs and witness suite.
- No gate lift; no `path_found`; no runtime claim.
