# Component pilot kickoff

December 25, 2026. [Ledger #29](https://github.com/lucas-albers-lz4/codeql-ucode-ledger/issues/29)
asks whether an existing-rule comparison adds useful evidence at manageable
triage cost. The first wave covers `uhttpd` C and a small LuCI ucode slice.
The runs below cover extraction readiness. See the [baseline results](baseline.md) for subsequent case scoring.

The starting ledger revision was `4866a9947cea104618a0fa48671ca2dd3ab50d4a`.
OpenWrt consumer main was `4cc67009e29cc565e9f3c4603ccff73b98b5ec78`
and producer main was `8f98ae6f5f336f4fc06a40ee7f83335a5c6c02c5`.
The consumer revision supplies the released workflow reference described
in the [rc.3 evidence](../rc3-pilot-and-upstream-compatibility/README.md).
The local host was Darwin arm64 with 10 CPUs, 16 GiB RAM and 51 GiB free.
Runs used CodeQL 2.27.7, separate writable homes, caches and databases.
The CLI launcher SHA-256 was
`4cc0b30cb027a9e162bb7b2ae71a8de688ba5cb71b06fa46e5903d538e5e119c`.
Timing used `/usr/bin/time -p`; peak memory is unknown.

## uhttpd C

The OpenWrt [25.12.6](https://github.com/openwrt/openwrt/blob/v25.12.6/package/network/services/uhttpd/Makefile)
and [25.12.7](https://github.com/openwrt/openwrt/blob/v25.12.7/package/network/services/uhttpd/Makefile)
package recipes pin `373145f72c884c36a2b16f7f47e74ffae06bd754` and
`93b05e0b65d91c23c5aa8fdde378df1f174ec71d`, respectively. The
25.12.7 recipe belongs to OpenWrt commit
`9b2171e9c4934faed2e074f9075c26686b55b505`.
The clean fixed source checkout had tree
`7617b0d5d722a41713aaa864cb7a113f4d350088`.
The source-first expectation was one C extraction command per tracked
C path, with `ubus.c` and `client.c` essential for the later comparison.

```sh
CODEQL_EXTRACTOR_CPP_AUTOINSTALL_DEPENDENCIES=false codeql database create FIXED_DB \
  --language=cpp --build-mode=none --source-root=UHTTPD --threads=1 --ram=2048 \
  --common-caches=RUN_CACHE
```

Paths are normalized above. Exit 0 in 7.36 s. The command log matched
all 15 expected C identities once each. The extractor marked all 15
partial and zero fully extracted. It reported missing headers including
`libubox/list.h`, `libubox/blobmsg.h` and `ucode/vm.h`. This database
is unsuitable for case scoring.

| Public case in 25.12.7 | Affected translation unit | Baseline outcome |
| --- | --- | --- |
| [GHSA-788h-w5m4-j5xv](https://github.com/openwrt/uhttpd/security/advisories/GHSA-788h-w5m4-j5xv) | `ubus.c` | Miss in the subsequent baseline |
| [GHSA-p2hf-3hpj-hfpc](https://github.com/openwrt/uhttpd/security/advisories/GHSA-p2hf-3hpj-hfpc) | `client.c` | Miss in the subsequent baseline |
| [GHSA-8m22-f4hp-hpp4](https://github.com/openwrt/uhttpd/security/advisories/GHSA-8m22-f4hp-hpp4) | `ubus.c` | Miss in the subsequent baseline |

### Matched C extraction with pinned headers

The initial no-build run did not inherit headers from the OpenWrt
source checkout. The retry used the headers from the verified
[OpenWrt 25.12.7 x86/64 toolchain archive](https://downloads.openwrt.org/releases/25.12.7/targets/x86/64/sha256sums)
(SHA-256 `08b60eb657e9f83fcfa610a40a8c8c68fce68390d659a3d65443c5fcba502098`)
and release recipe pins for libubox
`ff13b89e82e64cdd7853419504e51ec0c7e487e0`, ubus
`24864e7840b3a02a9ef76284a373f6b2f00b8a9b`, ucode
`b885dd0fe1e974551fb1233ca5f3aa74d80b74d9`, ustream-ssl
`99f1c0db5a729f615bc5114b3b52fd8ac8083f34`, and json-c 0.18
nodoc (SHA-256 `602cdefc1d2aab8318fc0814b7ce7d59e72514d4276ca3eff92f35f86cf1c160`).
The Git dependency checkouts were clean. The json-c public headers were
generated from the pinned templates with target `inttypes.h`, JSON
Pointer and JSON Patch enabled.

Homebrew Clang 23.1.7 cross-compiled both units to x86-64 Linux musl
ELF objects. Both lanes use the same 25.12.7 headers and flags
(`-std=gnu99 -D_DEFAULT_SOURCE -D_FILE_OFFSET_BITS=64 -DHAVE_UBUS -DHAVE_TLS -DHAVE_UCODE`).
Only the `uhttpd` source revision differs. CodeQL 2.27.7 traced the
compile-only command with `database create --language=cpp`,
`--command="/opt/homebrew/bin/bash COMPILER_SCRIPT"`,
`--threads=1 --ram=2048 --common-caches=RUN_CACHE --keep-trap`.
Initial trace attempts with system `sh` and `dirname` failed with
`Bad CPU type in executable`. Using Homebrew Bash and shell builtins
resolved that independent tracer issue.

| Source | Imported translation units | Extractor failures | Elapsed | Highest per-extractor peak RSS |
| --- | --- | ---: | ---: | ---: |
| 25.12.6 | `client.c`, `ubus.c` | 0 | 3.27 s | 40.59 MiB |
| 25.12.7 | `client.c`, `ubus.c` | 0 | 3.24 s | 41.62 MiB |

Both commands exited 0. Each expected unit has one imported TRAP
entry, an archived source hash matching its checkout and no
missing-header or compiler errors in the extractor log. The 25.12.6
tree was `410cf690a49034033fedfe0c6f97664fe5f75aff`. Both source
checkouts were clean. The run directory retains the recorded commands,
input hashes and raw receipts. See the [baseline results](baseline.md) for scoring.

## LuCI ucode

The 25.12.7 [feed recipe](https://github.com/openwrt/openwrt/blob/v25.12.7/feeds.conf.default)
pins LuCI `4574ce50db23612dffab7edd4ea2c3ac4bdc72c6`, tree
`c124e62f8ee07b359e46d59839cab5c20304f33d`. A clean checkout supplied
the Git blobs. Installed paths follow its
[`luci.mk`](https://github.com/openwrt/luci/blob/4574ce50db23612dffab7edd4ea2c3ac4bdc72c6/luci.mk)
projection. These are source-staged bytes.

| Installed path | Git blob | Route |
| --- | --- | --- |
| `usr/share/ucode/luci/dispatcher.uc` | `99712b85e7bd1a22f300b00403bd66621b3d40f4` | Plain, extension |
| `usr/share/rpcd/ucode/luci` | `b54011a84f4f2f7b0eeb89dcb06034574cb49099` | Plain, installed rpcd raw mode |
| `usr/share/ucode/luci/template/bmx7/bmxstatus.ut` | `12a85187e4c335d1c06c11fa13cf7417748e5b40` | Markup, inconclusive |

The macOS extractor and pack were copied from the qualified local
upstream-compatibility run at producer
`022fafd302ac6331f3aaa55e6894ceca4706391d`. Its extractor sources,
grammar build scripts, QL and locks matched the rc.3 producer revision
`2d1ea89316c3ead8729a4810c5a2aae26b648b8d`. The copied binary SHA-256
was `4196e8204f5abb22741ce1f3090818db72f41c9495aed1f4438fe073590045ad`.

The preflight ran `database init`, `database index-files` over the
three-file stage, `database finalize`, then `query run` and
`bqrs decode --format=json --entities=id,url,string` for
`SuccessfullyExtractedFiles.ql` and `ExtractionErrors.ql`.
All phases exited 0. Init, index and finalize took 0.73, 1.03 and
1.27 s. Both diagnostics queries and decodes took 3.88 s combined.
All three source digests, route decisions and distinct success rows
matched, with zero extraction diagnostics.

The public [BMX7 status-page fix](https://github.com/openwrt/luci/commit/e5fe67e5f01d9b4334dbbf7eb9e1df0f8358987a)
changes a server-side template expression. The pinned 25.12.7 feed
blob still carries the earlier expression and the extracted route is
markup-inconclusive. The upstream change is a candidate for a distinct
branch comparison and supplies no release or existing-rule hit.
For the first scored ucode case, select a public fix with plain ucode
and an applicable released check. Keep that selection independent of
the existing OpenVPN regression.

See the [component decision](baseline.md#cost-and-decision) for baseline overlap, triage and the status of `rpcd` expansion.
