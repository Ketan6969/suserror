import os
import sys
import threading
import time

# Check if we can import our local package or the installed one
try:
    import suserror
    print(f"[SUCCESS] suserror imported from: {suserror.__file__}")
except ImportError:
    print("[FAILURE] suserror not found in current environment.")
    sys.exit(1)

try:
    import pygame
    print(f"[SUCCESS] pygame version: {pygame.version.get_init() if pygame.get_init() else 'not initialized'}")
    pygame.mixer.init()
    print("[SUCCESS] pygame.mixer initialized.")
except Exception as e:
    print(f"[FAILURE] pygame initialization failed: {e}")

# Check sounds directory
pkg_dir = os.path.dirname(suserror.__file__)
sounds_dir = os.path.join(pkg_dir, "sounds")
print(f"Checking sounds directory: {sounds_dir}")

if os.path.exists(sounds_dir):
    sounds = os.listdir(sounds_dir)
    print(f"[SUCCESS] Found {len(sounds)} files in sounds directory: {sounds}")
else:
    print("[FAILURE] sounds directory NOT FOUND inside the package!")

# Test manual playback logic
def test_audio():
    print("\n--- Deep Audio Diagnostics ---")
    try:
        _init_mixer()
        print(f"Mixer Settings: {pygame.mixer.get_init()}")
        
        # Pick one sound to test specifically
        pkg_dir = os.path.dirname(suserror.__file__)
        sounds_dir = os.path.join(pkg_dir, "sounds")
        sounds = [f for f in os.listdir(sounds_dir) if f.endswith(".mp3")]
        
        if not sounds:
            print("[FAILURE] No sounds to test!")
            return
            
        test_file = os.path.join(sounds_dir, sounds[0])
        print(f"Testing with: {test_file}")
        
        # Test Sound object
        sound = pygame.mixer.Sound(test_file)
        duration = sound.get_length()
        volume = sound.get_volume()
        print(f"Sound Object - Duration: {duration:.2f}s, Volume: {volume}")
        
        if duration == 0:
            print("[FAILURE] Sound object reported 0.0 duration! (Decoding issue)")
        
        print("Playing via Sound.play()...")
        channel = sound.play()
        if channel:
            print(f"Channel active: {channel.get_busy()}, Volume: {channel.get_volume()}")
            time.sleep(1) # Listen for 1 second
            channel.stop()
        else:
            print("[FAILURE] No channel returned by sound.play() - Mixer may be overwhelmed or muted.")

        # Test Music streaming (sometimes better for mp3)
        print("\nTesting via pygame.mixer.music...")
        pygame.mixer.music.load(test_file)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play()
        time.sleep(1)
        if pygame.mixer.music.get_busy():
            print("[SUCCESS] Music module is busy (playing).")
            pygame.mixer.music.stop()
        else:
            print("[FAILURE] Music module is NOT busy after play().")

    except Exception as e:
        print(f"[ERROR] Diagnostic failed: {e}")

test_audio()
print("\nDebug finished.")
