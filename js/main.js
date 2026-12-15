(function () {
  'use strict';
  var d = document;

  // Année et avertissement du pied de page
  var an = d.getElementById('annee');
  if (an) an.textContent = new Date().getFullYear();
  var av = d.getElementById('avertissement');
  if (av) { if (SITE.avertissement) av.textContent = SITE.avertissement; else av.remove(); }
  d.querySelectorAll('[data-site="nom"]').forEach(function (e) { e.textContent = SITE.nom; });

  // Liens WhatsApp avec message prérempli
  d.querySelectorAll('[data-wa]').forEach(function (a) {
    a.href = 'https://wa.me/' + SITE.whatsapp + '?text=' + encodeURIComponent(a.getAttribute('data-wa'));
    a.target = '_blank';
    a.rel = 'noopener';
  });

  // Liens affiliés : ajoute l'identifiant s'il est renseigné dans data.js
  d.querySelectorAll('a[data-aff]').forEach(function (a) {
    var q = a.getAttribute('data-q');
    if (a.getAttribute('data-aff') === 'amazon' && AFFILIATION.amazonTag) {
      a.href = 'https://www.amazon.fr/s?k=' + encodeURIComponent(q) + '&tag=' + encodeURIComponent(AFFILIATION.amazonTag);
    }
    if (a.getAttribute('data-aff') === 'aliexpress' && AFFILIATION.aliexpressParam) {
      a.href += (a.href.indexOf('?') < 0 ? '?' : '&') + AFFILIATION.aliexpressParam;
    }
  });

  // Statistiques : clics WhatsApp et affiliés comptés comme événements GoatCounter
  if (SITE.goatcounter) {
    var gc = d.createElement('script');
    gc.async = true;
    gc.src = 'https://gc.zgo.at/count.js';
    gc.setAttribute('data-goatcounter', 'https://' + SITE.goatcounter + '.goatcounter.com/count');
    d.head.appendChild(gc);
    d.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-suivi]');
      if (!a || !window.goatcounter || !window.goatcounter.count) return;
      var page = location.pathname.replace(/\/$/, '/accueil').split('/').pop().replace('.html', '') || 'accueil';
      window.goatcounter.count({ path: 'clic-' + a.getAttribute('data-suivi') + '-' + page, title: a.textContent.trim(), event: true });
    });
  }

  // Menu téléphone
  var btn = d.querySelector('.menu-btn'), nav = d.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var ouvert = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!ouvert));
      btn.setAttribute('aria-label', ouvert ? 'Ouvrir le menu' : 'Fermer le menu');
      d.body.classList.toggle('menu-ouvert', !ouvert);
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { btn.setAttribute('aria-expanded', 'false'); d.body.classList.remove('menu-ouvert'); }
    });
  }

  // Section visible soulignée dans le menu (accueil)
  var lien = d.querySelector('.nav a[href$="#guides"]'), cible = d.getElementById('guides');
  if (lien && cible && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { lien.classList.toggle('actif', e.isIntersecting); });
    }, { rootMargin: '-40% 0px -50% 0px' }).observe(cible);
  }
})();
