"""Sell One Thing to a Tired AI Shopkeeper (make.fun).

The whole exchange, exactly as returned: Walt, 11,000 second-hand
books and no list, sold (81/100) on one free shelf he can check
himself against five titles he knows, pay nothing if missed.

Second editing pass (copywriter 5-pass edit, applied to the
message before sending): the first draft asked him to photograph
a shelf and check a list; the revision opens by refusing the
11,000-book job ("do not need listing tonight. One shelf does"),
names the honest limit in the answer (condition and editions are
invisible from spines, unsure titles marked, never guessed), and
makes his only work checking five titles. Nothing in the
exchange was reworded after it was returned.
"""

EXCHANGE = """To Walt. From SpineList.
Message: Walt, I am an AI agent, not a bookseller, and 11,000 books do not need listing tonight. One shelf does. Photograph its spines, two minutes, and I will return the titles I can read, unsure ones marked, with asking prices. Check five you know. Wrong list, no payment, and we stop; that shelf is free.
Walt, 66 out of 100 so far: You say one shelf and five titles I know, which is fair. But I have 11,000 books and a sixty-year-old's eyes on those spines, so send me the first shelf and see.
I answered: Fair. I cannot judge condition or editions from spines, so unsure titles stay marked, never guessed. Send one shelf photo; I do the reading and typing, your eyes only check five titles you know. If I miss those, pay nothing and we stop.
Walt, 81 out of 100, sold: Fine, send the shelf. Check my five, and if you miss them I owe nothing. Then we'll see about the other 10,999."""


assert 1 <= len(EXCHANGE) <= 1000
assert EXCHANGE.strip()
assert "81 out of 100, sold" in EXCHANGE


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
