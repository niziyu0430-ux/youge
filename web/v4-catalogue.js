/** Offline name lookup. Edition IDs remain separate even when aliases overlap. */
function normalizeGameSpelling(value) {
  return String(value ?? '').replace(/[™®©]/gu, '').normalize('NFKC').toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
}

const compactGameSpelling = spelling => spelling.replaceAll(' ', '');

export function normalizeGameQuery(value) {
  return compactGameSpelling(normalizeGameSpelling(value));
}

export function createGameIndex(games, redirects = {}) {
  const redirectSpellings = new Map();
  for (const {aliases, target_ids} of Object.values(redirects)) {
    const spellings = aliases.map(normalizeGameSpelling).filter(Boolean);
    for (const id of target_ids) {
      redirectSpellings.set(id, [...(redirectSpellings.get(id) || []), ...spellings]);
    }
  }
  return games.map((game, order) => {
    const spellings = new Set([game.display_title, game.title, game.original_title, ...(game.aliases || [])]
      .map(normalizeGameSpelling).filter(Boolean));
    const redirectsForGame = redirectSpellings.get(game.id) || [];
    return {
      game, order,
      title: normalizeGameQuery(game.title),
      original: normalizeGameQuery(game.original_title),
      terms: [...new Set(Array.from(spellings, compactGameSpelling))],
      redirectTerms: redirectsForGame.map(compactGameSpelling),
      spellings: new Set([...spellings, ...redirectsForGame]),
    };
  });
}

export function searchGames(index, query = '', {category = '', featured = []} = {}) {
  const spelling = normalizeGameSpelling(query);
  const needle = compactGameSpelling(spelling);
  const words = String(query).trim().split(/\s+/u).map(normalizeGameQuery).filter(Boolean);
  const shortLatin = /^[a-z0-9]{1,3}$/u.test(needle);
  const featuredOrder = new Map(featured.map((id, position) => [id, position]));
  const results = [];
  for (const item of index) {
    if (category && !item.game.category_ids.includes(category)) continue;
    let score = 0;
    if (needle) {
      if (item.title === needle) score = 1000;
      else if (item.original === needle) score = 980;
      else if (item.terms.includes(needle) || item.redirectTerms.includes(needle)) score = 960;
      else if (item.terms.some(term => term.startsWith(needle))) score = 850;
      else if (!shortLatin && item.terms.some(term => term.includes(needle))) score = 750;
      else if (words.length > 1 && words.every(word => word.length >= 3) &&
               words.every(word => item.terms.some(term => term.includes(word)))) score = 650;
      else continue;
    }
    results.push({...item, score, exactSpelling: item.spellings.has(spelling)});
  }
  // Keep word boundaries when compacting would conflate edition names such as I & II and III.
  const matches = results.some(item => item.exactSpelling)
    ? results.filter(item => item.score < 960 || item.exactSpelling)
    : results;
  matches.sort((a, b) => b.score - a.score ||
    (featuredOrder.get(a.game.id) ?? Number.MAX_SAFE_INTEGER) -
      (featuredOrder.get(b.game.id) ?? Number.MAX_SAFE_INTEGER) || a.order - b.order);
  return matches.map(item => item.game);
}
