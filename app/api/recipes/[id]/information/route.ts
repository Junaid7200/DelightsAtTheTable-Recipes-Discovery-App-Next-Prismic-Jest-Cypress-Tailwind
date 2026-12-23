import { NextResponse } from "next/server";
import { findRecipeById } from "@/app/lib/recipeStore";

// GET /api/recipes/:id/information
export async function GET(_request: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const recipe = findRecipeById(Number(id));
  if (!recipe) {
    return NextResponse.json({ status: "failure", message: "Recipe not found" }, { status: 404 });
  }
  return NextResponse.json(recipe);
}
