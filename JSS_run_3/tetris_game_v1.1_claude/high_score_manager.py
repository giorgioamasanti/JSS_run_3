"""
HighScoreManager for persistent high score storage.
"""

import json
import os
from datetime import datetime
from constants import HIGH_SCORE_FILE


class HighScoreManager:
    """Manages loading and saving of high scores."""
    
    def __init__(self):
        """Initialize the high score manager."""
        self.high_scores = []
        self.session_high = 0
        self.load_scores()
    
    def load_scores(self):
        """Load high scores from file."""
        try:
            if os.path.exists(HIGH_SCORE_FILE):
                with open(HIGH_SCORE_FILE, 'r') as f:
                    data = json.load(f)
                    self.high_scores = data.get('scores', [])
                    # Sort by score descending
                    self.high_scores.sort(key=lambda x: x['score'], reverse=True)
        except Exception as e:
            # If file doesn't exist or is corrupted, start fresh
            self.high_scores = []
    
    def save_score(self, score):
        """
        Save a new score if it qualifies.
        
        Args:
            score: Integer score value
            
        Returns:
            Boolean indicating if score was saved
        """
        # Update session high score
        if score > self.session_high:
            self.session_high = score
        
        # Create score entry
        score_entry = {
            'score': score,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Add to list
        self.high_scores.append(score_entry)
        
        # Sort and keep top 10
        self.high_scores.sort(key=lambda x: x['score'], reverse=True)
        self.high_scores = self.high_scores[:10]
        
        # Save to file
        try:
            with open(HIGH_SCORE_FILE, 'w') as f:
                json.dump({'scores': self.high_scores}, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving high scores: {e}")
            return False
    
    def get_top_scores(self, count=10):
        """
        Get top N scores.
        
        Args:
            count: Number of scores to return
            
        Returns:
            List of score dictionaries
        """
        return self.high_scores[:count]
    
    def get_all_time_high(self):
        """
        Get the all-time highest score.
        
        Returns:
            Integer score or 0 if no scores exist
        """
        if self.high_scores:
            return self.high_scores[0]['score']
        return 0
    
    def get_session_high(self):
        """
        Get the highest score from current session.
        
        Returns:
            Integer score
        """
        return self.session_high
    
    def reset_session_high(self):
        """Reset the session high score."""
        self.session_high = 0
    
    def is_high_score(self, score):
        """
        Check if a score qualifies as a high score.
        
        Args:
            score: Integer score to check
            
        Returns:
            Boolean indicating if it's a high score
        """
        if len(self.high_scores) < 10:
            return True
        return score > self.high_scores[-1]['score']
