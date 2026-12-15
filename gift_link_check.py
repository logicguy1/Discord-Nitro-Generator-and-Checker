"""Check the format of one Discord gift link locally."""

import re
from typing import Optional
from urllib.parse import urlsplit


def gift_link_error(pasted_link: str) -> Optional[str]:
    """Return an error message if the link has an invalid format."""
    link = pasted_link.strip()
    if not link:
        return "Paste a Discord gift link."
    if any(character.isspace() or not character.isprintable() for character in link):
        return "The link contains spaces or non-printing characters."

    try:
        url = urlsplit(link)
    except ValueError:
        return "The link could not be parsed as a URL."

    if url.scheme != "https":
        return "The gift link must start with https://."
    if (url.hostname or "").startswith("discord.gift."):
        return "This is a lookalike domain."
    if url.netloc.lower() != "discord.gift":
        return "The link must use the exact discord.gift domain."
    if url.path in ("", "/"):
        return "Gift code is missing."
    if re.fullmatch(r"/[A-Za-z0-9]+", url.path) is None:
        return "The link must contain one gift code using letters and numbers only."
    if "?" in link or "#" in link:
        return "The gift link must end after the code."
    return None


def main() -> int:
    try:
        link = input("Paste a Discord gift link: ")
    except EOFError:
        print("\nNo link entered.")
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130

    error = gift_link_error(link)
    if error is not None:
        print(error)
        return 1

    print("Gift-link format looks correct.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
