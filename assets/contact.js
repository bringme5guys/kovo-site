// Formulaire de contact Kovo (/contact/) : envoyé à l'équipe (hello@bekovo.com) par la même fonction que les demandes
// de démo, avec la mention « contact », l'outil concerné et le sujet. L'outil est présélectionné par ?outil=.
(function () {
  var ENDPOINT = 'https://rccdtwbbhkefsbakkcvq.supabase.co/functions/v1/demande-demo-kovo';
  var form = document.getElementById('contact-form');
  if (!form) return;
  var OUTILS = { 'signalz': 'Signalz', 'productize': 'Productize', 'promote': 'Promote', 'price-index': 'Price Index' };
  try {
    var o = new URLSearchParams(location.search).get('outil');
    if (o && OUTILS[o]) form.elements.outil.value = OUTILS[o];
  } catch (e) {}
  var EMAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  var regles = [
    ['nom', function (v) { return v.length >= 2; }, 'Indiquez votre nom et votre prénom.'],
    ['email', function (v) { return EMAIL.test(v); }, 'Indiquez une adresse e-mail valide, par exemple prenom@entreprise.fr.'],
    ['entreprise', function (v) { return v.length >= 2; }, 'Indiquez le nom de votre entreprise.'],
    ['message', function (v) { return v.length >= 10; }, 'Écrivez votre message (dix caractères au moins).']
  ];
  var alerte = document.getElementById('contact-alerte');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    alerte.hidden = true;
    var premier = null;
    regles.forEach(function (r) {
      var champ = form.elements[r[0]], ok = r[1](champ.value.trim());
      champ.setAttribute('aria-invalid', ok ? 'false' : 'true');
      document.getElementById('e-' + r[0]).textContent = ok ? '' : r[2];
      if (!ok && !premier) premier = champ;
    });
    if (premier) { premier.focus(); return; }
    var v = function (n) { return (form.elements[n].value || '').trim(); };
    var corps = {
      nom: v('nom'), email: v('email'), entreprise: v('entreprise'), fonction: 'Contact : ' + v('sujet'),
      secteur: v('outil') || 'Kovo', message: '[Message de contact] ' + v('sujet') + '\n\n' + v('message'),
      source: 'contact', type: 'contact', site_web: form.elements.site_web.value
    };
    var bouton = form.querySelector('button[type="submit"]');
    bouton.disabled = true; bouton.textContent = 'Envoi en cours…';
    fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) })
      .then(function (r) {
        if (r.status === 429) throw { k: 'rafale' };
        return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok || !d || d.ok !== true) throw { k: 'serveur' }; });
      })
      .then(function () {
        form.outerHTML = '<div class="thanks" tabindex="-1" role="status"><h2>Message envoyé</h2><p>Merci, nous vous répondons ' +
          'à l\'adresse indiquée, en général sous deux jours ouvrés.</p></div>';
        var t = document.querySelector('.thanks'); if (t) t.focus();
      })
      .catch(function (x) {
        bouton.disabled = false; bouton.textContent = 'Envoyer le message';
        alerte.querySelector('span').textContent = x && x.k === 'rafale'
          ? 'Trop de messages en peu de temps. Réessayez dans une heure ou écrivez à hello@bekovo.com.'
          : 'L\'envoi n\'a pas abouti. Réessayez ou écrivez directement à hello@bekovo.com.';
        alerte.hidden = false;
      });
  });
})();
