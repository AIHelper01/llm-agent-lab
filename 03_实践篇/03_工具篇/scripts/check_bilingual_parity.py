#!/usr/bin/env python3
"""Check the Chinese and English tools lessons, links and shared resources."""
from __future__ import annotations

import json
import os
import sys
from urllib.parse import unquote
from pathlib import Path

MODULE = Path(__file__).resolve().parent.parent
REPO = MODULE.parents[1]
ENGLISH_DIR = REPO / "english/03-practice/03_tools"
TEACHING_SUFFIXES = {".md", ".ipynb"}
CHECKPOINT_PART = ".ipynb_checkpoints"

# The executable skill definition has the same contents in both trees.
SHARED = {"03_skills/cases/01_weather_skill/w-openweather/SKILL.md"}

def teaching_files(root: Path) -> list[Path]:
    """Every markdown or notebook teaching file under ``root``, excluding editor checkpoints."""
    return sorted(
        path
        for path in root.rglob("*")
        if path.is_file()
        and path.suffix in TEACHING_SUFFIXES
        and CHECKPOINT_PART not in path.parts
    )


def counterpart(path: Path) -> Path:
    """Mirror a file between the Chinese tree and the english/ tree."""
    if ENGLISH_DIR in path.parents:
        return MODULE / path.relative_to(ENGLISH_DIR)
    return ENGLISH_DIR / path.relative_to(MODULE)


def source_text(path: Path) -> str:
    if path.suffix == ".ipynb":
        notebook = json.loads(path.read_text(encoding="utf-8"))
        return "\n".join("".join(cell.get("source", [])) for cell in notebook["cells"])
    return path.read_text(encoding="utf-8")


def check_no_legacy_suffix() -> list[str]:
    return [
        f"legacy language suffix still present: {path.relative_to(MODULE)}"
        for path in MODULE.rglob("*")
        if path.is_file() and ".zh-CN" in path.name
    ]


def check_one_to_one(chinese: list[Path], english: list[Path]) -> list[str]:
    problems: list[str] = []
    chinese_names = {path.relative_to(MODULE).as_posix() for path in chinese}
    english_names = {path.relative_to(ENGLISH_DIR).as_posix() for path in english}

    for path in chinese:
        name = path.relative_to(MODULE).as_posix()
        if name not in english_names:
            problems.append(f"Chinese master without an English edition: {name}")
    for path in english:
        name = path.relative_to(ENGLISH_DIR).as_posix()
        if name not in chinese_names:
            problems.append(f"English edition without a Chinese master: english/{name}")
    return problems


def check_resources() -> list[str]:
    problems = []
    for path in MODULE.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(MODULE)
        if relative.parts[0] == "scripts" or any(part.startswith(".") for part in relative.parts):
            continue
        if path.suffix == ".py" or relative.as_posix() in SHARED:
            copy = ENGLISH_DIR / relative
            if not copy.is_file() or copy.read_bytes() != path.read_bytes():
                problems.append(f"English tool missing or differs: {relative}")
    return problems


def check_counterpart_links(files: list[Path]) -> list[str]:
    problems: list[str] = []
    for path in files:
        target = counterpart(path)
        if not target.exists():
            continue
        link = os.path.relpath(target, path.parent).replace(os.sep, "/")
        if link not in unquote(source_text(path)):
            problems.append(
                f"missing link to counterpart {link}: "
                f"{path.relative_to(REPO).as_posix()}"
            )
    return problems


def main() -> int:
    legacy = check_no_legacy_suffix()
    chinese = [p for p in teaching_files(MODULE) if ENGLISH_DIR not in p.parents]
    english = [p for p in teaching_files(ENGLISH_DIR) if p.relative_to(ENGLISH_DIR).as_posix() not in SHARED]
    paired = [p for p in chinese if p.relative_to(MODULE).as_posix() not in SHARED]

    problems = legacy
    problems += check_one_to_one(paired, english)
    problems += check_resources()
    problems += check_counterpart_links(paired + english)

    print(f"Chinese master editions : {len(chinese)} ({len(SHARED)} language-neutral)")
    print(f"English editions        : {len(english)}")
    print(f"Counterpart links       : {len(paired + english)} checked")
    if problems:
        print(f"\nFAIL - {len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("\nOK - english/ mirrors the Chinese master tree one to one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
