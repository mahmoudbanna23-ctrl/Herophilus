/* Light / dark switch. Classic script, so it runs over file://. */
(function () {
  var root = document.documentElement;
  function paint(mode) {
    root.setAttribute('data-theme', mode);
    document.querySelectorAll('.theme-switch').forEach(function (b) {
      b.textContent = mode === 'light' ? 'Dark' : 'Light';
      b.title = 'Switch to ' + b.textContent.toLowerCase() + ' mode';
      b.setAttribute('aria-pressed', String(mode === 'light'));
    });
  }
  paint(root.getAttribute('data-theme') === 'light' ? 'light' : 'dark');
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.theme-switch')) return;
    var mode = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('wardround.theme', mode); } catch (err) {}
    paint(mode);
  });
})();
