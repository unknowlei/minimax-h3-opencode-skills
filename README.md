# MiniMax H3 Agent Skills

一套面向 Codex 和 OpenCode 的 MiniMax H3 视频提示词 Skill 系统。它把官方提示词规范、创意导演、模式路由、多镜头规划、最终提示词生成和提示词审查组合成一条完整工作流。

## 安装

把下面这个 GitHub 链接发给你的 AI，让它阅读仓库中的 `AGENTS.md` 并自动完成安装：

```text
https://github.com/unknowlei/minimax-h3-opencode-skills
```

安装器会根据当前宿主选择全局目录：

| 宿主 | macOS / Linux 全局目录 |
| --- | --- |
| Codex | `${CODEX_HOME:-$HOME/.codex}/skills` |
| OpenCode | `$HOME/.config/opencode/skills` |

六个组合 Skill 与官方 `h3-prompt-writing` 会被安装到同一目录。安装后请新建 Codex 或 OpenCode 会话，以便重新发现 Skill。

从旧版升级时，安装器会把六个 `minimax-h3-*` 前代目录移到带时间戳的备份位置，避免新旧 Skill 同时生效。已保存的提示词、脚本或配置也需要把旧标识符更新为对应的 `h3max-*` 名称；官方依赖 `h3-prompt-writing` 不改名。

可以直接对 AI 说：

```text
请安装这个仓库里的全部 Skill，并按仓库中的 AGENTS.md 执行：
https://github.com/unknowlei/minimax-h3-opencode-skills
```

安装完成后，新建一个 Codex 或 OpenCode 会话，然后说：

```text
使用 h3max-creative-director 帮我制作一个 MiniMax H3 视频提示词。
```

## Skill 组成

| Skill | 职责 |
| --- | --- |
| `h3-prompt-writing` | MiniMax 官方提示词结构规范，由安装 AI 从官方仓库获取 |
| `h3max-creative-director` | 所有 MiniMax H3 请求的总入口，负责提问、模式判断和路由 |
| `h3max-multishot-planner` | 对多镜头视频逐镜询问、规划、确认并输出镜头计划 |
| `h3max-text-video-prompt` | 生成纯文字 T2VA 提示词 |
| `h3max-reference-video-prompt` | 处理人物、物品、场景、风格、动作、音色等参考一致性需求 |
| `h3max-keyframe-video-prompt` | 处理明确的纯首帧、首尾帧和尾帧边界控制需求 |
| `h3max-prompt-reviewer` | 检查、修复和重写已有 H3 提示词 |

## 工作流程

```mermaid
flowchart TD
    A["用户的视频需求"] --> B["Creative Director"]
    B --> C["读取官方 h3-prompt-writing"]
    C --> D{"是否进入多镜头规划"}
    D -->|是| E["Multishot Planner"]
    E --> F["逐镜询问、规划与确认"]
    F --> G{"选择最终生成模式"}
    D -->|否| G
    G -->|纯文本| H["Text Video Prompt"]
    G -->|参考人物、物品或场景| I["Reference Video Prompt"]
    G -->|明确纯首帧或首尾帧| J["Keyframe Video Prompt"]
    G -->|审查已有提示词| K["Prompt Reviewer"]
```

## 核心规则

- 总导演是默认且最高优先级入口。
- 普通图片默认作为人物、物品、场景或风格参考，路由到参考一致性模式。
- 只有用户明确声明图片是纯首帧、尾帧或首尾帧，并且不承担任何参考一致性职责时，才进入关键帧模式。
- 用户明确要求多镜头时，必须先调用多镜头规划器。
- 视频时长达到10秒且用户没有说明单镜头或多镜头时，先询问是否使用多镜头。
- 多镜头规划必须逐镜执行；所有镜头确认前，不得进入最终提示词生成。
- 严格的是非题可以有2个选项，其他选择题必须提供至少5个有实际差异的选项。
- 每个阶段按需要提问。如果 Codex 的单次结构化输入上限更低，则分批提问或使用编号文本，不得丢失必需决策。

## 文档

- [系统架构](docs/architecture.md)
- [路由规则](docs/routing-guide.md)
- [多镜头流程](docs/multishot-workflow.md)
- [使用指南](docs/usage-guide.md)
- [使用示例](docs/examples.md)

## 验证

项目内置跨平台 Python 校验器。macOS / Linux 运行：

```bash
bash tests/validate-skills.sh
```

也可以直接运行：

```bash
python3 tests/validate_skills.py
```

Windows 仍可以使用 PowerShell 校验脚本：

```powershell
# PowerShell 7
pwsh -File .\tests\validate-skills.ps1

# Windows PowerShell 5.1
powershell -File .\tests\validate-skills.ps1
```
