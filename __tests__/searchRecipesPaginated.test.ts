import { searchRecipes } from '../app/lib/SearchRecipesPaginated';

describe('searchRecipes', () => {
  it('finds recipes by title and pages through them six at a time', async () => {
    const page1 = await searchRecipes('pasta', 1);
    const page2 = await searchRecipes('pasta', 2);

    expect(page1.totalResults).toBeGreaterThan(6);
    expect(page1.results).toHaveLength(6);
    expect(page2.results.length).toBeGreaterThan(0);
    expect(page1.results[0].title.toLowerCase()).toContain('pasta');
    expect(page1.results[0].id).not.toBe(page2.results[0].id);
  });

  it('strips HTML from the subtitle', async () => {
    const { results } = await searchRecipes('salad', 1);

    expect(results.length).toBeGreaterThan(0);
    expect(results[0].subtitle).not.toMatch(/<[^>]+>/);
  });

  it('treats a generic query like "Food" as "show everything"', async () => {
    const { totalResults } = await searchRecipes('Food', 1);

    expect(totalResults).toBe(150);
  });

  it('returns an empty state if the query is empty', async () => {
    const result = await searchRecipes('');

    expect(result.results).toEqual([]);
    expect(result.totalResults).toBe(0);
  });

  it('returns an empty state when nothing matches', async () => {
    const result = await searchRecipes('zzzz-no-such-dish', 1);

    expect(result.results).toEqual([]);
    expect(result.totalResults).toBe(0);
  });
});
