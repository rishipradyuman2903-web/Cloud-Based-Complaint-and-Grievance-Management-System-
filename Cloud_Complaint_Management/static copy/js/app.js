document.addEventListener('DOMContentLoaded', () => {
  const navToggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.main-nav');
  if (navToggle && nav) {
    navToggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(isOpen));
    });
  }

  document.querySelectorAll('.flash-close').forEach((button) => {
    button.addEventListener('click', () => button.closest('.flash')?.remove());
  });

  const description = document.querySelector('[data-count-target]');
  if (description) {
    const counter = document.getElementById(description.dataset.countTarget);
    const updateCount = () => { if (counter) counter.textContent = String(description.value.length); };
    description.addEventListener('input', updateCount);
    updateCount();
  }

  const search = document.getElementById('complaint-search');
  const filter = document.getElementById('status-filter');
  const list = document.getElementById('complaint-list');
  const emptyFilter = document.getElementById('empty-filter');
  if (list && (search || filter)) {
    const items = Array.from(list.querySelectorAll('[data-status]'));
    const applyFilters = () => {
      const query = (search?.value || '').trim().toLowerCase();
      const status = filter?.value || 'all';
      let visible = 0;
      items.forEach((item) => {
        const matchesText = (item.dataset.search || '').includes(query);
        const matchesStatus = status === 'all' || item.dataset.status === status;
        const show = matchesText && matchesStatus;
        item.hidden = !show;
        if (show) visible += 1;
      });
      if (emptyFilter) emptyFilter.hidden = visible !== 0;
    };
    search?.addEventListener('input', applyFilters);
    filter?.addEventListener('change', applyFilters);
  }

  document.querySelectorAll('form.complaint-form').forEach((form) => {
    form.addEventListener('submit', (event) => {
      if (!form.checkValidity()) {
        event.preventDefault();
        form.reportValidity();
      }
    });
  });
});
