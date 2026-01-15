import tkinter as tk
from config import *
from card_manager import CardManager

class FlashCardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Language Learner")
        self.root.config(padx=50, pady=50, bg=COLOR_BACKGROUND)

        self.card_manager = CardManager()
        self.flip_timer = None

        self._setup_ui()
        self.next_card()

    def _setup_ui(self):
        self.canvas = tk.Canvas(width=800, height=526, bg=COLOR_BACKGROUND, highlightthickness=0)
        
        self.card_bg = self.canvas.create_rectangle(
            10, 10, 790, 516, 
            fill=COLOR_CARD_FRONT, outline=COLOR_BACKGROUND
        )
        
        self.lang_text = self.canvas.create_text(400, 150, text="Title", font=FONT_LANG, fill=COLOR_TEXT_BLACK)
        self.word_text = self.canvas.create_text(400, 263, text="Word", font=FONT_WORD, fill=COLOR_TEXT_BLACK)
        self.canvas.grid(row=0, column=0, columnspan=2)

        self.wrong_button = tk.Button(
            text="Unknown ✗", 
            bg="#e7305b", fg="red",
            font=("Arial", 15, "bold"),
            highlightthickness=0, 
            command=self.next_card
        )
        self.wrong_button.grid(row=1, column=0, pady=20)

        self.right_button = tk.Button(
            text="Known ✓", 
            bg="#9bdeac", fg="green",
            font=("Arial", 15, "bold"),
            highlightthickness=0, 
            command=self.is_known
        )
        self.right_button.grid(row=1, column=1, pady=20)

    def next_card(self):
        if self.flip_timer:
            self.root.after_cancel(self.flip_timer)

        card = self.card_manager.get_next_card()
        
        if not card:
            self.handle_completion()
            return

        self.canvas.itemconfig(self.card_bg, fill=COLOR_CARD_FRONT)
        self.canvas.itemconfig(self.lang_text, text="French", fill=COLOR_TEXT_BLACK)
        self.canvas.itemconfig(self.word_text, text=card["French"], fill=COLOR_TEXT_BLACK)

        self.flip_timer = self.root.after(TIMER_DELAY_MS, self.flip_card)

    def flip_card(self):
        card = self.card_manager.current_card
        
        self.canvas.itemconfig(self.card_bg, fill=COLOR_CARD_BACK)
        self.canvas.itemconfig(self.lang_text, text="English", fill=COLOR_TEXT_WHITE)
        self.canvas.itemconfig(self.word_text, text=card["English"], fill=COLOR_TEXT_WHITE)

    def is_known(self):
        self.card_manager.remove_known_card()
        self.next_card()

    def handle_completion(self):
        self.canvas.itemconfig(self.card_bg, fill=COLOR_CARD_FRONT)
        self.canvas.itemconfig(self.lang_text, text="Congratulations!", fill=COLOR_TEXT_BLACK)
        self.canvas.itemconfig(self.word_text, text="You learned\neverything!", fill=COLOR_TEXT_BLACK)
        self.right_button.config(state="disabled")
        self.wrong_button.config(state="disabled")

if __name__ == "__main__":
    window = tk.Tk()
    app = FlashCardApp(window)
    window.mainloop()