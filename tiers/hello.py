import json

# Configuration
input_file = "gre_words_classified.json"
output_file = "tier4_words.txt"
selected_tier = 4

# Read JSON file
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# Extract words with the selected tier
words = [entry["word"] for entry in data if entry.get("tier") == selected_tier]

# Sort alphabetically (optional)
words.sort()

# Write to output file
with open(output_file, "w", encoding="utf-8") as f:
    for word in words:
        f.write(word + "\n")

print(f"Extracted {len(words)} words with tier {selected_tier} into {output_file}")
