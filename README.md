# design-principles

**简体中文** · [English](README.en.md)

视觉设计 skill。让编程助手做网页、海报、PPT、表格和图表时，有版式、字体、配色方面的原理和数值可查。

只给依据，不规定做法（Context, not control）。做得好不好比较依赖模型本身，模型能力越强，越能用好它。

[看案例](examples/README.md) · [看内容目录](skills/design-principles/SKILL.md)

## 安装

### 通用

适用于下面列出的所有助手，需要 Node.js：

```bash
npx skills add YukiagoTpf/design-principles -g
```

会自动识别已安装的助手。要指定的话加 `-a`，可以写多个：

```bash
npx skills add YukiagoTpf/design-principles -g -a claude-code codex cursor
```

去掉 `-g` 则只装到当前项目。更新用 `npx skills update design-principles`。

### Claude Code

```
/plugin marketplace add YukiagoTpf/design-principles
/plugin install design-principles@design-principles
```

### Codex

```bash
codex plugin marketplace add YukiagoTpf/design-principles
codex plugin add design-principles@design-principles
```

### Antigravity（agy）

```bash
agy plugin install https://github.com/YukiagoTpf/design-principles
```

### Grok

```bash
grok plugin install YukiagoTpf/design-principles --trust
```

### Pi

```bash
pi install git:github.com/YukiagoTpf/design-principles
```

### 其他助手

用通用命令，`-a` 后面写对应的名字：

| 助手 | `-a` | 助手 | `-a` |
| --- | --- | --- | --- |
| Cursor | `cursor` | Trae | `trae` |
| GitHub Copilot | `github-copilot` | Trae CN | `trae-cn` |
| Gemini CLI | `gemini-cli` | CodeBuddy | `codebuddy` |
| OpenCode | `opencode` | 通义灵码 | `lingma` |
| Windsurf | `windsurf` | Qoder | `qoder` |
| Cline | `cline` | Qwen Code | `qwen-code` |
| Roo Code | `roo` | Kimi Code CLI | `kimi-code-cli` |
| Kilo Code | `kilo` | OpenClaw | `openclaw` |
| Zed | `zed` | Continue | `continue` |
| Warp | `warp` | Augment | `augment` |
| Amp | `amp` | Junie | `junie` |
| Droid | `droid` | Goose | `goose` |

完整名单见 [skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。

### 手动安装

下载仓库，把 `skills/design-principles` 整个文件夹复制到助手的 skills 目录：

| 助手 | 目录 |
| --- | --- |
| Codex、agy、Cursor、Copilot、Gemini CLI、OpenCode、Windsurf、Cline、Grok、Pi 等大多数 | `~/.agents/skills/` |
| Claude Code | `~/.claude/skills/` |
| Antigravity 桌面版 | `~/.gemini/config/skills/` |
| Trae / Trae CN | `~/.trae/skills/` / `~/.trae-cn/skills/` |
| Kiro CLI | `~/.kiro/skills/` |
| CodeBuddy | `~/.codebuddy/skills/` |
| 通义灵码 | `~/.lingma/skills/` |
| Continue | `~/.continue/skills/` |
| OpenClaw | `~/.openclaw/skills/` |

只想在某个项目里用，放到项目的 `.agents/skills/`，Claude Code 放 `.claude/skills/`。

## 使用

装好后重开会话，直接说需求：

```
用 design-principles 给这个项目做一个官网
用 design-principles 重新排一下这张表
用 design-principles 看看这个页面为什么显得乱
```

## 范围

包含版式、层级、字体、中英混排、配色、照片、表格、图表、各种风格和常见问题排查，共 49 篇短文，助手按任务读其中几篇。不包含交互规范和动效。

## 贡献

提交前运行 `python3 scripts/check.py`，检查链接和格式。

## 来源

主要提炼自《设计入门教室》系列四册，全部重写，见 [SOURCES.md](skills/design-principles/SOURCES.md)。

[MIT](LICENSE)
