# 📝 Predictive Text Generator

A desktop application that suggests words and phrases based on user input, similar to autocomplete features in messaging apps. Built with **Python** and **Tkinter**, powered by an **N-gram (Trigram/Bigram/Unigram) language model** with backoff strategy.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Word Prediction** | Real-time word suggestions as you type using N-gram probabilities |
| **Backoff Strategy** | Trigram → Bigram → Unigram fallback for robust predictions |
| **Context Awareness** | Uses previous words to generate contextually relevant suggestions |
| **Confidence Scores** | Each suggestion shows a probability/confidence percentage |
| **Custom Dictionary** | Add/remove custom words that persist across sessions (JSON storage) |
| **Custom Training** | Train the model on your own text for personalized predictions |
| **Model Statistics** | View unigram, bigram, and trigram counts in real time |
| **Pre-trained Corpus** | Ships with 100+ built-in sentences covering everyday language |
| **Desktop GUI** | Clean Tkinter interface with suggestion chips and keyboard shortcuts |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- Tkinter (included with standard Python installations)

### Run the Application
```bash
git clone https://github.com/Mukilan114/text-genrator.git
cd text-genrator
python predictive_text_generator.py
```

---

## 🎮 How to Use

1. **Type in the text area** — suggestions appear automatically as you type
2. **Click a suggestion chip** — inserts the word into your text
3. **Press Tab** — accepts the top suggestion
4. **Add custom words** — use the Dictionary panel to add your own words
5. **Train on custom text** — paste text into the Training panel and click Train

---

## 🏗️ Architecture

```
predictive_text_generator.py
├── Built-in Training Corpus    — 100+ pre-loaded sentences
├── NGramPredictor Class        — N-gram language model engine
│   ├── tokenize()              — Text preprocessing
│   ├── train()                 — Build frequency counts from text
│   ├── predict()               — Trigram→Bigram→Unigram backoff prediction
│   ├── add/remove_custom_word()— Custom dictionary management
│   └── get_stats()             — Model statistics
├── PredictiveTextApp Class     — Tkinter GUI application
│   ├── Text input area         — Main typing area with key listeners
│   ├── Suggestion chips        — Clickable word predictions
│   ├── Dictionary panel        — Add/remove custom words
│   ├── Training panel          — Train model on custom text
│   └── Statistics panel        — Live model stats display
└── main()                      — Entry point
```

---

## 🧠 How the N-gram Model Works

The prediction engine uses **frequency-based N-gram modeling**:

1. **Training Phase** — The corpus is tokenized into words. The model counts occurrences of:
   - **Unigrams**: individual word frequencies
   - **Bigrams**: two-word sequence frequencies
   - **Trigrams**: three-word sequence frequencies

2. **Prediction Phase** — Given a context (the words you've typed):
   - First tries **trigram** match (2 previous words → next word)
   - Falls back to **bigram** match (1 previous word → next word)
   - Falls back to **unigram** match (most common words overall)
   - Results are ranked by probability and the top N suggestions are shown

---

## 📁 Project Structure

```
├── predictive_text_generator.py   # Main application (single file, ~800 lines)
└── README.md                      # Project documentation
```

A `custom_dictionary.json` file is automatically created when you add custom words.

---

## 🛠️ Technologies Used

- **Python 3** — Core language
- **Tkinter** — Desktop GUI framework
- **N-gram Language Model** — Trigram/Bigram/Unigram with backoff
- **JSON** — Custom dictionary persistence
- No external dependencies required!

---

## 📸 Key Concepts

- **N-gram Model**: A probabilistic model that predicts the next item in a sequence based on the previous N-1 items
- **Backoff Strategy**: When a trigram match isn't found, the model gracefully falls back to bigrams, then unigrams
- **Laplace Smoothing**: Handles unseen word combinations to avoid zero-probability predictions

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
