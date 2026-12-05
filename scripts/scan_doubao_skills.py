#!/usr/bin/env python3
"""扫描豆包现有 skill 资产，生成装表数据（JSON）。

扫描豆包的用户技能目录（.user_skills/）与内置技能，提取每个 skill 的：
资产名称、资产ID、描述、文件数、大小、依赖链接器、分组等，
输出为可直接装进「工具资产总账」表的 JSON 记录。

用法：
  python3 scan_doubao_skills.py [--out <json路径>] [--skills-dir <目录>]

默认输出到 ./examples/doubao_assets.json
"""

import argparse
import json
import os
import sys
from pathlib import Path


def read_frontmatter(skill_md: Path) -> dict:
    """读取 SKILL.md 的 frontmatter（name/description）。"""
    result = {"name": "", "description": ""}
    if not skill_md.exists():
        return result
    text = skill_md.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    in_fm = False
    for i, line in enumerate(lines):
        if line.strip() == "---":
            if not in_fm:
                in_fm = True
                continue
            else:
                break
        if in_fm:
            if line.startswith("name:"):
                result["name"] = line.split(":", 1)[1].strip()
            elif line.startswith("description:"):
                # 可能是单行，也可能是 >- 多行
                val = line.split(":", 1)[1].strip()
                if val in (">-", ">", "|", "|-"):
                    # 收集后续缩进行
                    desc_lines = []
                    j = i + 1
                    while j < len(lines) and (lines[j].startswith("  ") or lines[j].strip() == ""):
                        if lines[j].strip():
                            desc_lines.append(lines[j].strip())
                        j += 1
                    result["description"] = " ".join(desc_lines)
                else:
                    result["description"] = val
    return result


def scan_skill_dir(skill_dir: Path) -> dict:
    """扫描单个 skill 目录，返回资产记录。"""
    name = skill_dir.name
    fm = read_frontmatter(skill_dir / "SKILL.md")
    files = [p for p in skill_dir.rglob("*") if p.is_file() and ".git" not in p.parts]
    total_size = sum(p.stat().st_size for p in files)

    # 提取依赖链接器（description 里提到的 MCP）
    deps = ""
    full_text = fm["description"] + "\n" + (skill_dir / "SKILL.md").read_text(encoding="utf-8", errors="ignore") if (skill_dir / "SKILL.md").exists() else fm["description"]

    return {
        "资产名称": fm["name"] or name,
        "资产ID": name,
        "资产类型": "Skill 技能",
        "渠道": "豆包 自建技能",
        "来源平台": "豆包",
        "描述": fm["description"],
        "文件数": len(files),
        "大小KB": round(total_size / 1024, 1),
        "版本": "",
        "原始作者": "本地自建",
        "官方背书": "本地自建",
        "可用性": "可直接用",
        "复刻状态": "待归档",
        # 原件路径只保留相对目录名，避免泄露本机绝对路径
        "原件路径": f"<doubao-user-skills>/{name}",
    }


def main():
    parser = argparse.ArgumentParser(description="扫描豆包 skill 资产生成装表数据")
    parser.add_argument("--out", default=None, help="输出 JSON 路径")
    parser.add_argument("--skills-dir", default=None, help="豆包用户技能目录")
    args = parser.parse_args()

    skills_dir = Path(args.skills_dir) if args.skills_dir else Path(
        os.path.expanduser("~/Library/Application Support/Doubao/Default/.doubao/agent_mode/workspace/.user_skills")
    )

    if not skills_dir.exists():
        print(f"错误：技能目录不存在 {skills_dir}", file=sys.stderr)
        sys.exit(1)

    assets = []
    for d in sorted(skills_dir.iterdir()):
        if not d.is_dir():
            continue
        # 跳过符号链接指向不存在的
        if d.is_symlink() and not d.exists():
            continue
        try:
            assets.append(scan_skill_dir(d))
        except Exception as e:
            print(f"跳过 {d.name}: {e}", file=sys.stderr)

    out_path = args.out or str(Path(__file__).parent.parent / "examples" / "doubao_assets.json")
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(
        json.dumps({"assets": assets, "count": len(assets)}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"扫描完成：{len(assets)} 个 skill 资产")
    print(f"输出：{out_path}")
    for a in assets:
        print(f"  - {a['资产名称']}（{a['文件数']} 文件，{a['大小KB']}KB）")


if __name__ == "__main__":
    main()
