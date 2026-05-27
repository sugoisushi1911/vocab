import json
import argparse
import random
import textwrap
from rich.console import Console
from rich.panel import Panel

console = Console()

parser = argparse.ArgumentParser()

parser.add_argument("--file", default="gre_words_classified.json")
parser.add_argument("--tier", type=int)
parser.add_argument("--n", type=int)
parser.add_argument("--page", type=int, default=1)
parser.add_argument("--cols", nargs="+", default=["word", "tier", "meaning", "example", "synonyms"])
parser.add_argument("--sort", action="store_true")
parser.add_argument("--shuffle", action="store_true")

args = parser.parse_args()


# 🔹 Wrap long text nicely
def wrap_text(text, width=80):
    if not text:
        return ""
    return "\n".join(textwrap.wrap(str(text), width))


# 🔹 Pretty print using Rich
def print_pretty(data, cols):
    for item in data:
        # Title only if 'word' is requested
        title = ""
        if "word" in cols:
            title = f"[bold cyan]{item.get('word', '')}[/bold cyan]"

        content_lines = []

        for col in cols:
            if col == "word":
                continue

            value = item.get(col, "")

            # Handle lists (e.g., synonyms)
            if isinstance(value, list):
                value = ", ".join(value)

            value = wrap_text(value)

            content_lines.append(f"[bold]{col}:[/bold] {value}")

        # If no word in cols, include it inside content
        if "word" not in cols:
            content_lines.insert(0, f"[bold cyan]{item.get('word','')}[/bold cyan]")

        content = "\n\n".join(content_lines)

        console.print(
            Panel(
                content,
                title=title,
                expand=False
            )
        )


# 🔹 Load JSON
with open(args.file, "r") as f:
    data = json.load(f)

# 🔹 Filter
if args.tier is not None:
    data = [item for item in data if item.get("tier") == args.tier]

# 🔹 Shuffle / Sort
if args.shuffle:
    random.shuffle(data)
elif args.sort:
    data = sorted(data, key=lambda x: x["word"].lower())

# 🔹 Pagination
if args.n:
    page = max(args.page, 1)
    n = args.n
    start = (page - 1) * n
    end = start + n
    data = data[start:end]

# 🔹 Print
print_pretty(data, args.cols)
