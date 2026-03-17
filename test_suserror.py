import sys
import os
import time

# Add the current directory to sys.path so we can import suserror without installing it
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), ".")))

import suserror

def test_manual_play():
    print("Testing manual play_error()...")
    print("Playing 'subtle' sound...")
    suserror.play_error(mode="subtle")
    time.sleep(1.5)
    print("Playing 'chaotic' sound...")
    suserror.play_error(mode="chaotic")
    time.sleep(2.5)

def test_auto_hook():
    print("\nTesting auto(mode='chaotic')...")
    suserror.auto(mode="chaotic")
    
    print("Simulating an uncaught exception...")
    try:
        raise ValueError("CHAOS!")
    except ValueError:
        sys.excepthook(*sys.exc_info())
    
    time.sleep(2)

if __name__ == "__main__":
    # Create sounds dir if not exists (already done in execution)
    os.makedirs("suserror/sounds", exist_ok=True)
    
    test_manual_play()
    test_auto_hook()
    print("\nVerification script finished.")
