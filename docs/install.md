# 安装与验证

## 前置条件

- 已安装 [OpenCode](https://opencode.ai/)。
- 有 Git，且可以访问 GitHub；也可下载本仓库 ZIP 后手动解压。
- 项目只提供文本提示词工作流。安装和下面的检查不需要 MiniMax API 密钥、视频模型权重、GPU 或推理请求。实际生成视频请使用自己的服务或环境。

## 手动安装

1. 克隆本仓库；若要固定版本，可检出所需的标签或具体提交 SHA。

   ```sh
   git clone https://github.com/unknowlei/minimax-h3-opencode-skills.git
   ```

2. 选定一个目的地，[OpenCode Skills 文档](https://opencode.ai/docs/skills/)解释了搜索规则。项目级路径相对于你实际启动 OpenCode 的项目，不一定是刚克隆的仓库。

   | 安装范围 | Skill 目录 |
   | --- | --- |
   | Windows 全局 | `$HOME\.config\opencode\skills`（PowerShell） |
   | macOS/Linux 全局 | `~/.config/opencode/skills` |
   | 当前项目 | `<project>/.opencode/skills` |

3. 将本仓库 `skills/` 下每个包含 `SKILL.md` 的目录完整复制到目的地，不要只复制入口文件，也不要多套一层 `skills/`。遇到同名目录，先备份到 Skill 搜索目录以外。

4. 单独从 [MiniMax 官方仓库](https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing) 获取 `h3-prompt-writing`，完整复制该目录到同一个目的地。使用 Git 可以只检出相关 Skill：

   ```sh
   git clone --depth 1 --filter=blob:none --sparse https://github.com/MiniMax-AI/MiniMax-H3.git MiniMax-H3
   git -C MiniMax-H3 sparse-checkout set skills/h3-prompt-writing
   ```

   复制 `MiniMax-H3/skills/h3-prompt-writing` 即可，不要将整个模型仓库复制为 Skill。如果上游暂时不可达，可先安装本仓库的 Skill，但不要将缺少官方规范的部分视为已验证；网络恢复后补齐依赖。

## 检查和使用

- 在目标项目目录运行 `opencode debug skill`。检查能检索到本仓库的所有 Skill，并确认官方 `h3-prompt-writing` 单独存在。命令缺失时，先用 `opencode --help` 核对版本；也可逐一确认 `<skills-directory>/<name>/SKILL.md` 与参考文件已经复制到位。
- 打开新的 OpenCode 会话，自然提示即可，例如：`使用 minimax-h3-creative-director 帮我规划一个 8 秒纯文字视频提示词，先确认缺失信息。`
- 若技能没被加载，检查是否装进了当前项目、是否有重名 Skill、生效的 OpenCode 权限是否限制加载。
- 若只需卸载本套件，从安装目录移除本仓库复制的同名目录；其他 Skill 及任何共享的官方依赖不要一并删除。

## 维护者检查

项目自带静态验证脚本。已装 PowerShell 7 的 Windows、macOS 或 Linux 环境可从仓库根目录运行：

```sh
pwsh -NoProfile -File ./tests/validate-skills.ps1
```

它检查文件结构、流程约束和 JSON 夹具，不会执行模型、证明生成画质或验证视频服务帐号。
