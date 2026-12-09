# Recipe library tools

The app's 33 built-in recipes live in `index.html`. Everything else comes from `recipes.json`, which is built from one file per recipe in `tools/raw/`.

- `PROMPT.md`: the exact request used to read each Budget Bytes recipe page (rating, votes, servings, time, course, nutrition, ingredient lines, short steps in our own words, tags).
- `save.py URL < json`: saves one read recipe to `tools/raw/<slug>.json`.
- `ingredients.py`: the grocery price list (No Frills, CAD) and the phrases that identify each ingredient in a recipe line. Prices marked `est=1` are estimates.
- `parse.py`: turns an ingredient line into an ingredient id and amount.
- `build.py`: builds `recipes.json` (run from the repo root: `python3 tools/build.py`). It skips non-meals, recipes without a rating or nutrition, and recipes where under 60% of ingredient lines are recognised, and prints why.
- `state.json`: the queue of recipe pages still to read, the next listing page to scan, and what's done or failed.

Recipes, ratings and nutrition come from Budget Bytes; each recipe links back to its page for photos, the full method and reviews.
