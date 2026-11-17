"""Helpers for writing part packs. Each part becomes a custom part in A Better Life, with a lesson."""


def part(pid, name, prefix, summary, how, pins, *, layout="row", pitch=1, gap=3, value="", maker="", pn="",
         uses=(), mistakes=(), choosing="", polarity=None):
    """pins: list of (name, note). layout: row, chip (pin 1 bottom left, counting round) or twoRows."""
    return {
        "id": pid, "name": name, "prefix": prefix, "value": value, "summary": summary, "notes": how,
        "layout": layout, "pitch": pitch, "rowGap": gap,
        "pins": [{"name": n, "note": note} for n, note in pins],
        "maker": maker, "partNumber": pn, "supplierCode": "", "datasheet": "", "buyLink": "",
        "uses": list(uses), "mistakes": list(mistakes), "choosing": choosing,
        **({"polarity": polarity} if polarity else {}),
    }


CHIP = "A notch or dot marks pin 1. Fit it the way the drawing shows, ideally in a socket."
MODULE = "Pin order varies between makers of the same module. Match the labels printed on yours before ordering a board."


def numbered(names):
    """For chips with repeated pin names like GND: GND, GND2, GND3…"""
    seen, out = {}, []
    for n in names:
        seen[n] = seen.get(n, 0) + 1
        out.append(n if seen[n] == 1 else f"{n}{seen[n]}")
    return out
