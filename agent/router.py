"""A tiny intent router: the 'brain' of our future support bot."""
import re

INTENTS = {
    "rollback": {"rollback", "revert", "undo"},
    "deploy": {"deploy", "release", "ship"},
    "status": {"status", "health", "up", "down"},
    "help": {"help", "how", "docs"},
}


def route(message: str) -> str:
    text = re.sub(r"\broll\s+back\b", "rollback", message.lower())
    words = set(re.findall(r"[a-z]+", message.lower()))
    for intent, keywords in INTENTS.items():
        if words & keywords:
            return intent
    return "fallback"
