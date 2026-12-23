import { NextResponse } from "next/server";
import { similarRecipes } from "@/app/lib/recipeStore";

// GET /api/recipes/:id/similar?number=4
export async function GET(request: Request, { params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const { searchParams } = new URL(request.url);
  const number = Math.min(20, Math.max(1, Number(searchParams.get("number")) || 4));
  return NextResponse.json(similarRecipes(Number(id), number));
}
