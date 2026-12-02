# 核查样张（按默认口径核查）

> 本份为对外展示的作品样张，供客户看「我们能查多实、多细」。所有数据为 2026-12-02 实测，每条带可点来源链接。

## 一、核查对象
- 对象名称：LiveContainer（iOS App 启动器，在「不真正安装」的情况下运行 iOS 应用）
- 类型：☑ 开源项目（并发布 iOS 侧载 IPA）
- 来源链接：https://github.com/LiveContainer/LiveContainer
- 官方文档：https://livecontainer.github.io/docs/intro

## 二、结论（一句话）
- 结论：☑ 部分可用（需签名；项目健康但只发 IPA，安装依赖 SideStore/AltStore，首次需电脑或付费签名服务）
- 一句话说明：项目本身健康、活跃、可信，但**不在 App Store**，只能靠 SideStore/AltStore 签名侧载——免费 Apple ID 每 7 天重签一次且首次需电脑；用第三方付费签名服务则可纯手机装。它本身不解决「免电脑」问题。

## 三、关键数据（逐项带来源链接）
| 项目 | 数值 | 来源链接 |
| --- | --- | --- |
| 星数（GitHub stars） | 14977 | https://github.com/LiveContainer/LiveContainer |
| 许可证（license） | AGPL-3.0（GNU Affero GPL v3） | https://raw.githubusercontent.com/LiveContainer/LiveContainer/main/LICENSE |
| 最近提交时间 | 2026-11-27 | https://github.com/LiveContainer/LiveContainer/commit/f7965ef83fe281f008de180c2ac4a90f093451f9 |
| 最新稳定版本 | 3.8.0（2026-07-17 发布）；nightly 持续到 2026-11-27 | https://github.com/LiveContainer/LiveContainer/releases/tag/3.8.0 |
| 是否需要签名 | 是（侧载，需签名；iOS 26 以下 JIT 可用时可绕过重签） | https://github.com/LiveContainer/LiveContainer |
| 所在区域是否上架 | 未上架 App Store（仅 GitHub 提供 IPA） | https://livecontainer.github.io/docs/installation |

## 四、来源可信度
- 主要来源：☑ GitHub　☑ 官方文档站（livecontainer.github.io）
- 可信度评级：☑ 高
- 理由：组织账号（LiveContainer/LiveContainer，原 khanhduytran0/LiveContainer 已迁移）、官网与 GitHub 互相印证；星数高、公开源码、AGPL 许可证齐全、文档完整（含中文）。README 主动警告第三方闭源构建风险，态度透明。

## 五、本机可行性（iOS 无电脑）
- 能否在本机（iPhone、无电脑）落地：☑ 取决于签名路径（见下）
- 是否涉及装机/签名：☑ 是
- 可行性说明（两条路径，结论不同）：
  1. **免费 Apple ID 签名**：LiveContainer 本身要装，靠 AltStore 2.2.1+ 或 SideStore 0.6.2+（官方文档要求）。这两者首次安装都需电脑，签名每 7 天重签一次；纯无电脑、从零开始装不了。
  2. **第三方签名服务（付费证书）**：可纯手机安装，签的是付费证书，有效期按服务商期限，非 7 天。但官方文档明确点名「Sideloadly、i4/3u Tools、NB Tool、以及大多数 online signer」**不受支持**，装错了可能无法正常工作。
  装好之后，可在一个 LiveContainer 里跑多个应用、突破免费开发者账号的 3 个/10 个 App ID 上限，后续操作都在手机上完成。

## 六、风险与注意事项
- **签名 7 天过期（仅免费签名路径）**：免费 Apple ID 签名每 7 天失效，需重新签名，否则应用打不开；用第三方付费证书则无 7 天限制。这是侧载方案的固有代价。
- **第三方闭源构建的高危风险**：官方 README 明确警告——所有应用都装在 LiveContainer 容器内，第三方闭源构建「拥有对全部数据的完全访问权，包括 Keychain 项和登录凭据」。一定要用官方开源构建。来源：https://github.com/LiveContainer/LiveContainer
- **数据隔离的边界**：它靠绕过 codesign / 容器方案实现「不安装也能跑」，本身属于对 iOS 签名与安装机制的规避，稳定性受系统版本影响（iOS 26 以上 JIT 行为有变化）。
- **AGPL-3.0 传染性**：若客户要基于它做二次开发并对外提供服务，源码需开源，商用前要评估。

## 七、未查到 / 未知项
- 作者团队规模与真实身份：未知（未公开）。
- 是否有安全审计报告：未查到，官方未声明。

## 八、核查信息
- 核查日期：2026-12-02
- 核查人：查验
