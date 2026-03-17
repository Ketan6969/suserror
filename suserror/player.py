import os
import random
import threading
import pygame
import sys

# Initialize pygame mixer with standard settings for better compatibility
def _init_mixer():
    try:
        if not pygame.mixer.get_init():
            # Standard CD quality, stereo, small buffer to reduce lag
            pygame.mixer.init(44100, -16, 2, 512)
    except Exception:
        pass

def _play_sound_sync(sound_path):
    """Internal helper to play sound synchronously in a thread."""
    try:
        _init_mixer()
        
        if not pygame.mixer.get_init():
            return

        sound = pygame.mixer.Sound(sound_path)
        sound.play()
        
        # Wait for the sound to finish playing
        while pygame.mixer.get_busy():
            pygame.time.delay(100)
    except Exception as e:
        # Log to stderr if audio fails, so we can see it during debug
        print(f"[suserror] Audio playback failed: {e}", file=sys.stderr)

# Sound categories based on user-provided files
SOUND_MODES = {
    "subtle": [
        "anime-ahh.mp3",
        "gopgopgop.mp3"
    ],
    "chaotic": [
        "among-us-role-reveal-sound.mp3",
        "fahhhhhhhhhhhhhh.mp3",
        "jhinka-chika-jhinka-chika.mp3",
        "kya-cheda-bhosdi.mp3"
    ]
}

def play_error(mode="all", block_on_exit=True):
    """
    Plays a random sound from the bundled sounds directory.
    
    Args:
        mode (str): One of 'subtle', 'chaotic', or 'all' (default).
        block_on_exit (bool): If True, use a non-daemon thread so the program 
                             waits for the sound to finish before exiting.
    """
    try:
        # Get the path to the sounds directory relative to this file
        current_dir = os.path.dirname(os.path.abspath(__file__))
        sounds_dir = os.path.join(current_dir, "sounds")
        
        if not os.path.exists(sounds_dir):
            return

        # List all mp3 files in the sounds directory
        all_sounds = [f for f in os.listdir(sounds_dir) if f.endswith(".mp3")]
        
        if not all_sounds:
            return

        # Filter sounds based on mode
        if mode in SOUND_MODES:
            # Use only sounds that exist in the directory AND are in the mode list
            available_in_mode = [s for s in SOUND_MODES[mode] if s in all_sounds]
            if available_in_mode:
                sounds_to_choose = available_in_mode
            else:
                # Fallback to all sounds if mode exists but none of its sounds are found
                sounds_to_choose = all_sounds
        else:
            sounds_to_choose = all_sounds

        # Randomly select a sound
        selected_sound = random.choice(sounds_to_choose)
        sound_path = os.path.join(sounds_dir, selected_sound)

        # Play sound in a new thread. 
        # Using daemon=not block_on_exit ensures that if the main program crashes/exits,
        # the sound doesn't get cut off immediately (if block_on_exit is True).
        threading.Thread(target=_play_sound_sync, args=(sound_path,), daemon=not block_on_exit).start()
    except Exception:
        # Gracefully handle all errors to avoid crashing the main application
        pass
