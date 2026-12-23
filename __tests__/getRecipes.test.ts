import { getRandomRecipeCards } from '../app/lib/GetRecipes';

describe('getRandomRecipeCards', () => {
  it('returns the requested number of cards from the local data', async () => {
    const cards = await getRandomRecipeCards({ number: 6 });

    expect(cards).toHaveLength(6);
    for (const card of cards) {
      expect(typeof card.id).toBe('number');
      expect(card.title.length).toBeGreaterThan(0);
      expect(card.image).toMatch(/^\/recipes\/\d+\.svg$/);
    }
  });

  it('builds a short plain-text subtitle from the summary', async () => {
    const [card] = await getRandomRecipeCards({ number: 1 });

    expect(card.subtitle).not.toMatch(/<[^>]+>/);
    expect(card.subtitle.endsWith('…')).toBe(true);
    expect(card.subtitle.length).toBeLessThanOrEqual(121);
  });

  it('filters by tag', async () => {
    const cards = await getRandomRecipeCards({ number: 50, tags: ['soup'] });

    expect(cards.length).toBeGreaterThan(0);
    expect(cards.every((c) => /soup|chowder/i.test(c.title))).toBe(true);
  });
});
