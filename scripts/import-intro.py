#!/usr/bin/env python3
"""把每日 GitHub 监控的详细介绍转成 blog 文章。

用法:
  python3 scripts/import-intro.py <介绍文件.md> [--youtube URL] [--x URL] [--tags 标签1,标签2]

例:
  python3 scripts/import-intro.py ~/workspace/goals/laoji2024-x-30/files/2026-12-20-xxx-intro.md

做的事: 去掉 X 草稿/Shorts 脚本等素材段落,保留正文与实测补充,
生成 frontmatter(title 取 H1、date 取文件名日期、youtube/x 留空待填),
写入 content/posts/。已存在同名文件时拒绝覆盖。
"""
import argparse, pathlib, re, sys

DROP = ["X 草稿", "X 中文", "素材一", "素材二", "附一", "附二", "Shorts 脚本", "Day 5 X"]
BLOG = pathlib.Path(__file__).resolve().parent.parent

def clean(text):
    lines = text.splitlines()
    title = ""
    if lines and lines[0].startswith("# "):
        title = lines[0][2:].strip()
        lines = lines[1:]
    parts = re.split(r"(?m)^(## .+)$", "\n".join(lines))
    out = [parts[0]]
    for i in range(1, len(parts), 2):
        head = parts[i]
        body = parts[i + 1] if i + 1 < len(parts) else ""
        if any(d in head for d in DROP):
            continue
        out.append(head + body)
    body = "".join(out)
    body = re.sub(r"`?~/workspace/[^`\s）)]+`?", "（本地文件）", body)
    body = re.sub(r"`?workspace/[^`\s）)]+`?", "（本地文件）", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"
    return title, body

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--youtube", default="")
    ap.add_argument("--x", default="")
    ap.add_argument("--tags", default="开源项目,出海AI")
    ap.add_argument("--description", default="")
    args = ap.parse_args()

    src = pathlib.Path(args.src).expanduser()
    if not src.exists():
        sys.exit(f"文件不存在: {src}")
    m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+?)(?:-intro)?\.md$", src.name)
    if not m:
        sys.exit("文件名需形如 YYYY-MM-DD-项目名-intro.md")
    date, slug = m.group(1), m.group(2)
    dst = BLOG / "content" / "posts" / f"{date}-{slug}.md"
    if dst.exists():
        sys.exit(f"已存在,不覆盖: {dst}")

    title, body = clean(src.read_text(encoding="utf-8"))
    tags = ", ".join(f'"{t.strip()}"' for t in args.tags.split(",") if t.strip())
    fm = (f'---\ntitle: "{title}"\ndate: {date}\ntags: [{tags}]\n'
          f'description: "{args.description}"\nyoutube: "{args.youtube}"\n'
          f'x: "{args.x}"\ndraft: false\n---\n\n')
    dst.write_text(fm + body, encoding="utf-8")
    print(f"已生成 {dst}")
    print("下一步: 补 description/tags;视频和 X 帖发布后回填 youtube/x 字段;hugo 构建检查。")

if __name__ == "__main__":
    main()
