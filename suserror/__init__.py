import sys
from .player import play_error

__all__ = ["play_error", "auto"]

_original_excepthook = None
_current_mode = "all"

def _sus_excepthook(type, value, traceback):
    """Custom excepthook that plays a sound and then calls the original hook."""
    # Ensure the sound plays fully even if the program is exiting
    play_error(mode=_current_mode, block_on_exit=True)
    if _original_excepthook:
        _original_excepthook(type, value, traceback)
    else:
        sys.__excepthook__(type, value, traceback)

def auto(mode="all"):
    """
    Attaches suserror to sys.excepthook for automatic sound playback on uncaught exceptions.
    
    Args:
        mode (str): 'subtle', 'chaotic', or 'all' (default).
    """
    global _original_excepthook, _current_mode
    _current_mode = mode
    if sys.excepthook is not _sus_excepthook:
        _original_excepthook = sys.excepthook
        sys.excepthook = _sus_excepthook

def stop():
    """Restores the original excepthook."""
    global _original_excepthook
    if _original_excepthook:
        sys.excepthook = _original_excepthook
        _original_excepthook = None
