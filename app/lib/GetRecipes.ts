import "server-only";
import type { RecipeCardProps } from "@/app/types/CardType";
import placeholderImage from "@/public/imgNotFound.jpg";
import stripHtml from "@/app/lib/utils";
import { randomRecipes } from "@/app/lib/recipeStore";

export async function getRandomRecipeCards(
  { number = 6, tags = [] as string[] } = {}
): Promise<RecipeCardProps[]> {
  try {
    return randomRecipes(number, tags).map((r) => ({
      id: r.id,
      image: r.image || placeholderImage,
      title: r.title,
      subtitle: stripHtml(r.summary ?? "").slice(0, 120) + (r.summary ? "…" : ""),
    }));
  } catch {
    return [];
  }
}
