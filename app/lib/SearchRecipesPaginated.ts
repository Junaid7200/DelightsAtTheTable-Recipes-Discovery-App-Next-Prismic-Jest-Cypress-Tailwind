import stripHtml from "@/app/lib/utils";
import { searchLocalRecipes } from "@/app/lib/recipeStore";

const RECIPES_PER_PAGE = 6;

export async function searchRecipes(query: string, page: number = 1) {
  if (!query) {
    return { results: [], totalResults: 0 };
  }

  const safePage = Number.isFinite(page) && page > 0 ? Math.floor(page) : 1;
  const offset = (safePage - 1) * RECIPES_PER_PAGE;

  try {
    const data = searchLocalRecipes(query, offset, RECIPES_PER_PAGE);

    const cards = data.results.map((recipe) => ({
      id: recipe.id,
      image: recipe.image,
      title: recipe.title,
      subtitle: stripHtml(recipe.summary),
    }));

    return {
      results: cards,
      totalResults: data.totalResults,
    };
  } catch {
    return { results: [], totalResults: 0 };
  }
}
