# 核查样张（按默认口径核查）

> 本份为对外展示的作品样张，供客户看「我们能查多实、多细」。所有数据为 2026-12-02 实测，每条带可点来源链接。

## 一、核查对象
- 对象名称：StikDebug（iOS JIT 启用器 / 设备端调试器）
- 类型：☑ 开源项目（并发布 iOS 侧载 IPA）
- 来源链接：https://github.com/StikDebug/StikDebug
- 官方站点：https://stikdebug.xyz/

## 二、结论（一句话）
- 结论：☑ 部分可用（需签名；有签名服务则可纯手机装）
- 一句话说明：项目健康、可信，但**不在 App Store**，只能侧载签名安装——免费 Apple ID 每 7 天重签一次且首次需电脑；用第三方签名服务（付费证书）则可纯手机安装。

## 三、关键数据（逐项带来源链接）
| 项目 | 数值 | 来源链接 |
| --- | --- | --- |
| 星数（GitHub stars） | 3376（核查于 2026-12-02） | https://github.com/StikDebug/StikDebug |
| 许可证（license） | AGPL-3.0（GNU Affero GPL v3） | https://raw.githubusercontent.com/StikDebug/StikDebug/main/LICENSE |
| 最近提交时间 | 2026-11-20 | https://github.com/StikDebug/StikDebug/commit/63713ea2100660dc7066ee0e8d962858026f97aa |
| 最近版本/更新时间 | 3.2.2（2026-11-08 发布） | https://github.com/StikDebug/StikDebug/releases/tag/3.2.2 |
| 是否需要签名 | 是（侧载，需签名） | https://stikdebug.xyz/ |
| 所在区域是否上架 | 未上架 App Store（仅 GitHub 提供 IPA 与 AltStore 源） | https://stikdebug.xyz/ |

## 四、来源可信度
- 主要来源：☑ GitHub　☑ 官网（stikdebug.xyz）
- 可信度评级：☑ 高
- 理由：官方组织账号（StikDebug/StikDebug）、官网与 GitHub 互相印证；星数高、公开源码、AGPL 许可证齐全、issue 基本清零。

## 五、本机可行性（iOS 无电脑）
- 能否在本机（iPhone、无电脑）落地：☑ 取决于签名路径（见下）
- 是否涉及装机/签名：☑ 是
- 可行性说明（两条路径，结论不同）：
  1. **免费 Apple ID 签名**：首次安装需电脑（AltStore/SideStore），签名每 7 天重签一次；纯无电脑、从零开始装不了。
  2. **第三方签名服务（付费证书）**：可纯手机安装，先开本机 VPN 提供安装通道，签的是付费证书，有效期按服务商期限，非 7 天。
  装好之后日常启用 JIT、模拟定位可在手机上进行，不再依赖电脑。

## 六、风险与注意事项
- **签名 7 天过期（仅免费签名路径）**：免费 Apple ID 签名每 7 天失效，需重新签名，否则应用打不开；用第三方付费证书则按服务商期限，无 7 天限制。这是侧载方案的固有代价，不是项目缺陷。
- **功能性质**：它是开发者/爱好者工具（JIT 调试、进程管理、GPS 模拟），其中 GPS 模拟等能力可能违反部分应用的条款，用前自负责任。
- **官方已声明**：无账号、无分析追踪、数据不出设备；与 Apple 无关联。来源：https://stikdebug.xyz/ 隐私页。
- **AGPL-3.0 传染性**：若客户要基于它做二次开发并对外提供服务，源码需开源，商用前要评估。

## 七、未查到 / 未知项
- 作者团队规模与真实身份：未知（未公开）。
- 是否有安全审计报告：未查到，官网未声明。

## 八、核查信息
- 核查日期：2026-12-02
- 核查人：查验
