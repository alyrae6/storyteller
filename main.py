from word_collection import WordCollection
from story_template import TEMPLATES

def summarize(words):
    counts = {}
    for w in words:
        counts[w.part_of_speech] = counts.get(w.part_of_speech, 0) + 1
    return counts

def choose_template():
    print("\nAvailable story styles:\n")
    for i, t in enumerate(TEMPLATES, start=1):
        print(f"{i}. {t.name}")
    while True:
        choice = input("\nChoose a style: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(TEMPLATES):
            return TEMPLATES[int(choice) - 1]
        print("Invalid choice.")

def main():
    print("Welcome to StoryTeller\n")
    path = input("Enter path to word file: ").strip()
    words = WordCollection.from_file(path)

    counts = summarize(words)
    print(f"\nLoaded {len(words)} words:\n")
    for pos in sorted(counts):
        print(f"{pos}: {counts[pos]}")

    while True:
        template = choose_template()
        num = int(input("\nHow many sentences? ").strip())
        print(f"\n--- {template.name} Story ---\n")
        for _ in range(num):
            print(template.generate(words))
        again = input("\nGenerate another story? (yes/no): ").lower().strip()
        if again != "yes":
            break

    print("\nThank you for using StoryTeller!")

if __name__ == "__main__":
    main()
