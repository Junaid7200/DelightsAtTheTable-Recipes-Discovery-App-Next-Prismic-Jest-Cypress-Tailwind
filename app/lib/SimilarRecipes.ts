import "server-only";
import type { RecipeCardProps } from "@/app/types/CardType";
import placeholderImage from "@/public/imgNotFound.jpg";
import { similarRecipes } from "@/app/lib/recipeStore";

export async function getSimilarRecipes(
  id: string | number
): Promise<RecipeCardProps[]> {
  try {
    return similarRecipes(Number(id), 4).map((recipe) => ({
      id: recipe.id,
      title: recipe.title,
      image: recipe.image || placeholderImage,
      subtitle: `Ready in ${recipe.readyInMinutes} minutes.`,
    }));
  } catch {
    return [];
  }
}
