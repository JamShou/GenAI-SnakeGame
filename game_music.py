import pygame
import os
import sys

# Track music state
_music_enabled = True
_music_initialized = False

# Detect if running on web
try:
    IS_WEB = sys.platform == "emscripten"
except:
    IS_WEB = False

# Initialize pygame mixer for web compatibility
if IS_WEB:
    try:
        pygame.mixer.quit()
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        print("Pygame mixer initialized for web")
    except Exception as e:
        print(f"Failed to initialize mixer for web: {e}")


def init_music():
    """Initialize and start the background music"""
    global _music_enabled, _music_initialized
    _music_enabled = True
    
    # Debug: list available files
    print(f"Current directory: {os.getcwd()}")
    print(f"Files in directory: {os.listdir('.')}")
    print(f"Running on web: {IS_WEB}")
    
    # Try OGG first (for web), then MP3 (for desktop)
    music_files = ['music.ogg', 'music.mp3'] if IS_WEB else ['music.mp3', 'music.ogg']
    
    for music_file in music_files:
        print(f"Trying to load: {music_file}")
        try:
            if os.path.exists(music_file):
                print(f"File exists: {music_file}")
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)  # -1 means loop forever
                _music_initialized = True
                print(f"✓ Music loaded and playing: {music_file}")
                return True
            else:
                print(f"File not found: {music_file}")
        except (pygame.error, FileNotFoundError, IOError) as e:
            print(f"Error loading {music_file}: {e}")
            continue
        except Exception as e:
            print(f"Unexpected error with {music_file}: {e}")
            import traceback
            traceback.print_exc()
            continue
    
    print("⚠ No music file could be loaded")
    return False

def init_game_over_music():
    """Initialize and start the game over music"""
    global _music_enabled, _music_initialized
    _music_enabled = True
    
    print(f"Trying to load game over music...")
    
    # Try OGG first (for web), then MP3 (for desktop)
    music_files = ['game_over.ogg', 'game_over.mp3'] if IS_WEB else ['game_over.mp3', 'game_over.ogg']
    
    for music_file in music_files:
        print(f"Trying to load: {music_file}")
        try:
            if os.path.exists(music_file):
                print(f"File exists: {music_file}")
                pygame.mixer.music.load(music_file)
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1)  # -1 means loop forever
                _music_initialized = True
                print(f"✓ Game over music loaded and playing: {music_file}")
                return True
            else:
                print(f"File not found: {music_file}")
        except (pygame.error, FileNotFoundError, IOError) as e:
            print(f"Error loading {music_file}: {e}")
            continue
        except Exception as e:
            print(f"Unexpected error with {music_file}: {e}")
            import traceback
            traceback.print_exc()
            continue
    
    print("⚠ No game over music file could be loaded")
    return False

def toggle_music():
    """Toggle music on/off"""
    global _music_enabled
    _music_enabled = not _music_enabled
    
    if not _music_initialized:
        print("Music not initialized yet, starting now...")
        init_music()
        return _music_enabled
    
    if _music_enabled:
        try:
            pygame.mixer.music.set_volume(0.5)
            pygame.mixer.music.play(-1)
            print("Music turned ON")
        except pygame.error:
            print("Could not start music")
    else:
        pygame.mixer.music.stop()
        print("Music turned OFF")
    return _music_enabled


def is_music_enabled():
    """Check if music is currently enabled"""
    return _music_enabled


def update_music_loop():
    """Keep music looping - pygame.mixer.music handles this automatically"""
    # Only restart if music is enabled and has been initialized
    if _music_enabled and _music_initialized and not pygame.mixer.music.get_busy():
        try:
            pygame.mixer.music.play(-1)
        except pygame.error:
            # Music not loaded yet, ignore
            pass
