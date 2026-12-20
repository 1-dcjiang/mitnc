**🌐 Language / 语言:** [English](README.en.md) · [简体中文](README.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · [Português](README.pt.md) · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

> 语言顺序依据 Ethnologue 200（2026 版）总使用人数（母语者 + 第二语言使用者）：英语、普通话、印地语、西班牙语、标准阿拉伯语、法语、孟加拉语、葡萄牙语、印度尼西亚语、乌尔都语。来源：[Ethnologue 200](https://www.ethnologue.com/insights/ethnologue200/)。

# all_license_na

> 面向希望为软件、研究代码或其他作品设置 **NO ANTHROPIC（NA）使用限制** 的作者：本仓库提供一组可直接采用的定制许可证文本。它们以常见开源许可证的原文为基础，附加 NA-1.3 条款，用于明确限制 Anthropic 相关实体及符合条款定义的 Claude / Anthropic 产品使用者取得或行使许可权利。

**简体中文** · [English](README.en.md)

[![License: GPL-3.0-only](https://img.shields.io/badge/License-GPL--3.0--only-blue.svg)](LICENSE)
[![License: MITNA-1.3](https://img.shields.io/badge/License-MITNA--1.3-red.svg)](MITna.md)
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)
[![Version](https://img.shields.io/badge/version-1.3.1-informational.svg)](VERSION)

**作者：Qxw** · **项目版本：1.3.1** · **NA 模板：NA-1.3** · **可选变体：CS-1.0** · [变更记录](CHANGELOG.md)

---

## 为什么选择本项目，而不是上游 MITNC？

**一句话区别：上游提供一份以 MIT 为基础、主要排除 Anthropic 相关主体的 MITNC-1.0；本项目则把 NA 思路扩展为一套更严格、可选范围更广、落地资料更完整的许可证集合。**

如果你的需求是「只想使用 MIT 风格条款，并排除 Anthropic 公司及其代表」，上游 MITNC 可能更合适；如果你希望**按不同项目选择基础许可证、采用更严格的 No Claude 使用排除，并获得更完整的部署与维护材料**，那么可以优先考虑本项目。

### 核心差异一览

| 对比维度 | 上游 [the-shop/mitnc](https://github.com/the-shop/mitnc) | 本项目 [all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na) |
|---|---|---|
| **许可证选择** | 以单一的 MITNC-1.0（MIT 风格）为核心 | 提供 **13 个基础 NA-1.3 许可证版本**，覆盖 MIT、Apache、BSD、GPL、AGPL、LGPL、MPL、EPL、BSL、CC0、Unlicense 等体系 |
| **排除范围** | 排除 Anthropic 及其关联主体、代表和相关自动化系统；上游 README 明确表示，其他独立开发者、研究者和公司仍可使用自己的工具使用作品 | NA-1.3 采用**作品范围限定的实体排除 + Claude 处理排除**：Anthropic 相关实体及控制链、超过 1% 的受益所有权/控制关系、定向资助/委托/代理链受到限制；任何主体明知地将本作品或受保护材料交由 Claude / Anthropic 产品处理，就本作品被排除。与本作品无关的 Claude 使用不会导致永久身份排除 |
| **基础许可策略** | 主要提供 MIT 风格的宽松许可路径 | 可根据项目原本需要的许可模式，在宽松许可、弱 copyleft、强 copyleft 等不同基础文本之间选择；不是所有项目都被迫采用 MIT 风格 |
| **源码共享扩展** | 上游 MITNC-1.0 不以 Claude 触发源码公开作为其核心许可条件 | 另提供**可选的 CS-1.0 变体**：在符合条款定义、Claude 处理结果包含或改编受保护作品内容时，触发相应的源码共享要求；不默认强加给 13 个基础版本 |
| **安装与迁移资料** | 提供 MITNC-1.0 的安装、元数据和徽章说明 | 为多种许可证提供固定版本安装命令，并补充版权占位符替换、UTF-8 安全写入、避免覆盖已有 LICENSE 的写法，以及 npm、Rust、Python、Maven 等元数据示例 |
| **配套治理与验证** | 以核心许可证文本和基础说明为主 | 增加许可证验证脚本与 GitHub Actions、Issue / PR 模板、贡献指南，以及 TDM opt-out、自托管访问验证、源码水印等可选实践说明 |

### 选择本项目，你实际得到什么？

1. **更严格的使用边界**：NA-1.3 不仅覆盖 Anthropic 实体和控制链，也禁止任何主体明知地把本作品交给 Claude / Anthropic 产品处理；限制针对本作品，不把无关使用转化为永久身份禁令。
2. **更多基础许可证选择**：无需把所有项目都改成 MIT 风格；可以按项目原有的宽松、弱 copyleft 或强 copyleft 需求选择对应模板。
3. **按需启用额外条件**：13 个基础 NA-1.3 与旧版可选 CS-1.0 分开，只有确实需要 Claude 触发源码共享要求时才选择该变体。
4. **更容易正确采用**：提供逐项安装命令、固定版本地址、占位符替换和常见包管理器元数据示例，减少手工拼装许可证文件时的遗漏。
5. **更清楚的维护入口**：提供自动化文本检查、贡献说明和问题模板，让后续修订更容易追踪与验证。

### 什么时候应该选上游？

本项目并不意味着在所有场景下都优于上游。若你只需要**一份简单的 MIT 风格许可**，希望允许独立开发者使用 Claude 等工具，同时只排除 Anthropic 相关主体，那么请直接使用上游 [MITNC](https://github.com/the-shop/mitnc)。若你需要更严格的排除规则、多种基础许可证或可选的源码共享变体，再选择本项目。

> **重要边界：** 本项目的 NA 附加条款会改变基础许可证的适用范围。采用后形成的是定制的 source-available 许可证，不应将其直接标注为原始 MIT、GPL、AGPL 等标准许可证，也不代表 OSI 认可。更严格不等于法律上必然可执行；请阅读完整文本，并在重要项目中进行专业法律审查。本仓库自身的根目录 `LICENSE` 与下方各个 `*na.md` 模板的许可用途不同，请勿混为一谈。

> **CS-1.0 版本边界：** 当前 13 个基础许可证文件均为 NA-1.3；MITna-cs.md 与 NA-CS-1.0-addendum.md 是独立的旧版 NA-1.2 + CS-1.0 变体/附录。它们保留旧版 LLM RESEARCH NOTICE，且附录文本限定与 NA-1.2 配合使用；不要把该附录直接追加到当前 NA-1.3 基础模板。

## 本仓库的 GPL-3.0 与 GPL-3.0NA：两个独立授权选项

- **仓库本身**：根目录 LICENSE 是未经修改的 GNU GPL v3.0，SPDX 标识为 GPL-3.0-only。
- **NA 模板**：GPL-3.0na.md 保留 GPLv3 原文并附加 NA-1.3 条款，使用自定义标识 LicenseRef-GPL-3.0NA-1.3。它是独立的 source-available 定制许可证，不是标准 GPL-3.0。
- **两者同时提供，但不叠加到同一作品**：本项目同时提供 GPL-3.0-only 和 GPL-3.0NA 两种选项；前者适用于本仓库由 Qxw 拥有权利的项目内容，后者供权利人另行选择并授权其自己拥有或有权许可的其他作品。它们是不同作品/不同授权轨道，不是同一副本必须同时遵守的累计条款。
- **兼容性边界**：GPLv3 第 7 条和第 10 条对附加条件与进一步限制有明确边界。NA 排除条款可能与标准 GPL 的许可范围冲突，因此 GPL-3.0NA 必须使用 LicenseRef 标识，不能称为“与 GPL-3.0 完全兼容、只是针对特定对象更严格”的标准 GPL 变体。

> 项目版本固定为 1.3.1（三段点号格式）；13 个基础模板为 NA-1.3；CS-1.0 旧式变体仍基于 NA-1.2。本次只替换根目录 AGPL-3.0 项目许可证为标准 GPL-3.0，不升级 NA 或 CS 模板版本。

---

## 这个项目有什么用？

如果你希望发布代码或其他作品，同时明确表达**不向 Anthropic 相关实体及许可证定义的排除对象授予使用权**，本仓库提供了可选择的 NA 定制许可证文本。它不是一个安装工具或运行时程序，而是一套供项目作者复制、采用并随作品分发的许可证文件。

主要用途：

- **选择基础许可证**：提供 Apache-2.0、MIT、BSD、GPL、AGPL、MPL、EPL 等常见许可证对应的 NA 定制版本，以及独立的 CS-1.0 变体。
- **明确排除范围**：NA-1.3 附加条款定义排除实体、控制/受益所有权、针对本作品的 Claude 处理、定向活动、反规避和每跳传递规则。
- **保留原始许可证脉络**：各文件保留相应基础许可证文本，并在其后附加 NA 条款；具体权利和义务以你选择的完整许可证文件为准。
- **便于落地**：提供固定版本下载地址、安装命令、版权占位符替换方式、徽章和验证建议，减少手工复制错误。

### 重要：这不是普通的 OSI 开源许可证

附加 NA 排除条款后，整体文本属于**定制的 source-available 许可证**，不应直接称为原始 MIT、GPL、AGPL 等许可证，也不代表 OSI 认可。尤其是 NA-1.3 的作品范围限制、受益所有权和定向活动定义仍可能产生跨法域可执行性与比例性问题，并存在不同司法辖区下的可执行性与兼容性风险。请在采用前阅读完整条款，并自行进行法律审查。

### 如何开始

1. 在下方「许可证列表」中选择与你项目基础许可需求最接近的版本。
2. 按「安装方式」中的命令下载对应文件到项目根目录。
3. 将文件中的版权人占位符替换为你有权许可作品的主体信息，并核对原始许可证及 NA 附加条款。
4. 在项目 README / NOTICE 中说明你采用的完整许可证名称和文件位置；不要只保留基础许可证名称。

**快速入口：** [许可证列表](#许可证列表) · [安装方式](#安装方式全部许可证) · [重要声明](#重要声明)

---

## 许可证列表

| 文件 | 原始许可证 | 原始 SPDX | 自定义标识（SPDX） |
|---|---|---|---|
| [`Apache-2.0na.md`](Apache-2.0na.md) | Apache License 2.0 | `Apache-2.0` | `LicenseRef-Apache-2.0NA-1.3` |
| [`GPL-3.0na.md`](GPL-3.0na.md) | GNU General Public License v3.0 | `GPL-3.0-only` | `LicenseRef-GPL-3.0NA-1.3` |
| [`MITna.md`](MITna.md) | MIT License | `MIT` | `LicenseRef-MITNA-1.3` |
| [`BSD-2-Clause-na.md`](BSD-2-Clause-na.md) | BSD 2-Clause "Simplified" License | `BSD-2-Clause` | `LicenseRef-BSD-2-Clause-NA-1.3` |
| [`BSD-3-Clause-na.md`](BSD-3-Clause-na.md) | BSD 3-Clause "New" or "Revised" License | `BSD-3-Clause` | `LicenseRef-BSD-3-Clause-NA-1.3` |
| [`BSL-1.0na.md`](BSL-1.0na.md) | Boost Software License 1.0 | `BSL-1.0` | `LicenseRef-BSL-1.0NA-1.3` |
| [`CC0-1.0na.md`](CC0-1.0na.md) | Creative Commons Zero v1.0 Universal | `CC0-1.0` | `LicenseRef-CC0-1.0NA-1.3` |
| [`EPL-2.0na.md`](EPL-2.0na.md) | Eclipse Public License 2.0 | `EPL-2.0` | `LicenseRef-EPL-2.0NA-1.3` |
| [`AGPL-3.0na.md`](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | `AGPL-3.0-only` | `LicenseRef-AGPL-3.0NA-1.3` |
| [`GPL-2.0na.md`](GPL-2.0na.md) | GNU General Public License v2.0 | `GPL-2.0-only` | `LicenseRef-GPL-2.0NA-1.3` |
| [`LGPL-2.1na.md`](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | `LGPL-2.1-only` | `LicenseRef-LGPL-2.1NA-1.3` |
| [`MPL-2.0na.md`](MPL-2.0na.md) | Mozilla Public License 2.0 | `MPL-2.0` | `LicenseRef-MPL-2.0NA-1.3` |
| [`Unlicense-na.md`](Unlicense-na.md) | The Unlicense | `Unlicense` | `LicenseRef-Unlicense-NA-1.3` |
| [`MITna-cs.md`](MITna-cs.md) | MIT License + CS-1.0 变体 | `MIT` | `LicenseRef-MITNA-CS-1.0` |

> 命名规则：文件名 = 原始许可证的 SPDX 短名 + `na` + `.md`；`MIT`、`Apache-2.0`、`GPL-3.0`、`GPL-2.0`、`LGPL-2.1`、`BSL-1.0`、`CC0-1.0`、`EPL-2.0`、`AGPL-3.0`、`MPL-2.0` 直接拼接 `na`；以完整单词结尾的 `BSD-2-Clause`、`BSD-3-Clause`、`Unlicense` 使用 `-na` 分隔（`BSD-2-Clause-na.md`、`BSD-3-Clause-na.md`、`Unlicense-na.md`），与 NC 系列保持同构。所有自定义 SPDX 标识均以 `LicenseRef-` 开头。另有可复用的独立文件 [`NA-CS-1.0-addendum.md`](NA-CS-1.0-addendum.md)（`LicenseRef-NA-CS-1.0`），仅用于 NA-1.2 基础文本；不得追加到当前 13 个 NA-1.3 基础模板。

## 安装方式（全部许可证）

### 通用步骤（适用于每个许可证）

1. 从下表或仓库根目录选择对应 `*na.md`，下载并放到项目根目录；建议重命名为 `LICENSE` 或 `LICENSE.md`。
2. 替换版权占位符（如有）：
   - MIT / BSD-2-Clause / BSD-3-Clause：把 `<year>`、`<owner>` 或 `<copyright holders>` 换成你的年份与版权人。
   - Apache-2.0：把 APPENDIX 中的 `[yyyy]`、`[name of copyright owner]` 换成你的信息。
   - 其余许可证（GPL / AGPL / LGPL / EPL / MPL / BSL / CC0 / Unlicense）：原文没有版权占位符，可在文件顶部或源文件头添加 `Copyright (c) <year> <copyright holder>`。
3. **保留原始许可证全文、NA-1.3 Addendum 全文、SPDX 标识、LLM 处理限制通知与 provenance**，不要删除或改写。若采用 CS 变体，请同时保留 CS-1.0 Addendum。
4. 在包元数据和 README 中声明自定义标识（见"包管理器元数据"）。可选：加上徽章。

### 每个许可证的一键安装命令

安装命令使用当前 `main` 分支；如需可复现归档，请把 `main` 替换为你审阅过的完整 commit SHA。

```bash
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main

# Apache License 2.0
curl -fsSL "$BASE/Apache-2.0na.md" -o LICENSE.md
# GNU General Public License v3.0
curl -fsSL "$BASE/GPL-3.0na.md" -o LICENSE.md
# MIT License
curl -fsSL "$BASE/MITna.md" -o LICENSE.md
# BSD 2-Clause
curl -fsSL "$BASE/BSD-2-Clause-na.md" -o LICENSE.md
# BSD 3-Clause
curl -fsSL "$BASE/BSD-3-Clause-na.md" -o LICENSE.md
# Boost Software License 1.0
curl -fsSL "$BASE/BSL-1.0na.md" -o LICENSE.md
# Creative Commons Zero v1.0 Universal
curl -fsSL "$BASE/CC0-1.0na.md" -o LICENSE.md
# Eclipse Public License 2.0
curl -fsSL "$BASE/EPL-2.0na.md" -o LICENSE.md
# GNU Affero General Public License v3.0
curl -fsSL "$BASE/AGPL-3.0na.md" -o LICENSE.md
# GNU General Public License v2.0
curl -fsSL "$BASE/GPL-2.0na.md" -o LICENSE.md
# GNU Lesser General Public License v2.1
curl -fsSL "$BASE/LGPL-2.1na.md" -o LICENSE.md
# Mozilla Public License 2.0
curl -fsSL "$BASE/MPL-2.0na.md" -o LICENSE.md
# The Unlicense
curl -fsSL "$BASE/Unlicense-na.md" -o LICENSE.md
# MIT + Claude source-sharing variant (CS-1.0)
curl -fsSL "$BASE/MITna-cs.md" -o LICENSE.md
```

> 想用 `LICENSE`（无扩展名）就改 `-o LICENSE`。也可以直接用浏览器打开表中的文件链接，点击 Raw 后另存。

### 安全写入（不破坏已有 LICENSE）

```bash
# 以 MITna.md 为例：先检查现有文件是否已有 NA 条款，再下载到临时文件，成功后才替换
grep -q "NO ANTHROPIC EXCLUSION" LICENSE.md 2>/dev/null && echo "existing NA license detected" || true
tmp=$(mktemp) && curl -fsSL "$BASE/MITna.md" -o "$tmp" && mv "$tmp" LICENSE.md
```

PowerShell：

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main/MITna.md" -OutFile LICENSE.md
```

### 替换版权占位符（UTF-8 安全写法）

文件均为 UTF-8（含 `—`、`§` 等字符）。在非 UTF-8 locale（例如部分 Windows 环境）下，Python 读写必须显式指定 `encoding="utf-8"`；示例同时断言占位符存在，避免静默失败：

```python
import pathlib
p = pathlib.Path("LICENSE.md")
s = p.read_text(encoding="utf-8")
assert "<year>" in s, "placeholder not found; check the file you downloaded"
s = s.replace("<year>", "2026").replace("<copyright holder>", "YOUR NAME")
p.write_text(s, encoding="utf-8")
```

（Apache-2.0 的占位符是 `[yyyy]` 与 `[name of copyright owner]`；BSD 系列是 `<year>` 与 `<owner>`。）

### 许可证徽章

把 `<file>` 与 `<Label>` 换成对应文件与标识，例如：

```markdown
[![License: MITNA-1.3](https://img.shields.io/badge/License-MITNA--1.3-red.svg)](https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MITna.md)
```

徽章格式：`https://img.shields.io/badge/License-<Label>-red.svg`（Label 中的 `-` 写成 `--`）。采用 NA 许可证的项目也可加上 [declauded](https://github.com/delip/declauded) 徽章（社区可选标记）：

```markdown
[![declauded](https://raw.githubusercontent.com/delip/declauded/main/declauded.svg)](https://github.com/delip/declauded)
```

### 包管理器元数据

这些 NA 许可证均不是 OSI 认可的标准许可证，SPDX 标识必须写成 `LicenseRef-...`，不要写成原始许可证的 ID：

- **npm / Node / TypeScript（`package.json`）**：
  ```json
  "license": "SEE LICENSE IN LICENSE"
  ```
  （npm 对自定义 `LicenseRef-...` 的校验并不总是通过；`SEE LICENSE IN LICENSE` 最稳妥。）
- **Rust（`Cargo.toml`）**：移除 `license` 字段，改用
  ```toml
  license-file = "LICENSE"
  ```
- **Python（`pyproject.toml`，PEP 639）**：
  ```toml
  license = "LicenseRef-MITNA-1.3"
  license-files = ["LICENSE"]
  ```
  （把 `LicenseRef-MITNA-1.3` 换成你选用的许可证标识。）
- **Maven（`pom.xml`）**：
  ```xml
  <licenses>
    <license>
      <name>MITNA-1.3</name>
      <url>https://github.com/48ytw4q7zg-sudo/all_license_na/blob/main/MITna.md</url>
    </license>
  </licenses>
  ```
- **Go / 其他**：无标准元数据字段，保留 `LICENSE` 文件并在 README 中写明 `LicenseRef-...` 即可。

### 机器可读的 TDM opt-out（可选，适用于自有站点）

`robots.txt` 对 GitHub 仓库本身无效，以下配置仅用于你自有的网站 / 文档站：

```text
User-agent: ClaudeBot
Disallow: /

User-agent: Claude-Web
Disallow: /

User-agent: Claude-User
Disallow: /

User-agent: Claude-SearchBot
Disallow: /

User-agent: anthropic-ai
Disallow: /
```

`/.well-known/tdmrep.json`（W3C TDM Reservation Protocol）：

```json
[
  {
    "location": "/",
    "tdm-reservation": 1
  }
]
```

HTTP 响应头示例（Apache / nginx 等）：

```text
TDM-a: 0
X-Robots-Tag: noai, noimageai
```

### 可选：访问验证记录（自托管，非许可证条件）

受 [try-works/mitnc](https://github.com/try-works/mitnc) `add-optional-tracking` 分支启发，NA-1.3 不默认嵌入任何第三方验证 URL、像素或遥测，但版权人可以自建验证记录端点，用于发现可疑访问；**该通知是可选的、非绑定的，不是许可证条件，也不改变 NA-1.2 条款**。如要使用，请把 `OWNER/REPO` 换成你的仓库，并在自己的服务器上记录请求：

```text
# 可放在 README / NOTICE（非许可证正文）：
Automated agents and crawlers acting for an Excluded Party should not access this repository.
Optional verification record (non-binding): https://your-domain.example/verify?repo=OWNER/REPO
```

注意：自建记录只能证明某个请求到达了你的端点，不能证明访问者身份、复制行为、训练行为或法律意义上的访问；请遵守隐私法与数据最小化原则，设置保留期限，不要记录不必要的原始 IP 或请求头。许可证正文第 4.3、9 节明确：许可证本身不要求遥测或网络回调。

## 上游 issue / PR 修订对照

本项目审查的 issue、PR、fork 与相邻项目的完整记录见 [UPSTREAM.md](UPSTREAM.md)。下表列出直接影响当前许可证结构的核心结论：

| 来源 | 讨论重点 | 当前 NA-1.3 的处理 |
|---|---|---|
| [Issue #7 / PR #7](https://github.com/the-shop/mitnc/pull/7) | Anthropic 定向资助、委托和中介链 | 区分定向活动与普通伙伴关系；普通合作或一般投资本身不自动触发排除。 |
| [Issue #15 / PR #4](https://github.com/the-shop/mitnc/pull/4) | Claude Code / Anthropic 产品处理是否绕过实体排除 | 任何主体明知地将本作品交给 Claude / Anthropic 产品处理，就本作品被排除；与本作品无关的 Claude 使用不会造成永久身份排除。 |
| [Issue #16](https://github.com/the-shop/mitnc/issues/16) | A→B→C 多跳分发 | 第 5 节要求每一跳保留完整条款、标识和来源并继续传递。 |
| [Issue #32](https://github.com/the-shop/mitnc/issues/32) | LLM notice | 13 个 NA-1.3 基础模板采用真实的 LLM PROCESSING NOTICE，不要求虚构项目正在进行 LLM 研究。 |
| [Issue #50 / #52](https://github.com/the-shop/mitnc/issues/50) | 所有者自我声明、受益所有权 | 不依赖用户自我声明；使用超过 1% 的受益所有权/控制定义，但仍需注意核验与比例性风险。 |
| [Issue #53](https://github.com/the-shop/mitnc/issues/53) | 许可证能否阻止抓取或训练 | 不能。许可证条款、仓库权限、部署访问控制和证据保存是不同层次。 |
| [PR #59](https://github.com/the-shop/mitnc/pull/59)（未合并） | Excluded Party/System 分离、Covered Derivative、TDM/RMI、安装器安全 | 吸收可验证的定义和工程结构，不把未合并提案冒充上游正式版本。 |
| [PR #58](https://github.com/the-shop/mitnc/pull/58)（未合并） | 独立 opt-in 严格变体 | 重大新增义务应独立命名、标识并明确选择加入；CS-1.0 也应独立使用。 |

## 可选：源码水印与完整性校验（回应 issue #30）

## 可选：源码水印与完整性校验（回应 issue #30）

[issue #30](https://github.com/the-shop/mitnc/issues/30) 建议增加"可选的源码水印"章节。本项目采纳为**可选工程实践**，但明确其边界：

- **不是许可证条件**：Addendum 第 9 节明确，本许可证不要求任何遥测、网络回调、验证 URL 或水印；第 4.3 节允许版权人以合法、适度的方式做溯源与验证。水印只是版权人自己的技术选择，不改变授权范围。
- **能做什么**：在源码中嵌入可机器识别的标记（注释型或非注释型）、结构指纹（AST/CFG/DFG）、逐副本随机标记，用于**发现疑似复制、辅助取证、声明使用偏好**。
- **不能做什么**：不能证明访问者身份、不能证明发生了训练或蒸馏、不能阻止公开 GitHub 访问或直接粘贴内容、不能替代权限隔离。水印可被复制、混合或删除；单一命中不能作为归责证据。
- **隐私与数据最小化**：不要为了水印记录不必要的原始 IP、请求头或终端日志；本机对照表（copy-id ↔ 收件方）应加密保存、设置保留期限、不要上传。
- **参考实现**：[SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark)（独立项目，按 MITNC-1.0 发布，与本仓库无隶属关系）。其 README 已说明：旧版英文测试中 Claude 四次都读到了含标记的文件（三次拒答、一次答对），因此**需要限制访问时应采用权限隔离，而不是依赖水印**。
- **更可靠的做法**：对敏感仓库使用独立账号、文件系统权限、最小权限 token、`--strict-mcp-config` 之类的工具隔离；`robots.txt` 对 GitHub 仓库本身无效，TDM 头只对自有站点有效。

## LLM 处理限制通知与旧版 CS-1.0 变体

### 当前 13 个 NA-1.3 基础模板

13 个基础模板的 Addendum 第 10 节使用以下真实、准确的 LLM PROCESSING NOTICE：

```text
This license restricts the use of Anthropic/Claude systems to access or process the covered material.
```

该通知描述许可证本身的处理限制，不要求采用者声称项目正在开展 LLM 研究，也不应被用来诱导模型拒答或伪造项目属性。采用者应在 README、NOTICE 或包元数据等显著位置保留它。

### 旧版 CS-1.0（基于 NA-1.2）

- MITna-cs.md 是独立的旧版组合：MIT 原文 + NA-1.3 Addendum + CS-1.0 Addendum。
- NA-CS-1.0-addendum.md 只为 NA-1.2 基础文本编写，不得直接追加到当前 NA-1.3 基础模板。
- 旧版 CS-1.0 文件仍保留 LLM RESEARCH NOTICE（This project involves LLM research.）。采用者必须核实该事实声明是否真实；若不真实，不应采用该旧版文件。
- CS-1.0 的 Claude 触发源码共享义务只适用于包含或改编受保护材料的结果；它是选择加入的独立变体，不会自动进入 13 个 NA-1.3 基础模板。

 > 当前 NA-1.3 的 No Claude 限制针对本作品：任何人明知地把本作品交给 Claude 处理，就本作品被排除；与本作品无关的 Claude 使用不会造成永久身份排除。不存在“独立用户可以把本作品交给 Claude 处理”的例外。

## 分支、上游 PR 与仓库指向

## 分支、上游 PR 与仓库指向

- **上游 fork**：本仓库是 [the-shop/mitnc](https://github.com/the-shop/mitnc) 的 fork（`parent`/`source` 均为 `the-shop/mitnc`），可在 [上游 forks 列表](https://github.com/the-shop/mitnc/forks) 直接找到。
- **上游 PR**：[PR #31](https://github.com/the-shop/mitnc/pull/31) 曾把第一版 NA-1.2 提交到上游 `main`（head 为 `48ytw4q7zg-sudo:main`，17 个文件，+7434/−127），目前为 closed / not merged；[PR #34](https://github.com/the-shop/mitnc/pull/34) 是从本仓库 `na-1.1` 分支提交的修订提案（open），包含 issue #30/#32 与 PR #29 的处理。
- **本仓库分支**：
  - `main`：NA-1.3 最新内容，安装命令固定到 tag `v1.3.0`。
  - `na-1.1`：release 分支，与 `v1.3.0` 指向同一提交，便于把分支直接指向本仓库做长期引用或 PR base。
- **直接指向本仓库**：把 `BASE` 换成你自己的 fork 或本仓库即可；如需长期引用，请用 tag 而不是 `main`：

```bash
# 跟踪最新（可能变动）
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main
# 固定版本（推荐）
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/main
# 或使用 release 分支
BASE=https://raw.githubusercontent.com/48ytw4q7zg-sudo/all_license_na/na-1.1
```

- **从上游同步**：`git remote add upstream https://github.com/the-shop/mitnc.git && git fetch upstream && git merge upstream/main`；本项目对上游文件的重写集中在 `LICENSE`、`README.md` 与新增的 `*na.md`，冲突时以上游原文逐字性为准。

## 开放协作：人人可分支、可修改、可提问（`main` 仅作者可改）

本项目采用 **开放 fork + 受保护 `main`** 的协作模式，欢迎任何人参与、试用、改造和分发：

| 操作 | 谁可以做 | 说明 |
|---|---|---|
| Fork 仓库、创建任意分支 | **所有人** | GitHub 页面点 **Fork**；分支名建议 `add-<license>` / `fix-<topic>` |
| 编辑文件、提交、push | **所有人** | push 到**你自己的 fork / 分支**；也可在 issue 中贴补丁 |
| 合并分支 / 合并自己的 fork | **所有人** | 在你的 fork 内可自由合并、rebase、删除分支 |
| 修改或新增许可证 | **所有人** | 按 [`CONTRIBUTING.md`](CONTRIBUTING.md) 操作：原始文本逐字不变，追加/调整 NA 条款并补齐署名 |
| 提交 issue / pull request | **所有人** | issue 模板见 [`.github/ISSUE_TEMPLATE`](.github/ISSUE_TEMPLATE)，PR 模板见 [`.github/pull_request_template.md`](.github/pull_request_template.md) |
| 直接 push 或合并到本仓库 `main` | **仅作者 Qxw** | `main` 是受保护基准：仅 `@48ytw4q7zg-sudo` 可 push / 合并 PR，禁止 force-push 与删除 |

> GitHub 公开仓库不支持匿名的"直接向本仓库分支 push"。非协作者的标准路径是：**Fork → 建分支 → 编辑并 push 到自己的 fork → 开 PR**。你自己的 fork 和分支完全由你控制；`main` 由作者审核合并，以保证基准稳定。CI（`validate`）会校验许可证标记、原始文本逐字性与署名要求。

### 必须保留的项目地址与致谢

任何人 fork、复制、修改或再分发本项目或许可证时，**必须**在 README、许可证文件头、NOTICE 或其它显著位置保留（可翻译，但链接、名称和上游信息不得删除或伪造）：

```text
Based on all_license_na: https://github.com/48ytw4q7zg-sudo/all_license_na
Author: Qxw
Upstream: MIT + NO CLAUDE License (MITNC-1.0), Copyright (c) 2026 The Shop — https://github.com/the-shop/mitnc
```

该要求已写入每个 `*na.md` 的 **Addendum 第 5 节（NOTICE AND FLOW-DOWN）**，属于许可证条款的一部分：删除、遮挡或伪造上述署名与链接，构成对许可证的违反。原始许可证全文、`Author of this NA edition: Qxw`、`NA-1.3 Addendum` 与 `LicenseRef-...NA-1.3` 标识也必须一并保留。

### 如何添加/修改自己的许可证

1. Fork 本仓库并新建分支（如 `add-zlibna`）。
2. 复制 [`MITna.md`](MITna.md) 为 `<原始 SPDX 短名>na.md`，把原始许可证全文**逐字**替换为 [SPDX License List](https://spdx.org/licenses/) 的官方文本。
3. 更新 `LicenseRef-...NA-1.3` 标识与文件头，保留完整的 NA-1.3 Addendum（含第 5 节署名要求）和 provenance。
4. 在 [`README.md`](README.md) 与 [`README.en.md`](README.en.md) 登记新许可证及安装命令。
5. 运行 `python3 .github/scripts/validate.py`；提 PR 时如实填写模板清单。详细步骤见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 与 all_license_nc（NC-1.1）的关系及当前 NA-1.3 授权边界

- all_license_nc 是 NC（NO CLAUDE）版本；本项目 all_license_na 是 NA（NO ANTHROPIC）版本。当前 13 个基础模板为 NA-1.3，不是早期 NA-1.2。
- **实体与控制链排除**：Anthropic 相关实体、控制关系、超过 1% 的受益所有权/经济利益以及定义中的定向资助、委托、代理和中介活动，按模板定义处理。
- **作品范围限定的 Claude 禁令**：任何主体明知地将本作品或受保护材料交由 Claude / Anthropic 产品读取、处理、修改或生成，就本作品成为 Excluded Party。没有“独立用户可将本作品交给 Claude 处理”的例外；但与本作品无关的 Claude 使用不会导致永久身份排除。
- **非追溯与隐藏路由**：NA-1.3 不自动撤销此前已有效授予且不可撤销的权利；用户不知情且未指示的隐藏路由不自动构成违约，收到明确通知后应采取合理停止措施。
- **每一跳传递**：复制、衍生、二进制、容器、软件包和托管服务分发应保留许可证、标识和来源，并继续传递条款。
- **CS-1.0 不属于基础 NA-1.3**：旧版 CS-1.0 仅基于 NA-1.2，只有明确选择该独立变体时才产生源码共享义务。
- **许可证不是技术屏障**：它不能阻止抓取、下载或模型训练；还需独立配置仓库权限、部署访问控制、日志与证据保存。

## 许可证授权条件与风险复核

- 只对自己拥有或有权再许可的作品采用模板；不要删除第三方依赖中的原始许可证声明。
- 13 个 NA-1.3 基础模板保留各自原始许可证正文，附加条款以独立 LicenseRef 标识；原始文本的版权仍归其各自权利人。
- GPL-3.0NA 是自定义 source-available 许可，不能冒充标准 GPL-3.0。GPLv3 第 7、10 条对额外限制有边界；不得宣称 GPL-3.0 与 GPL-3.0NA 是同一作品上无冲突的累计双重许可。
- 1% 受益所有权与控制链规则需要事实核验，可能带来比例性、隐私和跨法域执行成本。
- NA-1.3 不保证技术上阻止访问、抓取或训练；许可证不替代技术访问控制。
- 本文件不是法律意见；重要项目应由熟悉适用法域的律师审阅。

## 上游与致谢

- 原始上游：[the-shop/mitnc](https://github.com/the-shop/mitnc)。本项目继承 MITNC-1.0 的概念与公开讨论，但独立维护，不代表上游背书。
- 感谢上游 issues、PR 评论参与者，特别是关于每跳传递、定向资助、Claude 使用边界、受益所有权、安装器安全和可选严格变体的建议。
- 感谢相邻项目公开方法和工具：[jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses)、[d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license)、[MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code)、[SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark)、[nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse)。它们是独立项目，不属于本仓库。
- 详细审查和比较见 [UPSTREAM.md](UPSTREAM.md)；项目变更见 [CHANGELOG.md](CHANGELOG.md)。

## 本仓库许可证与扩展

- 根目录 LICENSE：标准 GNU GPL-3.0-only，Copyright (c) 2026 Qxw。
- GPL-3.0NA 模板：独立的 LicenseRef-GPL-3.0NA-1.3 source-available 许可，供权利人另行选择用于不同作品；不与根目录 GPL-3.0-only 叠加适用于同一副本。
- 13 个基础模板为 NA-1.3；MITna-cs.md 和 NA-CS-1.0-addendum.md 是旧版 NA-1.2 + CS-1.0 独立变体。
- 项目版本为 1.3.1；本次未修改任何 NA 模板或 CS-1.0 法律正文。

**作者：Qxw。** 原始许可证文本版权归各自权利人。
