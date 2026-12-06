# Recipes

Recipes in [Cooklang](https://cooklang.org) format. Each folder is a category.

## Preview

Install [CookCLI](https://cooklang.org/cli/) 0.42.0 or later.

```
cook server
```

## Folder pictures

A category card shows `folder.jpg` from its folder.
Generate it from up to 4 recipe pictures with [uv](https://docs.astral.sh/uv/):

```
uv run scripts/folder_pictures.py          # new covers only
uv run scripts/folder_pictures.py --force  # replace all covers
```

The script keeps existing covers unless you use `--force`.

## Deploy

A push to `main` builds the site with `cook build web`
and publishes it to GitHub Pages.
