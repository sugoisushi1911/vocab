import json

with open("gre_words_classified.json", "r") as f:
    data = json.load(f)

result = [item for item in data if item["tier"] == 1]

print(json.dumps(result, indent=2))
print("total words: ", len(result))
