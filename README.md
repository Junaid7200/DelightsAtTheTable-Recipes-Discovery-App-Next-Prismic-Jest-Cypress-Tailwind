# Delícias à Mesa: Recipe Discovery App

Delícias à Mesa ("delights at the table") is a recipe discovery website. Visitors can browse featured recipes on the home page, search thousands of dishes by name, page through results, and open any recipe to see its ingredients, step-by-step instructions, summary and similar recipes. Page text such as hero copy, headings and labels is managed in Prismic CMS, and the recipe data comes from the Spoonacular API.

Built during the TechloSet full-stack bootcamp to learn Next.js (App Router), Tailwind CSS, responsive design, a headless CMS and automated testing.

> **Note on recipe data:** the RapidAPI subscription for the Spoonacular API has expired, so live recipe data does not load right now. The CMS content, layout and tests are still in place. A local data source that matches the API's shape is planned so the app works without the paid API.

## Results

- **98/100 Lighthouse performance** and **100/100 SEO** under mentor review.
- **0 Cumulative Layout Shift**, with loading states for the home, search and recipe pages.
- Recipe data from **4 Spoonacular endpoints**: random recipes, search, recipe details and similar recipes.
- **Unit tests** for every recipe data function and the recipe card, plus **end-to-end tests** for the full desktop and mobile user journey.

## Features

- **Home page** with a CMS-driven hero and a grid of random featured recipes.
- **Recipe search** (`/recipe?q=pasta`) from the navbar or the page itself, with numbered pagination (6 recipes a page, up to 5 page buttons) and a "Next" link.
- **Recipe detail page** (`/recipe/[id]`) with a hero image, ingredients, instructions, summary and four similar recipes.
- **About page** built from Prismic slices.
- **Responsive layout** with a mobile navigation drawer that has its own search box.
- **Loading states** for each route, plus custom error and not-found pages.
- **Caching:** API responses are cached for 48 hours with Next.js `fetch` revalidation, and Prismic content is cached until a webhook calls `/api/revalidate`.
- **Prismic previews** through `/api/preview` and `/api/exit-preview`, and a Slice Machine simulator page.
- **Typed error handling and logging** for API calls (`app/lib/spoonacular/`).

## Tech stack

| Area | Tools |
| --- | --- |
| Framework | Next.js 16 (App Router, server components), React 19, TypeScript |
| Styling | Tailwind CSS v4, clsx, React Icons |
| CMS | Prismic with Slice Machine (custom types and slices) |
| Data | Spoonacular API through RapidAPI |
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
  lib/spoonacular/       Error types and logger for API calls
  api/                   Prismic preview, exit-preview and revalidate routes
  types/                 Recipe and card types
slices/                  Prismic slices: PageHeader, OurMission
customtypes/             Prismic custom types: home, search_recipes, recipe_details, about_us, not_found
__tests__/               Jest unit tests
cypress/e2e/             Cypress end-to-end tests
```

## Running it locally

Requirements: Node.js 20 or later and npm.

```bash
npm install
npm run dev        # http://localhost:3000
```

Create a `.env.local` file in the project root with these variables (names only, never commit values):

- `RAPIDAPI_KEY`: your RapidAPI key with a Spoonacular subscription
- `NEXT_PUBLIC_PRISMIC_ENVIRONMENT`: optional, overrides the Prismic repository name in `slicemachine.config.json`

Without a valid `RAPIDAPI_KEY` the CMS content renders but recipe sections will be empty.

### Scripts

| Script | What it does |
| --- | --- |
| `npm run dev` | Start the dev server |
| `npm run build` | Production build |
| `npm run start` | Serve the production build |
| `npm run lint` | Run ESLint |
| `npm run slicemachine` | Start Slice Machine to edit Prismic slices and types |
| `npm test` | Run Jest unit tests in watch mode |
| `npm run cypress:open` | Open Cypress for end-to-end tests (run `npm run dev` first) |

## Author

Built by [Syed Junaid Jaffery](https://github.com/Junaid7200) as part of the TechloSet full-stack bootcamp.
