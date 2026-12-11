# GEO research data contract — reference implementation / GEO 研究数据契约参考实现

This is a small, offline research artifact accompanying [the study](../research-data-contract.en.md) ([中文](../research-data-contract.md)), not a standalone package or an empirical dataset. All observations, evidence and labels in the fixture are invented; no platform was queried. The research repository's [copyright notice](../../../../COPYRIGHT.md) applies. No independent open-source license is granted by this delivery. Third-party dependencies retain their own licenses.

这是文章配套的离线研究参考实现，不是独立软件或真实平台数据集。全部观测、证据及标签为虚构；没有调用生成式平台。适用研究文库著作权声明，未独立授予开源许可；依赖项遵守各自许可。

## Recompute / 复算

Python 3.13.5 on Linux was used for the local verification; Other Python and OS combinations have not been verified. Work in a trusted local directory. The exact installed dependency versions are recorded in `requirements.txt` (version pins, not a hash-locked supply-chain attestation). In a clean environment with package access:

```bash
python -m venv .venv
# Linux/macOS (Windows users: activate with .venv\Scripts\Activate.ps1 instead):
source .venv/bin/activate
python -m pip install -r requirements.txt
python validate.py --check-expected
python -m unittest discover -s tests -v
```

The first command creates an environment; installation needs a package source or an authorized local wheel cache. Validation and tests use local files only; no network calls, credentials or external models. Exit code 0 indicates successful validation (and, if requested, equality with the fixed expected result); 1 indicates a rejected bundle or mismatch. `--bundle PATH` selects another bundle using this trusted validator. Date-time and HTTP(S) URL constraints are enforced explicitly by Python rather than relying on optional JSON Schema format plugins. Review code and schema before running untrusted material; this is not a sandbox. Keep the manifest anchored to a trusted commit/digest; a regenerated manifest alone is not authentication. The script does not generate signatures, fetch sources, verify legal permission or judge semantic accuracy. The manifest covers the explicitly declared core and referenced raw artifacts, not this study's Markdown, itself, runtime caches or arbitrary unreferenced files. Extra manifest entries are rejected; unrelated unlisted filesystem files are ignored, so publish only the allowlisted files. Text-only profile: native screenshots, videos and multi-turn traces require an extension; do not describe this as lossless capture of all interfaces.

本地在 Linux / Python 3.13.5 环境验证；未测试其他系统及版本组合。安装需合法软件包来源，校验及测试本身离线运行。`--bundle PATH` 可检查其他契约包；`--check-expected` 对比固定结果，退出码 0/1 分别代表通过/拒绝。哈希清单仅覆盖核心文件及声明的原始文本，不覆盖清单自身或文章；未列出的任意磁盘文件不参加检查，因此发布时仍需按允许清单导出。不要运行不可信代码或 Schema；校验器不是安全沙箱、语义裁决器或授权验证器。当前仅文本参考实现，不支持完整截图、视频、多轮轨迹保存。

## Independent plan anchor / 独立计划锚定

Before real collection, independently retain the output of the following command (run from the trusted `repro` directory), with protocol documentation, time and custody records. Array order is significant; the profile uses Python JSON serialization with sorted object keys, ASCII escaping and compact separators, not a universal canonicalization standard. The digest covers the study/schema/protocol identifiers, window, queries, conditions, slots and gold snapshots. It excludes outcomes. Do not generate a replacement anchor from a suspect bundle.

真实采集前，应独立保管下列摘要及协议、时间和责任记录。该序列化约定保留数组顺序，不是通用规范化标准；摘要不包含观测结果。不得用待核验包重新生成预期锚点。

```bash
python -c "from validate import load_json, plan_digest; from pathlib import Path; print(plan_digest(load_json(Path('dataset.json'))))"
python validate.py --expected-plan-sha256 YOUR_INDEPENDENT_DIGEST --check-expected
```

Replace the placeholder with the independently recorded 64-character lowercase hexadecimal digest. Omit `--check-expected` for a new study unless an independent expected summary exists. Without an external digest, jointly removing a slot and its terminal record can pass internal validation. A digest alone does not prove preregistration time. / 将占位符替换为独立留存的摘要；新研究无独立预期结果时省略 `--check-expected`。未提供独立摘要时，同时删除计划槽位及对应终态可能通过包内校验；摘要本身不证明事前登记时间。

## Assets / 文件

| File | Purpose / 用途 |
| --- | --- |
| [protocol.md](protocol.md) | Frozen example protocol, data dictionary and acquisition guidance / 固定示例协议、数据字典与采集规则 |
| [dataset.json](dataset.json) | Synthetic exchange object; use as a structural example, not as real data / 合成数据结构示例 |
| [schema/dataset.schema.json](schema/dataset.schema.json) | Draft 2020-12 structural constraints / 结构约束 |
| [validate.py](validate.py) | Cross-record and manifest checks, deterministic summary / 跨记录、哈希校验及复算 |
| [expected-summary.json](expected-summary.json) | Independently specified fixture expectations / 固定预期值 |
| [tests/test_contract.py](tests/test_contract.py) | Positive and negative regression tests / 正反例回归 |
| [manifest.sha256](manifest.sha256) | Byte digests of declared payload / 声明载荷字节摘要 |
| [requirements.txt](requirements.txt) | Exact dependency versions observed / 依赖版本 |

For actual acquisition, duplicate the structure outside the publication tree, choose a new study ID, mark evidence as `observation`, use an approved scope, replace all invented rows and record real run conditions. Never overwrite a published version. In a new bundle, derive its manifest from the reviewed allowlist and use a separately specified expected result if applicable. Do not reuse the fixed synthetic expected-summary as empirical truth. See the protocol for explicit constraints and omissions.

真实采集须在独立工作副本中重新建立研究标识与权限范围、替换所有合成记录；不得覆盖已发布版本，不得以合成预期值作为真实结果。每个新版本应复核允许清单及独立计算预期（如适用）。
