# mcprack-sync-vscode

Keep **VS Code** (GitHub Copilot MCP) server configuration up to date from a
[mcprack](https://github.com/VitexSoftware/mcprack) catalog.

## Install

```bash
sudo apt install mcprack-sync-vscode
```

## Setup

```bash
mcprack-sync-vscode configure \
  --url https://mcprack.example.com \
  --token mcr_your_token_here

mcprack-sync-vscode sync
mcprack-sync-vscode sync --dry-run
mcprack-sync-vscode status
```

Default target (Linux): `~/.config/Code/User/mcp.json` (uses Code Insiders
path if that file already exists and the stable one does not).

Merges the `servers` key (VS Code / Copilot shape). Local-only servers are
preserved unless you pass `--replace`.

## Agent Skills

`sync` also writes the skills you selected in mcprack into `~/.copilot/skills`.
A skill directory you made yourself is never overwritten or removed; only the
skills mcprack put there are. Skip skills with `sync --no-skills`.

Scripts inside skills are programs your agent may run, so they are synced only
after `mcprack-sync-vscode configure --allow-skill-scripts` on that machine.

## Server groups

Only the mcprack server groups you choose are registered, one entry
`mcprack-<group>` per group (create groups at `<mcprack>/groups`).

```bash
mcprack-sync-vscode sync                 # asks which groups, then for confirmation
mcprack-sync-vscode sync --group NAME    # no questions; repeatable
```

The choice is remembered. Unattended runs use it and never add a group by
themselves; without a confirmed choice they change nothing. After a sync in a
terminal you are offered the hourly systemd user timer.

## Timer

```bash
systemctl --user enable --now mcprack-sync-vscode.timer
```

## License

MIT
