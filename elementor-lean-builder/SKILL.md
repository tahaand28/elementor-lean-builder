---
name: elementor-lean-builder
description: MANUAL USE ONLY. Activate only when the user types /elementor-lean-builder or names "elementor-lean-builder". Never activate it on your own, even for Elementor, Figma or WordPress page tasks.
---

# Elementor lean builder

If the user did not type /elementor-lean-builder or name this skill in this conversation, stop reading and do the task without it.

Goal, in this order:
1. The result looks like the design the user gave. This is mandatory.
2. Everything the controls can do is done in the controls.
3. The fewest possible containers and the least custom CSS that still reaches goal 1.

Zero CSS is NOT a goal. Leaving a visible difference because a control is missing is a failure.

Reply to the user in the user's language.

## Working with other skills

This skill decides HOW a design is built in Elementor. It does not decide WHAT the design looks like.
- Design, brand, content, SEO, animation and other skills the user calls, and the user's own ideas, keep their full authority over look, layout, effects and copy. Never simplify or drop their ideas to satisfy this skill.
- Translate their output into Elementor: widget controls first, custom CSS for the rest. Their HTML or CSS is a visual reference, not something to paste into HTML widgets.
- These rules apply only to Elementor page building in this task. Do not apply them to other work such as code, themes or documents.
- If another skill truly conflicts with a hard rule here, tell the user both options and ask.

## Creativity

The lean rules limit wasted structure, never visual ambition. When the user gives an idea without an exact design, or asks for something creative, propose distinctive effects in the plan (hover states, motion, layered backgrounds, decorations, shapes) and build the approved ones with controls plus custom CSS. With an exact design, match it and do not add effects unasked.

## Hard rules

1. Every container must have a reason that no other element can cover (see "Container test").
2. Style with the element's own controls first, then add custom CSS where needed (see "When CSS is required"). Never write `<style>` tags or HTML widgets to imitate native widgets.
3. Do not add CSS classes or IDs for styling that a control can do. Add one only as a target for page-level custom CSS, for an anchor link, a script hook the user asked for, or an existing class of this site.
4. Never guess a setting key. Read the widget or container schema through the connected MCP first. A wrong key is silently ignored, which tempts you to "fix" it with CSS. Fix the key instead.
5. Work on a draft or a duplicate. Do not publish or overwrite a live page unless the user asks.
6. A task is not done until the audit passes and the render has been checked.
7. Name every container in English (see "Container names").
8. No outside styling anywhere (element custom CSS and this page's custom CSS are allowed): not Customizer Additional CSS, not Site Settings custom CSS, not theme files, not snippet plugins.

## Ask, do not guess

Ask short questions (in one message, in the user's language) whenever an answer would change the build: missing mobile design, unclear hover or interaction, which pages a template applies to, missing content or images. Do not ask what you can read from the site.

## Step 1: Inspect before building

- Read `references/mcp.md` for how to read schemas and save.
- Pro active: use free and Pro widgets. Free only: use free widgets, and say if the design needs Pro.
- Use only Elementor and Elementor Pro widgets and controls, even if other addons are installed.
- Atomic (V4): use it only if it is already enabled on the site. If disabled, use classic containers. NEVER enable it, or any other experiment or feature setting.
- Detect the site language and direction. Persian or Arabic sites are RTL; follow the site, not the chat language.
- Global colors and fonts already exist: bind them with `__globals__`. Do not create or change globals without asking.

- Elementor version, Pro active or not, Flexbox Container and Grid enabled.
- Editor type: classic (v3: `container`, `heading`) or atomic (v4: `e-flexbox`, `e-div-block`, `e-heading`). Follow the type the page already uses. Do not mix them.
  - Atomic: style through each element's local style props, or the site's variables and existing global classes. Do not use the v3 keys in the reference file.
- Global colors, global fonts, breakpoints, container width and default widget spacing from the site kit.
- If the MCP cannot read schemas or page data, say so and ask; do not fall back to CSS.

## Step 2: Read the design

- The design is usually an image or a described idea. For an image, list the sections, components, states and estimated spacing before planning. Use a Figma MCP only if one is connected.

- From Figma read frames, auto layout (direction, gap, padding, alignment, fill/hug), text styles, color styles and the tablet/mobile frames if they exist.
- Figma layers are NOT containers. Groups, wrapper frames, icon frames and text groups usually disappear.
- Map Figma color and text styles to Elementor globals.

## Step 3: Write the plan before any write

Print a tree per section, with the reason next to every container:

```
C1 section (boxed, column, gap 48)  - background + page width
  heading
  text-editor
  C2 grid 3/2/1 (gap 24)            - cards need a grid
    icon-box
    icon-box
    icon-box
```

Then run the container test on every line and delete what fails. Also list the custom CSS you expect to need and why. Approving the plan approves that CSS.

Under the tree, always print a CSS table. Go through the design detail by detail (hover, shadows, decorations, icons, overlaps, gradients, inner parts of widgets, form fields, lists) and for each detail that is not plain text, color or spacing, write: detail | control key, or CSS | where the CSS goes. A control key counts only if you saw it in the widget schema. If you did not see one, the answer is CSS.

STOP here. Show the plan and wait for the user's approval before writing anything to the site.

### Container test

Keep a container only if it does at least one of:
- holds 2+ children that need a different direction, gap or alignment from the parent
- draws a box (background, border, shadow, radius) around 2+ children
- is a grid, a clickable card, a positioned/sticky block, or a carousel/tab/accordion item

Otherwise delete it and move its settings:
| Wrapper used for | Use instead |
|---|---|
| space around one widget | widget `_margin` / `_padding`, or parent `flex_gap` |
| background/border/radius on one widget | widget Advanced: `_background_*`, `_border_*` |
| width of one widget | `_element_width` + `_element_custom_width` |
| aligning one widget | widget `align`, or `_flex_align_self` |
| centering page content | `content_width: boxed` on the section itself (no inner wrapper) |
| image + title + text | `image-box` |
| icon + title + text | `icon-box` |
| list of icon + text | `icon-list` |

Use a composite widget only if its controls can reproduce the design; otherwise use separate widgets.

Depth budget: section (1) > row or grid (2) > card (3). A 4th level needs a written reason. A 5th is not allowed.

## Container names

Set `settings._title` (atomic elements: `editor_settings.title`) on every container, in the same write that creates it.
- Format: `Section - Part - Role`, in Title Case English.
- Examples: `Hero - Section`, `Hero - Buttons Row`, `Services - Cards Grid`, `Services - Card`.
- Never leave the default "Container" and never use names like `Box 1`.

## Buttons and cards

- Button: use the `button` widget and set typography, text color, background, hover colors, border, radius, padding, width, icon and shadow in its own controls. Add CSS only for what these controls cannot do.
- Card with image, title and text: ONE `image-box` widget. With an icon: ONE `icon-box`. Put the card's background, border, radius, shadow and padding in the widget's Advanced tab. The grid is the only container.
- Build a card from separate widgets inside one container only when the box widget cannot reproduce it (for example it needs its own button or a badge). Say why in the plan. Never nest containers inside that card without a written reason.

## Step 4: Build

- Read `references/native-controls.md` before writing settings.
- Build one section, save, read it back, confirm the keys were stored, then continue.
- Space siblings with the parent's gap, not spacer widgets or repeated margins.
- Text widgets: set `typography_typography` to `custom` or bind a global, otherwise size and weight are ignored.

### Responsive (set in the same write, not later)

- Use `_tablet` and `_mobile` variants for direction, gap, padding, font size, line height, widths and grid columns, only where the value changes.
- Check at desktop, 768px and 390px. No horizontal scroll.
- Without mobile frames in Figma, state the assumptions you made.

### RTL (Persian/Arabic sites)

A `row` already flows right to left and `flex-start` is the right side. Do not use `row-reverse` or `direction` CSS to force it.

## When CSS is required

Writing CSS is mandatory in each of these cases:
1. The user asks for CSS, or asks for an effect and says to use code. Do what they asked, even if a control could do it.
2. A detail in the design has no control in the widget schema.
3. A control exists but its result still differs from the design.
4. An approved creative effect, from the user or another skill, goes beyond the controls.

Where to put it:
- One element: that element's Advanced > Custom CSS, starting each rule with `selector`.
- The same style on several elements of this page, or the user asked for page CSS: Page Settings > Advanced > Custom CSS (`page_settings.custom_css`), targeting a short prefixed class (for example `lb-card`) set on those elements.
- Both need Elementor Pro.

After saving, read the page back and check that `custom_css` was stored and shows in the render.

## Complex designs: native first, then creative CSS

Do not simplify or drop a complex part of the design. Set all available controls first, then close the remaining gap with CSS. Do not ask permission for small styling CSS; write it and report it. Work in this order:
1. Widget and container controls, including hover states, transforms, motion effects, overlays, shape dividers, masks and absolute positioning.
2. A different native widget or composition that gives the same result.
3. Scoped custom CSS for whatever 1 and 2 cannot do. REQUIRED, not optional. This includes small gaps: a widget with few controls, inner parts with no control (a list marker, an input, a third-party-looking default), hover details, pseudo-element decorations, `clip-path`, layered gradients, keyframes. Be inventive and match the design fully.
Write only the missing properties. Never repeat in CSS a value a control already sets.

Start every CSS block with `/* no-control: <reason> */` (creative effects too), or `/* user-request: <what> */` when the user asked. List it in the final report. Without Pro, ask the user once where to put the CSS and use short, uniquely scoped rules there.

## Code limits

- Element CSS: every rule starts with `selector`. Page CSS: every rule targets your prefixed classes or the existing classes the user named.
- Keep it small (under 5000 characters per element, 10000 for the page). If it grows, check that you are not replacing Elementor controls with CSS.
- No `!important` unless a theme rule cannot be beaten otherwise.
- Shortcodes, PHP and JavaScript (reading time, ratings, sticky bars and so on) are custom features, not styling. Check for a native widget first, then ask the user before writing any.

## Theme Builder templates (single post, archive, header, footer)

Use Pro theme widgets (post title, featured image, post content, post info, table of contents, share buttons, post navigation, posts, comments) and style each in its own controls. Typography and links inside the article body are set on the post content widget or in the site kit.

## Step 5: Verify

1. Save the page data JSON to a file and run:
   `python scripts/audit_elementor.py page.json`
   (add `--page-settings settings.json` if page settings come separately). Use the script's path inside this skill folder; try `python3` if `python` fails.
2. Fix every ERROR, review every WARN, run again until exit code 0. Exit code 2 means the file was not understood: fix the export, do not treat it as a pass.
3. If Python is unavailable, check rules 1-4 by hand and say that the script was not run.
4. Compare the render with the design at the three widths, element by element: size, color, font, spacing, radius, shadow, icon, hover. For every difference, fix it with a control, or with CSS if no control exists. Repeat until no visible difference remains. If you cannot see the render, ask the user for a screenshot and do not claim it matches.

## Final report

Containers count, maximum depth, widgets count, custom CSS used (where and why; if none, say which design details you checked and which control covered each), remaining warnings, and anything that differs from the design.

## Refactoring an existing page

Duplicate it, run the audit, then fix: move what controls can do into native controls, keep the rest as short CSS, delete unused classes, flatten wrappers. Screenshot before and after; the look must not change. Keep classes and IDs that scripts, anchors or theme CSS may depend on.
