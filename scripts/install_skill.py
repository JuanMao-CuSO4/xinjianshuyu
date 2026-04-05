from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = SKILL_ROOT.name


def codex_global_dir() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        return Path(codex_home).expanduser() / "skills" / SKILL_NAME
    return Path.home() / ".codex" / "skills" / SKILL_NAME


def opencode_global_dir() -> Path:
    custom_dir = os.environ.get("OPENCODE_CONFIG_DIR")
    if custom_dir:
        return Path(custom_dir).expanduser() / "skills" / SKILL_NAME
    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")
    if xdg_config_home:
        return Path(xdg_config_home).expanduser() / "opencode" / "skills" / SKILL_NAME
    if os.name == "nt":
        appdata = os.environ.get("APPDATA")
        if appdata:
            return Path(appdata) / "opencode" / "skills" / SKILL_NAME
    return Path.home() / ".config" / "opencode" / "skills" / SKILL_NAME


def opencode_project_dir(project_root: Path) -> Path:
    return project_root / ".opencode" / "skills" / SKILL_NAME


def install_to(destination: Path, force: bool) -> None:
    if destination.resolve() == SKILL_ROOT.resolve():
        raise ValueError("Source and destination are the same directory.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        if not force:
            raise FileExistsError(
                f"Destination already exists: {destination}\n"
                "Re-run with --force to replace it."
            )
        shutil.rmtree(destination)
    shutil.copytree(
        SKILL_ROOT,
        destination,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git", ".DS_Store"),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install the xinjian-shuyu-column skill for Codex or OpenCode."
    )
    parser.add_argument(
        "--tool",
        choices=("codex", "opencode"),
        required=True,
        help="Target host tool.",
    )
    parser.add_argument(
        "--scope",
        choices=("global", "project"),
        default="global",
        help="Install globally or into a specific project. Codex supports global only.",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        help="Project root for a project-scoped OpenCode install.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace an existing installed copy.",
    )
    return parser.parse_args()


def resolve_destination(args: argparse.Namespace) -> Path:
    if args.tool == "codex":
        if args.scope != "global":
            raise ValueError("Codex installation currently supports only --scope global.")
        return codex_global_dir()

    if args.scope == "global":
        return opencode_global_dir()

    if args.project_root is None:
        raise ValueError("OpenCode project installs require --project-root.")
    return opencode_project_dir(args.project_root.expanduser().resolve())


def main() -> None:
    args = parse_args()
    destination = resolve_destination(args)
    install_to(destination, force=args.force)
    print(destination)


if __name__ == "__main__":
    main()
