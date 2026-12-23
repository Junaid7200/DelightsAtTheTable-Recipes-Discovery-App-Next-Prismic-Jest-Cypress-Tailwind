import { NextResponse } from "next/server";
import { randomRecipes } from "@/app/lib/recipeStore";

// GET /api/recipes/random?number=6&tags=dessert
export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const number = Math.min(100, Math.max(1, Number(searchParams.get("number")) || 6));
  const tags = (searchParams.get("tags") ?? "").split(",").map((t) => t.trim()).filter(Boolean);
  return NextResponse.json({ recipes: randomRecipes(number, tags) });
}
