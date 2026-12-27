# Component pilot CLI maintenance rehearsal

December 27, 2026. [Ledger #29](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/issues/29)
asks for the cost of one compatible tool update where practical.
This is a retrospective comparison of the previous and current CLI
releases on the same two C/C++ inputs. It follows the
[merged pilot closeout](../component-pilot-followthrough/README.md).
The reviewed closeout merged as
`1f74e1f76215b5272641f73dc1809245c8f052fc`.
[Ledger PR #32](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/pull/32)

## Inputs and method

The December 27 GitHub release API listed CodeQL 2.27.7 as latest.
Both versions used the macOS CLI and the C/C++ query packs from the
corresponding official release. The Linux C/C++ bundles supplied the
QL packs. The executable used for both compilations was Homebrew
Clang 23.1.7 on macOS arm64, targeting x86-64 Linux musl.

| Tool release | macOS CLI archive SHA-256 | C++ bundle SHA-256 |
| --- | --- | --- |
| [2.27.6](https://github.com/github/codeql-action/releases/tag/codeql-bundle-v2.27.6) | `ded9d52294b4ba4f89e6d1e83053bb94d07c50c9bdea9841ec9897e5fa2ffbc9` | `d8fde49c3d6debf6bddc3c2cc025a0c895a4b17535d2893f75b821a084092233` |
| [2.27.7](https://github.com/github/codeql-action/releases/tag/codeql-bundle-v2.27.7) | `855d710fe2e199b9361778e758b9db3e14c2e132ecb3786f94fc1163af2f45df` | `2488602f8d85350466e1ba7744d58ebde46ea23703ff8945fff2ac59d826a10e` |

Both resolved the same 61 queries in `cpp-code-scanning.qls` from
`codeql/cpp-queries@1.10.2`. Its SHA-256 was
`5a86509d584dff204cf22024284b84cdba2ca0d81f50d6104d8bb48f09982721`.
A comparison of 3,706 QL source, suite, pack metadata and compiled
query files found byte-identical QL sources and suites. It found 658
different `.qlx` files and 49 different `.yml` files.

The first input was the exact arithmetic-control fixture from the
previous wave. It expected one result at `IntMultToLong.cpp:2:10–14`
and none at the eligible near miss on line 3. The second was the fixed
`uhttpd` source `93b05e0b65d91c23c5aa8fdde378df1f174ec71d`, with
only `client.c` and `ubus.c` compiled using the same pinned 25.12.7
headers and options as the original [extraction record](../component-pilot-kickoff/README.md).
The repository and Git dependency checkouts were clean. The existing
2.27.7 result on the fixed input was zero alerts. This was the comparison
expectation recorded before output.

Each run used a fresh database, home, temp directory and writable
cache. The four compiler traces and analyses ran serially. The
commands below use normalized paths. The compile wrappers, exact
arguments, and input hashes remain with the local raw artifacts.

```sh
codeql database create DB --language=cpp --source-root=SOURCE \
  --command="/opt/homebrew/bin/bash COMPILE_SCRIPT" --threads=1 \
  --ram=2048 --common-caches=CACHE --keep-trap
codeql resolve queries --search-path=PACKS --format=json SUITE
codeql database analyze DB SUITE --search-path=PACKS --threads=2 \
  --ram=4096 --format=sarifv2.1.0 --output=RESULT --common-caches=CACHE
```

## Observed results and cost

All commands exited zero. Exact extracted identities, archived source
hashes, result multiplicity and rule IDs matched between the two
versions. Each control run reported one result at the expected
location and none on the eligible near miss. Each `uhttpd` run
reported both target units and four included headers as successfully
extracted and zero alerts. Neither version reported extractor failures.
[Normalized receipt](receipt.json)

| Run | 2.27.6 extraction | 2.27.6 analysis | 2.27.7 extraction | 2.27.7 analysis |
| --- | ---: | ---: | ---: | ---: |
| Arithmetic control | 5.00 s | 5.23 s | 2.61 s | 5.57 s |
| Fixed `uhttpd` slice | 3.25 s | 6.65 s | 3.47 s | 6.62 s |

Those phases totaled 20.13 s on 2.27.6 and 18.27 s on 2.27.7.
Both CLI installations were already available. Rechecking the two
cached installer ZIPs took 4.13 s. Downloading the 2.27.6 C++ bundle
took 2.02 s on this host. Unpacking the QL packs from the old and
already-cached current bundles took 0.62 s and 0.61 s. The exact
receipt comparison took 0.07 s. The run used elapsed timing. These
single-run measurements do not estimate an upgrade speedup, a full
CLI installation, hosted rollout cost or human triage effort.

The rehearsal fills the local tool-maintenance measurement in #29.
It does not change the earlier case scores. The current OpenWrt
release lock remains in place. The earlier hold on `rpcd` expansion
and automatic dispatch still applies.
