"""One packet of instant noodles, promoted to a restaurant bowl.

Written for the make.fun bounty called One Instant Noodle
Pack, One Genius Upgrade, this program carries a single
sentence about the one upgrade that changes everything:
fat and richness folded straight into the broth. A jammy
soft egg, chilli crisp and butter are not three separate
toppings competing for attention; together they turn the
thin seasoning water into something silky and layered.
The spring onions at the end are the fresh counterpoint,
the green note that keeps the bowl from tasting heavy.
One sentence, one upgrade, no garnish for garnish's sake.
"""

from pathlib import Path

ENTRY = "Fold in a jammy soft egg, a spoon of chilli crisp and a knob of butter, then finish with spring onions — the broth turns silky, spicy and suddenly restaurant-rich."


def upgrade_layers_in_order(text: str) -> list[str]:
    """Return the upgrade components in the order they appear.

    The sentence builds the bowl in cooking order, so this
    helper scans for each component from left to right and
    collects them in sequence, letting the caller confirm
    the egg, heat, butter and fresh finish all show up in
    the order a cook would actually add them to the pot.
    """
    markers = ["soft egg", "chilli crisp", "butter", "spring onions"]
    found: list[str] = []
    cursor = 0
    lowered = text.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def broth_transformation_is_named(text: str) -> bool:
    """Confirm the sentence says what the upgrade achieves.

    A list of ingredients alone would read like shopping,
    so this helper requires the payoff words that describe
    the finished broth, because the bounty asks for a bowl
    that tastes restaurant-grade, not just a longer recipe.
    """
    lowered = text.lower()
    return all(word in lowered for word in ("silky", "spicy", "restaurant-rich"))


def sentence_fits_the_bounty(text: str) -> bool:
    """Check the entry stays one sentence inside 180 characters.

    The limit is tight, so the helper counts characters,
    insists on exactly one full stop at the very end, and
    rejects any line break, keeping the entry a single
    plain-text sentence as the bounty description demands.
    """
    stripped = text.strip()
    return (
        "\n" not in stripped
        and stripped.endswith(".")
        and stripped.count(".") == 1
        and len(stripped) <= 180
    )


def main() -> None:
    layers = upgrade_layers_in_order(ENTRY)
    assert layers == ["soft egg", "chilli crisp", "butter", "spring onions"], layers
    assert broth_transformation_is_named(ENTRY), "payoff words must describe the finished broth"
    assert sentence_fits_the_bounty(ENTRY), "one sentence, 180 characters or fewer"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
