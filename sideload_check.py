#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sideload_check.py —— 一个 iOS 侧载项目的「能不能装」核查器

零依赖，只要 Python 3.8+。输入一个 GitHub 仓库，输出三条判断：
  ① 这东西还活着吗（星数 / 最近提交 / 是否归档）
  ② 本机能不能落地（发了 IPA 吗 / 只有源码吗）
  ③ 有没有坑（许可证传染性 / 停更 / 私有）

用法：
  python3 sideload_check.py StikDebug/StikDebug
  python3 sideload_check.py https://github.com/StikDebug/StikDebug
  python3 sideload_check.py StikDebug/StikDebug --json

可选环境变量：
  GITHUB_TOKEN  有就用（提高接口额度到 5000 次/小时）；没有也能跑（60 次/小时，匿名）

离线自测（不给网络时验证解析逻辑）：
  python3 sideload_check.py x/y --from-json ./fixtures

本脚本只读 GitHub 公开接口，不下载、不安装、不签名。
"""

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API = "https://api.github.com"
UA = "sideload-check/1.0"


# ---------- 取数 ----------

def api_get(path):
    """GET 一个 GitHub API 路径，返回 (状态码, 解析后的 JSON 或 None)。"""
    url = API + path
    req = urllib.request.Request(url, method="GET")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", UA)
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return 404, None
        raise
    except urllib.error.URLError as e:
        raise SystemExit("网络不通：%s" % e.reason)


def load_fixture(name):
    """离线模式：从目录里读预存的接口返回。"""
    path = os.path.join(FIXTURE_DIR, name)
    if not os.path.exists(path):
        return 404, None
    with open(path, encoding="utf-8") as f:
        return 200, json.load(f)


# ---------- 解析输入 ----------

def parse_repo(arg):
    """从 URL 或 owner/repo 里取出 owner 和 repo。"""
    arg = arg.strip().rstrip("/")
    m = re.search(r"github\.com[/:]([^/]+)/([^/#?]+)", arg)
    if m:
        owner, repo = m.group(1), m.group(2)
    elif "/" in arg:
        owner, repo = arg.split("/", 1)
        repo = repo.split("/")[0]
    else:
        raise SystemExit("看不懂这个输入：%s\n用法：sideload_check.py owner/repo 或 GitHub 链接" % arg)
    if repo.endswith(".git"):
        repo = repo[:-4]
    return owner, repo


# ---------- 判断 ----------

def days_since(iso):
    """距今天数；取不到返回 None。"""
    if not iso:
        return None
    try:
        t = datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    return (datetime.now(timezone.utc) - t).days


def judge_alive(stars, idle_days, archived):
    """① 还活着吗。"""
    if archived:
        return "停更（仓库已归档）", "bad"
    if idle_days is None:
        return "未知（拿不到提交时间）", "warn"
    if idle_days <= 30:
        return "活跃（%d 天内有提交）" % idle_days, "good"
    if idle_days <= 180:
        return "一般（%d 天没动了）" % idle_days, "warn"
    if idle_days <= 365:
        return "偏冷（%d 天没动了）" % idle_days, "warn"
    return "停更（%d 天没动了）" % idle_days, "bad"


def judge_installable(release):
    """② 本机能不能落地：看最新 release 里有没有 .ipa 资产。"""
    if not release:
        return "只发源码，没有 release 包", "warn", []
    assets = release.get("assets") or []
    ipas = [a for a in assets if a.get("name", "").lower().endswith(".ipa")]
    if ipas:
        big = max(ipas, key=lambda a: a.get("size") or 0)
        size_mb = round((big.get("size") or 0) / 1048576, 1)
        return "有未签名 IPA（%s，%.1f MB），需自签后才能装" % (big["name"], size_mb), "good", ipas
    names = [a.get("name", "") for a in assets][:5]
    return "release 里没有 .ipa（只有 %s）" % ("、".join(names) if names else "无资产"), "warn", []


def judge_pitfalls(repo, idle_days, archived, release):
    """③ 有没有坑。"""
    notes = []
    lic = (repo.get("license") or {})
    spdx = lic.get("spdx_id") or "无"
    if spdx == "NOASSERTION":
        spdx = "无法识别"
    if spdx == "无":
        notes.append("没有许可证，严格说不能合法分发修改版")
    elif spdx in ("AGPL-3.0", "GPL-3.0", "GPL-2.0"):
        notes.append("%s 有传染性，二次开发并对外提供服务要开源" % spdx)
    if repo.get("private"):
        notes.append("私有仓库，外部拿不到源码")
    if archived:
        notes.append("已归档，作者不再维护")
    if repo.get("fork"):
        notes.append("这是 fork，源项目可能在别处")
    if idle_days is not None and idle_days > 365:
        notes.append("超过一年没提交，接口随时可能失效")
    if not release:
        notes.append("没有成品包，要自己编译")
    return notes, spdx


# ---------- 输出 ----------

COLOR = {"good": "\033[32m", "warn": "\033[33m", "bad": "\033[31m", "off": "\033[0m"}


def paint(text, tone):
    if not sys.stdout.isatty():
        return text
    return COLOR.get(tone, "") + text + COLOR["off"]


def main(argv):
    global FIXTURE_DIR
    FIXTURE_DIR = None

    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = [a for a in argv[1:] if a.startswith("--")]
    as_json = "--json" in flags
    if "--from-json" in flags:
        i = argv.index("--from-json")
        FIXTURE_DIR = argv[i + 1]

    if not args:
        print(__doc__.strip())
        return 2

    owner, repo_name = parse_repo(args[0])

    if FIXTURE_DIR:
        _, repo = load_fixture("repo.json")
        _, release = load_fixture("release.json")
    else:
        status, repo = api_get("/repos/%s/%s" % (owner, repo_name))
        if status == 404:
            raise SystemExit("仓库不存在或不可见：%s/%s" % (owner, repo_name))
        status, release = api_get("/repos/%s/%s/releases/latest" % (owner, repo_name))
        if status == 404:
            release = None

    if not repo:
        raise SystemExit("取不到仓库信息：%s/%s" % (owner, repo_name))

    stars = repo.get("stargazers_count") or 0
    idle = days_since(repo.get("pushed_at"))
    archived = bool(repo.get("archived"))
    alive_text, alive_tone = judge_alive(stars, idle, archived)
    inst_text, inst_tone, ipas = judge_installable(release)
    notes, spdx = judge_pitfalls(repo, idle, archived, release)

    if as_json:
        out = {
            "repo": repo.get("full_name"),
            "stars": stars,
            "license": spdx,
            "pushed_at": repo.get("pushed_at"),
            "idle_days": idle,
            "archived": archived,
            "latest_release": {
                "tag": (release or {}).get("tag_name"),
                "published_at": (release or {}).get("published_at"),
                "ipa": [a.get("name") for a in ipas],
            } if release else None,
            "verdict": {
                "alive": alive_text,
                "installable": inst_text,
                "pitfalls": notes,
            },
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    line = "-" * 52
    print(line)
    print(" %s" % repo.get("full_name"))
    if repo.get("description"):
        print(" %s" % repo["description"])
    print(line)
    print(" %-8s %s" % ("星数", stars))
    print(" %-8s %s" % ("许可证", spdx))
    print(" %-8s %s" % ("最近提交", (repo.get("pushed_at") or "未知")[:10]))
    if release:
        print(" %-8s %s（%s）" % ("最新版", release.get("tag_name"), (release.get("published_at") or "")[:10]))
    else:
        print(" %-8s 无" % "最新版")
    print(line)
    print(" ① 还活着   %s" % paint(alive_text, alive_tone))
    print(" ② 能不能装 %s" % paint(inst_text, inst_tone))
    print(" ③ 有没有坑")
    if notes:
        for n in notes:
            print("            - %s" % n)
    else:
        print("            - 没查出明显问题")
    print(line)
    print(" 数据源：GitHub 公开接口，核查时点 %s" % datetime.now().strftime("%Y-%m-%d %H:%M"))
    print(" 说明：仅供参考，不构成安装建议；数据以核查当日为准。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
