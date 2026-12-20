**语言 / Language：** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**一套面向 NO ANTHROPIC / 针对作品的 NO CLAUDE 限制需求的定制许可证集合：提供 13 种 NA-1.3 基础许可证模板，不要求所有项目都被迫采用 MIT 风格许可。**

[![仓库许可证：GPL-3.0-only](https://img.shields.io/badge/Repository%20license-GPL--3.0--only-blue.svg)](LICENSE)
[![示例模板：MITNA-1.3](https://img.shields.io/badge/Example%20template-MITNA--1.3-red.svg)](MITna.md)
[![版本](https://img.shields.io/badge/version-1.3.1-informational.svg)](VERSION)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)

**项目版本：** 1.3.1 · **当前基础模板：** NA-1.3 · **历史可选变体：** NA-1.2 + CS-1.0 · **作者：** Qxw · [变更记录](CHANGELOG.md)

**仓库：** https://github.com/48ytw4q7zg-sudo/all_license_na · **上游：** https://github.com/the-shop/mitnc

> 本仓库提供许可证文本和采用文档，不是运行时工具或技术访问控制系统。NA 模板属于定制的 source-available 许可文本，不是 OSI 认可的标准开源许可证。采用前请阅读完整模板及[法律边界说明](LEGAL.md)。

---

## 1. 项目是什么？

all_license_na 将上游 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的思路扩展为一套多基础许可证模板。当前每个基础模板均保留对应原始许可证全文，并附加统一的 NA-1.3 条款。

目前 13 个模板覆盖 MIT、Apache-2.0、BSD-2-Clause、BSD-3-Clause、GPL-2.0、GPL-3.0、AGPL-3.0、LGPL-2.1、MPL-2.0、EPL-2.0、BSL-1.0、CC0-1.0 和 Unlicense。

核心政策边界是**针对作品本身**：任何主体明知地将受保护作品或材料交由 Claude / Anthropic 产品处理，就本作品受到排除。与本作品无关的 Claude 使用，不会单独导致个人永久失去许可资格。具体定义、范围、例外和传递义务，以你选择的完整许可证文本为准。

### 快速路径

1. 先阅读第 2 节，比较本项目、上游和代表性社区分支的差异。
2. 在[许可证矩阵](#3-许可证矩阵)中选择基础许可证。
3. 按照[安装与迁移指南](INSTALLATION.md)下载文件、替换适用的版权占位符，并保留完整许可证文本。
4. 在项目说明和包元数据中声明完整许可证名称及自定义 LicenseRef 标识。

---

## 2. 为什么选择本项目，而不是上游 MITNC 或其他分支？

本项目不主张所有衍生项目都不如自己，也不认为一种授权策略适用于所有人。真正的差异在于：**多种基础许可证选择、针对作品的 NA-1.3 限制，以及统一的采用和校验流程。**

| 比较维度 | 上游 the-shop/mitnc | 代表性社区衍生方案 | all_license_na |
|---|---|---|---|
| 基础许可证选择 | 以 MIT 风格的 MITNC-1.0 为核心 | 通常聚焦某一类政策或文档改动；独立项目可能提供更多配置 | 提供 13 种基础许可证对应的 NA-1.3 模板 |
| 排除实体 | 定义 Anthropic 及指定关联方、代表和 Anthropic 运营的系统 | 部分分支提出更广泛的实体、使用行为或结果交付排除 | NA-1.3 定义 Anthropic 集团、所有权/控制关系及特定定向活动 |
| Claude 处理 | MITNC-1.0 主要围绕排除 Anthropic 及其系统；其文本保留独立用户为自身非 Anthropic 目的使用自选工具的空间 | 例如 CipherLaw 的 MITNC-1.1 分支进一步细化排除与结果交付规则 | 明知地将本作品交给 Claude / Anthropic 产品处理，就本作品受到限制；与本作品无关的 Claude 使用不会造成永久身份禁令 |
| 额外源码共享义务 | 不是 MITNC-1.0 的核心条件 | 部分提案探索更严格的选择加入义务 | 保留独立命名的旧版 CS-1.0 变体，不把它静默加入当前 13 个 NA-1.3 模板 |
| 采用资料 | 提供安装、包元数据和徽章指导 | 各分支分别增加可选访问记录、徽章或采用量统计等功能 | 提供统一安装说明、包元数据示例、来源记录约定、验证脚本和 GitHub Actions |
| 维护与可追溯性 | 由上游项目维护 | 各 Fork 差异较大 | 统一模板版本、贡献流程、CI 检查和独立的上游研究记录 |

**已检查的代表性分支：** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion)、[try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking)、[delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge)、[nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics)、[Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) 和 [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude)。这些是代表性示例，并不表示已经审计上游的每一个 Fork。审查范围与结论见 [UPSTREAM.md](UPSTREAM.md)。

### 什么时候应该选择哪一个项目？

- **选择上游 MITNC：** 只需要简单的 MIT 风格许可，并且上游现有政策边界已经符合你的需求。
- **选择 all_license_na：** 希望保留 MIT 以外的基础许可路线，需要当前 NA-1.3 针对作品的处理限制，或者需要统一的安装、元数据及验证资料。
- **同时选择工具层访问控制：** 如果你的目标是阻止某个本地程序或 Agent 读取文件，应另行配置权限隔离。许可证本身不是技术屏障，无法独立阻止下载、抓取或模型处理。

独立项目 [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) 提供 22 种许可证配置和兼容性分析；[d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) 提供采用 FAQ、元数据示例和自动化流程。它们有不同的范围和设计取舍。本项目不宣称自己拥有最大的许可证目录。

---

## 3. 许可证矩阵

当前 13 个基础模板均为 NA-1.3。下表中的自定义标识均以 LicenseRef 开头，因为它们是定制许可证文本，不是 SPDX 标准许可证标识。

| 文件 | 原始许可证 | 原始 SPDX 标识 | 自定义标识 |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### 独立的历史材料

[MITna-cs.md](MITna-cs.md) 和 [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) 是基于 NA-1.2 的旧版 CS-1.0 材料，不属于当前 13 个 NA-1.3 基础模板。不要将旧版附录追加到当前 NA-1.3 模板。

---

## 4. 安装与采用

请先阅读[安装与迁移指南](INSTALLATION.md)，其中包括：

- 选择并下载一个许可证文件；
- 保留原始许可证全文和完整 NA 附加条款；
- 替换版权占位符；
- 避免静默覆盖已有 LICENSE 的安全安装方式；
- npm、Rust、Python 和 Maven 包元数据；
- 徽章及可复现的来源引用。

快速试用可以从当前 main 分支下载 Raw 文件。main 是可变分支，不是固定版本。v1.3.0 Tag 属于更早的 NA-1.2 版本，不应作为当前 NA-1.3 模板的固定引用。需要可复现采用时，请先审查具体提交，再固定其完整 commit SHA。

---

## 5. 验证、维护与贡献

仓库提供验证脚本和 GitHub Actions 工作流，用于检查许可证标记、原始文本完整性和必要署名。贡献请遵循 [CONTRIBUTING.md](CONTRIBUTING.md)。

- Fork 本仓库，并在自己的分支上开展工作。
- 保留原始许可证全文、来源记录和自定义 LicenseRef 标识。
- 新增模板时，同步登记 README 和验证脚本映射。
- 提交 PR 前运行验证脚本。
- main 是维护中的基准分支，直接修改需要经过作者审核。

本仓库自身采用标准 **GPL-3.0-only**，而自定义 GPL-3.0NA 是供其他作品单独选择的 LicenseRef 授权。二者是**两个独立授权轨道**，不会作为累计条件叠加到仓库同一副本上。详情见 [LEGAL.md](LEGAL.md)。

---

## 6. 文档与研究资料

| 文档 | 内容 |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | 安装、迁移、占位符、元数据、徽章和版本固定 |
| [ADOPTION.md](ADOPTION.md) | TDM opt-out、自托管控制、可选访问记录和水印的能力边界 |
| [LEGAL.md](LEGAL.md) | source-available 定位、GPL-3.0 / GPL-3.0NA 区分、NA-1.3 和旧版 CS-1.0 边界 |
| [UPSTREAM.md](UPSTREAM.md) | 上游 Issue / PR、代表性 Fork 比较、项目优势与不足 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 贡献规则、来源记录和自动验证 |
| [CHANGELOG.md](CHANGELOG.md) | 项目版本历史 |

---

## 7. 重要边界

- NA-1.3 是定制的 source-available 许可证文本，不是 OSI 认可的开源许可证。不要只把 NA 模板标注为 MIT、GPL、Apache 或其他原始 SPDX 许可证。
- 仅对你拥有权利或获得再许可授权的作品使用模板，不要删除第三方依赖的原始声明。
- 根目录 LICENSE 是标准 GPL-3.0-only；GPL-3.0NA 是独立的自定义 LicenseRef 模板。不要将二者描述成适用于同一作品、没有冲突的累计双重许可。
- 当前 13 个模板均为 NA-1.3；历史 CS-1.0 材料基于 NA-1.2，必须保持独立。
- 许可证不能从技术上阻止访问、爬取、下载或训练。确有技术限制需求时，应另行使用仓库权限、身份验证和部署访问控制。
- 可执行性、比例性和兼容性可能因司法辖区而不同。本项目不构成法律意见；重要用途应由合格律师审阅。

**作者：** Qxw。原始许可证文本的版权仍归各自权利人所有。

语言排序参考 Ethnologue 200（2026）总使用人数（母语者 + 第二语言使用者）。来源：[Ethnologue 200](https://www.ethnologue.com/insights/ethnologue200/)。
