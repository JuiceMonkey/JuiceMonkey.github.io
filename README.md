# Budget Meal Planner

A free web app for planning a week of budget meals in Kelowna, BC. Pick how many people, days and meals, set a weekly budget and a store, and it chooses recipes and writes a priced shopping list.

- Recipes, star ratings and nutrition from [Budget Bytes](https://www.budgetbytes.com/) (each recipe links to the original).
- Stores: No Frills, Real Canadian Superstore, Walmart, Save-On-Foods, Safeway, Costco.
- Family ratings and favourites, foods to avoid, an "at home" list, and quick / high-protein filters.
- Works offline and installs to your home screen (Share → Add to Home Screen on iPhone, or ⋮ → Install app on Android).
- Everything you enter stays on your device. Use **Your data → Export** to back up or share ratings with family.

## Prices

Live at https://juicemonkey.github.io/. `prices.json` holds the grocery prices. It is updated weekly; the app loads it each time it opens. Prices you type into the shopping list override it on your device.

## Files

- `index.html`: the whole app
- `prices.json`: weekly prices
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: install and offline support
