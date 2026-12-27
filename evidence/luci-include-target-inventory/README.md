# LuCI include target inventory

[Ucode #194](https://github.com/lucas-albers-lz4/codeql-ucode/issues/194)
owns the markup bridge. The explicit testing query in
[producer PR #210](https://github.com/lucas-albers-lz4/codeql-ucode/pull/210)
enumerates direct include syntax under the installed LuCI template
root. It distinguishes a target in the stage, a nonliteral path, and
a literal path with no staged target. These are syntax and static
lookup observations.

## Source-first expectation

The clean candidate checkout
`02e02c4be328dcc597d6d90c5e14c0e231a188c1` starts from
`8f98ae6f5f336f4fc06a40ee7f83335a5c6c02c5`.
The exact source manifest and three-query baseline are recorded in
[the rc.3 profile evidence](../luci-dec07-rc3-profile/README.md).
The source oracle used the same `luci-dec07` projection at LuCI
`20ec61d6bb3d980e03b498a9546a682ee8e8e280` and independently
inventoried the direct calls from the pinned Git bytes. It masked the two
comment examples and used the pinned runtime's template-root and
`.ut` convention for literal lookups. Oracle SHA-256
`d8b7a0ea80ed1510e4581908022b27fb04776e86e1c2b1fb87d5e0264f0f3499`.

The full stage retained the reviewed 77 source files without adding
synthetic controls. A separate fresh database staged the existing
markup bridge controls with two additional lookalikes. The expected
fixture rows distinguish canonical, qualified, missing canonical,
and computed targets. A member call and a markup comment should
produce no direct-call rows.

## Observed

The CodeQL 2.27.7 run matched all 77 exact extraction paths and routes
with zero extraction diagnostics. The explicit query matched the
pre-output oracle with 35 distinct call entities and exact tuple
multiplicity. The [receipt](receipt.json) retains all call positions,
dispositions and targets.

| Disposition | Calls | Scope |
| --- | ---: | --- |
| `resolved` | 32 | Each has one matching staged template path. |
| `nonliteral` | 2 | The root header and footer defer theme selection to runtime. |
| `literal_unresolved` | 1 | `admin_status/index.ut:59` names the conditional Lua view. The pinned source has `modules/luci-lua-runtime/luasrc/view/admin_status/luaindex.htm` outside the selected ucode stage. |

The fixture database matched all four expected inventory rows. The
canonical and qualified targets resolved. The missing canonical
target stayed unresolved with an extracted same-basename alternative.
The computed input was nonliteral. Both lookalikes were absent.
The existing markup bridge smoke verifier passed on that database.
Independent review matched the source oracle, exact head, local
receipts and test wiring. The optional-call exclusion was outside
these fixture rows.

Each local database used a fresh HOME, TMPDIR, cache, stage and
writable database. The copied extractor and dependencies matched the
prior verified build. The profile phases were `database init`,
`database index-files`, `database finalize`, then `query run` and
`bqrs decode` for successful files, extraction errors and the
inventory. One thread and a 2 GiB CLI RAM hint were used per query.
All phases exited zero. The profile inventory and decode took
1.97 s and 0.25 s. The complete 2.27.7 fixture verifier took
18.41 s. The same verifier passed on a fresh local CodeQL 2.27.4
database in 18.25 s, matching the CLI version used by the hosted
QL smoke jobs.

The candidate still resolves the same three default scan queries.
The released rc.3 manual profile continues to use its existing
locked bundle and markup-inconclusive disposition. This source
comparison supplies explicit testing evidence for a later reviewed
consumer or release decision.

## Linux candidate bundle

The [Linux release gate](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/52173658967)
passed on the GitHub merge checkout
`4c7bffa987c778d0302ea3efbdb90845e65564b7`. Its tree
`74ed50bb29392761dba11d713eb44415c824880d` matched the reviewed PR head.
The [retained artifact](https://github.com/lucas-albers-lz4/codeql-ucode/actions/runs/52173658967/artifacts/18001727967)
matched its ZIP digest. The bundle's query bytes matched the checkout
and manifest. Both native-package lane suite listings still contained
the same three default queries.
[Bundle comparison receipt](candidate-bundle-receipt.json)
