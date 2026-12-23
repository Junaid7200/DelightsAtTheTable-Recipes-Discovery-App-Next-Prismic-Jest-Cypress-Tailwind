import { getRecipeById } from '../app/lib/GetRecipeById';

describe('getRecipeById', () => {
  it('returns the full recipe from the local data', async () => {
    const recipe = await getRecipeById(1001);

    expect(recipe).not.toBeNull();
    expect(recipe?.id).toBe(1001);
    expect(recipe?.title).toBe('Chicken Spaghetti Pasta');
    expect(recipe?.image).toBe('/recipes/1001.svg');
    expect(recipe?.extendedIngredients.length).toBeGreaterThan(0);
    expect(recipe?.analyzedInstructions[0].steps.length).toBeGreaterThan(0);
  });

  it('returns null for an id that does not exist', async () => {
    expect(await getRecipeById(999999)).toBeNull();
  });

  it('returns null for an invalid id', async () => {
    expect(await getRecipeById(Number('abc'))).toBeNull();
  });
});
