from __future__ import annotations

import argparse
import sys

from prettytable import PrettyTable, TableStyle, from_csv, from_json, from_markdown
from prettytable.colortable import ColorTable, Theme, Themes

FIELD_NAMES = ["City name", "Area", "Population", "Annual Rainfall"]
ROWS = [
    ["Adelaide", 1295, 1158259, 600.5],
    ["Brisbane", 5905, 1857594, 1146.4],
    ["Darwin", 112, 120900, 1714.7],
    ["Hobart", 1357, 205556, 619.5],
    ["Melbourne", 1566, 3806092, 646.9],
    ["Perth", 5386, 1554769, 869.4],
    ["Sydney", 2058, 4336374, 1214.8],
]

STYLE_NAMES: dict[str, TableStyle] = {
    style.name.lower(): style for style in TableStyle
}

THEME_NAMES: dict[str, Theme] = {
    name.lower(): theme
    for name, theme in vars(Themes).items()
    if isinstance(theme, Theme)
}

VALID_OUTPUT_FORMATS = ("text", "html", "json", "csv", "latex", "mediawiki", "markdown")


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the prettytable CLI."""
    parser = argparse.ArgumentParser(
        prog="python -m prettytable",
        description="PrettyTable - Format tabular data for terminal display",
    )
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser(
        "demo", help="Run the built-in demo showcasing styles and themes"
    )

    fmt_parser = subparsers.add_parser(
        "format", help="Read tabular data and format it for output"
    )
    fmt_parser.add_argument(
        "--input-format",
        choices=("csv", "json", "markdown"),
        default="csv",
        help="Input data format (default: csv)",
    )
    fmt_parser.add_argument(
        "--output-format",
        choices=VALID_OUTPUT_FORMATS,
        default="text",
        help="Output format (default: text)",
    )
    fmt_parser.add_argument(
        "--style",
        choices=list(STYLE_NAMES.keys()),
        default=None,
        help="Table style to apply",
    )
    fmt_parser.add_argument(
        "--sort-by",
        default=None,
        help="Field name to sort by",
    )
    fmt_parser.add_argument(
        "--no-header",
        action="store_true",
        help="Suppress header row in output",
    )
    fmt_parser.add_argument(
        "--align",
        choices=("l", "c", "r"),
        default=None,
        help="Column alignment (l=left, c=center, r=right)",
    )
    fmt_parser.add_argument(
        "file",
        nargs="?",
        type=argparse.FileType("r"),
        default=None,
        help="Input file (default: stdin)",
    )

    list_parser = subparsers.add_parser(
        "list", help="List available styles, formats, or themes"
    )
    list_parser.add_argument(
        "resource",
        choices=("styles", "formats", "themes"),
        help="What to list",
    )

    return parser


def run_demo() -> None:
    """Run the built-in demo showing all styles and color themes."""
    table = PrettyTable()
    table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            table.add_row(row, divider=True)
        else:
            table.add_row(row)

    for style in TableStyle:
        print("PrettyTable style:", style.name)
        print()
        table.set_style(style)
        print(table)
        print()

    table = ColorTable()
    table.field_names = FIELD_NAMES
    for row in ROWS:
        if row[0] == "Hobart":
            table.add_row(row, divider=True)
        else:
            table.add_row(row)

    for name, theme in vars(Themes).items():
        if isinstance(theme, Theme):
            print("ColorTable theme:", name)
            print()
            table.theme = theme
            print(table)
            print()


def run_format(args: argparse.Namespace) -> None:
    """Read input data and output it in the specified format and style."""
    input_file = args.file if args.file is not None else sys.stdin
    if args.input_format == "csv":
        table = from_csv(input_file)
    elif args.input_format == "json":
        table = from_json(input_file.read())
    elif args.input_format == "markdown":
        table = from_markdown(input_file.read())
    else:
        msg = f"Unsupported input format: {args.input_format}"
        raise ValueError(msg)

    if args.style:
        table.set_style(STYLE_NAMES[args.style])

    if args.sort_by:
        table.sortby = args.sort_by

    if args.no_header:
        table.header = False

    if args.align:
        table.align = args.align

    print(table.get_formatted_string(args.output_format))


def run_list(args: argparse.Namespace) -> None:
    """List available styles, output formats, or color themes."""
    if args.resource == "styles":
        for name in sorted(STYLE_NAMES.keys()):
            print(f"  {name}")
    elif args.resource == "formats":
        for name in sorted(VALID_OUTPUT_FORMATS):
            print(f"  {name}")
    elif args.resource == "themes":
        for name in sorted(THEME_NAMES.keys()):
            print(f"  {name}")


def main() -> None:
    """Entry point for the prettytable CLI."""
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None or args.command == "demo":
        run_demo()
    elif args.command == "format":
        run_format(args)
    elif args.command == "list":
        run_list(args)


if __name__ == "__main__":
    main()
