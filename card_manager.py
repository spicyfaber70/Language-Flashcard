import pandas
import random
from config import *
import os

class CardManager:
    def __init__(self):
        self.word_list = {}
        self.current_card = {}
        self._load_data()

    def _load_data(self):
        try:
            if os.path.exists(SAVE_FILE):
                data = pandas.read_csv(SAVE_FILE)
            else:
                data = pandas.read_csv(DATA_FILE)
            
            self.word_list = data.to_dict(orient="records")
            
        except FileNotFoundError:
            print("CSV files not found. Using dummy data for demonstration.")
            self.word_list = [
                {"French": "Le Chat", "English": "The Cat"},
                {"French": "La Pomme", "English": "The Apple"},
                {"French": "Bonjour", "English": "Hello"},
            ]

    def get_next_card(self):
        if not self.word_list:
            return None
        
        self.current_card = random.choice(self.word_list)
        return self.current_card

    def remove_known_card(self):
        if self.current_card in self.word_list:
            self.word_list.remove(self.current_card)
            
            # Save the updated list to CSV so we don't see this word again
            data = pandas.DataFrame(self.word_list)
            data.to_csv(SAVE_FILE, index=False)