# 颜色与 Token 参考

BIEL VI 2.0 两版主题的完整 Token 与终端 ANSI 色值。官方品牌色：主绿 `#00A251`，中性 `#000000` / `#919196` / `#FFFFFF`。整体观感见 `docs/shots/compare.png`。

## BIEL · 伯恩 VI 2.0（浅 / paper）

- 文件：`themes/biel-vi2-light.json`, `terminal/biel-vi2-light.json`
- `base`: **light**
- `--background`: `#F5F6F3`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#F5F6F3` |
| `--editor-surface` | `#FFFFFF` |
| `--foreground` | `#17251D` |
| `--card` | `#FFFFFF` |
| `--card-foreground` | `#17251D` |
| `--popover` | `#FFFFFF` |
| `--popover-foreground` | `#17251D` |
| `--primary` | `#00A251` |
| `--primary-foreground` | `#0B2417` |
| `--secondary` | `#EDF0EA` |
| `--secondary-foreground` | `#17251D` |
| `--muted` | `#ECEFE9` |
| `--muted-foreground` | `#5E6B62` |
| `--accent` | `#DFF0E4` |
| `--accent-foreground` | `#0C3D24` |
| `--border` | `#DCE3DB` |
| `--floating-border` | `#C8D2C8` |
| `--menu-separator` | `#E6EBE5` |
| `--input` | `#FFFFFF` |
| `--ring` | `#0A8842` |
| `--text-link` | `#047038` |
| `--theme-accent-foreground` | `#0B2417` |
| `--editor-selection` | `#CFEADB` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#EDF0EA` |
| `--sidebar-foreground` | `#17251D` |
| `--sidebar-primary` | `#00A251` |
| `--sidebar-primary-foreground` | `#0B2417` |
| `--sidebar-accent` | `#CFEADB` |
| `--sidebar-accent-foreground` | `#0C3D24` |
| `--sidebar-border` | `#DCE3DB` |
| `--sidebar-ring` | `#0A8842` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#EDF0EA` |
| `--worktree-sidebar-foreground` | `#17251D` |
| `--worktree-sidebar-accent` | `#CFEADB` |
| `--worktree-sidebar-accent-foreground` | `#0C3D24` |
| `--worktree-sidebar-border` | `#DCE3DB` |
| `--worktree-sidebar-section-divider` | `#E1E7DE` |
| `--worktree-sidebar-ring` | `#0A8842` |
| `--worktree-sidebar-active` | `#00A251` |
| `--worktree-sidebar-active-border` | `#DCE3DB` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#F0F2EE` |
| `--tab-active` | `#FFFFFF` |
| `--tab-active-foreground` | `#17251D` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#E2EFE6` |
| `--chat-bold-foreground` | `#0C3D24` |
| `--chat-muted-foreground` | `#5E6B62` |
| `--chat-inline-code` | `#E6F2E8` |
| `--chat-inline-code-foreground` | `#007041` |
| `--chat-inline-code-border` | `#CFE4D5` |
| `--chat-code-block` | `#F7F9F5` |
| `--chat-selection` | `#CFEADB` |
| `--chat-selection-foreground` | `#0C3D24` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#0F6B3C` |
| `--diff-added-background` | `#E4F0E8` |
| `--diff-added-emphasis` | `#CFE6D8` |
| `--diff-added-gutter` | `#0F6B3C` |
| `--diff-removed` | `#B72024` |
| `--diff-removed-background` | `#F6E3E3` |
| `--diff-removed-emphasis` | `#EECFCF` |
| `--diff-removed-gutter` | `#B72024` |
| `--git-decoration-added` | `#0F6B3C` |
| `--git-decoration-modified` | `#8A5A12` |
| `--git-decoration-deleted` | `#B72024` |
| `--git-decoration-renamed` | `#174B8E` |
| `--git-decoration-untracked` | `#007041` |
| `--git-decoration-copied` | `#59426F` |
| `--git-decoration-ignored` | `#919196` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#00A251` |
| `--chart-2` | `#0A8842` |
| `--chart-3` | `#919196` |
| `--chart-4` | `#174B8E` |
| `--chart-5` | `#F08519` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#DCEFE1` |
| `--host-badge-foreground` | `#055E33` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#E6EBE5` |
| `--split-divider-hover` | `#CBD6CC` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#17251D` | 14.68 : 1 |
| 次级文字 | `--muted-foreground` | `#5E6B62` | 5.16 : 1 |
| 链接 | `--text-link` | `#047038` | 5.73 : 1 |
| 主色（作文字） | `--primary` | `#00A251` | 3.08 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#17251D` | 14.68 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#0B2417` | 4.92 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#FFFFFF` |
| `foreground` | `#17251D` |
| `cursor` | `#00A251` |
| `cursorAccent` | `#FFFFFF` |
| `selectionBackground` | `#CFEADB` |
| `selectionForeground` | `#0C3D24` |
| `black` | `#5E6B62` |
| `red` | `#B72024` |
| `green` | `#0F6B3C` |
| `yellow` | `#8A5A12` |
| `blue` | `#174B8E` |
| `magenta` | `#59426F` |
| `cyan` | `#0A7A6E` |
| `white` | `#5E6B62` |
| `brightBlack` | `#7E8B82` |
| `brightRed` | `#8F181C` |
| `brightGreen` | `#0A5C33` |
| `brightYellow` | `#714B0E` |
| `brightBlue` | `#123C72` |
| `brightMagenta` | `#4A3459` |
| `brightCyan` | `#075E54` |
| `brightWhite` | `#17251D` |
| `bold` | `#0C1A12` |


---

## BIEL · 伯恩 VI 2.0（深 / canvas）

- 文件：`themes/biel-vi2-dark.json`, `terminal/biel-vi2-dark.json`
- `base`: **dark**
- `--background`: `#121412`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#121412` |
| `--editor-surface` | `#151816` |
| `--foreground` | `#E8EAE6` |
| `--card` | `#1A1D1B` |
| `--card-foreground` | `#E8EAE6` |
| `--popover` | `#1B1E1C` |
| `--popover-foreground` | `#E8EAE6` |
| `--primary` | `#00A251` |
| `--primary-foreground` | `#0B2417` |
| `--secondary` | `#20231F` |
| `--secondary-foreground` | `#D2D5D0` |
| `--muted` | `#1E211E` |
| `--muted-foreground` | `#8C8C90` |
| `--accent` | `#21402F` |
| `--accent-foreground` | `#EAF3EC` |
| `--border` | `#2A2E2A` |
| `--floating-border` | `#3A3F3A` |
| `--menu-separator` | `#22261F` |
| `--input` | `#1A1D1B` |
| `--ring` | `#44C069` |
| `--text-link` | `#6BE0A0` |
| `--theme-accent-foreground` | `#0B2417` |
| `--editor-selection` | `#26402F` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#0F100F` |
| `--sidebar-foreground` | `#C9CCC7` |
| `--sidebar-primary` | `#00A251` |
| `--sidebar-primary-foreground` | `#0B2417` |
| `--sidebar-accent` | `#21402F` |
| `--sidebar-accent-foreground` | `#EAF3EC` |
| `--sidebar-border` | `#232622` |
| `--sidebar-ring` | `#44C069` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#0F100F` |
| `--worktree-sidebar-foreground` | `#C9CCC7` |
| `--worktree-sidebar-accent` | `#21402F` |
| `--worktree-sidebar-accent-foreground` | `#EAF3EC` |
| `--worktree-sidebar-border` | `#232622` |
| `--worktree-sidebar-section-divider` | `#1E211E` |
| `--worktree-sidebar-ring` | `#44C069` |
| `--worktree-sidebar-active` | `#44C069` |
| `--worktree-sidebar-active-border` | `#2A3A30` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#0E100E` |
| `--tab-active` | `#1A1D1B` |
| `--tab-active-foreground` | `#E8EAE6` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#1C2620` |
| `--chat-bold-foreground` | `#F2F5F1` |
| `--chat-muted-foreground` | `#8C8C90` |
| `--chat-inline-code` | `#182620` |
| `--chat-inline-code-foreground` | `#7AD78A` |
| `--chat-inline-code-border` | `#2A3A30` |
| `--chat-code-block` | `#171B18` |
| `--chat-selection` | `#26402F` |
| `--chat-selection-foreground` | `#EAF3EC` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#6BE0A0` |
| `--diff-added-background` | `#16271D` |
| `--diff-added-emphasis` | `#1F3527` |
| `--diff-added-gutter` | `#6BE0A0` |
| `--diff-removed` | `#FF6B6B` |
| `--diff-removed-background` | `#2E1A1A` |
| `--diff-removed-emphasis` | `#3C2222` |
| `--diff-removed-gutter` | `#FF6B6B` |
| `--git-decoration-added` | `#6BE0A0` |
| `--git-decoration-modified` | `#D6B871` |
| `--git-decoration-deleted` | `#FF6B6B` |
| `--git-decoration-renamed` | `#7FA6D8` |
| `--git-decoration-untracked` | `#44C069` |
| `--git-decoration-copied` | `#B79BD6` |
| `--git-decoration-ignored` | `#6E6E70` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#44C069` |
| `--chart-2` | `#00A251` |
| `--chart-3` | `#919196` |
| `--chart-4` | `#7FA6D8` |
| `--chart-5` | `#F08519` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#1B3327` |
| `--host-badge-foreground` | `#8FE0A9` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#22261F` |
| `--split-divider-hover` | `#3A3F3A` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#E8EAE6` | 15.29 : 1 |
| 次级文字 | `--muted-foreground` | `#8C8C90` | 5.53 : 1 |
| 链接 | `--text-link` | `#6BE0A0` | 11.28 : 1 |
| 主色（作文字） | `--primary` | `#00A251` | 5.54 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#C9CCC7` | 11.41 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#0B2417` | 4.92 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#121412` |
| `foreground` | `#D7DAD5` |
| `cursor` | `#44C069` |
| `cursorAccent` | `#121412` |
| `selectionBackground` | `#26402F` |
| `selectionForeground` | `#EAF3EC` |
| `black` | `#3A3F3A` |
| `red` | `#FF6B6B` |
| `green` | `#6BE0A0` |
| `yellow` | `#D6B871` |
| `blue` | `#7FA6D8` |
| `magenta` | `#B79BD6` |
| `cyan` | `#6FD3C4` |
| `white` | `#C9CCC7` |
| `brightBlack` | `#8C8C90` |
| `brightRed` | `#FF8A8A` |
| `brightGreen` | `#8FE9B4` |
| `brightYellow` | `#E4CA8A` |
| `brightBlue` | `#9CBCE6` |
| `brightMagenta` | `#CBB4E2` |
| `brightCyan` | `#8FE0D1` |
| `brightWhite` | `#F2F5F1` |
| `bold` | `#F2F5F1` |
