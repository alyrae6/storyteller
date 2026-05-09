import random
from word_collection import WordCollection

class StoryTemplate:
    def __init__(self, name, pattern):
        self._name = name
        self._pattern = pattern

    @property
    def name(self):
        return self._name

    @property
    def pattern(self):
        return self._pattern

    def generate(self, words: WordCollection):
        output = []
        for token in self._pattern:
            # Placeholder like {n}, {adj}, {v}, etc.
            if token.startswith("{") and token.endswith("}"):
                pos = token[1:-1]  # remove braces
                subset = words.filter_by_pos(pos)

                if len(subset) == 0:
                    output.append("")  # no word available
                else:
                    # choose a random word of that part of speech
                    output.append(random.choice(list(subset)).text)
            else:
                # literal word
                output.append(token)

        # Build sentence
        sentence = " ".join(output).strip()
        return sentence.capitalize() + "."
        

# ---------------------------------------------------------
#  REQUIRED TEMPLATES (module-level list)
#  These MUST be outside the class, at the bottom of the file.
# ---------------------------------------------------------

TEMPLATES = [
    StoryTemplate("Adventure", [
        "The", "{adj}", "{n}", "{v}", "{adv}",
        "{prep}", "the", "{adj}", "{n}"
    ]),

    StoryTemplate("Mystery", [
        "A", "{adj}", "{n}", "{adv}", "{v}",
        "while", "the", "{n}", "{v}",
        "{prep}", "the", "{n}"
    ]),

    StoryTemplate("Simple", [
        "The", "{adj}", "{n}", "{v}", "{adv}"
    ]),
]
