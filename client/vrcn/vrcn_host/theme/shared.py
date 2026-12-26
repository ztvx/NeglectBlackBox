"""vrcn_host.theme.shared - what a `.vrcntheme` file may contain (host 2.1.2). Theme files are passed around between people.

A picture path that names another computer (`//host/x`, `\\\\host\\x`) makes Windows contact that computer as soon as the theme is shown. So a theme file may
name one picture, the wallpaper, and only on this PC; its custom QSS may not load anything (`{icon_check}`, the program's own tick, is fine). Not "find the
bad links": Qt reads `url(` arguments in ways a check here would have to copy exactly (escapes, brackets in quotes, `{token}` placeholders).

  is_local(path)           a path on this PC: `C:/x.png`, `C:\\x.png`, `/x.png`, `:/x.png`, `x.png`
  value_problem(key, v)    one override ("" = fine)
  qss_problem(text)        custom QSS with its placeholders already filled in ("" = fine)

Only files go through this (import, themes folder). What the user picks or types on the Appearance page is the user's own choice."""

from __future__ import annotations

import re

_LOCAL = re.compile(r'(?:[A-Za-z]:[\\/]+|:/|/)?(?![\\/])[^\x00-\x1f*?"<>|:]*')
_URL = re.compile(r"url\s*\(", re.I)
_VALUE_BAD = re.compile(r"[{};\\\x00-\x1f]|url\s*\(|//|/\*|@", re.I)


def is_local(path: str) -> bool:
    return _LOCAL.fullmatch(path.strip()) is not None


def value_problem(key: str, value: str) -> str:
    if key == "bg_image":
        return "" if is_local(value) else "the wallpaper is not a file on this PC"
    return f"the value of {key!r} is not allowed" if _VALUE_BAD.search(value) else ""


def qss_problem(text: str) -> str:
    if "\\" in text:  # an escape can spell every word below
        return "the custom QSS contains a backslash"
    if _URL.search(text) or "@import" in text.lower():
        return "the custom QSS loads a file (url / @import); only the wallpaper may be a picture"
    if "qproperty-" in text.lower():  # sets texts, and can switch HTML in labels on again
        return "the custom QSS changes texts or settings of the program (qproperty-)"
    return ""


__all__ = ["is_local", "qss_problem", "value_problem"]
