for (const panel of document.querySelectorAll('.office-preview')) {
  const filter = panel.querySelector('.office-filter');
  const select = filter.querySelector('select');
  filter.hidden = false;
  select.addEventListener('change', () => {
    for (const row of panel.querySelectorAll('tbody tr')) {
      row.hidden = select.selectedIndex !== 0 && row.dataset.stage !== select.value;
    }
  });
}
