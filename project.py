import re
import textwrap

class RuleBasedWritingAssistant:
    def __init__(self):
        self.filler_words = ["very", "just", "basically", "really", "actually"]
        self.word_replacements = {
            "very big": "huge",
            "really good": "excellent",
            "really bad": "poor",
            "a lot": "many",
            "big problem": "major issue"
        }
        self.formal_map = {
            "kinda": "kind of",
            "wanna": "want to",
            "gonna": "going to",
            "kids": "children",
            "stuff": "materials/items",
            "okay": "acceptable",
            "yeah": "yes",
            "gotta": "have got to"
        }
        self.suggestions = []
        self.original_text = ""
        self.cleaned_text = ""

        self.synonym_map = {
            "good": "excellent",
            "bad": "poor",
            "big": "large",
            "small": "tiny",
            "happy": "joyful",
            "sad": "unhappy",
            "important": "crucial",
            "problem": "issue",
            "thing": "aspect",
            "stuff": "materials",
            "kids": "children",
        }

    def _suggest_word_synonyms(self, text):
        words = text.split()
        new_words = []

        for w in words:
            # Remove punctuation around the core word for lookup
            core = re.sub(r'[^A-Za-z]', '', w)
            lower = core.lower()

            if lower in self.synonym_map:
                alt = self.synonym_map[lower]
                self.suggestions.append(
                    f'Suggested synonym for "{core}": "{alt}"'
                )
                # Auto-replace core word with synonym, keep punctuation
                new_word = w.replace(core, alt)
                new_words.append(new_word)
            else:
                new_words.append(w)

        return " ".join(new_words)

    def improve_text(self, text):
        self.suggestions.clear()        # optional: reset suggestions each run
        self.original_text = text
        text = self._remove_filler_words(text)
        text = self._suggest_stronger_words(text)   # phrase-level
        text = self._suggest_word_synonyms(text)    # NEW: word-level suggestions
        text = self._fix_grammar(text)
        text = self._improve_formatting(text)
        self.cleaned_text = text
        return text

    def _remove_filler_words(self, text):
        words = text.split()
        new_words = []
        for word in words:
            if word.lower() not in self.filler_words:
                new_words.append(word)
            else:
                self.suggestions.append(f'Removed filler word: "{word}"')
        return " ".join(new_words)

    def _suggest_stronger_words(self, text):
        for weak, strong in self.word_replacements.items():
            pattern = re.compile(r'\b' + re.escape(weak) + r'\b', re.IGNORECASE)
            if pattern.search(text):
                text = pattern.sub(strong, text)
                self.suggestions.append(f'Replaced "{weak}" with "{strong}"')
        return text

    def _fix_grammar(self, text):
        # Capitalize 'i' to 'I' when alone
        text = re.sub(r'\bi\b', 'I', text)
        # Add full stop if missing at end of sentence
        if text and text[-1] not in ['.', '!', '?']:
            text += '.'
            self.suggestions.append('Added a full stop at the end.')
        # Capitalize letter after punctuation followed by space
        text = re.sub(r'([.!?])\s*(\w)', lambda m: m.group(1) + ' ' + m.group(2).upper(), text)
        return text

    def _improve_formatting(self, text):
        # Remove extra spaces
        text = re.sub(r'\s+', ' ', text)
        # Capitalize first letter of the paragraph
        text = text.strip()
        if text:
            text = text[0].upper() + text[1:]
        return text

    def convert_to_formal(self, text):
        self.suggestions.clear()  # Clear previous suggestions
        for informal, formal in self.formal_map.items():
            pattern = re.compile(r'\b' + re.escape(informal) + r'\b', re.IGNORECASE)
            if pattern.search(text):
                text = pattern.sub(formal, text)
                self.suggestions.append(f'Replaced informal "{informal}" with formal "{formal}"')
        self.cleaned_text = text  # Update cleaned_text
        return text

    def readability_score(self, text):
        # Basic heuristic readability
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        if not sentences:
            return "N/A", 0
        avg_sentence_length = sum(len(s.split()) for s in sentences) / len(sentences)
        words = text.split()
        complex_words = sum(1 for w in words if len(w) > 6)
        word_complexity = (complex_words / len(words)) * 100 if words else 0
        paragraphs = text.split('\n\n')
        paragraph_density = len(sentences) / len(paragraphs) if paragraphs else len(sentences)

        score = 100 - (avg_sentence_length * 2) - word_complexity - (paragraph_density * 5)
        score = max(min(int(score), 100), 0)

        if score > 80:
            level = "Easy"
        elif score > 60:
            level = "Moderate"
        else:
            level = "Difficult"
        return f"{level} (Score: {score})" , score

    def split_long_sentences(self, text, max_len=20):
        sentences = re.split(r'([.!?])', text)
        new_text = ""
        for i in range(0, len(sentences), 2):
            sentence = sentences[i].strip() if i < len(sentences) else ""
            end = sentences[i+1] if (i+1) < len(sentences) else ''
            words = sentence.split()
            if len(words) > max_len:
                chunks = textwrap.wrap(sentence, width=60, break_long_words=False, replace_whitespace=False)
                new_sentence = '.\n'.join(chunks)
                new_text += new_sentence + end + ' '
                self.suggestions.append(f'Suggested splitting long sentence: "{sentence}"')
            else:
                new_text += sentence + end + ' '
        return new_text.strip()

    def generate_report(self):
        report = "--- AI-LESS Writing Assistant Report ---\n"
        report += "Original Text:\n" + self.original_text + "\n\n"
        report += "Cleaned Text:\n" + self.cleaned_text + "\n\n"
        report += "Suggestions Made:\n"
        for sug in self.suggestions:
            report += f"- {sug}\n"
        return report

def main():
    assistant = RuleBasedWritingAssistant()
    report = None

    while True:
        print("\nAI-LESS Writing Assistant")
        print("1. Improve Text")
        print("2. Check Readability")
        print("3. Convert to Formal Tone")
        print("4. Export Report")
        print("5. Exit")
        choice = input("Select an option (1-5): ")

        if choice == '1':
            text = input("Paste your paragraph here:\n")
            improved = assistant.improve_text(text)
            improved = assistant.split_long_sentences(improved)
            print("\nImproved Text:\n" + improved)

        elif choice == '2':
            text = input("Paste your paragraph here:\n")
            level, score = assistant.readability_score(text)
            print(f"\nReadability: {level} (Score: {score})")

        elif choice == '3':
            text = input("Paste your paragraph here:\n")
            formal_text = assistant.convert_to_formal(text)
            print("\nFormal Text:\n" + formal_text)

        elif choice == '4':
            if assistant.cleaned_text:
                report = assistant.generate_report()
                filename = input("Enter filename to save report: ")
                with open(filename, 'w') as file:
                    file.write(report)
                print(f"Report saved as '{filename}'.")
            else:
                print("No improved text available. Please improve text first.")

        elif choice == '5':
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid option. Please select from 1-5.")

if __name__ == '__main__':
    main()
