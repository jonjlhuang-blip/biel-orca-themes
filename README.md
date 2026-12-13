# BIEL VI 2.0 for Orca

伯恩光学 VI 2.0 官方风格的 Orca 主题，**浅色 + 深色**两版，一个数据插件，零代码、零权限、零常驻进程。

| 主题 | 载体 | 基调 |
|---|---|---|
| **BIEL · 伯恩 VI 2.0（浅）** | 纸面 | 奶油纸面 × 伯恩绿 `#00A251` |
| **BIEL · 伯恩 VI 2.0（深）** | 画布 | 石墨画布 × 伯恩绿（亮阶） |

![并排对比](docs/shots/compare.png)

独立的伯恩主题仓库，与个人主题（`ning-orca-themes`）分开安装、分开更新。

---

## 安装

Orca **1.4.246 及以上**。主题属于纯数据贡献（`execution: "data"`），安装与启用**不需要授权审批**。

### 方式一：Git URL（推荐）

Orca **设置 → 插件 → 添加插件 → Git URL**，粘贴：

```
https://github.com/jonjlhuang-blip/biel-orca-themes
```

或 CLI：

```sh
orca plugin install jonjlhuang-blip/biel-orca-themes
```

### 方式二：本地文件夹

```sh
git clone https://github.com/jonjlhuang-blip/biel-orca-themes
orca plugin install ./biel-orca-themes
```

### 启用

设置 → 外观 → 选择 `BIEL · 伯恩 VI 2.0（浅）` 或 `（深）`；终端配色在同页终端主题列表中并列提供。

---

## 设计依据

严格遵循伯恩官方 VI（`biel-vi-brand` 规范 + `biel-vi-2` 工艺层），不自行发明品牌色：

**官方色板（取自官方手册第 3 章）**

- 主绿 伯恩专用色 `#00A251`
- 绿亮度阶梯 `#7AD78A` / `#44C069` / `#0A8842` / `#007041`
- 中性：无限黑 `#000000` · 坚定灰 `#919196` · 光色白 `#FFFFFF`

**工艺纪律（VI 2.0）**

- **绿只做信号**：一屏一盏灯。绿只出现在当前活动 Session 指示条、主按钮、聚焦环、当前 tab、行内强调——不做大面积背景、不做装饰色带、不做渐变。
- **非绿即灰阶**：绿之外一切用中性灰解决；图表多系列用绿谱系 + 坚定灰。
- **四阶明暗**：浅色纸面 `#F5F6F3 → #FFFFFF`，深色画布 `#0E100E → #1A1D1B`，焦点单点提亮。
- **绿底配黑字**（白字压绿仅 3.34:1 不达标）：主按钮为绿底深墨字（6.29:1）。

光谱色仅作点缀级语义：深红 `#B72024`（删除/错误）、深蓝 `#174B8E`（信息/重命名）、深紫 `#59426F`（调试）。

---

## 覆盖范围

App UI、侧栏与活动 Session 指示、Tab、命令面板、Chat / Markdown、代码语法高亮、Git Diff、终端 ANSI、按钮 / Hover / Focus / Selected / Success / Warning / Error。在 Orca 官方公开主题 token 范围内实现。

---

## 可读性（WCAG）

| | 正文 | 次级 muted | 绿底按钮（黑字） | 链接 |
|---|---|---|---|---|
| **浅色** | 14.7 : 1 | 5.2 : 1 | 6.3 : 1 | 5.7 : 1 |
| **深色** | 15.3 : 1 | 5.5 : 1 |（亮绿作信号） | 11.3 : 1 |

语法色、终端 ANSI 均核算到 ≥ 4.5:1（注释灰为有意弱化的次要信息）。

完整色值与 Token 映射见 **[docs/TOKENS.md](docs/TOKENS.md)**。

---

## 验证

- `orca plugin validate . --json` → `valid: true`，`needsApproval: false`，`execution: data`，无 capabilities。
- 已在 Orca 1.4.309 上经 Git URL 端到端安装，装为 `jonjlhuang-blip.biel-orca-themes@1.0.0`，`content-only`、已启用。
- `docs/shots/preview-biel-light.png` / `preview-biel-dark.png` 是按主题 JSON 真实色值渲染的 Token 精确样张。

### 已知限制

- 主题的系统性实机窗口截图需把主题设为当前活动主题才能捕获（Orca `plugin shot` 不绘制插件主题），会重绘正在使用的窗口；如需实机截图可在窗口空闲时补拍。
- 颜色对比度基于色值静态核算，实际渲染受系统字体平滑与显示器色彩管理影响。

---

## 许可与来源

MIT。色值来自伯恩官方品牌手册（经 `biel-vi-brand` / `biel-vi-2` 技能库核对）。主题结构与 Manifest 形态沿用 Orca 官方主题插件实现，未修改 Orca 本体。
