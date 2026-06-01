def get_text():
    print("=== Text Analyser Tool ===")
    print("1. Type/paste text manually")
    print("2. Load from a .txt file")
    choice = input("Choose (1 or 2): ")

    if choice == "1":
        text = input("Paste your text: ")
    else:
        filename = input("Enter filename (e.g. sample.txt): ")
        with open(filename, "r") as f:
            text = f.read()

    return text

text = get_text()
print(f"\nYou entered {len(text)} characters.")

def basic_stats(text):
    # Split into words → creates an array/list
    words = text.lower().split()          # ["hello", "world", ...]
    sentences = text.split(".")          # split by full stop
    sentences = [s for s in sentences if s.strip()]

    char_count = len(text)                # O(1)
    word_count = len(words)               # O(1)
    sentence_count = len(sentences)       # O(1)

    # Average word length — O(n) traversal
    avg_word_len = sum(len(w) for w in words) / word_count

    # Longest & shortest word — O(n) traversal
    longest  = max(words, key=len)
    shortest = min(words, key=len)

    return {
        "characters": char_count,
        "words": word_count,
        "sentences": sentence_count,
        "avg_word_len": round(avg_word_len, 2),
        "longest": longest,
        "shortest": shortest,
        "words_list": words    # pass to next step
    }


from collections import Counter

# Common words to ignore (stopwords)
STOPWORDS = {"the", "a", "an", "is", "in", "it",
             "of", "and", "to", "was", "for"}

def word_frequency(words):
    # Remove stopwords and punctuation
    clean = [w.strip(".,!?\"'") for w in words
             if w not in STOPWORDS and len(w) > 1]

    # Build frequency HashMap — O(n)
    freq_map = {}
    for word in clean:
        freq_map[word] = freq_map.get(word, 0) + 1

    # Sort by frequency — O(n log n)
    sorted_words = sorted(freq_map.items(),
                          key=lambda x: x[1],
                          reverse=True)

    top10 = sorted_words[:10]   # O(1) slice
    return freq_map, top10


def readability_score(stats):
    # Simple readability: avg words per sentence
    # Short sentences = easy. Long = complex.
    wps = stats["words"] / max(stats["sentences"], 1)

    if wps < 10:   level = "Easy (children's book level)"
    elif wps < 20: level = "Medium (newspaper level)"
    else:          level = "Complex (academic level)"
    return round(wps, 1), level

def display_report(stats, top10, readability):
    wps, level = readability
    print("\n" + "="*40)
    print("        TEXT ANALYSIS REPORT")
    print("="*40)
    print(f"  Characters  : {stats['characters']}")
    print(f"  Words       : {stats['words']}")
    print(f"  Sentences   : {stats['sentences']}")
    print(f"  Avg word len: {stats['avg_word_len']} letters")
    print(f"  Longest word: {stats['longest']}")
    print(f"  Readability : {level}")
    print("\n  Top 10 Words:")
    for i, (word, count) in enumerate(top10, 1):
        print(f"  {i:2}. {word:15} {count} times")
    print("="*40)


def export_report(stats, top10, readability):
    wps, level = readability
    with open("report.txt", "w") as f:
        f.write("TEXT ANALYSIS REPORT\n")
        f.write(f"Words: {stats['words']}\n")
        f.write(f"Readability: {level}\n")
        f.write("Top 10 Words:\n")
        for word, count in top10:
            f.write(f"  {word}: {count}\n")
    print("\nReport saved to report.txt!")

# ── Main — wire everything together ──
def main():
    text  = get_text()
    stats = basic_stats(text)
    freq_map, top10 = word_frequency(stats["words_list"])
    readability = readability_score(stats)
    display_report(stats, top10, readability)

    save = input("\nSave report to file? (y/n): ")
    if save.lower() == "y":
        export_report(stats, top10, readability)

if __name__ == "__main__":
    main()
