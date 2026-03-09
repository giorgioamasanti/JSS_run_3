
import json, os

class ScoreManager:

    def __init__(self):
        self.score = 0
        self.session_high = 0
        self.file = "highscores.json"
        self.all_time_high = self.load_high_score()

    def add_score(self, rows):
        self.score += rows * 100

        if self.score > self.session_high:
            self.session_high = self.score

    def load_high_score(self):
        if os.path.exists(self.file):
            with open(self.file,"r") as f:
                return json.load(f).get("high",0)
        return 0

    def save_high_score(self):
        if self.score > self.all_time_high:
            self.all_time_high = self.score
            with open(self.file,"w") as f:
                json.dump({"high":self.all_time_high},f)
