import json
import requests
import time

FILE = "gre_words_classified.json"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

BATCH_SIZE = 20        # how many words per run
SAVE_EVERY = 1         # save after each word (crash-safe)
SLEEP_TIME = 0.3       # avoid overload


def fetch_from_llama(word):
    prompt = f"""
You are a GRE vocabulary assistant.

For the word: "{word}", generate:
- A precise GRE-level meaning (1-2 lines, concise)
- One clear example sentence
- 3-5 strong GRE-level synonyms

Return ONLY valid JSON:
{{
  "meaning": "...",
  "example": "...",
  "synonyms": ["...", "..."]
}}
"""

    try:
        res = requests.post(OLLAMA_URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        })

        output = res.json()["response"]

        # Extract JSON safely
        start = output.find("{")
        end = output.rfind("}") + 1
        json_str = output[start:end]

        parsed = json.loads(json_str)

        return {
            "meaning": parsed.get("meaning", "").strip(),
            "example": parsed.get("example", "").strip(),
            "synonyms": parsed.get("synonyms", [])
        }

    except Exception:
        print(f"❌ Failed: {word}")
        return {"meaning": "", "example": "", "synonyms": []}


# Load data
with open(FILE, "r") as f:
    data = json.load(f)

processed = 0
total = len(data)

for i, item in enumerate(data):
    word = item.get("word")

    # Skip already enriched
    if item.get("meaning") and item.get("example") and item.get("synonyms"):
        continue

    print(f"[{i+1}/{total}] Enriching: {word}")

    result = fetch_from_llama(word)

    item["meaning"] = result["meaning"]
    item["example"] = result["example"]
    item["synonyms"] = result["synonyms"]

    processed += 1

    # Save progress frequently (CRITICAL)
    if processed % SAVE_EVERY == 0:
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)

    time.sleep(SLEEP_TIME)

    # Stop after batch
    if processed >= BATCH_SIZE:
        print(f"\n⏹ Batch complete: {processed} words processed")
        break


# Final save
with open(FILE, "w") as f:
    json.dump(data, f, indent=2)

print("\n✅ Done (progress saved)")
