import recipesData from "@/data/recipes.json";
import type { RecipeDetail } from "@/app/types/RecipeDetail";
import type { SimilarRecipe } from "@/app/types/SimilarRecipe";

// The local "database": 150 recipes in data/recipes.json, shaped like the
// Spoonacular responses the frontend was built against. Images are local
// placeholder SVGs in public/recipes. Regenerate both with scripts/generate-recipes.py.
export type StoredRecipe = RecipeDetail & {
  imageType: string;
  summary: string;
  readyInMinutes: number;
  servings: number;
  cuisines: string[];
  dishTypes: string[];
};

const recipes = recipesData as StoredRecipe[];

// Words that mean "show me anything" rather than a real filter.
const GENERIC_QUERIES = new Set(["", "food", "foods", "recipe", "recipes", "all", "any"]);

export function getAllRecipes(): StoredRecipe[] {
  return recipes;
}

export function findRecipeById(id: number): StoredRecipe | null {
  return recipes.find((r) => r.id === id) ?? null;
}

function matchesTag(recipe: StoredRecipe, tag: string): boolean {
  const t = tag.trim().toLowerCase();
  return (
    recipe.dishTypes.some((d) => d.toLowerCase() === t) ||
    recipe.cuisines.some((c) => c.toLowerCase() === t)
  );
}

export function randomRecipes(number = 6, tags: string[] = []): StoredRecipe[] {
  const pool = tags.length ? recipes.filter((r) => tags.every((t) => matchesTag(r, t))) : [...recipes];
  // Fisher-Yates shuffle on a copy, then take the first `number`.
  const shuffled = [...pool];
  for (let i = shuffled.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
  }
  return shuffled.slice(0, Math.max(0, number));
}

function scoreRecipe(recipe: StoredRecipe, tokens: string[]): number {
  const title = recipe.title.toLowerCase();
  const kinds = [...recipe.dishTypes, ...recipe.cuisines].join(" ").toLowerCase();
  const ingredients = recipe.extendedIngredients.map((i) => i.name.toLowerCase()).join(" ");
  let score = 0;
  for (const token of tokens) {
    let tokenScore = 0;
    if (title.includes(token)) tokenScore += 3;
    if (kinds.includes(token)) tokenScore += 2;
    if (ingredients.includes(token)) tokenScore += 1;
    if (tokenScore === 0) return 0; // every word has to match somewhere
    score += tokenScore;
  }
  return score;
}

export function searchLocalRecipes(query: string, offset = 0, number = 6) {
  const q = query.trim().toLowerCase();
  let matches: StoredRecipe[];
  if (GENERIC_QUERIES.has(q)) {
    matches = recipes;
  } else {
    const tokens = q.split(/\s+/).filter(Boolean);
    matches = recipes
      .map((r) => ({ r, score: scoreRecipe(r, tokens) }))
      .filter((x) => x.score > 0)
      .sort((a, b) => b.score - a.score || a.r.id - b.r.id)
      .map((x) => x.r);
  }
  return {
    results: matches.slice(offset, offset + number),
    offset,
    number,
    totalResults: matches.length,
  };
}

export function similarRecipes(id: number, number = 4): SimilarRecipe[] {
  const recipe = findRecipeById(id);
  if (!recipe) return [];
  const mainType = recipe.dishTypes[0];
  const cuisine = recipe.cuisines[0];
  return recipes
    .filter((r) => r.id !== id)
    .map((r) => ({
      r,
      score: (r.dishTypes[0] === mainType ? 2 : 0) + (r.cuisines[0] === cuisine ? 1 : 0),
    }))
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score || Math.abs(a.r.id - id) - Math.abs(b.r.id - id))
    .slice(0, number)
    .map(({ r }) => ({
      id: r.id,
      title: r.title,
      imageType: r.imageType,
      readyInMinutes: r.readyInMinutes,
      image: r.image,
    }));
}
