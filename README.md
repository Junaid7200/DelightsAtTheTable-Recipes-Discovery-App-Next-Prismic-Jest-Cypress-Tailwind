# Delícias à Mesa: Recipe Discovery App

Delícias à Mesa ("delights at the table") is a recipe discovery website. Visitors can browse featured recipes on the home page, search 150 dishes by name, cuisine, meal type or ingredient, page through results, and open any recipe to see its ingredients, step-by-step instructions, summary and similar recipes. Page text such as hero copy, headings and labels is managed in Prismic CMS, and the recipe data comes from a built-in local recipe database.

Built during the TechloSet full-stack bootcamp to learn Next.js (App Router), Tailwind CSS, responsive design, a headless CMS and automated testing.

> **About the recipe data:** the app was first built on the Spoonacular API through RapidAPI. That paid subscription has ended, so the app now ships with its own recipe database: 150 recipes in `data/recipes.json`, in the same shape the Spoonacular endpoints returned, with placeholder artwork for every dish. No API key is needed and every page works out of the box.

## Results

- **98/100 Lighthouse performance** and **100/100 SEO** under mentor review.
- **0 Cumulative Layout Shift**, with loading states for the home, search and recipe pages.
- **150 recipes** across 30 dishes and 11 cuisines, served by **4 local endpoints** that mirror Spoonacular: random recipes, search, recipe details and similar recipes.
- **Unit tests** for every recipe data function and the recipe card, plus **end-to-end tests** for the full desktop and mobile user journey.

## Features

- **Home page** with a CMS-driven hero and a grid of random featured recipes.
- **Recipe search** (`/recipe?q=pasta`) from the navbar or the page itself, with numbered pagination (6 recipes a page, up to 5 page buttons) and a "Next" link.
- **Recipe detail page** (`/recipe/[id]`) with a hero image, ingredients, instructions, summary and four similar recipes.
- **About page** built from Prismic slices.
- **Responsive layout** with a mobile navigation drawer that has its own search box.
- **Loading states** for each route, plus custom error and not-found pages.
- **Local recipe API** under `/api/recipes` (see below), plus Prismic content that is cached until a webhook calls `/api/revalidate`.
- **Prismic previews** through `/api/preview` and `/api/exit-preview`, and a Slice Machine simulator page.
- **Search ranking** that scores title matches above cuisine, meal type and ingredient matches. A generic search like "food" lists every recipe.

## Tech stack

| Area | Tools |
| --- | --- |
| Framework | Next.js 16 (App Router, server components), React 19, TypeScript |
| Styling | Tailwind CSS v4, clsx, React Icons |
| CMS | Prismic with Slice Machine (custom types and slices) |
| Data | Local JSON recipe database with Next.js route handlers (originally the Spoonacular API) |
| Testing | Jest and React Testing Library (unit), Cypress (end to end) |

## Project structure

```
app/
  page.tsx, home/        Home page
  recipe/page.tsx        Search results with pagination
  recipe/[id]/           Recipe detail page
  about/                 About page (Prismic slices)
  components/            Nav, Hero, Search, Card, RecipeHeroImage, Footer
  lib/                   Data functions: GetRecipes, SearchRecipesPaginated, GetRecipeById,
                         SimilarRecipes, GetHomeData, GetAboutData
  lib/recipeStore.ts     The local recipe database: lookup, search, random and similar
  lib/spoonacular/       Error types from the original API integration
  api/recipes/           Local recipe API (random, complexSearch, information, similar)
  api/                   Prismic preview, exit-preview and revalidate routes
  types/                 Recipe and card types
data/recipes.json        150 recipes in Spoonacular's response shape
public/recipes/          Placeholder artwork, one SVG per recipe
scripts/                 generate-recipes.py rebuilds the data and artwork
slices/                  Prismic slices: PageHeader, OurMission
customtypes/             Prismic custom types: home, search_recipes, recipe_details, about_us, not_found
__tests__/               Jest unit tests
cypress/e2e/             Cypress end-to-end tests
```

## Live demo

[del-cias-mesa-recipes-discovery-app.vercel.app](https://del-cias-mesa-recipes-discovery-app.vercel.app)

## Running it locally

Requirements: Node.js 20 or later and npm.

```bash
npm install
npm run dev        # http://localhost:3000
```

No API keys are needed. The recipe data is bundled with the app, and the Prismic repository is public.

Optional: set `NEXT_PUBLIC_PRISMIC_ENVIRONMENT` in `.env.local` to point at a different Prismic repository than the one in `slicemachine.config.json`.

### Local recipe API

The same data the pages use is also available over HTTP, with the same paths and response shapes as the Spoonacular endpoints the app was built on:

| Endpoint | Returns |
| --- | --- |
| `GET /api/recipes/random?number=6&tags=dessert` | `{ recipes: [...] }`, random recipes, optionally filtered by meal type or cuisine |
| `GET /api/recipes/complexSearch?query=pasta&number=6&offset=0` | `{ results, offset, number, totalResults }` |
| `GET /api/recipes/1001/information` | One full recipe with ingredients and instructions |
| `GET /api/recipes/1001/similar?number=4` | Recipes of the same meal type and cuisine |

To change the recipes, edit `scripts/generate-recipes.py` and run `python3 scripts/generate-recipes.py .` from the project root.

### Scripts

| Script | What it does |
| --- | --- |
| `npm run dev` | Start the dev server |
| `npm run build` | Production build |
| `npm run start` | Serve the production build |
| `npm run lint` | Run ESLint |
| `npm run slicemachine` | Start Slice Machine to edit Prismic slices and types |
| `npm test` | Run Jest unit tests in watch mode (`npx jest` runs them once) |
| `npm run cypress:open` | Open Cypress for end-to-end tests (run `npm run dev` first) |

## Author

Built by [Syed Junaid Jaffery](https://github.com/Junaid7200) as part of the TechloSet full-stack bootcamp.
