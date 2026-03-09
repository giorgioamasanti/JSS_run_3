import pygame
class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {
            'bg_music': 'assets/sounds/bg_music.mp3',
            'place': 'assets/sounds/place.wav',
            'row_clear': 'assets/sounds/row_clear.wav',
            'game_over': 'assets/sounds/game_over.wav'
        }
    def play_sound(self, sound_name):
        try:
            sound_file = self.sounds.get(sound_name)
            if sound_file.endswith('.mp3'):
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play(-1)
            else:
                sound = pygame.mixer.Sound(sound_file)
                sound.play()
        except Exception as e:
            print(f"Sound '{sound_name}' could not play: {e}")
