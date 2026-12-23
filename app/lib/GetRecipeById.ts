import "server-only";
import type { RecipeDetail } from "@/app/types/RecipeDetail";
import { findRecipeById } from "@/app/lib/recipeStore";

export async function getRecipeById(id: number): Promise<RecipeDetail | null> {
  if (!Number.isFinite(id)) return null;
  try {
    return findRecipeById(id);
  } catch {
    return null;
  }
}
