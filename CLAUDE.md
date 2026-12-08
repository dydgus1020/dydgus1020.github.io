@AGENTS.md

# Claude Code notes

The shared agent guidelines above (`AGENTS.md`) apply in full. The notes below are specific to Claude Code.

- Repository root: this folder (`dydgus1020.github.io`). The parent folder holds the user's private CV sources (TeX, PDF, photo); read them only as sources and never copy them into this repository.
- Permissions are defined in `.claude/settings.json`. Personal overrides belong in `.claude/settings.local.json`, which is git-ignored.
- Before `git push` to `origin/master`, summarize the staged diff and confirm with the user unless they already asked for a push in the current request.
- Keep `.claude/` and `CLAUDE.md` in the `exclude` list of `_config.yml` so they are never published on the site.
