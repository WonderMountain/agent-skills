#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
errors = []
names = {}

skill_files = sorted(ROOT.glob("skills/**/SKILL.md"))
if not skill_files:
    errors.append("没有发现 SKILL.md")

for path in skill_files:
    text = path.read_text(encoding="utf-8")
    if "TODO" in text:
        errors.append(f"{path}: 仍包含 TODO")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{path}: 缺少有效 frontmatter")
        continue
    frontmatter = match.group(1)
    name_match = re.search(r"^name:\s*['\"]?([^'\"\n]+)", frontmatter, re.M)
    description_match = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    if not name_match:
        errors.append(f"{path}: 缺少 name")
        continue
    name = name_match.group(1).strip()
    if not NAME.fullmatch(name):
        errors.append(f"{path}: name 不符合小写连字符规范")
    if path.parent.name != name:
        errors.append(f"{path}: 文件夹名与 name 不一致")
    if not description_match or not description_match.group(1).strip():
        errors.append(f"{path}: 缺少 description")
    if name in names:
        errors.append(f"{path}: 与 {names[name]} 重名")
    names[name] = path
    metadata = path.parent / "agents" / "openai.yaml"
    if not metadata.exists():
        errors.append(f"{path}: 缺少 agents/openai.yaml")

if errors:
    print("Skill 验证失败：")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Skill 验证通过：{len(skill_files)} 个")
