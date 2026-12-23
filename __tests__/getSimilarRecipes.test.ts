import { getSimilarRecipes } from '../app/lib/SimilarRecipes';

describe('getSimilarRecipes', () => {
  it('returns four similar recipes, never the recipe itself', async () => {
    const recipes = await getSimilarRecipes(1001);

    expect(recipes).toHaveLength(4);
    expect(recipes.some((r) => r.id === 1001)).toBe(false);
    expect(recipes[0].image).toMatch(/^\/recipes\/\d+\.svg$/);
    expect(recipes[0].subtitle).toMatch(/^Ready in \d+ minutes\.$/);
  });

  it('accepts the id as a string, the way the page passes it', async () => {
    const recipes = await getSimilarRecipes('1001');

    expect(recipes).toHaveLength(4);
  });

  it('returns an empty array for an unknown recipe', async () => {
    expect(await getSimilarRecipes(123)).toEqual([]);
  });
});
