# 核查样张（按默认口径核查）

> 本份为对外展示的作品样张，供客户看「我们能查多实、多细」。所有数据为 2026-12-02 实测，每条带可点来源链接。

## 一、核查对象
- 对象名称：SideStore（AltStore 的社区分支，免 AltServer 的侧载工具）
- 类型：☑ 开源项目（并发布 iOS 侧载 IPA）
- 来源链接：https://github.com/SideStore/SideStore
- 官方文档：https://docs.sidestore.io/

## 二、结论（一句话）
- 结论：☑ 需签名才可用（要签名和配对文件；首次必须电脑，iOS 27 免电脑路线目前不通）
- 一句话说明：项目健康、可信，是「免电脑侧载」链条的核心一环，但它**自己首次安装仍需电脑**（生成配对文件）；装好之后才摆脱电脑、靠本地 VPN 每 7 天自动重签。纯 iPhone、无电脑、从零开始，装不了它。

## 三、关键数据（逐项带来源链接）
| 项目 | 数值 | 来源链接 |
| --- | --- | --- |
| 星数（GitHub stars） | 7858 | https://github.com/SideStore/SideStore |
| 许可证（license） | AGPL-3.0（GNU Affero GPL v3） | https://raw.githubusercontent.com/SideStore/SideStore/develop/LICENSE |
| 最近提交时间 | 2026-11-07 | https://github.com/SideStore/SideStore/commit/4f3d18d98c5fbee72c80f787ceb2e8e09ded60a6 |
| 最新版本/更新时间 | 0.7.0-alpha（2026-09-15）；0.6.4 被官方标注「DO NOT USE」 | https://github.com/SideStore/SideStore/releases |
| 是否需要签名 | 是（侧载，需签名） | https://docs.sidestore.io/docs/installation/prerequisites |
| 所在区域是否上架 | 未上架 App Store（仅 GitHub 提供 IPA） | https://docs.sidestore.io/docs/installation/prerequisites |

## 四、来源可信度
- 主要来源：☑ GitHub　☑ 官方文档站（docs.sidestore.io）
- 可信度评级：☑ 高
- 理由：官方组织账号（SideStore/SideStore）、文档站与 GitHub 互相印证；星数高、公开源码、AGPL 许可证齐全。注意其版本线略混乱（有 0.6.x/0.7.0 与旧 1.x 两套），需仔细核对，这正体现了「不能只看首页」的必要性。

## 五、本机可行性（iOS 无电脑）
- 能否在本机（iPhone、无电脑）落地：☑ 首次不能（需电脑），装好后可脱电脑
- 是否涉及装机/签名：☑ 是
- 可行性说明：
  - **官方明确要求首次安装需电脑**：文档原话列了「A computer … only for initial install」，并需要在本机安装 LocalDevVPN（App Store 免费），再用电脑上的 iloader 生成配对文件。来源：https://docs.sidestore.io/docs/installation/prerequisites
  - 首次装好后，SideStore 用你个人的 Apple ID 签名，并通过一个特殊 VPN（EM Proxy + LocalDevVPN）让 iOS 接受安装，之后可**每 7 天在后台自动重签**，日常不再需要电脑。
  - 纯无电脑的替代：第三方付费签名服务可绕过首次电脑这一步，但代价是付费 + 信任第三方证书，且这已不是 SideStore 官方路径。
  - 另：iOS 26.4 之后 Apple 对配对文件的校验有变化（lockdown 配对文件会被拒），需改用 Remote Pairing 文件，这一步仍需要电脑生成。来源：https://github.com/FrizzleM/SideInstaller（社区项目 README，非官方，供交叉参考）

## 六、风险与注意事项
- **签名 7 天过期**：免费 Apple ID 签名每 7 天失效，SideStore 靠后台自动重签续命，但若设备长期关机或 VPN 未开，重签会失败，应用打不开。
- **Apple 服务器侧改动会打破登录**：0.7.0-alpha 的发布说明明确写着，Apple 服务器端改动导致 0.6.4 及之前版本登录时报 503，被迫发临时版修复。说明这条链对 Apple 的封堵很敏感，随时可能再次失效。来源：https://github.com/SideStore/SideStore/releases/tag/0.7.0-alpha
- **版本易装错**：0.6.4 官方标注「DO NOT USE」，0.6.0 标注「Broken Refresh」，装错版本会导致刷新失败。需要按 release 说明选版本。
- **需要额外组件**：要装 LocalDevVPN（App Store 免费 App）并保持 VPN 开启，还要用到 anisette 服务器（社区维护，可能不稳）。
- **AGPL-3.0 传染性**：若客户要基于它做二次开发并对外提供服务，源码需开源，商用前要评估。

## 七、未查到 / 未知项
- 维护团队规模与真实身份：未知（未公开）。
- 是否有安全审计报告：未查到，官方未声明。

## 八、核查信息
- 核查日期：2026-12-02
- 核查人：查验
