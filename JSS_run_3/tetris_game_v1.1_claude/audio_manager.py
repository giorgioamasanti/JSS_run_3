"""
AudioManager for handling music and sound effects.
"""

import pygame
import os
from constants import MUSIC_VOLUME, SFX_VOLUME


class AudioManager:
    """Manages background music and sound effects."""
    
    def __init__(self):
        """Initialize audio manager."""
        # Initialize pygame mixer if not already initialized
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        
        self.music_enabled = True
        self.sfx_enabled = True
        self.music_volume = MUSIC_VOLUME
        self.sfx_volume = SFX_VOLUME
        
        # Sound effects dictionary
        self.sounds = {}
        
        # Try to load sound effects (gracefully handle missing files)
        self._load_sounds()
    
    def _load_sounds(self):
        """Load sound effect files if they exist."""
        sound_files = {
            'rotate': 'rotate.wav',
            'move': 'move.wav',
            'drop': 'drop.wav',
            'clear': 'clear.wav',
            'game_over': 'game_over.wav'
        }
        
        for sound_name, filename in sound_files.items():
            try:
                # Try to load from audio folder
                path = os.path.join('audio', filename)
                if os.path.exists(path):
                    self.sounds[sound_name] = pygame.mixer.Sound(path)
                    self.sounds[sound_name].set_volume(self.sfx_volume)
            except:
                # If file doesn't exist or can't load, skip it
                pass
    
    def play_music(self, music_file=None):
        """
        Play background music.
        
        Args:
            music_file: Path to music file (optional)
        """
        if not self.music_enabled:
            return
        
        try:
            if music_file and os.path.exists(music_file):
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(self.music_volume)
                pygame.mixer.music.play(-1)  # Loop indefinitely
        except:
            # Gracefully handle missing music file
            pass
    
    def stop_music(self):
        """Stop background music."""
        try:
            pygame.mixer.music.stop()
        except:
            pass
    
    def play_sound(self, sound_name):
        """
        Play a sound effect.
        
        Args:
            sound_name: Name of the sound ('rotate', 'move', 'drop', 'clear', 'game_over')
        """
        if not self.sfx_enabled:
            return
        
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass
    
    def set_music_volume(self, volume):
        """
        Set music volume.
        
        Args:
            volume: Float between 0.0 and 1.0
        """
        self.music_volume = max(0.0, min(1.0, volume))
        try:
            pygame.mixer.music.set_volume(self.music_volume)
        except:
            pass
    
    def set_sfx_volume(self, volume):
        """
        Set sound effects volume.
        
        Args:
            volume: Float between 0.0 and 1.0
        """
        self.sfx_volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.sfx_volume)
    
    def toggle_music(self):
        """Toggle background music on/off."""
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            try:
                pygame.mixer.music.unpause()
            except:
                pass
        else:
            try:
                pygame.mixer.music.pause()
            except:
                pass
    
    def toggle_sfx(self):
        """Toggle sound effects on/off."""
        self.sfx_enabled = not self.sfx_enabled
    
    def is_music_enabled(self):
        """Check if music is enabled."""
        return self.music_enabled
    
    def is_sfx_enabled(self):
        """Check if sound effects are enabled."""
        return self.sfx_enabled
