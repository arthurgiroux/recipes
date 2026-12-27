# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A recipe collection in [Cooklang](https://cooklang.org) format, published as a static site. No application code, tests or linter. Each top-level folder is a category (for example `Breads`, `Desserts`, `Starters`).

## Commands

- Preview locally: `cook server` (needs [CookCLI](https://cooklang.org/cli/) 0.42.0 or later).
- Build the site: `cook build web _site` (`_site/` is git-ignored).
- Make category covers: `uv run scripts/folder_pictures.py` (new covers only) or `--force` (replace all).

## Structure

- Recipe: `<Category>/<Name>.cook`, with an optional photo `<Name>.jpg` of the same base name beside it.
- Category cover: `<Category>/folder.jpg`. `scripts/folder_pictures.py` builds it from up to 4 recipe photos in that folder. Run it after you add the first photo to a new category, or after you change photos.
- `.github/workflows/pages.yml` deploys to GitHub Pages on each push to `main`. It pins `COOK_VERSION`, then copies `.site/favicon/*` over the generated icons.
- `.site/` holds site assets (favicon, logo, QR code). It is not recipe content.

## Recipe conventions

Use the `clean-recipe` skill (`.claude/skills/clean-recipe/SKILL.md`) when you add or fix a recipe. It defines the front matter key order, units, temperatures and syntax. Key rules:

- Front matter keys, in order: `title, prep time, author, source, course, servings, cook time, tags, diet`.
- Show metric and US units for each measure, and `°C (°F)` for temperatures.

## Photos

Prepare each recipe photo before you commit it:

1. Crop to the dish. Remove background and clutter. Keep the ratio near square or 4:5, not tall.
2. Resize to 1200 px wide.
3. Enhance a little: more brightness, contrast, color and sharpness.
4. Strip all metadata (EXIF, GPS). `sips` cannot do this.
5. Save as JPEG beside the recipe, same base name.

```
sips -c <height> <width> --cropOffset <y> <x> in.jpg --out crop.jpg
ffmpeg -i crop.jpg -map_metadata -1 \
  -vf "scale=1200:-2:flags=lanczos,eq=brightness=0.03:contrast=1.08:saturation=1.12:gamma=1.05,unsharp=5:5:0.6" \
  -q:v 3 "<Category>/<Name>.jpg"
```

Check the result with `file`: it must show no `GPS-Data`. View the image and adjust the crop.
