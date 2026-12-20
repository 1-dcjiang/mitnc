# 上游审查、分支比较与致谢

审查日期：2026-12-20。原始上游：[the-shop/mitnc](https://github.com/the-shop/mitnc)。本项目：[all_license_na](https://github.com/48ytw4q7zg-sudo/all_license_na)。

本文件记录公开 issues、pull requests、forks 和相邻项目的审查结果，不构成法律意见，也不表示上游或相关项目认可本项目。

## 代表性分支的实际差异检查

以下分支差异以各仓库当时的 main 为比较基准，检查日期为 2026-12-20。这些是代表性案例，并不构成对所有 Fork 的完整审计。

| 仓库 / 分支 | 相对 main 修改的文件 | 实际观察到的变化 | 对本项目的参考意义 |
|---|---|---|---|
| [CipherLaw/mitnc — expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion) | LICENSE、README.md；领先 2 个提交 | 提出 MITNC-1.1 文案，扩展定义，并更详细地描述定向活动、结果交付和中介链 | 可用于比较如何界定为 Anthropic 定向委托、路由或交付作品的情形 |
| [try-works/mitnc — add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking) | LICENSE、README.md；领先 3 个提交 | 增加可选访问检测、验证记录，并讨论追踪像素 | 当前项目仅说明可选的自托管、非绑定记录，不默认嵌入第三方端点或像素 |
| [delip/mitnc — add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge) | README.md；领先 1 个提交 | 增加 declauded 徽章 | 属于展示层辅助，不改变许可授权条件 |
| [nagisanzenin/mitnc — docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics) | README.md；领先 2 个提交 | 增加社区采用情况统计 | 采用量需要披露扫描覆盖、时间戳和误报局限，不能当作执法证据 |
| [Priestru/mitnc — extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) | 仅 LICENSE；领先 1 个提交 | 增加使用行为触发：个人通过 Claude / Anthropic 产品处理作品时，就该次作品处理受到排除；条款强调排除针对使用行为，不永久针对个人 | 与 NA-1.3 针对作品的 Claude 处理边界具有直接比较价值；该分支没有同步修改 README |
| [welcome-to-the-sunny-side/mitnc — only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude) | LICENSE、README.md；领先 1 个提交 | 以明显讽刺性的 MITOC-1.0 文本反转普通授权对象，只授予 Anthropic，排除其他人 | 不是面向一般项目的排除 Anthropic 替代方案 |

以上比较基于检查日期可见的分支差异，不代表相关项目认可本项目，也不构成法律有效性验证或对全部仓库内容的穷尽审查。分支内容之后仍可能变化。

## 上游 issue 讨论

- [Issue #7 / PR #7](https://github.com/the-shop/mitnc/pull/7)：专项资助、委托、代理和中介链。应区分普通合作关系与定向支持的具体项目，避免无限扩张排除范围。
- [Issue #15 / PR #4](https://github.com/the-shop/mitnc/pull/4)：用户主动把作品交给 Claude 处理可能绕过实体排除。NA-1.3 将禁令限定为明知地把本作品交给 Claude 处理；与本作品无关的 Claude 使用不会导致永久身份排除。早期 NA-1.2 曾采用更宽的身份排除，现仅保留在旧版 CS-1.0 变体中。
- [Issue #16](https://github.com/the-shop/mitnc/issues/16)：A→B→C 每一跳都应传递完整条款、标识和来源；合同同意、衍生作品与纯事实数据仍需分别判断。
- [Issue #13](https://github.com/the-shop/mitnc/issues/13)：商业许可、间接控制、互惠、过渡、国际 IP 和安装卫生。吸收结构化定义、定向活动和 flow-down，不宜把所有投资者/伙伴一概排除。
- [Issue #50](https://github.com/the-shop/mitnc/issues/50)：真正权利人仍可依法处分其拥有的权利；要求独立书面授权比依赖用户自我声明更可靠。
- [Issue #52](https://github.com/the-shop/mitnc/issues/52)：任何持股即排除可能波及指数基金、员工股权和间接持有人；阈值与实际控制标准更易审查，但 1% 规则仍有核验和比例性风险。
- [Issue #32](https://github.com/the-shop/mitnc/issues/32)：当前 13 个 NA-1.3 基础模板使用真实的 LLM PROCESSING NOTICE，不要求作者声称项目从事 LLM 研究；旧版 NA-1.2 + CS-1.0 变体仍保留旧研究声明，若该事实不真实就不应采用。提示文字不是访问控制。
- [Issue #30](https://github.com/the-shop/mitnc/issues/30)：水印、结构指纹和 hooks 可辅助溯源，但不能保证阻止读取、抓取或训练。
- [Issue #53](https://github.com/the-shop/mitnc/issues/53)：许可证不能技术上阻止下载或训练，应保留版权链、版本、日志、通知和证据，不承诺自动执法。

## 上游 PR 创新

### [PR #59：MITNC-1.1](https://github.com/the-shop/mitnc/pull/59)（未合并）

可吸收的结构：将 Excluded Party（法律主体）与 Excluded System（模型/服务/爬虫/代理）分开；定义 Covered Derivative，避免把仅访问、引用或独立创作都夸大为衍生作品；明确每跳传递、下游权利、专利/数据库权、RMI、TDM、终止与补救；区分 Anthropic 定向资助与普通合作；安装器采用临时文件、失败清理、默认不覆盖、显式 FORCE 备份。

不直接复制：PR #59 仍是未合并提案；其狭窄附带处理许可与当前 NA-1.3 的作品范围限制不同：NA-1.3 不允许独立用户把本作品交给 Claude 处理，但不会因无关 Claude 使用永久排除个人。结构性改进与政策选择必须分开审查。

### [PR #58：MITNC-1.0-STRICT](https://github.com/the-shop/mitnc/pull/58)（未合并）

该提案把间接利益、数据经纪人、多层分包、第三方托管 Claude、合成数据、嵌入、Tokenizer、RL 轨迹和评测痕迹等更严格义务放在单独 opt-in 文件中。可吸收原则：重大新义务必须有独立名称、标识和明确选择加入，不得静默改变旧授权。CS-1.0 独立命名也遵循这一原则。

### 其他 PR

- [PR #23](https://github.com/the-shop/mitnc/pull/23)：访问记录 URL/像素不能证明复制或训练，且引入隐私和第三方依赖；本项目不默认嵌入追踪像素。
- [PR #26](https://github.com/the-shop/mitnc/pull/26)：采用量指标需披露扫描覆盖、误报、缓存和时间戳，不能作为执法证据。
- [PR #29](https://github.com/the-shop/mitnc/pull/29)：双语 README 互链，已扩展为多语言入口。
- [PR #33](https://github.com/the-shop/mitnc/pull/33)：CLAUDE.md 是非约束性请求，不能替代 LICENSE。
- [PR #34](https://github.com/the-shop/mitnc/pull/34)：本项目曾向上游提交 NA 提案；截至审查时仍未合并，不代表上游正式采纳。

## Fork 与相邻项目

上游 fork 列表：[the-shop/mitnc/forks](https://github.com/the-shop/mitnc/forks)。本次比较的是可识别的重点分支和相邻项目，不声称逐个审计所有 fork。

- [CSharperMantle/the-shop-mitnc](https://github.com/CSharperMantle/the-shop-mitnc)：检查到的文件基本是上游 MITNC-1.0 镜像，没有发现实质性独立条款创新。
- [Radium-bit/all_license_na](https://github.com/Radium-bit/all_license_na)：本项目的下游 fork，扩展了若干 NA 模板文件，但检查时仍保留旧 README 和根 AGPL LICENSE；不是上游官方版本，扩写条款必须逐项核对原文、授权范围和 SPDX。
- [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses)：独立项目，提供 22 种许可 profile 和兼容性分析；优势是覆盖广、按许可证家族分类清晰。
- [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license)：独立 VNAC-1.2 项目，提供 FAQ、Cargo/npm/Python 元数据示例、robots.txt/TDMRep 示例和自动化工作流；优势是采用者易上手、示例可执行。
- [MoyaMryia/refuse-claude-code](https://github.com/MoyaMryia/refuse-claude-code)：通过本地设置、deny hook、AGENTS.md/CLAUDE.md 和安装/验证脚本做工具层拒绝；比纯文档更可执行，但不能替代法律许可。
- [SevenKing9015/no-claude-watermark](https://github.com/SevenKing9015/no-claude-watermark)：源码标记、AST/CFG/DFG 指纹、多语言水印和 hooks 可辅助溯源，但不能保证阻止模型读取或训练。
- [nagisanzenin/mitnc-pulse](https://github.com/nagisanzenin/mitnc-pulse)：采用追踪、提交证据、JSON/RSS 和 dashboard；可学习公开方法论，但第三方遥测不应成为默认许可义务。

## 本项目优势与差距

**优势：** 覆盖 13 个许可证家族；区分原始许可证正文与 NA 附加条款并保留 provenance；NA-1.3 的实体/控制链、受益所有权和作品范围 Claude 处理排除更清晰；CS-1.0 独立命名并选择加入；有中英文主文档、验证脚本、贡献规范和上游问题映射；根目录 GPL-3.0-only 与可选 GPL-3.0NA 模板分轨，避免把自定义 LicenseRef 冒充标准 GPL。

**差距：** 旧版 NA-1.2 对任何曾使用 Claude 的独立用户作身份排除，范围极宽；当前 NA-1.3 已把排除限定为明知地处理本作品，仍需审查受益所有权、定向活动和跨法域可执行性。旧版 CS-1.0 的“This project involves LLM research”对部分采用者可能不真实；当前 13 个 NA-1.3 基础模板已改用准确的 LLM PROCESSING NOTICE。GPL-3.0NA 不应描述为与标准 GPL 无冲突的累计许可。许可证不能技术上阻止抓取或训练；法律条款、仓库权限、部署访问控制和证据保存应分层设计。

## 当前版本和授权状态

- 项目版本：**1.3.1**（三段点号格式，本次不提高版本号）。
- 根目录项目许可证：**GPL-3.0-only**。
- 13 个基础模板：**NA-1.3**；旧式可选源码共享变体：**NA-1.2 + CS-1.0**。
- GPL-3.0NA 是自定义 source-available LicenseRef，不是标准 GPL-3.0。
- 上游：[the-shop/mitnc](https://github.com/the-shop/mitnc)；作者及 NA 改编：Qxw。
- 公开讨论：[Issues](https://github.com/the-shop/mitnc/issues) · [Pull requests](https://github.com/the-shop/mitnc/pulls) · [Forks](https://github.com/the-shop/mitnc/forks)。

**免责声明：** 本文件仅记录公开项目内容和技术审查，不构成法律意见。拟采用许可证前，请由熟悉相关司法辖区的律师审阅。