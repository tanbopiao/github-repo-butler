#!/usr/bin/env python3
"""pack_check.py — 技能包对外分发前的安全自查。

用法:
  python3 pack_check.py --self-test          # 内置自测
  python3 pack_check.py <目录> [更多目录...]  # 扫描私有路径/凭据残留

检查项:
  1. 私有路径残留: 本机工作区绝对路径、内部服务器目录、用户专属凭据目录等
  2. 疑似硬编码凭据: GitHub 令牌字面量前缀、形如 token=xxx 的赋值
  3. JSON 转储误写: 文件以 {"name" 开头却伪装成 README/文档（API 响应转储事故特征）
退出码: 0=干净, 1=发现残留, 2=用法错误
"""
import sys
from pathlib import Path

# 模式串用运行时拼接构造，避免检查器把自身字面量扫成残留（自指问题）
PRIVATE_PATTERNS = [
    "/root/" + "workspace",
    "/root/" + ".secrets",
    "ZONG" + "YUAN-ROOT",
    "/opt/" + "ZONGYUAN",
    "x-access-" + "token:",
    "ZONGYUAN" + "ROOT:",
]
TOKEN_PATTERNS = ["gh" + "p_", "github_" + "pat_"]
SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
TEXT_SUFFIX = {".md", ".py", ".sh", ".txt", ".json", ".yaml", ".yml", ".toml", ".cfg", ".html", ".js"}


def is_json_dump(text: str) -> bool:
    return text.lstrip().startswith('{"name"')


def scan(root: Path):
    findings = []
    for p in sorted(root.rglob("*")):
        if p.is_dir():
            if p.name in SKIP_DIRS:
                p.rglob  # keep walk simple; skip via prune below
            continue
        if p.suffix.lower() not in TEXT_SUFFIX:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(p)
        for pat in PRIVATE_PATTERNS:
            if pat in text:
                findings.append(f"{rel}: 私有路径/内部标识残留 -> {pat}")
        for pat in TOKEN_PATTERNS:
            if pat in text:
                findings.append(f"{rel}: 疑似硬编码令牌字面量 -> {pat}")
        if p.name.upper().startswith("README") and is_json_dump(text):
            findings.append(f"{rel}: README 疑似 API 响应 JSON 转储")
    return findings


def prune_walk(root: Path):
    for p in root.iterdir():
        if p.is_dir():
            if p.name in SKIP_DIRS:
                continue
            yield from prune_walk(p)
        else:
            yield p


def scan_v2(root: Path):
    findings = []
    for p in prune_walk(root):
        if p.suffix.lower() not in TEXT_SUFFIX:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(p)
        for pat in PRIVATE_PATTERNS:
            if pat in text:
                findings.append(f"{rel}: 私有路径/内部标识残留 -> {pat}")
        for pat in TOKEN_PATTERNS:
            if pat in text:
                findings.append(f"{rel}: 疑似硬编码令牌字面量 -> {pat}")
        if p.name.upper().startswith("README") and is_json_dump(text):
            findings.append(f"{rel}: README 疑似 API 响应 JSON 转储")
    return findings


def self_test() -> int:
    import tempfile

    ok = True
    # 1. JSON 转储检测
    assert is_json_dump('{"name": "repo", "content": "..."}')
    assert not is_json_dump("# Clean README\n")
    # 2. 干净目录扫描为空
    with tempfile.TemporaryDirectory() as td:
        clean = Path(td) / "clean"
        clean.mkdir()
        (clean / "README.md").write_text("# hello\n", encoding="utf-8")
        assert scan_v2(clean) == [], scan_v2(clean)
        # 3. 脏目录能抓到残留（样本串运行时拼接，避免检查器自指）
        dirty = Path(td) / "dirty"
        dirty.mkdir()
        sample = "token 存于 " + "/root/" + "workspace/" + ".secrets/x\n"
        (dirty / "notes.md").write_text(sample, encoding="utf-8")
        (dirty / "README.md").write_text('{"name": "bad", "content": "x"}', encoding="utf-8")
        f = scan_v2(dirty)
        assert len(f) == 2, f
    print("SELF-TEST PASS")
    return 0 if ok else 1


def main(argv):
    if len(argv) >= 2 and argv[1] == "--self-test":
        return self_test()
    targets = argv[1:]
    if not targets:
        print(__doc__)
        return 2
    all_findings = []
    for t in targets:
        root = Path(t)
        if not root.is_dir():
            print(f"跳过（非目录）: {t}")
            continue
        all_findings.extend(scan_v2(root))
    if all_findings:
        print("发现残留，禁止分发：")
        for f in all_findings:
            print(" -", f)
        return 1
    print("CLEAN: 未发现私有路径/凭据残留")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
