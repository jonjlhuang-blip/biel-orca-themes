import json
from pathlib import Path

R = Path(__file__).resolve().parent.parent


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def h2(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def L(h):
    r, g, b = h2(h)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def cr(a, b):
    x, y = L(a), L(b)
    hi, lo = max(x, y), min(x, y)
    return (hi + 0.05) / (lo + 0.05)


def group_of(t):
    if t.startswith("--diff") or t.startswith("--git-decoration"):
        return "Git / Diff"
    if t.startswith("--chat"):
        return "Chat"
    if t.startswith("--tab"):
        return "Tab"
    if t.startswith("--worktree-sidebar"):
        return "Worktree sidebar"
    if t.startswith("--sidebar"):
        return "Sidebar"
    if t.startswith("--chart"):
        return "Chart"
    if t.startswith("--host-badge"):
        return "Badge"
    if t.startswith("--split"):
        return "Split"
    return "Core"


def build(name, title):
    t = json.loads((R / "themes" / f"{name}.json").read_text(encoding="utf-8"))
    term = json.loads((R / "terminal" / f"{name}.json").read_text(encoding="utf-8"))["terminal"]
    toks = t["tokens"]
    bg = toks["--background"]
    out = [f"## {title}\n", f"- 文件：`themes/{name}.json`, `terminal/{name}.json`",
           f"- `base`: **{t['base']}**", f"- `--background`: `{bg}`", ""]
    order = ["Core", "Sidebar", "Worktree sidebar", "Tab", "Chat", "Git / Diff", "Chart", "Badge", "Split"]
    buckets = {g: [] for g in order}
    for k, v in toks.items():
        buckets.setdefault(group_of(k), []).append((k, v))
    for g in order:
        items = buckets.get(g, [])
        if not items:
            continue
        out.append(f"### {g}\n")
        out.append("| Token | 色值 |")
        out.append("|---|---|")
        for k, v in items:
            out.append(f"| `{k}` | `{v}` |")
        out.append("")
    out.append("### 对比度（相对 `--background`）\n")
    out.append("| 用途 | Token | 值 | 对比度 |")
    out.append("|---|---|---|---|")
    checks = [("正文", "--foreground"), ("次级文字", "--muted-foreground"),
              ("链接", "--text-link"), ("主色（作文字）", "--primary"), ("侧栏文字", "--sidebar-foreground")]
    seen = set()
    for label, tk in checks:
        if tk in toks and tk not in seen:
            seen.add(tk)
            out.append(f"| {label} | `{tk}` | `{toks[tk]}` | {cr(toks[tk], bg):.2f} : 1 |")
    if "--primary" in toks and "--primary-foreground" in toks:
        out.append(f"| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `{toks['--primary-foreground']}` | {cr(toks['--primary-foreground'], toks['--primary']):.2f} : 1 |")
    out.append("")
    out.append("### 终端 ANSI\n")
    out.append("| Key | 色值 |")
    out.append("|---|---|")
    for k, v in term.items():
        out.append(f"| `{k}` | `{v}` |")
    out.append("")
    return "\n".join(out)


header = """# 颜色与 Token 参考

BIEL VI 2.0 两版主题的完整 Token 与终端 ANSI 色值。官方品牌色：主绿 `#00A251`，中性 `#000000` / `#919196` / `#FFFFFF`。整体观感见 `docs/shots/compare.png`。
"""

body = [header, build("biel-vi2-light", "BIEL · 伯恩 VI 2.0（浅 / paper）"), "\n---\n",
        build("biel-vi2-dark", "BIEL · 伯恩 VI 2.0（深 / canvas）")]
(R / "docs" / "TOKENS.md").write_text("\n".join(body), encoding="utf-8")
print("wrote TOKENS.md")
