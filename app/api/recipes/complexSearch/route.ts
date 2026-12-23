import { NextResponse } from "next/server";
import { searchLocalRecipes } from "@/app/lib/recipeStore";

// GET /api/recipes/complexSearch?query=pasta&number=6&offset=0
export async function GET(request: Request) {
  const { searchParams } = new URL(request.url);
  const query = searchParams.get("query") ?? "";
  const number = Math.min(100, Math.max(1, Number(searchParams.get("number")) || 10));
  const offset = Math.max(0, Number(searchParams.get("offset")) || 0);
  return NextResponse.json(searchLocalRecipes(query, offset, number));
}
