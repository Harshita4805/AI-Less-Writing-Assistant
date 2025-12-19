# AI-Less Writing Assistant

A **Python console-based writing assistant** that improves student writing using **rule-based NLP**, without any machine learning or internet connection.

The tool runs in the terminal, takes a paragraph as input, and returns a cleaner, more formal, and more readable version of the text.

---

## Features

- **Improve Text**
  - Removes filler words like `very`, `just`, `basically`, `really`, `actually`.
  - Replaces weak phrases such as `very big` → `huge`, `really good` → `excellent`.
  - Suggests synonyms for individual words using a custom `synonym_map`.
  - Fixes basic grammar:
    - Converts standalone `i` → `I`.
    - Ensures sentences end with `.`, `!`, or `?`.
    - Capitalizes the first letter after punctuation.
  - Cleans formatting:
    - Removes extra spaces.
    - Capitalizes the first letter of the paragraph.
  - Suggests splitting **long sentences** by breaking them into smaller chunks.

- **Check Readability**
  - Calculates a simple readability score based on:
    - Average sentence length.
    - Word complexity (words longer than 6 letters).
    - Paragraph density (sentences per paragraph).
  - Outputs a label:
    - `Easy`, `Moderate`, or `Difficult` with a numeric score.

- **Convert to Formal Tone**
  - Rule-based mapping of informal words to formal ones, for example:
    - `kinda` → `kind of`
    - `wanna` → `want to`
    - `gonna` → `going to`
    - `kids` → `children`
    - `stuff` → `materials/items`
    - `yeah` → `yes`
    - `gotta` → `have got to`

- **Export Report**
  - Generates a text report containing:
    - Original text.
    - Cleaned (improved) text.
    - List of all suggestions and changes made.
  - Saves the report as a `.txt` file.

- **Interactive CLI Menu**
  - Simple menu with options:
    1. Improve Text  
    2. Check Readability  
    3. Convert to Formal Tone  
    4. Export Report  
    5. Exit  

---

## How It Works (Internally)

The core logic is inside the `RuleBasedWritingAssistant` class:

- `improve_text(text)`
  - Orchestrates the full pipeline:
    1. `_remove_filler_words`
    2. `_suggest_stronger_words`
    3. `_suggest_word_synonyms`
    4. `_fix_grammar`
    5. `_improve_formatting`
  - Stores:
    - `original_text`
    - `cleaned_text`
  - Collects messages in `self.suggestions`.

- `_remove_filler_words(text)`
  - Iterates through words and drops those in `self.filler_words`.
  - Logs each removed filler word as a suggestion.

- `_suggest_stronger_words(text)`
  - Uses regex to find phrase patterns from `self.word_replacements`.
  - Replaces them with stronger alternatives and logs suggestions.

- `_suggest_word_synonyms(text)`
  - Splits text into words.
  - For each word:
    - Strips punctuation to get the core word.
    - Looks up the core (lowercased) in `self.synonym_map`.
    - If found, replaces it and logs: `Suggested synonym for "X": "Y"`.

- `_fix_grammar(text)`
  - Fixes lowercase `i`.
  - Adds a full stop at the end if missing.
  - Capitalizes the letter after `.`, `!`, or `?`.

- `_improve_formatting(text)`
  - Collapses multiple spaces into one.
  - Strips leading/trailing spaces.
  - Capitalizes the first character of the paragraph.

- `convert_to_formal(text)`
  - Clears old suggestions.
  - Replaces informal words using `self.formal_map` via regex.
  - Updates `cleaned_text` and logs each replacement.

- `readability_score(text)`
  - Splits text into sentences and counts words per sentence.
  - Counts complex words (length > 6).
  - Computes a score in the range 0–100 and returns:
    - A label string, e.g. `"Moderate (Score: 62)"`.
    - The numeric score.

- `split_long_sentences(text, max_len=20)`
  - Splits text into sentences.
  - For sentences longer than `max_len` words:
    - Uses `textwrap.wrap` to break into smaller chunks.
    - Joins chunks with `.\n` to visually suggest splitting.
    - Logs a suggestion about splitting the long sentence.

- `generate_report()`
  - Builds a multi-section string with:
    - Original text.
    - Cleaned text.
    - Bullet list of suggestions.

The `main()` function provides the menu loop and connects user input with these methods.

---

## Installation

1. Ensure **Python 3** is installed.
2. Save the file as `project.py` (or any name you prefer).
3. No external libraries are required (only standard library: `re`, `textwrap`).

---

## Usage

Open a terminal in the project folder and run:
python project.py

Then follow the on-screen menu:

- Choose **1** to paste a paragraph and get an improved version.
- Choose **2** to calculate readability for any text.
- Choose **3** to convert informal text to a more formal tone.
- Choose **4** to export the latest processed text and suggestions as a report.
- Choose **5** to exit.

---

## Example

**Input (Improve Text):**
i really wanna say that this is a very big problem and the kids are happy but the plan is good.

**Possible Output:**
I want to say that this is a huge issue and the children are joyful but the plan is excellent.

Suggestions might include:

- Removed filler word: "really"  
- Removed filler word: "very"  
- Replaced "very big" with "huge"  
- Suggested synonym for "problem": "issue"  
- Suggested synonym for "good": "excellent"  
- Replaced informal "wanna" with formal "want to"  

---

## Project Goals

- Provide an **offline**, transparent writing helper for students.
- Demonstrate **rule-based NLP** without using machine learning.
- Improve clarity, formality, and readability of academic writing.
