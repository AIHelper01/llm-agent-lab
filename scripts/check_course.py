"""Check the two course maps and notebook pairs without calling any service."""

import ast
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

import nbformat

ROOT = Path(__file__).resolve().parents[1]


def course_pairs(index):
    pairs = []
    for line in index.read_text().splitlines():
        if not line.startswith("| ["):
            continue
        paths = re.findall(r"\]\(([^)]+)\)", line)
        if len(paths) != 2:
            raise ValueError(f"Expected two lesson links in {line}")
        pair = tuple((index.parent / unquote(url)).resolve() for url in paths)
        for path in pair:
            if not path.is_relative_to(ROOT) or not path.is_file():
                raise FileNotFoundError(path)
        pairs.append(pair)
    if not pairs or len(set(pairs)) != len(pairs):
        raise ValueError(f"Empty course map or duplicate rows in {index}")
    return pairs


def check_notebook(path):
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    for i, cell in enumerate(book.cells):
        if cell.cell_type == "code":
            compile(cell.source, f"{path} cell {i}", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    return [cell.cell_type for cell in book.cells]


def main():
    pairs = course_pairs(ROOT / "README.zh-CN.md")
    reverse = course_pairs(ROOT / "english/README.md")
    if pairs != [(zh, en) for en, zh in reverse]:
        raise ValueError("The two course maps differ in order or lesson links")
    tools = ROOT / "03_实践篇/03_工具篇"
    english_tools = ROOT / "english/03-practice/03_tools"
    subprocess.run([sys.executable, tools / "scripts/check_bilingual_parity.py"], check=True)
    for zh, en in pairs:
        if zh.is_relative_to(tools) and en != english_tools / zh.relative_to(tools):
            raise ValueError(f"Tool lesson outside English practice folder: {en}")
    count = 0
    for zh, en in pairs:
        if zh == en or zh.suffix != en.suffix:
            raise ValueError(f"Invalid pair: {zh}, {en}")
        if re.search(r"[\u3400-\u9fff]", en.read_text()):
            raise ValueError(f"Check Chinese characters in {en}")
        if zh.suffix == ".ipynb":
            if check_notebook(zh) != check_notebook(en):
                raise ValueError(f"Cell order differs: {zh}, {en}")
            count += 1
    print(f"Checked {len(pairs)} lesson pairs, including {count} notebook pairs.")


if __name__ == "__main__":
    main()
