/* Progressive enhancement only: no fetches, analytics or storage. */
(function () {
  'use strict';
  var dialog = document.getElementById('cal-sub-feeds');
  if (!dialog) return;
  var opener = null;
  document.querySelectorAll('.cal-sub-open').forEach(function (a) {
    a.addEventListener('click', function (ev) {
      if (!dialog.showModal) return;
      ev.preventDefault(); opener = a; dialog.showModal();
      var first = dialog.querySelector('a[href], button, input');
      if (first) first.focus();
    });
  });
  dialog.querySelector('[data-sub-close]').addEventListener('click', function () {
    if (dialog.open) dialog.close(); else window.location.hash = '';
  });
  dialog.addEventListener('click', function (ev) { if (ev.target === dialog && dialog.open) dialog.close(); });
  dialog.addEventListener('close', function () { if (opener) opener.focus(); opener = null; });
  dialog.querySelectorAll('[data-sub-copy]').forEach(function (button) {
    button.addEventListener('click', function () {
      var value = button.getAttribute('data-sub-copy');
      function select() {
        var input = document.getElementById(button.getAttribute('data-sub-copy-target'));
        input.focus(); input.select();
      }
      if (!navigator.clipboard || !navigator.clipboard.writeText) { select(); return; }
      navigator.clipboard.writeText(value).then(function () {
        button.textContent = 'Copied';
        setTimeout(function () { button.textContent = 'Copy iCal'; }, 2000);
      }, select);
    });
  });
})();
