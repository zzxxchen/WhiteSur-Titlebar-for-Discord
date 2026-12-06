#!/usr/bin/env python3
"""Generate whitesur-titlebar-left.theme.css from whitesur-titlebar.theme.css.

The two theme files are intentionally independent: the left theme embeds the
same artwork and button rules, then adds the left-side layout on top. Run this
script whenever the right-side theme changes.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "whitesur-titlebar.theme.css"
DST = ROOT / "whitesur-titlebar-left.theme.css"

css = SRC.read_text()

old_name = "@name WhiteSur Titlebar for Discord"
new_name = "@name WhiteSur Titlebar for Discord (Left)"
if old_name not in css:
    raise SystemExit(f"cannot find metadata: {old_name}")
css = css.replace(old_name, new_name, 1)

old_description = (
    "@description WhiteSur / macOS traffic-light window buttons for Discord's "
    "custom titlebar. Only the window controls are restyled; every other Discord "
    "surface is left untouched."
)
new_description = (
    "@description WhiteSur / macOS traffic-light window buttons for Discord's "
    "custom titlebar, placed on the left in close / minimize / maximize order. "
    "Only the window controls are restyled; every other Discord surface is left "
    "untouched."
)
if old_description not in css:
    raise SystemExit("cannot find the theme description")
css = css.replace(old_description, new_description, 1)

notice = "\n/* Generated from whitesur-titlebar.theme.css by scripts/build-left.py. */\n"
end_of_comment = css.index(" */\n") + len(" */\n")
css = css[:end_of_comment] + notice + css[end_of_comment:]

left_layout = """
/* ===== Left-side layout ===== */

:root {
\t/* Horizontal distance from the left window edge */
\t--titlebar-buttons-inset: 16px;
\t--titlebar-buttons-left: var(--titlebar-buttons-inset);

\t/* Vertically center the traffic lights inside Discord's titlebar */
\t--titlebar-bar-height: 32px;
\t--titlebar-buttons-top: calc((var(--titlebar-bar-height) - var(--titlebar-button-size, 16px)) / 2);

\t/* Move the back/forward arrows clear of the traffic lights */
\t--titlebar-nav-offset: 88px;
\t--titlebar-nav-top: 6px;

\t/* Inset the help/inbox icons from the right window edge */
\t--titlebar-trailing-inset: 12px;
}

[class*="winButtons_"] {
\tposition: fixed !important;
\ttop: var(--titlebar-buttons-top, 8px) !important;
\tleft: var(--titlebar-buttons-left, var(--titlebar-buttons-inset, 16px)) !important;
\tright: auto !important;
\tbottom: auto !important;
\tz-index: 102 !important;
\tmargin: 0 !important;
}

/* Keep the navigation arrows to the right of the traffic lights. */
[class*="backForwardButtons_"] {
\ttransform: translate(var(--titlebar-nav-offset, 88px), var(--titlebar-nav-top, 6px)) !important;
}

/* Keep the help/inbox icons away from the right edge. */
[class*="trailing_"]:has([class*="winButtons_"]) {
\tmargin-inline-end: var(--titlebar-trailing-inset, 12px) !important;
}

/* WhiteSur / macOS left-side order: close, minimize, maximize */
[class*="winButtonClose_"] {
\torder: 1 !important;
}

[class*="winButtonMinMax_"]:first-child {
\torder: 2 !important;
}

[class*="winButtonMinMax_"]:not(:first-child) {
\torder: 3 !important;
}
"""

DST.write_text(css.rstrip() + "\n" + left_layout)
print(f"wrote {DST.relative_to(ROOT)}")
