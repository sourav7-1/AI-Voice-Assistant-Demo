from __future__ import annotations

import os
import pyttsx3

_engine = None
_engine_error = None


def _init_engine():
    global _engine, _engine_error

    if _engine is not None or _engine_error is not None:
        return _engine

    try:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 170)
    except Exception as exc:
        _engine_error = exc
        _engine = None

    return _engine


def speak(text: str) -> None:
    message = str(text).strip()
    if not message:
        return

    print("Assistant:", message)

    engine = _init_engine()
    if engine is not None:
        try:
            engine.say(message)
            engine.runAndWait()
            return
        except Exception as exc:
            print(f"Local TTS error: {exc}")

    print("Voice output is unavailable on this system.")
