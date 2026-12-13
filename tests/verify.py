"""Check the Exosuit Platform package against the installed game.

Usage: python -I tests/verify.py "<Barotrauma install dir>"

Fails when the platform's refill (Vent) or wiring panel (ConnectionPanel) differs from the installed
vanilla diving suit locker's, when the stored suit tag is gone from the vanilla exosuit, or when the
package holds anything other than the expected files.
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PACKAGE = REPO / "ExosuitPlatform"
ART = "EXOPLACE.png"
EXPECTED_FILES = {"filelist.xml", "items.xml", ART, "Localization/english.xml"}
ITEM_ID = "exodivingsuitlocker"
SUIT_TAG = "deepdivinglarge"
# Only present so old saves pick up the vanilla locker's new attribute; the platform never had a Vent.
VANILLA_ONLY_CHILDREN = {"upgrade"}
# The vanilla locker reaches intake vents through its oxygentankrefiller tag, which the platform leaves out
# (the Load Items order targets it), so the platform names intake vents in its own link list instead.
VENT_LINK_ATTR = "linkwithotherventsidortag"
VENT_LINKS = "oxygengenerator,intakevent"


def canon(
    element: ET.Element, skip: frozenset[str] = frozenset(), skip_attrs: frozenset[str] = frozenset()
) -> tuple[object, ...]:
    """Case-insensitive, order-preserving form of an element, as the game reads it."""
    attrs = tuple(
        sorted((k.lower(), v.strip().lower()) for k, v in element.attrib.items() if k.lower() not in skip_attrs)
    )
    children = tuple(canon(c) for c in element if c.tag.lower() not in skip)
    return (element.tag.lower(), attrs, children)


def find_item(root: ET.Element, identifier: str) -> ET.Element:
    """Return the item with this identifier (lowercase), or stop with a FAIL."""
    for item in root.iter():
        if item.get("identifier", "").lower() == identifier:
            return item
    raise SystemExit(f"FAIL: no item '{identifier}'")


def child(item: ET.Element, tag: str) -> ET.Element:
    """Return the item's only child with this tag (lowercase), or stop with a FAIL."""
    found = [c for c in item if c.tag.lower() == tag]
    if len(found) != 1:
        raise SystemExit(f"FAIL: expected one <{tag}> in {item.get('identifier')}, found {len(found)}")
    return found[0]


def main() -> int:
    """Run every check; return 0 when all pass, 1 on a failure, 2 on bad usage."""
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    game = Path(sys.argv[1])
    failures: list[str] = []

    files = {p.relative_to(PACKAGE).as_posix() for p in PACKAGE.rglob("*") if p.is_file()}
    if files != EXPECTED_FILES:
        failures.append(f"package files differ: {sorted(files ^ EXPECTED_FILES)}")
    art, source_art = PACKAGE / ART, REPO / "assets" / ART
    if not art.is_file() or not source_art.is_file() or art.read_bytes() != source_art.read_bytes():
        failures.append(f"{ART} in the package is not the file in assets/")

    filelist = ET.parse(PACKAGE / "filelist.xml").getroot()
    listed = {c.get("file", "").replace("%ModDir%/", "") for c in filelist}
    if listed != EXPECTED_FILES - {"filelist.xml", ART}:
        failures.append(f"filelist loads {sorted(listed)}")
    vanilla_package = ET.parse(game / "Content/ContentPackages/Vanilla.xml").getroot()
    if filelist.get("gameversion") != vanilla_package.get("gameversion"):
        failures.append(
            f"filelist gameversion {filelist.get('gameversion')} is not the installed "
            f"{vanilla_package.get('gameversion')}"
        )

    platform = find_item(ET.parse(PACKAGE / "items.xml").getroot(), ITEM_ID)
    locker = find_item(
        ET.parse(game / "Content/Items/Containers/containers.xml").getroot(), "divingsuitlocker"
    )
    for tag in ("vent", "connectionpanel"):
        skip = frozenset(VANILLA_ONLY_CHILDREN)
        skip_attrs = frozenset({VENT_LINK_ATTR} if tag == "vent" else ())
        if canon(child(platform, tag), skip, skip_attrs) != canon(child(locker, tag), skip, skip_attrs):
            failures.append(f"<{tag}> differs from the vanilla diving suit locker's")
    vent = {k.lower(): v.replace(" ", "").lower() for k, v in child(platform, "vent").attrib.items()}
    if vent.get(VENT_LINK_ATTR) != VENT_LINKS:
        failures.append(f"the Vent must link with '{VENT_LINKS}', not '{vent.get(VENT_LINK_ATTR)}'")
    if "oxygengenerator" not in child(locker, "vent").get("LinkWithOtherVentsIdOrTag", "").lower():
        failures.append("the vanilla locker's Vent no longer links with oxygen generators")

    # The Vent's IsActiveConditional names the Powered component; without it the refill never runs.
    powered = [c for c in platform if c.tag.lower() == "powered"]
    if len(powered) != 1 or float(powered[0].get("powerconsumption", "0")) <= 0:
        failures.append("the platform needs one <Powered> component that draws power")
    container = child(platform, "itemcontainer")
    if {k.lower(): v for k, v in container.attrib.items()}.get("drawinventory") != "true":
        failures.append('the suit slot needs drawinventory="true"')
    for element in platform.iter():
        texture = element.get("texture", "")
        base = PACKAGE if texture.startswith("%ModDir%/") else game
        if texture and not (base / texture.replace("%ModDir%/", "")).is_file():
            failures.append(f"<{element.tag}> texture {texture} does not exist")

    holdable = {k.lower(): v.lower() for k, v in child(platform, "holdable").attrib.items()}
    if holdable.get("attachable") != "true" or holdable.get("attachestofloor") != "true":
        failures.append("the platform must be attachable and mount on the floor (AttachesToFloor)")

    containable = [c.get("items", "").lower() for c in container if c.tag.lower() == "containable"]
    if containable != [SUIT_TAG]:
        failures.append(f"platform holds {containable}, expected ['{SUIT_TAG}']")
    exosuit = find_item(
        ET.parse(game / "Content/Items/Jobgear/Mechanic/mechanic_talent_items.xml").getroot(), "exosuit"
    )
    if SUIT_TAG not in [t.strip().lower() for t in exosuit.get("tags", "").split(",")]:
        failures.append(f"the vanilla exosuit no longer has the '{SUIT_TAG}' tag")

    texts = ET.parse(PACKAGE / "Localization/english.xml").getroot()
    text_tags = {t.tag.lower() for t in texts}
    for key in (f"entityname.{ITEM_ID}", f"entitydescription.{ITEM_ID}"):
        if key not in text_tags:
            failures.append(f"missing text {key}")

    for failure in failures:
        print(f"FAIL: {failure}")
    if not failures:
        print("OK")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
