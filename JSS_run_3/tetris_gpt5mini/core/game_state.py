class GameState:
    def __init__(self):
        self.score = 0
        self.fall_speed = 30

    def update_score(self, rows_cleared):
        self.score += rows_cleared * 100
        if self.score >= 500:
            self.fall_speed = 20
        if self.score >= 1000:
            self.fall_speed = 10
