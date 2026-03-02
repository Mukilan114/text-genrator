"""
Predictive Text Generator
==========================
A desktop application that suggests words/phrases based on user input,
using N-gram (Trigram/Bigram/Unigram) language model with backoff strategy.

Features:
  - Word Prediction: Real-time next-word suggestions as you type
  - Context Awareness: Uses previous 1-2 words (trigram/bigram backoff)
  - Customizable Dictionary: Add/remove frequently used words
  - Basic Machine Learning: N-gram model with frequency-based ranking

Author : Mukil
Date   : 2026-02-24
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import re
import json
import os
from collections import defaultdict, Counter

# ──────────────────────────────────────────────
# TRAINING CORPUS
# ──────────────────────────────────────────────

TRAINING_CORPUS = """
I am going to the store to buy some groceries for dinner tonight.
She is going to the park with her friends after school.
He was reading a book about machine learning and artificial intelligence.
They are working on a new project for the company.
We need to finish the report before the deadline tomorrow.
The weather is beautiful today and I want to go outside.
I would like to thank you for your help with the project.
Can you please send me the document by the end of the day.
I am looking forward to meeting you at the conference next week.
The team is working hard to deliver the product on time.
I have been learning Python programming for the past six months.
She enjoys reading books about history and science fiction.
We should schedule a meeting to discuss the project requirements.
The restaurant serves delicious food at reasonable prices.
I need to update my resume before applying for the new job.
Thank you for your kind words and encouragement.
The students are preparing for their final exams next month.
He is planning to travel to Europe during the summer vacation.
I am happy to help you with any questions you may have.
The company announced a new product launch next quarter.
Please let me know if you need any additional information.
I think we should consider a different approach to this problem.
The movie was really good and I enjoyed watching it.
She has been working at the company for over five years.
We are excited to announce the release of our new software.
I want to learn more about data science and machine learning.
The conference will be held at the convention center downtown.
He suggested that we meet at the coffee shop tomorrow morning.
I am writing to inform you about the upcoming changes.
The professor explained the concept in a very clear manner.
We had a great time at the party last night.
I am sorry for the delay in responding to your email.
The new employee started working in the marketing department.
She is interested in pursuing a career in software engineering.
We need to improve our customer service to retain clients.
The book provides a comprehensive overview of the topic.
I hope you have a wonderful day and a great weekend.
The project manager assigned tasks to each team member.
He is very passionate about environmental conservation.
I will send you the updated version of the document soon.
The training session was very informative and helpful.
She completed the assignment ahead of the deadline.
We are looking for talented individuals to join our team.
The application was developed using Python and Django framework.
I appreciate your patience and understanding in this matter.
The city has many beautiful parks and recreational areas.
He received an award for his outstanding performance at work.
I am currently working on a research paper about climate change.
The hospital provides excellent healthcare services to patients.
She volunteers at the local community center every weekend.
I would like to schedule a call to discuss the proposal.
The software update includes several bug fixes and new features.
We plan to launch the marketing campaign next month.
The teacher encouraged the students to think critically.
He is developing a mobile application for healthcare management.
I need to prepare a presentation for the board meeting.
The university offers a wide range of courses and programs.
She received positive feedback from her supervisor.
We should focus on improving the user experience of our website.
The competition was fierce but our team performed exceptionally well.
I am grateful for the opportunity to work with such a talented team.
The report highlights the key findings of the research study.
He made significant contributions to the open source community.
I want to explore new technologies and expand my skill set.
The event attracted a large number of participants from around the world.
She is currently pursuing her master's degree in computer science.
We have implemented several security measures to protect user data.
The client requested a revision of the initial design proposal.
I look forward to hearing from you at your earliest convenience.
The internship program provides valuable hands-on experience.
He enjoys solving complex problems using programming languages.
I am confident that we can achieve our goals this year.
The startup raised significant funding in their latest round.
She is an expert in natural language processing and text analysis.
We need to optimize the database queries for better performance.
The workshop focused on developing leadership and communication skills.
I have attached the relevant documents for your review.
The government announced new policies to support small businesses.
He is working on his doctoral thesis in artificial intelligence.
I think this is a great opportunity for personal growth.
The library has an extensive collection of books and digital resources.
She managed the project effectively and delivered results on time.
We are committed to providing high quality products and services.
The algorithm uses machine learning techniques to classify data.
I would recommend this course to anyone interested in programming.
The meeting has been rescheduled to next Wednesday afternoon.
He participated in a hackathon and won the first prize.
I am excited about the new developments in technology this year.
The organization is dedicated to promoting education and literacy.
She presented her research findings at the international conference.
We should invest in training and development for our employees.
The server experienced downtime due to a hardware failure.
I need to review the code before pushing it to production.
The festival celebrates the rich cultural heritage of the region.
He is mentoring junior developers in the engineering team.
I want to build a predictive text generator for my project.
The database stores information about users and their preferences.
She collaborated with colleagues from different departments.
We have successfully completed the first phase of the project.
The mobile app has been downloaded over a million times.
I am planning to attend the tech summit next month.
The research paper was published in a prestigious journal.
He is responsible for managing the cloud infrastructure.
I think we need more time to test the application thoroughly.
The school organized a career fair for graduating students.
She developed an innovative solution to automate the process.
We are proud of the progress we have made so far.
The network security team identified and resolved the vulnerability.
I hope to contribute meaningfully to this project.
The customer support team handled the issue professionally.
He is learning about blockchain technology and its applications.
I have completed the required training modules for this quarter.
The design team created a user friendly interface for the app.
She was promoted to the position of senior software engineer.
We should adopt agile methodologies for our development process.
The data analysis revealed interesting patterns and trends.
I am looking for an internship in the field of data science.
The system generates automatic reports based on input data.
He plays a crucial role in the product development cycle.
I want to improve my communication and presentation skills.
The online platform offers courses in various programming languages.
She implemented a machine learning model for sentiment analysis.
We need to address the feedback from the user testing sessions.
The annual conference brings together experts from multiple disciplines.
I appreciate your dedication and hard work on this project.
The cloud computing services have reduced operational costs significantly.
He automated the testing process using Python scripts.
I am working on improving the performance of the web application.
The museum features exhibits from different historical periods.
She earned a certification in project management from a reputed institute.
We have received overwhelmingly positive responses from our customers.
The artificial intelligence system can process natural language text.
I would like to request an extension for the project deadline.
The team celebrated their success after completing the milestone.
He is exploring opportunities in the field of cybersecurity.
I think machine learning has the potential to transform industries.
The initiative aims to bridge the digital divide in rural areas.
She wrote a comprehensive guide for beginners in web development.
We should leverage data analytics to make informed business decisions.
The program provides scholarships to deserving students.
I need to configure the development environment before starting work.
The keynote speaker shared insights on the future of technology.
He contributed to the development of an open source framework.
I am studying the impact of social media on communication patterns.
The healthcare system is adopting electronic medical records.
She organized a workshop on effective code review practices.
We plan to expand our operations to international markets next year.
I have a good understanding of object oriented programming concepts.
The chatbot uses natural language processing to understand user queries.
I love programming in Python because it is simple and powerful.
The weather forecast predicts rain for the rest of the week.
Can you help me with this assignment before the deadline.
I just finished reading an interesting article about space exploration.
She is going to present her project at the science fair tomorrow.
The new update for the app includes a dark mode feature.
We are planning a team outing to the beach this weekend.
He failed the test but he is determined to try again.
I am not sure if I can attend the meeting this afternoon.
The company is expanding its operations to new markets overseas.
She likes to go for a morning run before starting her day.
We need to find a better solution to this recurring problem.
The manager approved the budget for the new marketing campaign.
I want to become a better programmer by practicing every day.
The traffic was heavy this morning because of the road construction.
She is taking an online course in digital marketing this semester.
We had a productive brainstorming session about the product roadmap.
He enjoys playing chess and solving mathematical puzzles in his free time.
I cannot believe how fast this year has gone by already.
The team is conducting user research to improve the product design.
She received a scholarship to study abroad at a prestigious university.
We should try to reduce our carbon footprint and protect the environment.
The new policy requires all employees to complete safety training annually.
I am thinking about starting a blog to share my programming experiences.
Good morning I hope you are doing well today.
How are you doing I hope everything is going fine.
Thank you so much for helping me with this problem.
I really appreciate your support and guidance throughout the project.
The quick brown fox jumps over the lazy dog in the field.
Can we schedule a meeting for tomorrow to discuss the project plan.
I am very excited about the new opportunity at the company.
Please find the attached file for your reference and review.
I will be there in a few minutes just need to finish this task.
Looking forward to your response and feedback on the proposal.
It was great talking to you and I hope we can connect again soon.
I have been working on this for the past few hours and made good progress.
Let me know if you have any questions or need further clarification.
The weather is getting warmer and spring is just around the corner.
I think we should take a different approach to solve this issue.
Happy birthday I hope you have a fantastic day filled with joy.
The meeting will start at ten in the morning please be on time.
I am running late but I will be there as soon as possible.
She is one of the most talented engineers I have ever worked with.
The food at the new restaurant downtown is absolutely delicious.
"""


# ──────────────────────────────────────────────
# N-GRAM PREDICTION ENGINE
# ──────────────────────────────────────────────

class NGramPredictor:
    """
    N-gram language model with trigram/bigram/unigram backoff.

    The model stores frequency counts for:
      - Unigrams  (single words)
      - Bigrams   (2-word sequences)
      - Trigrams   (3-word sequences)

    Prediction uses backoff: trigram → bigram → unigram.
    """

    def __init__(self):
        self.unigrams = Counter()
        self.bigrams = defaultdict(Counter)     # bigrams[w1] = Counter({w2: count})
        self.trigrams = defaultdict(Counter)     # trigrams[(w1,w2)] = Counter({w3: count})
        self.custom_dictionary = set()
        self.total_words = 0
        self._config_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "custom_dictionary.json"
        )
        self._load_custom_dictionary()

    # ── Tokenization ──

    @staticmethod
    def tokenize(text: str) -> list:
        """Convert text to lowercase tokens (words only)."""
        return re.findall(r"[a-zA-Z']+", text.lower())

    # ── Training ──

    def train(self, text: str):
        """Train the model on a given text string."""
        tokens = self.tokenize(text)
        self.total_words += len(tokens)

        for i, token in enumerate(tokens):
            self.unigrams[token] += 1

            if i >= 1:
                prev = tokens[i - 1]
                self.bigrams[prev][token] += 1

            if i >= 2:
                prev2 = tokens[i - 2]
                prev1 = tokens[i - 1]
                self.trigrams[(prev2, prev1)][token] += 1

    # ── Prediction ──

    def predict(self, context: str, top_n: int = 5) -> list:
        """
        Predict next words given the context string.

        Returns a list of (word, confidence) tuples, ranked by likelihood.
        Uses backoff: trigram → bigram → unigram.
        """
        tokens = self.tokenize(context)
        predictions = {}

        # --- Trigram lookup ---
        if len(tokens) >= 2:
            key = (tokens[-2], tokens[-1])
            if key in self.trigrams:
                total = sum(self.trigrams[key].values())
                for word, count in self.trigrams[key].most_common(top_n * 2):
                    score = count / total
                    predictions[word] = predictions.get(word, 0) + score * 3  # weight trigrams

        # --- Bigram lookup ---
        if len(tokens) >= 1:
            key = tokens[-1]
            if key in self.bigrams:
                total = sum(self.bigrams[key].values())
                for word, count in self.bigrams[key].most_common(top_n * 2):
                    score = count / total
                    predictions[word] = predictions.get(word, 0) + score * 2  # weight bigrams

        # --- Unigram fallback ---
        if len(predictions) < top_n:
            total = sum(self.unigrams.values())
            if total > 0:
                for word, count in self.unigrams.most_common(top_n * 3):
                    if word not in predictions:
                        score = count / total
                        predictions[word] = score * 0.5

        # --- Boost custom dictionary words ---
        for word in self.custom_dictionary:
            if word in predictions:
                predictions[word] *= 1.5  # 50% boost
            else:
                predictions[word] = 0.3   # ensure it appears

        # --- Partial-word filtering (autocomplete mid-word) ---
        # If the user is typing a partial word (no trailing space), filter by prefix
        if context and not context.endswith(" "):
            raw = re.findall(r"[a-zA-Z']+", context.lower())
            if raw:
                prefix = raw[-1]
                partial_matches = {}
                for word, score in predictions.items():
                    if word.startswith(prefix) and word != prefix:
                        partial_matches[word] = score
                # Also add words from unigrams matching the prefix
                for word, count in self.unigrams.items():
                    if word.startswith(prefix) and word != prefix and word not in partial_matches:
                        partial_matches[word] = count / max(sum(self.unigrams.values()), 1)
                # For custom dictionary
                for word in self.custom_dictionary:
                    if word.startswith(prefix) and word != prefix and word not in partial_matches:
                        partial_matches[word] = 0.3
                if partial_matches:
                    predictions = partial_matches

        # Sort and return top N
        ranked = sorted(predictions.items(), key=lambda x: x[1], reverse=True)
        return ranked[:top_n]

    # ── Custom Dictionary ──

    def add_custom_word(self, word: str):
        """Add a word to the custom dictionary."""
        word = word.lower().strip()
        if word:
            self.custom_dictionary.add(word)
            # Also add to unigrams so it participates in predictions
            self.unigrams[word] += 5
            self._save_custom_dictionary()

    def remove_custom_word(self, word: str):
        """Remove a word from the custom dictionary."""
        word = word.lower().strip()
        self.custom_dictionary.discard(word)
        self._save_custom_dictionary()

    def _save_custom_dictionary(self):
        """Persist custom dictionary to JSON file."""
        try:
            with open(self._config_path, "w") as f:
                json.dump(list(self.custom_dictionary), f)
        except IOError:
            pass

    def _load_custom_dictionary(self):
        """Load custom dictionary from JSON file."""
        try:
            if os.path.exists(self._config_path):
                with open(self._config_path, "r") as f:
                    words = json.load(f)
                    self.custom_dictionary = set(words)
        except (IOError, json.JSONDecodeError):
            pass

    # ── Stats ──

    def get_stats(self) -> dict:
        """Return model statistics."""
        return {
            "vocabulary_size": len(self.unigrams),
            "total_words_trained": self.total_words,
            "bigram_contexts": len(self.bigrams),
            "trigram_contexts": len(self.trigrams),
            "custom_words": len(self.custom_dictionary),
        }


# ──────────────────────────────────────────────
# TKINTER GUI APPLICATION
# ──────────────────────────────────────────────

class PredictiveTextApp:
    """
    Desktop GUI for the Predictive Text Generator.

    Layout:
      ┌────────────────────────────────────────┐
      │  Header / Title                        │
      ├────────────────────────────────────────┤
      │  Text Input Area                       │
      │  ┌──────────────────────────────────┐  │
      │  │  [suggestion1] [suggestion2] ... │  │
      │  └──────────────────────────────────┘  │
      ├──────────┬─────────────────────────────┤
      │ Dict     │  Stats / Train Panel        │
      │ Panel    │                             │
      └──────────┴─────────────────────────────┘
    """

    # ── Color Palette ──
    BG_DARK      = "#0f0f1a"
    BG_CARD      = "#1a1a2e"
    BG_INPUT     = "#16213e"
    ACCENT       = "#0f3460"
    ACCENT_LIGHT = "#533483"
    HIGHLIGHT    = "#e94560"
    TEXT_PRIMARY = "#eaeaea"
    TEXT_MUTED   = "#8892b0"
    SUCCESS      = "#64ffda"
    CHIP_BG      = "#162447"
    CHIP_HOVER   = "#1f4068"
    BORDER       = "#233554"

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Predictive Text Generator — N-gram Model")
        self.root.geometry("960x720")
        self.root.configure(bg=self.BG_DARK)
        self.root.minsize(800, 600)

        # Initialize predictor
        self.predictor = NGramPredictor()
        self.predictor.train(TRAINING_CORPUS)

        # Track suggestion buttons
        self.suggestion_buttons = []

        self._build_ui()
        self._update_stats()

    # ── UI Construction ──

    def _build_ui(self):
        """Construct all UI elements."""
        # Configure ttk styles
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Dark.TFrame", background=self.BG_DARK)
        style.configure("Card.TFrame", background=self.BG_CARD)
        style.configure("Dark.TLabel", background=self.BG_DARK,
                        foreground=self.TEXT_PRIMARY, font=("Segoe UI", 10))
        style.configure("Card.TLabel", background=self.BG_CARD,
                        foreground=self.TEXT_PRIMARY, font=("Segoe UI", 10))
        style.configure("Header.TLabel", background=self.BG_DARK,
                        foreground=self.HIGHLIGHT, font=("Segoe UI", 20, "bold"))
        style.configure("Sub.TLabel", background=self.BG_DARK,
                        foreground=self.TEXT_MUTED, font=("Segoe UI", 10))
        style.configure("Stat.TLabel", background=self.BG_CARD,
                        foreground=self.SUCCESS, font=("Consolas", 11))
        style.configure("StatKey.TLabel", background=self.BG_CARD,
                        foreground=self.TEXT_MUTED, font=("Segoe UI", 9))
        style.configure("Accent.TButton", background=self.ACCENT,
                        foreground=self.TEXT_PRIMARY, font=("Segoe UI", 10, "bold"),
                        borderwidth=0, padding=6)
        style.map("Accent.TButton",
                  background=[("active", self.ACCENT_LIGHT)])
        style.configure("Danger.TButton", background=self.HIGHLIGHT,
                        foreground="#ffffff", font=("Segoe UI", 9, "bold"),
                        borderwidth=0, padding=4)

        # ── HEADER ──
        header_frame = ttk.Frame(self.root, style="Dark.TFrame")
        header_frame.pack(fill="x", padx=20, pady=(15, 5))

        ttk.Label(header_frame, text="⌨  Predictive Text Generator",
                  style="Header.TLabel").pack(side="left")
        ttk.Label(header_frame, text="N-gram Model  |  Trigram → Bigram → Unigram Backoff",
                  style="Sub.TLabel").pack(side="right", pady=8)

        # Separator
        sep = tk.Frame(self.root, bg=self.BORDER, height=1)
        sep.pack(fill="x", padx=20, pady=(5, 10))

        # ── TEXT INPUT AREA ──
        input_frame = ttk.Frame(self.root, style="Dark.TFrame")
        input_frame.pack(fill="x", padx=20, pady=(0, 5))

        ttk.Label(input_frame, text="Start typing below — predictions appear in real time",
                  style="Sub.TLabel").pack(anchor="w", pady=(0, 5))

        self.text_input = scrolledtext.ScrolledText(
            input_frame,
            wrap=tk.WORD,
            height=6,
            font=("Consolas", 13),
            bg=self.BG_INPUT,
            fg=self.TEXT_PRIMARY,
            insertbackground=self.HIGHLIGHT,
            selectbackground=self.ACCENT_LIGHT,
            relief="flat",
            padx=12,
            pady=10,
            borderwidth=2,
        )
        self.text_input.pack(fill="x")
        self.text_input.bind("<KeyRelease>", self._on_key_release)
        self.text_input.bind("<Tab>", self._accept_top_suggestion)
        self.text_input.focus_set()

        # ── SUGGESTION CHIPS ──
        self.suggestion_frame = tk.Frame(self.root, bg=self.BG_DARK)
        self.suggestion_frame.pack(fill="x", padx=20, pady=(5, 10))

        self.suggestion_label = ttk.Label(
            self.suggestion_frame,
            text="Suggestions will appear here…",
            style="Sub.TLabel"
        )
        self.suggestion_label.pack(anchor="w")

        self.chips_frame = tk.Frame(self.suggestion_frame, bg=self.BG_DARK)
        self.chips_frame.pack(fill="x", pady=(5, 0))

        # ── BOTTOM PANELS (Dictionary + Stats + Train) ──
        bottom_frame = ttk.Frame(self.root, style="Dark.TFrame")
        bottom_frame.pack(fill="both", expand=True, padx=20, pady=(0, 15))

        # -- Custom Dictionary Panel --
        dict_card = tk.Frame(bottom_frame, bg=self.BG_CARD, bd=0,
                             highlightthickness=1, highlightbackground=self.BORDER)
        dict_card.pack(side="left", fill="both", expand=True, padx=(0, 8))

        dict_header = tk.Frame(dict_card, bg=self.BG_CARD)
        dict_header.pack(fill="x", padx=12, pady=(10, 5))
        tk.Label(dict_header, text="📖  Custom Dictionary", font=("Segoe UI", 12, "bold"),
                 bg=self.BG_CARD, fg=self.HIGHLIGHT).pack(side="left")

        # Add word row
        add_row = tk.Frame(dict_card, bg=self.BG_CARD)
        add_row.pack(fill="x", padx=12, pady=5)

        self.dict_entry = tk.Entry(
            add_row, font=("Segoe UI", 10), bg=self.BG_INPUT,
            fg=self.TEXT_PRIMARY, insertbackground=self.TEXT_PRIMARY,
            relief="flat", bd=0
        )
        self.dict_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 5))
        self.dict_entry.bind("<Return>", lambda e: self._add_dict_word())

        add_btn = tk.Button(
            add_row, text="+ Add", font=("Segoe UI", 9, "bold"),
            bg=self.ACCENT, fg=self.TEXT_PRIMARY, relief="flat",
            activebackground=self.ACCENT_LIGHT, cursor="hand2",
            command=self._add_dict_word, padx=10
        )
        add_btn.pack(side="right")

        # Word list
        self.dict_listbox = tk.Listbox(
            dict_card, font=("Consolas", 10), bg=self.BG_INPUT,
            fg=self.SUCCESS, selectbackground=self.ACCENT,
            relief="flat", bd=0, activestyle="none"
        )
        self.dict_listbox.pack(fill="both", expand=True, padx=12, pady=(0, 5))

        remove_btn = tk.Button(
            dict_card, text="✕  Remove Selected", font=("Segoe UI", 9, "bold"),
            bg=self.HIGHLIGHT, fg="#ffffff", relief="flat",
            activebackground="#c0392b", cursor="hand2",
            command=self._remove_dict_word, padx=8
        )
        remove_btn.pack(padx=12, pady=(0, 10), anchor="w")

        self._refresh_dict_list()

        # -- Right column: Stats + Training --
        right_col = tk.Frame(bottom_frame, bg=self.BG_DARK)
        right_col.pack(side="right", fill="both", expand=True, padx=(8, 0))

        # Stats Card
        stats_card = tk.Frame(right_col, bg=self.BG_CARD, bd=0,
                              highlightthickness=1, highlightbackground=self.BORDER)
        stats_card.pack(fill="x", pady=(0, 8))

        tk.Label(stats_card, text="📊  Model Statistics", font=("Segoe UI", 12, "bold"),
                 bg=self.BG_CARD, fg=self.HIGHLIGHT).pack(anchor="w", padx=12, pady=(10, 5))

        self.stats_frame = tk.Frame(stats_card, bg=self.BG_CARD)
        self.stats_frame.pack(fill="x", padx=12, pady=(0, 10))

        # Training Card
        train_card = tk.Frame(right_col, bg=self.BG_CARD, bd=0,
                              highlightthickness=1, highlightbackground=self.BORDER)
        train_card.pack(fill="both", expand=True)

        tk.Label(train_card, text="🧠  Train with Custom Text", font=("Segoe UI", 12, "bold"),
                 bg=self.BG_CARD, fg=self.HIGHLIGHT).pack(anchor="w", padx=12, pady=(10, 5))
        tk.Label(train_card, text="Paste your own text below to improve predictions",
                 font=("Segoe UI", 9), bg=self.BG_CARD,
                 fg=self.TEXT_MUTED).pack(anchor="w", padx=12)

        self.train_text = scrolledtext.ScrolledText(
            train_card, wrap=tk.WORD, height=4,
            font=("Consolas", 10), bg=self.BG_INPUT,
            fg=self.TEXT_PRIMARY, insertbackground=self.HIGHLIGHT,
            relief="flat", padx=8, pady=6
        )
        self.train_text.pack(fill="both", expand=True, padx=12, pady=5)

        train_btn = tk.Button(
            train_card, text="⚡  Train Model", font=("Segoe UI", 10, "bold"),
            bg=self.ACCENT, fg=self.TEXT_PRIMARY, relief="flat",
            activebackground=self.ACCENT_LIGHT, cursor="hand2",
            command=self._train_custom, padx=12
        )
        train_btn.pack(padx=12, pady=(0, 10), anchor="e")

    # ── Event Handlers ──

    def _on_key_release(self, event):
        """Handle key release — update predictions."""
        # Ignore modifier keys
        if event.keysym in ("Shift_L", "Shift_R", "Control_L", "Control_R",
                            "Alt_L", "Alt_R", "Caps_Lock", "Tab"):
            return

        text = self.text_input.get("1.0", tk.END).strip()
        if not text:
            self._clear_suggestions()
            return

        predictions = self.predictor.predict(text, top_n=6)
        self._display_suggestions(predictions)

    def _accept_top_suggestion(self, event):
        """Accept the top suggestion when Tab is pressed."""
        if self.suggestion_buttons:
            first_word = self.suggestion_buttons[0]["text"].split("\n")[0]
            self._insert_suggestion(first_word)
        return "break"  # prevent default Tab behavior

    def _insert_suggestion(self, word: str):
        """Insert a suggested word into the text area."""
        current = self.text_input.get("1.0", tk.END)
        # If mid-word (no trailing space), replace the partial word
        if current.rstrip("\n") and not current.rstrip("\n").endswith(" "):
            # Remove partial word
            content = current.rstrip("\n")
            parts = content.rsplit(" ", 1)
            if len(parts) > 1:
                new_text = parts[0] + " " + word + " "
            else:
                new_text = word + " "
            self.text_input.delete("1.0", tk.END)
            self.text_input.insert("1.0", new_text)
        else:
            self.text_input.insert(tk.END, word + " ")

        self.text_input.see(tk.END)
        # Trigger new predictions
        self._on_key_release(type("Event", (), {"keysym": ""})())

    # ── Suggestion Display ──

    def _display_suggestions(self, predictions: list):
        """Render prediction chips below the text area."""
        # Clear old chips
        for widget in self.chips_frame.winfo_children():
            widget.destroy()
        self.suggestion_buttons.clear()

        if not predictions:
            self.suggestion_label.config(text="No suggestions — keep typing…")
            return

        max_score = predictions[0][1] if predictions else 1
        self.suggestion_label.config(text=f"💡  {len(predictions)} suggestions  (press Tab to accept top)")

        for word, score in predictions:
            confidence = min(int((score / max_score) * 100), 100)
            btn = tk.Button(
                self.chips_frame,
                text=f"{word}\n{confidence}%",
                font=("Segoe UI", 10, "bold"),
                bg=self.CHIP_BG,
                fg=self.SUCCESS,
                activebackground=self.CHIP_HOVER,
                activeforeground="#ffffff",
                relief="flat",
                cursor="hand2",
                padx=14,
                pady=4,
                command=lambda w=word: self._insert_suggestion(w),
            )
            btn.pack(side="left", padx=(0, 8), pady=2)
            self.suggestion_buttons.append(btn)

    def _clear_suggestions(self):
        """Clear all suggestion chips."""
        for widget in self.chips_frame.winfo_children():
            widget.destroy()
        self.suggestion_buttons.clear()
        self.suggestion_label.config(text="Suggestions will appear here…")

    # ── Custom Dictionary ──

    def _add_dict_word(self):
        """Add a word to the custom dictionary."""
        word = self.dict_entry.get().strip()
        if not word:
            return
        if not word.isalpha():
            messagebox.showwarning("Invalid Word", "Please enter alphabetic characters only.")
            return
        self.predictor.add_custom_word(word)
        self.dict_entry.delete(0, tk.END)
        self._refresh_dict_list()
        self._update_stats()

    def _remove_dict_word(self):
        """Remove the selected word from the custom dictionary."""
        selection = self.dict_listbox.curselection()
        if not selection:
            messagebox.showinfo("Select Word", "Please select a word to remove.")
            return
        word = self.dict_listbox.get(selection[0])
        self.predictor.remove_custom_word(word)
        self._refresh_dict_list()
        self._update_stats()

    def _refresh_dict_list(self):
        """Refresh the dictionary listbox."""
        self.dict_listbox.delete(0, tk.END)
        for word in sorted(self.predictor.custom_dictionary):
            self.dict_listbox.insert(tk.END, word)

    # ── Training ──

    def _train_custom(self):
        """Train the model on user-provided text."""
        text = self.train_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showinfo("Empty Text", "Please paste some text to train the model.")
            return
        self.predictor.train(text)
        self.train_text.delete("1.0", tk.END)
        self._update_stats()
        messagebox.showinfo("Training Complete",
                            f"Model trained successfully!\n"
                            f"Vocabulary size: {len(self.predictor.unigrams)}")

    # ── Stats ──

    def _update_stats(self):
        """Update the stats display."""
        for widget in self.stats_frame.winfo_children():
            widget.destroy()

        stats = self.predictor.get_stats()
        labels = {
            "vocabulary_size": "Vocabulary Size",
            "total_words_trained": "Total Words Trained",
            "bigram_contexts": "Bigram Contexts",
            "trigram_contexts": "Trigram Contexts",
            "custom_words": "Custom Dictionary Words",
        }

        for key, display_name in labels.items():
            row = tk.Frame(self.stats_frame, bg=self.BG_CARD)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=display_name, font=("Segoe UI", 9),
                     bg=self.BG_CARD, fg=self.TEXT_MUTED, width=22,
                     anchor="w").pack(side="left")
            tk.Label(row, text=str(stats[key]), font=("Consolas", 11, "bold"),
                     bg=self.BG_CARD, fg=self.SUCCESS,
                     anchor="e").pack(side="right")


# ──────────────────────────────────────────────
# MAIN ENTRY POINT
# ──────────────────────────────────────────────

def main():
    """Launch the Predictive Text Generator application."""
    root = tk.Tk()
    
    # Set dark title bar on Windows (best-effort)
    try:
        root.tk.call("tk", "scaling", 1.25)
    except tk.TclError:
        pass

    app = PredictiveTextApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
