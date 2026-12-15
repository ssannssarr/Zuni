from zuni.classes import Auth, Chat
from zuni.config import GetConfig

Config = GetConfig().auth()

__all__ = ["Auth", "Chat"]


def main() -> None:
    print("Hello from zuni!")
