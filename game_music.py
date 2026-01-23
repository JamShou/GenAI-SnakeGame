import pygame
import os
import sys

# Track music state
_music_enabled = True

# Detect if running on web
try:
    IS_WEB = sys.platform == "emscripten"
except:
    IS_WEB = False


def init_music():
    """Initialize and start the background music"""
    global _music_enabled
    _music_enabled = True
    
    # Try OGG first (for web), then MP3 (for desktop)
    music_files = ['music.ogg', 'music.mp3'] if IS_WEB else ['music.mp3', 'music.ogg']
    
    for music_file in music_files:
        try:
            if os.path.exists(music_file):
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)  # -1 means loop forever
                print(f"Music loaded and playing: {music_file}")
                return True
        except (pygame.error, FileNotFoundError, IOError) as e:
            print(f"Could not load {music_file}: {e}")
            continue
    
    print("No music file found")
    return False

def init_game_over_music():
    """Initialize and start the game over music"""
    global _music_enabled
    _music_enabled = True
    
    # Try OGG first (for web), then MP3 (for desktop)
    music_files = ['game_over.ogg', 'game_over.mp3'] if IS_WEB else ['game_over.mp3', 'game_over.ogg']
    
    for music_file in music_files:
        try:
            if os.path.exists(music_file):
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)  # -1 means loop forever
                print(f"Music loaded and playing: {music_file}")
                return True
        except (pygame.error, FileNotFoundError, IOError) as e:
            print(f"Could not load {music_file}: {e}")
            continue
    
    print("No game over music file found")
    return False

def toggle_music():
    """Toggle music on/off"""
    global _music_enabled
    _music_enabled = not _music_enabled
    if _music_enabled:
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
        print("Music turned ON")
    else:
        pygame.mixer.music.stop()
        print("Music turned OFF")
    return _music_enabled


def is_music_enabled():
    """Check if music is currently enabled"""
    return _music_enabled


def update_music_loop():
    """Keep music looping - pygame.mixer.music handles this automatically"""
    # Only restart if music is enabled
    if _music_enabled and not pygame.mixer.music.get_busy():
        pygame.mixer.music.play(-1)
