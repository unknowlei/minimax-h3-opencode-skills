# AI Installation Contract

When a user gives you this repository URL and asks you to install it, perform the installation instead of only explaining commands.

## Install Target

Install globally for the active agent host unless the user explicitly requests project-local installation. If the host cannot be identified, ask whether the target is Codex or OpenCode before writing.

- Codex global target on macOS/Linux: `${CODEX_HOME:-$HOME/.codex}/skills`
- Codex global target on Windows: `%CODEX_HOME%\skills` when set, otherwise `%USERPROFILE%\.codex\skills`
- OpenCode global target on macOS/Linux: `$HOME/.config/opencode/skills`
- OpenCode global target on Windows: `$HOME\.config\opencode\skills`
- OpenCode project-local target: `<project>/.opencode/skills`

This contract does not define a Codex project-local target. If the user requests one, follow the current Codex installation policy available in that environment or ask for the intended location; do not reuse the OpenCode project-local path silently.

## Required Installation

1. Clone or download this repository to a temporary directory.
2. On macOS/Linux, run `python3 tests/validate_skills.py`. On Windows, run `pwsh -File .\tests\validate-skills.ps1` with PowerShell 7 or `powershell -File .\tests\validate-skills.ps1` with Windows PowerShell 5.1. Stop before installation if validation fails.
3. Locate every directory under `skills/` that contains `SKILL.md`.
4. Fetch the official `h3-prompt-writing` dependency into the temporary staging area from:
   `https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills/h3-prompt-writing`
5. Prefer a shallow sparse clone of `https://github.com/MiniMax-AI/MiniMax-H3.git` restricted to `skills/h3-prompt-writing`. Do not modify the selected host's skills target if this dependency cannot be staged.
6. Stage the official dependency and all six bundled skills as seven sibling directories. Do not add an extra repository or `skills/` nesting level.
7. Confirm that these seven staged files exist before changing the target:
   - `<stage>/h3-prompt-writing/SKILL.md`
   - `<stage>/h3max-creative-director/SKILL.md`
   - `<stage>/h3max-multishot-planner/SKILL.md`
   - `<stage>/h3max-text-video-prompt/SKILL.md`
   - `<stage>/h3max-reference-video-prompt/SKILL.md`
   - `<stage>/h3max-keyframe-video-prompt/SKILL.md`
   - `<stage>/h3max-prompt-reviewer/SKILL.md`
8. Inspect the target for the six predecessor `minimax-h3-*` directories. Treat each as the predecessor of its matching `h3max-*` skill, move it to a timestamped backup outside the active discovery root, and report the backup path. Do not leave both generations active. Before replacing an existing same-name `h3max-*` skill, create the same kind of recoverable backup. Do not delete unrelated skills.
9. Copy all seven staged sibling directories into the selected host's skills target, then confirm the same seven `SKILL.md` files exist there and none of the six predecessor directories remains active. Do not link the global target to a temporary staging directory.
10. If the selected host is OpenCode and `opencode` is available, run `opencode debug skill` and verify that all seven names are discovered. For Codex, verify the seven installed paths and tell the user that discovery occurs in a new session.
11. Report the exact target directory, installed skill names, backup paths, and validation result.
12. Tell the user to start a new Codex or OpenCode session so previously loaded skill content is not reused.

## Safety

- Preserve unrelated files and skills.
- Never recursively delete the complete Codex or OpenCode skills directory.
- Treat the official dependency as upstream content; fetch it from the MiniMax repository rather than substituting a reconstructed copy.
- If network access prevents staging the official dependency, leave the existing target unchanged, report the missing dependency, and provide the exact retry step.
