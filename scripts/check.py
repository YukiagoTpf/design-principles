#!/usr/bin/env python3
"""检查 skill 的知识树是否完整。只用标准库，在仓库任意目录都能运行。

查这些：
- SKILL.md 的 name / description 符合 Agent Skills 规范
- 每片叶子都能从 SKILL.md 一跳到达，没有孤儿，也没有断链
- 每片叶子有标题和「何时读」，且不超过大小上限
- 各家插件清单是合法 JSON，版本号一致
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LEAF_BYTES = 9_000
MAX_SKILL_LINES = 500
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")

errors = []


def local_links(path):
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if not re.match(r"[a-z]+:", target):
            yield target, (path.parent / target).resolve()


def check_skill(skill):
    text = skill.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{skill}: 缺 frontmatter")
        return
    meta = dict(re.findall(r"^(\w+):[ \t]*(.+)$", match.group(1), re.M))
    name, description = meta.get("name", ""), meta.get("description", "")
    if name != skill.parent.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{skill}: name 不合规范或与目录名不一致：{name!r}")
    if not 1 <= len(description) <= 1024:
        errors.append(f"{skill}: description 长度 {len(description)}，应为 1-1024")
    if text.count("\n") > MAX_SKILL_LINES:
        errors.append(f"{skill}: 超过 {MAX_SKILL_LINES} 行")

    linked = {target for _, target in local_links(skill)}
    leaves = sorted((skill.parent / "references").rglob("*.md"))
    for leaf in leaves:
        rel = leaf.relative_to(ROOT)
        body = leaf.read_text(encoding="utf-8")
        if leaf.resolve() not in linked:
            errors.append(f"{rel}: SKILL.md 没有链接到它")
        if not re.match(r"# .+\n\n何时读：.+\n", body):
            errors.append(f"{rel}: 开头应为「# 标题」空一行再「何时读：」")
        size = len(body.encode("utf-8"))
        if size > MAX_LEAF_BYTES:
            errors.append(f"{rel}: {size} 字节，超过 {MAX_LEAF_BYTES}，考虑拆分")
    print(f"{skill.parent.name}: {len(leaves)} 片叶子")


skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
if not skills:
    errors.append("skills/ 下没有找到 SKILL.md")
for skill in skills:
    check_skill(skill)
for md in sorted(ROOT.rglob("*.md")):
    for raw, target in local_links(md):
        if not target.exists():
            errors.append(f"{md.relative_to(ROOT)}: 断链 {raw}")

versions = {}
for manifest in sorted(ROOT.glob(".*-plugin/plugin.json")):
    versions[str(manifest.relative_to(ROOT))] = json.loads(manifest.read_text(encoding="utf-8"))["version"]
for catalog in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
    json.loads((ROOT / catalog).read_text(encoding="utf-8"))
if len(set(versions.values())) != 1:
    errors.append(f"插件清单版本号不一致：{versions}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("通过")
