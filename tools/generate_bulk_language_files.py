#!/usr/bin/env python3
import argparse
from pathlib import Path


def write_exact(path: Path, target_lines: int, lines: list[str], executable: bool = False) -> None:
    if len(lines) > target_lines:
        lines = lines[:target_lines]
    while len(lines) < target_lines:
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if executable:
        path.chmod(0o755)


def markdown_lines(n: int) -> list[str]:
    lines = [f"# Generated Markdown Fixture ({n} lines)", "", "Synthetic markdown content for git analysis fixtures.", ""]
    i = 1
    while len(lines) < n:
        lines.append(f"- Item {i}: generated content line for markdown fixtures.")
        i += 1
    return lines


def bash_lines(n: int) -> list[str]:
    lines = ["#!/usr/bin/env bash", "set -euo pipefail", "", f'echo "Bash fixture with target {n} lines"']
    i = 1
    while len(lines) < n:
        lines.append(f'echo "generated bash line {i}"')
        i += 1
    return lines


def javascript_lines(n: int) -> list[str]:
    lines = [
        f"// Generated JavaScript fixture ({n} lines)",
        "export function generatedValues() {",
        "  const values = [",
    ]
    i = 1
    while len(lines) < n - 4:
        lines.append(f'    "js-generated-line-{i}",')
        i += 1
    lines.extend(["  ]", "  return values", "}"])
    return lines


def vue_lines(n: int) -> list[str]:
    lines = ["<template>", "  <section>", "    <h2>Generated Vue Fixture</h2>"]
    i = 1
    while len(lines) < (n // 2):
        lines.append(f"    <p>vue-generated-line-{i}</p>")
        i += 1
    lines.extend(["  </section>", "</template>", "", "<script>", "export default {", "  name: 'GeneratedFixture',", "  data() {", "    return {", "      values: ["])
    j = 1
    while len(lines) < n - 5:
        lines.append(f"        'vue-script-line-{j}',")
        j += 1
    lines.extend(["      ]", "    }", "  }", "}", "</script>"])
    return lines


def python_lines(n: int) -> list[str]:
    lines = [f'"""Generated Python fixture ({n} lines)."""', "", "def generated_values():"]
    i = 1
    while len(lines) < n - 2:
        lines.append(f"    value_{i} = 'py-generated-line-{i}'")
        i += 1
    lines.extend(["    return [", "        " + ", ".join([f"value_{k}" for k in range(1, max(2, min(25, i)))]) + ",", "    ]"])
    if len(lines) > n:
        lines = lines[: n - 1] + ["    return []"]
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate bulk language fixture files with exact line counts.")
    parser.add_argument("--lines", type=int, required=True, help="Exact number of lines per generated file.")
    args = parser.parse_args()

    n = args.lines
    root = Path(__file__).resolve().parents[1]

    write_exact(root / "bulk/markdown" / f"generated_{n}.md", n, markdown_lines(n))
    write_exact(root / "bulk/bash" / f"generated_{n}.sh", n, bash_lines(n), executable=True)
    write_exact(root / "bulk/javascript" / f"generated_{n}.js", n, javascript_lines(n))
    write_exact(root / "bulk/vue" / f"generated_{n}.vue", n, vue_lines(n))
    write_exact(root / "bulk/python" / f"generated_{n}.py", n, python_lines(n))

    print(f"Generated fixture files with {n} lines each for 5 languages.")


if __name__ == "__main__":
    main()
