# design-principles

[简体中文](README.md) · **English**

A visual design skill for coding agents: layout, typography, color, tables and charts for web pages, posters and slides. Written in Chinese, including mixed Chinese and Latin typesetting.

Context, not control: it gives the model reference material and leaves the decisions to it, so results depend largely on how capable the model is.

[Examples](examples/README.md) · [Contents](skills/design-principles/SKILL.md)

## Install

### Any agent

Requires Node.js. Detects the agents you have installed:

```bash
npx skills add YukiagoTpf/design-principles -g
```

Pick agents with `-a`, for example `-a claude-code codex cursor github-copilot gemini-cli opencode windsurf cline trae`. See the [full list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Drop `-g` to install into the current project only.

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

### Antigravity (agy)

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

### Manual

Copy the `skills/design-principles` folder into your agent's skills directory. Most agents read `~/.agents/skills/`; Claude Code reads `~/.claude/skills/`. Others are listed in the [Chinese README](README.md#手动安装).

## Scope

49 short notes; the agent reads the few a task needs. Interaction patterns and motion are not covered.

## Sources

Mostly distilled from the four-volume 《设计入门教室》 series (CITIC Press, Chinese edition) and rewritten. See [SOURCES.md](skills/design-principles/SOURCES.md).

[MIT](LICENSE)
