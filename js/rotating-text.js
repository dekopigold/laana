/* Texte qui tourne, adapté en JavaScript sans bibliothèque à partir du composant
   « Rotating Text » de React Bits (https://reactbits.dev), © 2026 David Haz,
   licence MIT + Commons Clause : utilisable dans un site, pas revendable seul.
   Usage : <span class="rt" data-mots="mot 1|mot 2|mot 3" data-intervalle="2600">mot 1</span> */
(function () {
  'use strict';
  var reduit = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('.rt[data-mots]').forEach(function (el) {
    var mots = el.getAttribute('data-mots').split('|');
    var pause = parseInt(el.getAttribute('data-intervalle'), 10) || 2600;
    if (mots.length < 2 || reduit) return;           // moins de mouvement : on garde le premier mot
    var i = 0;
    el.setAttribute('aria-hidden', 'true');
    function construire(mot) {
      var bloc = document.createElement('span');
      bloc.className = 'rt-mot';
      Array.from(mot).forEach(function (c, k) {
        var s = document.createElement('span');
        s.className = 'rt-car';
        s.textContent = c === ' ' ? ' ' : c;
        s.style.transitionDelay = (k * 22) + 'ms';
        bloc.appendChild(s);
      });
      return bloc;
    }
    el.textContent = '';
    var actuel = construire(mots[0]);
    actuel.classList.add('rt-in');
    el.appendChild(actuel);
    setInterval(function () {
      if (document.hidden) return;
      i = (i + 1) % mots.length;
      var ancien = actuel;
      ancien.classList.remove('rt-in');
      ancien.classList.add('rt-out');
      actuel = construire(mots[i]);
      setTimeout(function () {
        ancien.remove();
        el.appendChild(actuel);
        requestAnimationFrame(function () { requestAnimationFrame(function () { actuel.classList.add('rt-in'); }); });
      }, 380);
    }, pause);
  });
})();
