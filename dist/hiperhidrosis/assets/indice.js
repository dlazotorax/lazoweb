/* Índice lateral de las páginas con cuatro o más secciones (solo pantallas anchas). */
(function () {
  var prose = document.querySelector('.prose-section > .prose');
  if (!prose || prose.parentElement.querySelectorAll('.prose').length > 1) return;
  var h2 = prose.querySelectorAll('h2');
  if (h2.length < 4) return;
  var nav = document.createElement('nav');
  nav.className = 'indice';
  nav.setAttribute('aria-label', 'En esta página');
  var t = document.createElement('p');
  t.textContent = 'En esta página';
  nav.appendChild(t);
  h2.forEach(function (h, i) {
    if (!h.id) h.id = 'seccion-' + (i + 1);
    var a = document.createElement('a');
    a.href = '#' + h.id;
    a.textContent = h.textContent;
    nav.appendChild(a);
  });
  prose.parentElement.classList.add('con-indice');
  prose.parentElement.appendChild(nav);
})();
