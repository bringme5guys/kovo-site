/* Kovo : bascule jour / nuit, sélecteur d'applications, formulaire de démo. Partagé par / et /demo/. */
(function () {
  // Point d'envoi des demandes de démo
  var DEMO_ENDPOINT = 'https://rccdtwbbhkefsbakkcvq.supabase.co/functions/v1/demande-demo-kovo';

  /* Bascule jour / nuit */
  var html = document.documentElement;
  var toggle = document.getElementById('theme-toggle');
  var meta = document.querySelector('meta[name="theme-color"]');
  function apply(theme) {
    var clair = theme === 'light';
    html.setAttribute('data-theme', clair ? 'light' : 'dark');
    html.style.colorScheme = clair ? 'light' : 'dark';
    meta.setAttribute('content', clair ? '#F6F7F9' : '#0C0D0F');
    toggle.setAttribute('aria-label', clair ? 'Passer en thème sombre' : 'Passer en thème clair');
    toggle.title = toggle.getAttribute('aria-label');
  }
  apply(html.getAttribute('data-theme'));
  toggle.addEventListener('click', function () {
    var next = html.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    apply(next);
    try { localStorage.setItem('kovo-theme', next); } catch (e) { /* stockage indisponible */ }
  });

  /* Sélecteur d'applications : fermeture par Échap et clic extérieur */
  var sw = document.querySelector('.switcher');
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && sw.open) { sw.open = false; sw.querySelector('summary').focus(); }
  });
  document.addEventListener('click', function (e) { if (sw.open && !sw.contains(e.target)) sw.open = false; });

  /* Formulaire de démo (accueil et page /demo/) */
  var panel = document.getElementById('demo-panel');
  if (!panel) return;
  var FORM_HTML = [
    '<form class="form" id="demo-form" novalidate>',
    '<div class="field">',
    '<label for="f-nom">Nom et prénom</label>',
    '<input id="f-nom" name="nom" type="text" autocomplete="name" required aria-describedby="e-nom">',
    '<p class="field__err" id="e-nom"></p>',
    '</div>',
    '<div class="field">',
    '<label for="f-email">E-mail professionnel</label>',
    '<input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required aria-describedby="e-email">',
    '<p class="field__err" id="e-email"></p>',
    '</div>',
    '<div class="field">',
    '<label for="f-entreprise">Entreprise</label>',
    '<input id="f-entreprise" name="entreprise" type="text" autocomplete="organization" required aria-describedby="e-entreprise">',
    '<p class="field__err" id="e-entreprise"></p>',
    '</div>',
    '<div class="field">',
    '<label for="f-fonction">Fonction <span class="opt">(facultatif)</span></label>',
    '<input id="f-fonction" name="fonction" type="text" autocomplete="organization-title">',
    '</div>',
    '<div class="field field--full">',
    '<label for="f-outil">Quel outil vous intéresse ? <span class="opt">(facultatif)</span></label>',
    '<div class="select">',
    '<select id="f-outil" name="outil">',
    '<option value="">Je ne sais pas encore</option>',
    '<option value="Signalz">Signalz</option>',
    '<option value="Productize">Productize</option>',
    '<option value="Promote">Promote</option>',
    '<option value="Price Index">Price Index</option>',
    '<option value="MediaInsight">MediaInsight</option>',
    '<option value="Plusieurs outils">Plusieurs outils</option>',
    '</select>',
    '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    '</div>',
    '</div>',
    '<div class="field field--full">',
    '<label for="f-message">Message <span class="opt">(facultatif)</span></label>',
    '<textarea id="f-message" name="message" rows="4"></textarea>',
    '</div>',
    '<div class="hp" aria-hidden="true">',
    '<label for="f-site">Site web</label>',
    '<input id="f-site" name="site_web" type="text" tabindex="-1" autocomplete="off">',
    '</div>',
    '<div class="alert" id="form-alert" role="alert" hidden><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg><span></span></div>',
    '<div class="form__foot">',
    '<button class="btn btn--primary" type="submit" id="form-submit">Demander une démo</button>',
    '<p class="form__note">Vos informations servent uniquement à répondre à votre demande.</p>',
    '</div>',
    '</form>'
  ].join('');
  panel.innerHTML = FORM_HTML;
  try {   // lien depuis un outil (ex. priceindex.fr/... -> /demo/?outil=price-index) : outil présélectionné
    var o = new URLSearchParams(location.search).get('outil');
    var OUTILS = { 'signalz': 'Signalz', 'productize': 'Productize', 'promote': 'Promote', 'price-index': 'Price Index', 'mediainsight': 'MediaInsight' };
    o = o || panel.getAttribute('data-outil');
    if (o && OUTILS[o]) document.getElementById('f-outil').value = OUTILS[o];
  } catch (e) {}
  var form = document.getElementById('demo-form');
  var alertBox = document.getElementById('form-alert');
  var submit = document.getElementById('form-submit');
  var EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  var rules = [
    { id: 'f-nom', err: 'e-nom', test: function (v) { return v.length >= 2; }, msg: 'Indiquez votre nom et votre prénom.' },
    { id: 'f-email', err: 'e-email', test: function (v) { return EMAIL.test(v); }, msg: 'Indiquez une adresse e-mail valide, par exemple prenom@entreprise.fr.' },
    { id: 'f-entreprise', err: 'e-entreprise', test: function (v) { return v.length >= 2; }, msg: 'Indiquez le nom de votre entreprise.' }
  ];
  function setErr(r, on) {
    var input = document.getElementById(r.id);
    input.setAttribute('aria-invalid', on ? 'true' : 'false');
    document.getElementById(r.err).textContent = on ? r.msg : '';
  }
  rules.forEach(function (r) {
    document.getElementById(r.id).addEventListener('input', function (e) {
      if (e.target.getAttribute('aria-invalid') === 'true' && r.test(e.target.value.trim())) setErr(r, false);
    });
  });
  function showAlert(text) {
    alertBox.querySelector('span').textContent = text;
    alertBox.hidden = false;
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    alertBox.hidden = true;
    var first = null;
    rules.forEach(function (r) {
      var ok = r.test(document.getElementById(r.id).value.trim());
      setErr(r, !ok);
      if (!ok && !first) first = document.getElementById(r.id);
    });
    if (first) { first.focus(); return; }

    var v = function (n) { return (form.elements[n].value || '').trim(); };
    var body = {
      nom: v('nom'), email: v('email'), entreprise: v('entreprise'), fonction: v('fonction'),
      secteur: v('outil'), message: v('message'), source: panel.getAttribute('data-source') || 'bekovo.com', site_web: form.elements['site_web'].value
    };
    submit.disabled = true;
    submit.textContent = 'Envoi en cours…';
    fetch(DEMO_ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (res) {
        if (res.status === 429) throw { kind: 'rate' };
        return res.json().catch(function () { return {}; }).then(function (data) {
          if (!res.ok || !data || data.ok !== true) throw { kind: 'server' };
        });
      })
      .then(function () {
        panel.innerHTML = '<div class="thanks" tabindex="-1" role="status">' +
          '<h3><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>Merci, votre demande est bien envoyée.</h3>' +
          '<p>Nous revenons vers vous à l\'adresse indiquée. Pour toute précision, écrivez-nous à <a class="link" href="mailto:hello@bekovo.com">hello@bekovo.com</a>.</p></div>';
        panel.querySelector('.thanks').focus();
      })
      .catch(function (err) {
        if (err && err.kind === 'rate') showAlert('Trop de demandes en peu de temps. Réessayez plus tard, ou écrivez-nous à hello@bekovo.com.');
        else showAlert('L\'envoi n\'a pas abouti. Réessayez dans un instant, ou écrivez-nous à hello@bekovo.com.');
        submit.disabled = false;
        submit.textContent = 'Demander une démo';
      });
  });
})();
