import json
import argparse

def load_data(file_path):
    with open(file_path, "r") as f:
        return json.load(f)

def filter_words(data, tier=None):
    if tier is None:
        return data
    return [item for item in data if item.get("tier") == tier]

def format_table(data, limit=None):
    if limit:
        data = data[:limit]

    if not data:
        print("No results found.")
        return

    max_word_len = max(len(item["word"]) for item in data)

    print(f"{'WORD':<{max_word_len}}  TIER")
    print("-" * (max_word_len + 6))

    for item in data:
        print(f"{item['word']:<{max_word_len}}  {item['tier']}")

def format_list(data, limit=None):
    if limit:
        data = data[:limit]

    words = [item["word"] for item in data]
    print("\n".join(words))

def main():
    parser = argparse.ArgumentParser(description="GRE word filter tool")

    parser.add_argument("--file", default="gre_words_classified.json")
    parser.add_argument("--tier", type=int, help="Filter by tier (e.g., 1, 2)")
    parser.add_argument("--n", type=int, help="Number of results to show")
    parser.add_argument("--table", action="store_true", help="Show in table format")

    args = parser.parse_args()

    data = load_data(args.file)
    filtered = filter_words(data, args.tier)

    # optional: sort alphabetically
    filtered = sorted(filtered, key=lambda x: x["word"])

    if args.table:
        format_table(filtered, args.n)
    else:
        format_list(filtered, args.n)

if __name__ == "__main__":
    main()
