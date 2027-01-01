#!/usr/bin/env python3
"""Audit Elementor page data for extra containers and CSS misuse.

Exit codes: 0 = no errors, 1 = errors found, 2 = input not understood.
"""
import argparse
import json
import re
import sys

LAYOUT = {"container", "section", "column", "e-flexbox", "e-div-block"}
# Settings that give a container a visible or behavioural reason to exist.
REASON = re.compile(
    r"^(background_|border_|box_shadow|position$|sticky$|link$|overflow$|min_height|shape_divider)"
)


def load(path):
    with open(path, encoding="utf-8-sig") as f:
        data = json.load(f)
    # Accept a raw list, a template export, or a JSON string stored in meta.
    if isinstance(data, str):
        data = json.loads(data)
    return data


def elements_of(data):
    page_settings = {}
    if isinstance(data, dict):
        page_settings = data.get("page_settings") or {}
        data = data.get("content", data.get("elements", data.get("_elementor_data")))
        if isinstance(data, str):
            data = json.loads(data)
    if not isinstance(data, list) or not data:
        raise ValueError("no element list found")
    if not all(isinstance(e, dict) and "elType" in e for e in data):
        raise ValueError("elements have no 'elType'; this is not Elementor page data")
    return data, page_settings


class Audit:
    def __init__(self):
        self.errors, self.warns = [], []
        self.containers = self.widgets = self.max_depth = 0

    def check_css(self, css, here):
        if len(css) > 5000:
            self.errors.append(f"{here}: custom CSS is {len(css)} characters (limit 5000)")
        body = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        body = re.sub(r"@keyframes[^{]*\{(?:[^{}]*\{[^{}]*\})*\s*\}", "", body)
        outside = [
            part.strip()
            for group in re.findall(r"([^{};]+)\{", body)
            if not group.strip().startswith("@")
            for part in group.split(",")
            if not part.strip().startswith("selector")
        ]
        if outside:
            self.errors.append(f"{here}: {len(outside)} CSS selectors do not start with 'selector', e.g. '{outside[0][:60]}'")
        important = body.count("!important")
        if important:
            self.warns.append(f"{here}: !important used {important} times")

    def walk(self, el, depth, path):
        kind = el.get("elType", "")
        name = el.get("widgetType", kind)
        s = el.get("settings") or {}
        if not isinstance(s, dict):
            s = {}
        kids = el.get("elements") or []
        here = f"{path}>{name}#{el.get('id', '?')}"

        if kind in LAYOUT:
            self.containers += 1
            depth += 1
            self.max_depth = max(self.max_depth, depth)
            editor = el.get("editor_settings") or {}
            title = str(s.get("_title") or editor.get("title") or "").strip()
            if not title:
                self.errors.append(f"{here}: container has no name (_title)")
            elif not title.isascii() or re.fullmatch(r"(?i)(container|box|div|section)[ _-]*\d*", title):
                self.errors.append(f"{here}: name '{title}' must be a descriptive English name")
            types = sorted(k.get("widgetType", k.get("elType", "")) for k in kids)
            if types in (["heading", "image", "text-editor"], ["heading", "icon", "text-editor"]):
                box = "image-box" if "image" in types else "icon-box"
                self.warns.append(f"{here}: looks like a card; use one {box} widget if it can match the design")
            boxed = any(
                REASON.match(k) and v not in ("", None, [], {})
                for k, v in s.items()
            )
            if not kids and not boxed:
                self.errors.append(f"{here}: empty container")
            elif len(kids) == 1 and not boxed:
                msg = f"{here}: wraps a single child with no box style; move its spacing/width to the child"
                (self.warns if depth == 1 else self.errors).append(msg)
            if depth == 4:
                self.warns.append(f"{here}: depth 4, needs a written reason")
            elif depth > 4:
                self.errors.append(f"{here}: depth {depth}, maximum is 4")
        else:
            self.widgets += 1
            if name == "spacer":
                self.warns.append(f"{here}: spacer widget; use gap or margin")
            if name == "html" and "<style" in str(s.get("html", "")).lower():
                self.errors.append(f"{here}: <style> inside an HTML widget")

        if name == "shortcode":
            self.warns.append(f"{here}: shortcode is custom code; confirm the user approved it")

        css = str(s.get("custom_css", "")).strip()
        if css:
            self.check_css(css, here)
            if "no-control:" in css or "user-request:" in css:
                self.warns.append(f"{here}: custom CSS with a stated reason, verify it")
            else:
                self.errors.append(f"{here}: custom CSS without a '/* no-control: ... */' reason")
        for key in ("_css_classes", "css_classes", "_element_id"):
            if str(s.get(key, "")).strip():
                self.warns.append(f"{here}: {key}='{s[key]}', keep only if not used for styling")

        for child in kids:
            self.walk(child, depth, here)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("page")
    p.add_argument("--page-settings")
    args = p.parse_args()
    try:
        elements, page_settings = elements_of(load(args.page))
        if args.page_settings:
            page_settings = load(args.page_settings)
        if not isinstance(page_settings, dict):
            page_settings = {}
    except (OSError, ValueError) as exc:
        print(f"CANNOT AUDIT: {exc}")
        return 2

    a = Audit()
    for el in elements:
        a.walk(el, 0, "")
    page_css = str(page_settings.get("custom_css", "")).strip()
    if page_css:
        if len(page_css) > 10000:
            a.errors.append(f"page settings: custom CSS is {len(page_css)} characters (limit 10000)")
        if "no-control:" not in page_css and "user-request:" not in page_css:
            a.errors.append("page settings: custom CSS without a 'no-control:' or 'user-request:' comment")
        else:
            a.warns.append("page settings: custom CSS present, verify no control could do it")
        if page_css.count("!important"):
            a.warns.append(f"page settings: !important used {page_css.count('!important')} times")

    for line in a.errors:
        print("ERROR", line)
    for line in a.warns:
        print("WARN ", line)
    print(
        f"containers={a.containers} widgets={a.widgets} max_depth={a.max_depth} "
        f"errors={len(a.errors)} warnings={len(a.warns)}"
    )
    return 1 if a.errors else 0


if __name__ == "__main__":
    sys.exit(main())
