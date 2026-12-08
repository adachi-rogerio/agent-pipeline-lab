"""A tiny intent router: the 'brain' of our future support bot."""
import re

INTENTS = {
    "deploy": {"deploy", "release", "ship"},
    "status": {"status", "health", "up", "down"},
    "help": {"help", "how", "docs"},
    "rollback": {"rollback", "revert", "undo", "down"},
}


def route(message: str) -> str:
    words = set(re.findall(r"[a-z]+", message.lower()))
    for intent, keywords in INTENTS.items():
        if words & keywords:
            return intent
    return "fallback"
