document.addEventListener('DOMContentLoaded', () => {
  // Responsive navigation
  const menuButton = document.querySelector('.mobile-menu-button');
  const navigation = document.querySelector('.primary-nav');
  if (menuButton && navigation) {
    menuButton.addEventListener('click', () => {
      const isOpen = navigation.classList.toggle('is-open');
      menuButton.setAttribute('aria-expanded', String(isOpen));
    });
    navigation.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        navigation.classList.remove('is-open');
        menuButton.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // Dismiss server flash messages
  document.querySelectorAll('.flash-dismiss').forEach((button) => {
    button.addEventListener('click', () => button.closest('.flash-message')?.remove());
  });

  // Live description character count
  const description = document.querySelector('[data-count-target]');
  if (description) {
    const counter = document.getElementById(description.dataset.countTarget);
    const updateCount = () => {
      if (counter) counter.textContent = String(description.value.length);
    };
    description.addEventListener('input', updateCount);
    updateCount();
  }

  // Search and status filtering on student and admin lists
  const search = document.getElementById('complaint-search');
  const statusFilter = document.getElementById('status-filter');
  const list = document.getElementById('complaint-list');
  const emptyFilter = document.getElementById('empty-filter');
  if (list && (search || statusFilter)) {
    const rows = Array.from(list.querySelectorAll('[data-status]'));
    const applyFilters = () => {
      const query = (search?.value || '').trim().toLowerCase();
      const selectedStatus = statusFilter?.value || 'all';
      let visibleCount = 0;
      rows.forEach((row) => {
        const matchesSearch = (row.dataset.search || '').includes(query);
        const matchesStatus = selectedStatus === 'all' || row.dataset.status === selectedStatus;
        const visible = matchesSearch && matchesStatus;
        row.hidden = !visible;
        if (visible) visibleCount += 1;
      });
      if (emptyFilter) emptyFilter.hidden = visibleCount !== 0;
    };
    search?.addEventListener('input', applyFilters);
    statusFilter?.addEventListener('change', applyFilters);
  }

  // Native validation with a focusable first invalid field
  document.querySelectorAll('.submission-form').forEach((form) => {
    form.addEventListener('submit', (event) => {
      if (!form.checkValidity()) {
        event.preventDefault();
        form.reportValidity();
      }
    });
  });
});
