const dialog = document.querySelector('dialog');
document.querySelector('#remove')?.addEventListener('click', () => dialog.showModal());
document.querySelector('#cancel')?.addEventListener('click', () => dialog.close());
const notice = document.querySelector('[role=status]');
if (notice) {
  const url = new URL(location.href);
  url.searchParams.delete('done');
  history.replaceState(null, '', url);
  setTimeout(() => notice.remove(), 2500);
}
