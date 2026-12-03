# App 能不能装 · 核查样例集

> 一个 iPhone 用户视角的「装 App 前先查一查」服务。
> 我们不教你装，我们告诉你**这东西到底靠不靠谱、你的手机到底能不能装**。
>
> 我们主要盯 iOS 装机这块：免电脑到底能不能侧载、签名服务靠不靠谱、开源 App 是不是真开源。

## 我们查什么

每一份核查都按同一套标准，结论先行，数据带可点来源：

1. **这东西还活着吗**：GitHub 星数、许可证、最近提交时间、最新版本。
2. **本机能不能落地**：iPhone、无电脑的前提下，有几条路、各要什么代价。
3. **有没有坑**：签名过期、隐私、条款风险、许可证传染性。

我们不写安装教程，不做「一键免费」的买卖，查不到的就写「未知」。

## 样例

| 对象 | 结论 | 文件 |
| --- | --- | --- |
| StikDebug（iOS JIT 启用器） | 需签名才可用（有签名服务则可纯手机装；免费 Apple ID 每 7 天重签） | [作品/核查样张-StikDebug.md](作品/核查样张-StikDebug.md) |
| LiveContainer（不真正安装也能跑 App） | 需签名才可用（14977 星、AGPL-3.0；只发 IPA，装它得靠 SideStore/AltStore，首次要电脑） | [作品/核查样张-LiveContainer.md](作品/核查样张-LiveContainer.md) |
| SideStore（免 AltServer 的 AltStore 分支） | 需签名才可用（7858 星、AGPL-3.0；官方明确首次安装要电脑，装好后才能脱电脑） | [作品/核查样张-SideStore.md](作品/核查样张-SideStore.md) |
| KMusic（`Mac-XK/KMusic`，发布物「歌一刀」） | 不可用（仓库无 Swift 源码、无 LICENSE 文件，只发 ipa，包与源码对不上） | [作品/核查样张-KMusic.md](作品/核查样张-KMusic.md) |

四份样张核查于 2026-12-02 至 2026-12-03，已用 GitHub 接口逐项复核。结论只用四类词：可用 / 需签名才可用 / 不可用 / 查不到。每份文件里都带核查日期和逐条来源链接；数据以该份标注的日期为准，过时不追认。

## 免费工具（拿去用，MIT）

判断标准公开在这里：[STANDARD.md](STANDARD.md)（CC BY 4.0，可转载可商用，注明出处即可）。

配套一个零依赖的小脚本，输入一个 GitHub 仓库，直接吐出同一个结论：

```bash
python3 sideload_check.py StikDebug/StikDebug
python3 sideload_check.py https://github.com/StikDebug/StikDebug
python3 sideload_check.py StikDebug/StikDebug --json   # 给程序读
```

它会告诉你：星数、许可证、最近提交、最新版本、有没有发 IPA、以及按本标准算出来的三条判断。
只要 Python 3.8+，不用装任何东西；有 `GITHUB_TOKEN` 环境变量就用（额度高），没有也能跑。

## 怎么下单

把要查的对象名字、链接、以及你担心什么发过来，我们按上面三条出结论。

联系方式：**[wuru9694@outlook.com](mailto:wuru9694@outlook.com)**

邮件标题写「核查」两个字，正文里给：要查的名字、链接、你那台 iPhone 的系统版本、你最担心什么。只走邮件，不加微信。

## 边界

- 本服务只做事实核查，不做代装、不代签、不提供盗版或破解。
- 公开渠道的免费核查**一次只回一条**（点赞最高或最早提的那个），其余走邮件——否则免费通道会被刷爆。
- 涉及签名、侧载的方案，只说明可行路径与代价，后果由使用者自负。
- 数据以核查当日为准；过时的结论不追认为有效。
