# 核查样张（按默认口径核查）

> 本份为对外展示的作品样张，主题为「真假开源」核查。所有数据为 2026-12-03 实测，每条带可核出处（GitHub API / 仓库文件 / release 资产）。

## 一、核查对象
- 对象名称：KMusic（仓库 `Mac-XK/KMusic`，发布物名为「歌一刀」，README 声称基于 SwiftUI 的多源音乐聚合播放器，iOS/macOS）
- 类型：☑ 开源项目（对外声称开源）
- 来源链接：https://github.com/Mac-XK/KMusic
- 核查主题：源码在哪、仓库发的包和源码是否同一份、许可证、最近提交。

## 二、结论（一句话）
- 结论：☑ 不可用（不可验证）
- 一句话说明：仓库**没有可编译的 Swift 源码、没有 LICENSE 文件**，却对外声称「MIT 开源 + SwiftUI 源码」，并发布 ipa——包与源码对不上，无法从仓库复现它发的应用。这是「声称开源、实际无源码」的典型样本。

## 三、关键数据（逐项带可核出处）
| 项目 | 数值 | 来源 |
| --- | --- | --- |
| 星数（GitHub stars） | 467 | https://api.github.com/repos/Mac-XK/KMusic |
| 主语言 | JavaScript（不是 Swift） | https://api.github.com/repos/Mac-XK/KMusic |
| 许可证（GitHub 识别） | null（无 LICENSE 文件，未识别到任何许可证） | https://api.github.com/repos/Mac-XK/KMusic |
| README 自述许可证 | 声称 MIT（并链接 `LICENSE` 文件） | https://github.com/Mac-XK/KMusic/blob/main/README.md#L90 |
| 仓库根目录文件 | 仅 6 个：README.md + 5 个 .js 音源文件，无 .xcodeproj、无 Swift 源码 | https://github.com/Mac-XK/KMusic/tree/main |
| 最近提交时间 | 2026-08-21（已 3 个多月无提交） | https://api.github.com/repos/Mac-XK/KMusic/commits |
| 最新发布物 | ipa 文件 `_2.3.0_22.2.ipa`（约 3.8 MB） | https://github.com/Mac-XK/KMusic/releases/tag/歌一刀2.3.0 |
| 是否归档 | 否 | https://api.github.com/repos/Mac-XK/KMusic |

## 四、来源可信度
- 主要来源：☑ GitHub（仓库 + API 实测）
- 可信度评级：☑ 低
- 理由：仓库存在、有星、未归档，但**源码与宣传不符**。三条硬事实：① 主语言是 JavaScript，不是宣称的 Swift；② 根目录没有任何 Swift 源码和 Xcode 工程；③ GitHub 识别 `license=null`，README 里「MIT License(LICENSE)」链接指向一个仓库里不存在的文件。

## 五、包与源码一致性（本样张核心）

| 维度 | 事实 | 出处 |
| --- | --- | --- |
| 源码在哪 | 仓库里没有 Swift 源码，只有 5 个音源 `.js` 脚本 | https://github.com/Mac-XK/KMusic/tree/main |
| 发布的包 | release 发的是编译好的 `.ipa`（歌一刀 2.3.0） | https://github.com/Mac-XK/KMusic/releases |
| 包 vs 源码 | 无法对应：没有源码，无法从仓库重新编译出该 ipa | 上述两处 |
| 许可证 | 声称 MIT，但无 LICENSE 文件，GitHub 识别为 null | https://api.github.com/repos/Mac-XK/KMusic |
| 活跃度 | 最近提交 2026-08-21，单一作者（Mac-XK），最近 30 条提交均为同一人 | https://api.github.com/repos/Mac-XK/KMusic/commits |

## 六、风险与注意事项
- **无源码**：仓库不提供它自称「SwiftUI 多源播放器」的任何 Swift 源码，只有音源脚本，等于「只有配方没有产品」。
- **无许可证文件**：README 声称 MIT，但 `LICENSE` 文件不存在，仓库没有随代码附带的许可证文本，声称的开源许可无法落地。
- **只发二进制 ipa**：符合团队标准「只发二进制包不发源码」的红线。
- **同名项目多**：GitHub 上存在多个同名 KMusic（如 Android 版、Flutter 版），本核查对象锁定为 `Mac-XK/KMusic`，结论不适用于其他同名仓库。
- 本样张只核查「源码完整性 / 许可证 / 包与源码一致性」的事实，不做任何法律定性，也不涉及使用方法。

## 七、未查到 / 未知项
- 发布的 ipa 内部实际编译来源：未知（仓库无对应源码，无法核对 ipa 与任何代码的关系）。
- 作者身份与团队：未知（单一账号 Mac-XK，无其他公开信息）。

## 八、核查信息
- 核查日期：2026-12-03
- 核查人：查验
