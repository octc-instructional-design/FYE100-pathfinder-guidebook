/* Book Contents dropdown. Without this script the button is a plain link to the home page contents. */
(function () {
  var btn = document.querySelector('.contents-btn[data-menu]');
  var panel = document.getElementById('toc-panel');
  if (!btn || !panel) return;
  btn.setAttribute('role', 'button');
  btn.setAttribute('aria-expanded', 'false');
  btn.setAttribute('aria-controls', 'toc-panel');

  // Mark the section the reader is in.
  var here = location.pathname.replace(/[^/]*$/, '');
  panel.querySelectorAll('a[data-dir]').forEach(function (a) {
    var dir = new URL(a.getAttribute('href'), location.href).pathname.replace(/[^/]*$/, '');
    if (dir === here) { a.setAttribute('aria-current', 'page'); a.classList.add('tm-here'); }
  });

  function open() {
    panel.hidden = false; btn.setAttribute('aria-expanded', 'true');
    var cur = panel.querySelector('.tm-here') || panel.querySelector('a');
    if (cur) { cur.scrollIntoView({ block: 'nearest' }); cur.focus(); }
  }
  function close(refocus) {
    if (panel.hidden) return;
    panel.hidden = true; btn.setAttribute('aria-expanded', 'false');
    if (refocus) btn.focus();
  }
  btn.addEventListener('click', function (e) {
    e.preventDefault();
    panel.hidden ? open() : close(true);
  });
  btn.addEventListener('keydown', function (e) {
    if (e.key === ' ') { e.preventDefault(); btn.click(); }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') close(true);
  });
  document.addEventListener('click', function (e) {
    if (!panel.hidden && !panel.contains(e.target) && !btn.contains(e.target)) close(false);
  });
  panel.addEventListener('focusout', function (e) {
    if (e.relatedTarget && !panel.contains(e.relatedTarget) && e.relatedTarget !== btn) close(false);
  });
})();
