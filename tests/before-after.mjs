// Screens compared before and after a pull request (shared workflow before-after.yml): the service on its own catalogue,
// with an empty data folder, no login and no outside request (tests/before_after_server.py).
const card = async (page) => {
  await page.locator('tr[data-fiche] .name-link, tr[data-fiche]').first().click({ timeout: 20000 });
  await page.waitForSelector('#fiche[open]');
};
export default {
  title: 'Carnet de briques',
  paths: ['web', 'app', 'data'],
  serve: 'python3 tests/before_after_server.py',
  time: '2026-12-29T09:00:00Z',
  wait: 1200,
  views: [
    { name: 'Recherche', url: '#idees' },
    { name: 'Boutiques', url: '#boutiques' },
    { name: 'Marques', url: '#marques' },
    { name: 'Synchro', url: '#synchro' },
    { name: 'Fiche d’un set', url: '#idees', element: '#fiche', steps: card },
  ],
};
