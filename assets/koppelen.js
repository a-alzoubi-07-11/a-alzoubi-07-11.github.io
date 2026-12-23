/* Connect page: builds the widget code and shows the real widget as a preview. */
(function () {
  'use strict';
  var form = document.getElementById('kp-form'); if (!form) return;
  var L = (document.documentElement.lang || 'ar').slice(0, 2), prev = document.getElementById('kp-prev'), code = document.getElementById('kp-code');
  var DONE = { ar: 'انتسخ الكود ✓', nl: 'Code gekopieerd ✓', en: 'Code copied ✓' }[L];
  var copy = document.getElementById('kp-copy'), LABEL = copy.textContent;
  function draw() {
    var v = {}; ['lang', 'show', 'topic', 'limit'].forEach(function (k) { v[k] = form.elements[k].value; });
    var tools = v.show === 'tools'; form.elements.topic.closest('label').hidden = tools;
    var attrs = ' data-lang="' + v.lang + '" data-show="' + v.show + '"' + (!tools && v.topic ? ' data-topic="' + v.topic + '"' : '') + ' data-limit="' + v.limit + '"';
    code.textContent = '<div data-gidsnederland' + attrs + '></div>\n<script src="https://gidsnederland.nl/api/widget.js" async></script>';
    copy.textContent = LABEL;
    Object.assign(prev.dataset, v); if (tools) prev.dataset.topic = '';
    if (window.GidsNederland) window.GidsNederland.draw(prev);
  }
  form.addEventListener('change', draw); form.addEventListener('submit', function (e) { e.preventDefault(); });
  copy.addEventListener('click', function () {
    var select = function () { var r = document.createRange(); r.selectNodeContents(code); var g = getSelection(); g.removeAllRanges(); g.addRange(r); };
    if (navigator.clipboard) navigator.clipboard.writeText(code.textContent).then(function () { copy.textContent = DONE; }, select); else select();
  });
  draw();
})();
