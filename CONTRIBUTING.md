# 参与贡献

欢迎通过 [GitHub Issues](https://github.com/unknowlei/minimax-h3-opencode-skills/issues) 报告安装、路由或提示词质量问题，也欢迎提交 PR。

- 反馈时，请注明 OpenCode 版本、安装范围（全局或项目）、使用的仓库提交、所调用的 Skill，以及期望与实际发生的行为。
- 示例请使用自制或有权公开的内容；提交前移除个人资料、访问令牌、API 密钥和私有参考素材。安全问题请遵循 [安全报告指南](SECURITY.md)，不要发公开 Issue。
- 优先提交范围小、方便复查的改动。变更路由、问题规则或输出格式时，请同步更新相关文档、示例以及适用的测试夹具。
- 从仓库根目录运行 `pwsh -NoProfile -File ./tests/validate-skills.ps1`。在 PR 说明里写清做过哪些验证，哪些没做。这是静态检查，不等同于模型生成质量测试。
- 提交前确认你有权以本仓库 [MIT 许可证](LICENSE) 贡献相关内容；不要为方便安装而把 MiniMax 官方依赖或第三方素材直接复制进仓库。
