import pygame

# Track music state
_music_enabled = True


def init_music():
    """Initialize and start the background music"""
    global _music_enabled
    _music_enabled = True
    try:
        pygame.mixer.music.load('music.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)  # -1 means loop forever
        print("Music loaded and playing: music.mp3")
        return True
    except (pygame.error, FileNotFoundError, IOError) as e:
        print(f"Could not load music.mp3: {e}")
        return False
    except Exception as e:
        print(f"Error initializing music: {e}")
        import traceback
        traceback.print_exc()
        return False

def init_game_over_music():
    """Initialize and start the background music"""
    global _music_enabled
    _music_enabled = True
    try:
        pygame.mixer.music.load('game_over.mp3')
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)  # -1 means loop forever
        print("Music loaded and playing: game_over.mp3")
        return True
    except (pygame.error, FileNotFoundError, IOError) as e:
        print(f"Could not load game_over.mp3: {e}")
        return False
    except Exception as e:
        print(f"Error initializing music: {e}")
        import traceback
        traceback.print_exc()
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
