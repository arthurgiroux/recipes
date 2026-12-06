---
name: clean-recipe
description: Clean up a Cooklang recipe (.cook) in this repo. Fixes front matter, tags, syntax, units (metric and US) and temperatures (°C and °F). Use when asked to clean, fix, normalize or import a recipe.
---

Target: one `.cook` file. If none is named, ask which.

## Front matter

Keep only these keys, in this order:

```
title, prep time, author, source, course, servings, cook time, tags, diet
```

- Remove `description`, `image`, `yield`, `nutrition` and other keys.
- Keep `author` and `source` when known.
- `tags`: comma separated, lowercase, max 7. Use dish type, main ingredient, method, diet.
- `diet`: short, for example `Vegetarian`, `Low lactose`.

## Image

- If the file has an `image` URL, download it with `curl -sSfL`.
- Save beside the recipe, same base name, `.jpg`.
- Check with `file`. Then remove the `image` key.

## Units

Show every measure in metric and US units.

- Weight: `@pasta{500%g}(1lb 2oz)`. Use `oz` and `lb`.
- Liquid, not baking: main unit is `cup`, secondary is `ml` in the note: `@water{1%cup}(240ml)`. 8fl oz is 1 cup. Round down to the nearest simple cup fraction: `@olive oil{⅓%cup}(100ml)`. Keep the source `ml` value. Below ¼ cup, use `ml` as main and `fl oz` in the note.
- Liquid, baking: main unit is `ml`, `cup` in the note: `@milk{250%ml}(1 cup)`.
- Keep `tsp` and `tbsp`. They are valid in both systems.
- Counts need no conversion.
- Put the converted value first in the note, before other notes: `(2lb 3oz, boneless, skinless)`.
- Round to the nearest practical kitchen value.
- Use `cup` for dry or small items with a known density, and for liquids.

## Temperature

Write both scales: `180 °C (350 °F)`.

- Use the form `°C` and `°F` with a space before the sign.
- Fan oven: `200 °C (400 °F), or 180 °C fan (350 °F)`.
- Remove gas marks.
- Round °F to the nearest 5.

Convert lengths too: `30x22x5cm / 12x8½x2in`.

## Cooklang syntax

- Ingredient: `@name{qty%unit}(note)`. No unit: `@eggs{2}`. No quantity: `@salt{}`.
- Multi word names need braces: `@olive oil{}`.
- Cookware: `#name{}`. Name is a short noun. Move sizes to the text.
- Timer: `~{30%minutes}`.
- Sections: `== Name ==`.
- Put prep words (chopped, sliced) in the note, not the name.
- Each ingredient listed in a step must have a quantity if the source gives one.
- Add missing ingredients that the text refers to, for example salt.
- Use `{2}(small, cut into wedges)`, not `{2%small}`.

## Text

- One step per paragraph. No hard line wraps.
- Short, active sentences. Imperative mood.
- Remove marketing text, nutrition text, and personal stories.
- Keep the original meaning and order.

## Finish

- Do not commit unless asked.
- Reply with a short list of changes.
