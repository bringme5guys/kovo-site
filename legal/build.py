"""Génère les pages légales des outils Kovo sur bekovo.com.

  python3 legal/build.py

Pour chaque outil (Signalz, Productize, Promote, Price Index) et pour Kovo lui-même :
  /legal/<outil>/cgv/                conditions générales de vente (professionnels, vente sur devis)
  /legal/<outil>/confidentialite/    politique de confidentialité
  /legal/<outil>/cookies/            cookies et stockage local
  /legal/<outil>/mentions-legales/   mentions légales
plus /legal/ (index). Une seule source pour la société : legal/societe.json. Tant qu'un champ manque, il s'affiche
« à compléter » et les pages portent noindex : elles ne doivent pas être publiées en l'état comme définitives.
Gabarit : en-tête et pied de page de confidentialite/index.html, styles du site.
"""
import html
import json
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
S = json.loads((RACINE / "legal" / "societe.json").read_text())
MAJ = S["mise_a_jour"]
EMAIL = S["email"]
MANQUE = []


def champ(cle, libelle):
    v = S.get(cle)
    if v:
        return html.escape(str(v))
    MANQUE.append(cle)
    return f'<mark class="a-completer">[{libelle} à compléter]</mark>'


def editeur():
    morceaux = [champ("raison_sociale", "raison sociale"), champ("forme", "forme juridique")]
    if S.get("capital") is not None:
        morceaux.append(f"au capital de {html.escape(str(S['capital']))}")
    return ", ".join(morceaux)


MAIL = f'<a class="link" href="mailto:{EMAIL}">{EMAIL}</a>'
CONTACT = '<a class="link" href="/contact/">formulaire de contact</a>'

# --- Outils ----------------------------------------------------------------------------------------------------
OUTILS = {
    "signalz": {
        "nom": "Signalz", "domaine": "signalz.fr", "hebergement_site": "ovh",
        "service": "Signalz est un service en ligne d'analyse de marchés : il compare la demande (recherches, tendances) à l'offre "
                   "visible en ligne et présente, marché par marché, des fiches, des indicateurs et des estimations.",
        "donnees_compte": "votre adresse e-mail, votre nom si vous le donnez, vos marchés suivis, statuts, décisions et notes",
        "donnees_specifiques": [
            ("Données de marché", "Signalz lit des données publiques ou agrégées : volumes de recherche, tendances par pays (par exemple "
             "les tendances de recherche Pinterest), pages de résultats et sites présents. Ces données sont regroupées par mot-clé, "
             "pays et période. Elles ne portent pas sur des personnes : nous ne collectons aucune donnée personnelle sur les "
             "utilisateurs de ces plateformes, nous ne les revendons pas et ne publions rien en leur nom."),
        ],
        "cookies": [("signalz_session", "cookie", "garde votre session ouverte après connexion par lien e-mail", "durée de la session"),
                    ("session de connexion", "stockage local", "jeton de connexion du service d'authentification", "jusqu'à la déconnexion"),
                    ("kovo-theme", "stockage local", "votre choix de thème clair ou sombre", "jusqu'à ce que vous l'effaciez")],
        "clauses": [
            ("Nature des informations fournies", "Les volumes, tendances, scores et estimations (probabilité, délai, valeur) sont "
             "calculés à partir de sources externes et de modèles statistiques. Ce sont des aides à la décision, pas des "
             "garanties : l'Éditeur ne garantit ni leur exhaustivité, ni un résultat commercial. Les décisions prises à partir "
             "de Signalz relèvent du Client."),
        ],
    },
    "productize": {
        "nom": "Productize", "domaine": "weproductize.ai", "hebergement_site": "ovh",
        "service": "Productize est un service en ligne de conduite du développement produit, en dix étapes de l'idéation à "
                   "l'apprentissage : cadrage, conception, sourcing et devis fournisseurs, validation, échantillons, "
                   "industrialisation, lancement. Des propositions sont préparées par intelligence artificielle et validées par l'utilisateur.",
        "donnees_compte": "votre adresse e-mail, votre nom, votre organisation, vos projets, fiches produit, cahiers des charges, "
                          "fournisseurs, devis et fichiers que vous y déposez",
        "donnees_specifiques": [
            ("Fournisseurs", "Les coordonnées des fournisseurs que vous enregistrez ou importez servent à leur envoyer, à votre "
             "demande et un envoi à la fois, vos cahiers des charges et demandes de devis. Chaque envoi est fait depuis "
             "Productize au nom de votre organisation, avec votre adresse en réponse. Le suivi d'ouverture d'un lien de cahier "
             "des charges est enregistré pour vous indiquer qu'il a été consulté."),
            ("Intelligence artificielle", "Les contenus nécessaires à une proposition (par exemple la description d'un projet) sont "
             "transmis à un fournisseur de modèles d'intelligence artificielle qui agit comme sous-traitant et ne les utilise pas "
             "pour entraîner ses modèles. Les propositions sont signalées comme telles et validées par une personne."),
            ("Boutiques en ligne", "Si vous connectez une boutique, ses identifiants d'accès sont conservés chiffrés et ne servent "
             "qu'aux publications que vous lancez vous-même."),
        ],
        "cookies": [("session de connexion", "stockage local", "jeton de connexion du service d'authentification", "jusqu'à la déconnexion"),
                    ("kovo-theme", "stockage local", "votre choix de thème clair ou sombre", "jusqu'à ce que vous l'effaciez")],
        "clauses": [
            ("Propositions de l'intelligence artificielle", "Les textes, plans, cahiers des charges et autres contenus proposés "
             "par l'intelligence artificielle sont des projets. Le Client les vérifie avant tout usage, en particulier avant de les "
             "transmettre à un fournisseur ou de les publier."),
            ("Envois et publications", "Les envois aux fournisseurs et les publications sur une boutique en ligne sont faits à "
             "l'initiative du Client, qui choisit les destinataires et reste responsable des contenus envoyés et des engagements "
             "pris envers ses fournisseurs. L'Éditeur n'est pas partie aux relations entre le Client et ses fournisseurs."),
        ],
    },
    "promote": {
        "nom": "Promote", "domaine": "letspromote.eu", "hebergement_site": "ovh",
        "service": "Promote est un service en ligne de préparation du lancement d'un produit : message, textes par canal, visuels, "
                   "plan de campagne et fichiers d'export. Des propositions sont préparées par intelligence artificielle et validées par l'utilisateur.",
        "donnees_compte": "votre adresse e-mail, votre nom, vos produits, textes, visuels, plans et exports",
        "donnees_specifiques": [
            ("Intelligence artificielle", "Les contenus nécessaires à une proposition (fiche produit, message) sont transmis à des "
             "fournisseurs de modèles d'intelligence artificielle (textes et images) qui agissent comme sous-traitants. Les "
             "propositions sont signalées comme telles et validées par une personne."),
            ("Fiches reçues de Productize", "Une fiche produit envoyée depuis Productize n'est importée qu'après acceptation dans "
             "Promote. Les deux services ont des bases distinctes."),
        ],
        "cookies": [("session de connexion", "stockage local", "jeton de connexion du service d'authentification", "jusqu'à la déconnexion"),
                    ("kovo-theme", "stockage local", "votre choix de thème clair ou sombre", "jusqu'à ce que vous l'effaciez")],
        "clauses": [
            ("Préparation sans publication", "Promote prépare des contenus et des plans ; il ne publie rien et n'engage aucune "
             "dépense publicitaire. La publication et les budgets relèvent du Client, qui vérifie les contenus, notamment leur "
             "conformité au droit de la publicité et aux règles des plateformes, avant tout usage."),
            ("Propositions de l'intelligence artificielle", "Les textes et visuels générés sont des projets. L'Éditeur ne garantit "
             "pas qu'ils soient libres de droits de tiers dans tous les cas ; le Client s'assure qu'ils peuvent être utilisés "
             "comme il l'envisage."),
        ],
    },
    "price-index": {
        "nom": "Price Index", "domaine": "priceindex.fr", "hebergement_site": "ovh",
        "service": "Price Index est un service en ligne de suivi des prix : à partir du catalogue du Client, il relève à intervalles "
                   "réguliers les prix affichés publiquement par les concurrents choisis et calcule le positionnement prix du Client.",
        "donnees_compte": "votre adresse e-mail, votre catalogue de produits, vos concurrents suivis, vos validations de "
                          "rapprochements et l'historique des prix relevés",
        "donnees_specifiques": [
            ("Prix relevés", "Price Index relève des prix, disponibilités et noms de vendeurs affichés publiquement par des sites "
             "marchands et des comparateurs de prix. Il ne collecte aucune donnée de compte client sur ces sites et ne vise "
             "aucune personne : les informations relevées concernent des produits et des enseignes."),
        ],
        "cookies": [("pi_session", "cookie", "garde votre session ouverte après connexion", "14 jours"),
                    ("pi-theme", "stockage local", "votre choix de thème clair ou sombre", "jusqu'à ce que vous l'effaciez")],
        "clauses": [
            ("Nature des prix relevés", "Les prix proviennent de pages publiques à la date du relevé. Ils peuvent différer du prix "
             "en vigueur au moment de la consultation (promotion récente, prix réservé à un magasin ou à un programme de "
             "fidélité) et un rapprochement automatique peut être erroné : le Client peut confirmer ou rejeter chaque "
             "rapprochement. L'Éditeur ne garantit pas l'exhaustivité des relevés, ni la couverture de tous les produits ou concurrents."),
            ("Décisions de prix", "Price Index est une aide à la décision. Les prix pratiqués par le Client et leur conformité au "
             "droit de la concurrence et de la consommation relèvent de sa seule responsabilité."),
        ],
    },
}

HEBERGEURS = {
    "ovh": "OVH SAS, 2 rue Kellermann, 59100 Roubaix, France (serveur en France)",
    "github": "GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis",
}
BASES = "Supabase Inc. (base de données et authentification, données stockées dans l'Union européenne, à Paris)"
EMAILS = "un prestataire d'envoi d'e-mails transactionnels"


# --- Pages -----------------------------------------------------------------------------------------------------
def p(*t):
    return "".join(f"<p>{x}</p>" for x in t)


def cgv(o):
    nom = o["nom"]
    blocs = [
        ("1. Objet et champ d'application", p(
            f"Les présentes conditions générales de vente (CGV) régissent la fourniture du service {nom} (le « Service ») par "
            f"{editeur()} (l'« Éditeur ») à ses clients professionnels (le « Client »).",
            "Le Service est réservé aux professionnels agissant dans le cadre de leur activité. Il n'est pas proposé aux consommateurs.")),
        ("2. Description du Service", p(o["service"],
            "Le Service est accessible en ligne, par des comptes nominatifs créés sur invitation de l'Éditeur ou d'un administrateur du Client.")),
        ("3. Documents contractuels", p(
            "Le contrat est formé du devis ou bon de commande accepté par le Client et des présentes CGV. En cas de contradiction, "
            "le devis prévaut sur les CGV. Les conditions générales d'achat du Client ne s'appliquent pas, sauf accord écrit de l'Éditeur.")),
        ("4. Commande", p(
            "Toute commande fait l'objet d'un devis précisant le périmètre (fonctionnalités, nombre d'utilisateurs, volumes), "
            "le prix, la durée et les modalités de paiement. La commande est ferme à la réception du devis signé ou accepté par écrit.")),
        ("5. Prix, facturation et paiement", p(
            "Les prix sont ceux du devis, exprimés en euros hors taxes ; la TVA applicable s'y ajoute. Sauf mention contraire du "
            "devis, les factures sont payables à trente jours à compter de leur date d'émission, par virement.",
            "Tout retard de paiement entraîne de plein droit des pénalités au taux d'intérêt appliqué par la Banque centrale "
            "européenne à son opération de refinancement la plus récente majoré de dix points, ainsi qu'une indemnité forfaitaire "
            "pour frais de recouvrement de quarante euros (articles L.441-10 et D.441-5 du Code de commerce). Après mise en "
            "demeure restée sans effet pendant quinze jours, l'Éditeur peut suspendre l'accès au Service.")),
        ("6. Durée, renouvellement et résiliation", p(
            "La durée et le renouvellement sont fixés par le devis. À défaut, le contrat est conclu pour un mois, renouvelable "
            "tacitement par périodes d'un mois, et chaque partie peut le résilier par écrit (e-mail compris) avec un préavis de trente jours.",
            "En cas de manquement grave de l'autre partie non réparé trente jours après mise en demeure, chaque partie peut résilier "
            "le contrat de plein droit, sans préjudice de dommages et intérêts.")),
        ("7. Accès, comptes et usage", p(
            "Le Client désigne les personnes autorisées et veille à la confidentialité de leurs accès. Il s'interdit toute "
            "utilisation contraire à la loi ou aux présentes CGV, toute tentative d'accès non autorisé, de revente du Service à "
            "des tiers ou de reproduction du Service.")),
        ("8. Données du Client", p(
            "Le Client reste propriétaire des données qu'il fournit ou crée dans le Service. Il peut en demander l'export pendant "
            "la durée du contrat et jusqu'à trente jours après sa fin ; elles sont ensuite supprimées, sauf obligation légale de conservation.",
            "Pour les données personnelles traitées pour le compte du Client, l'Éditeur agit en qualité de sous-traitant au sens "
            "du RGPD : il ne les traite que sur instruction du Client et pour fournir le Service, assure leur sécurité et ne fait "
            "appel qu'à des sous-traitants présentant des garanties suffisantes. Un accord de traitement des données peut être "
            f"signé sur demande à {MAIL}.")),
        ("9. Disponibilité, maintenance et assistance", p(
            "L'Éditeur s'efforce d'assurer l'accès au Service en continu, sous une obligation de moyens. Des interruptions peuvent "
            "survenir pour maintenance, mise à jour ou incident ; l'Éditeur s'efforce de les limiter et d'en prévenir le Client "
            f"quand elles sont prévues. L'assistance est assurée par e-mail à {MAIL}, les jours ouvrés.")),
    ]
    n = 10
    for titre, texte in o["clauses"]:
        blocs.append((f"{n}. {titre}", p(texte)))
        n += 1
    suite = [
        ("Propriété intellectuelle", p(
            "Le Service, ses logiciels, interfaces, marques et contenus restent la propriété de l'Éditeur. Le Client reçoit un droit "
            "d'utilisation personnel, non exclusif et non transférable, pour la durée du contrat et pour ses besoins internes.")),
        ("Responsabilité", p(
            "La responsabilité de l'Éditeur ne peut être engagée qu'en cas de faute prouvée et pour les seuls dommages directs. "
            "Elle est limitée, toutes causes confondues, aux sommes payées par le Client au titre du Service pendant les douze "
            "mois précédant le fait générateur. L'Éditeur n'est pas responsable des dommages indirects tels que perte de chiffre "
            "d'affaires, de bénéfice, de clientèle ou de données dues à un usage non conforme.")),
        ("Confidentialité", p(
            "Chaque partie garde confidentielles les informations de l'autre partie dont elle a connaissance à l'occasion du "
            "contrat, pendant sa durée et trois ans après sa fin.")),
        ("Force majeure", p(
            "Aucune partie n'est responsable d'un manquement dû à un cas de force majeure au sens de l'article 1218 du Code civil.")),
        ("Références", p(
            "Sauf refus écrit du Client, l'Éditeur peut mentionner son nom comme client, sans divulguer aucune donnée du Client.")),
        ("Modification des CGV", p(
            "L'Éditeur peut modifier les CGV. Les nouvelles conditions s'appliquent aux commandes et renouvellements postérieurs à "
            "leur publication ; pour un contrat en cours, elles sont notifiées au Client trente jours avant leur entrée en vigueur.")),
        ("Droit applicable et litiges", p(
            "Les présentes CGV sont soumises au droit français. En cas de litige, les parties recherchent d'abord une solution "
            f"amiable ; à défaut, compétence exclusive est attribuée au tribunal de commerce de {champ('tribunal', 'ville du tribunal')}, "
            "y compris en cas de pluralité de défendeurs ou d'appel en garantie.")),
    ]
    for titre, texte in suite:
        blocs.append((f"{n}. {titre}", texte))
        n += 1
    intro = p(f"Dernière mise à jour : {MAJ}.")
    return f"Conditions générales de vente {nom}", "Conditions générales de vente", intro + "".join(f"<h2>{t}</h2>{c}" for t, c in blocs)


def confidentialite(o):
    nom = o["nom"]
    blocs = [
        ("Responsable du traitement", p(
            f"{editeur()}, {champ('adresse', 'adresse du siège')} (l'« Éditeur »), est responsable des traitements décrits ici. "
            f"Pour toute question ou demande : {MAIL} ou le {CONTACT}.")),
        ("Comptes utilisateurs", p(
            f"Pour vous donner accès à {nom}, nous traitons {o['donnees_compte']}. Base légale : l'exécution du contrat conclu avec "
            "votre organisation. Ces données sont conservées pendant la durée du contrat, puis supprimées dans les trente jours, "
            "sauf obligation légale de conservation.",
            "Les données que votre organisation dépose dans le service (catalogues, projets, contenus) sont traitées pour son compte : "
            "votre organisation en est responsable et l'Éditeur agit en sous-traitant.")),
    ]
    for titre, texte in o["donnees_specifiques"]:
        blocs.append((titre, p(texte)))
    blocs += [
        ("Demandes de démo et messages de contact", p(
            "Quand vous nous écrivez (formulaire de démo ou de contact, e-mail), nous recevons votre nom, votre e-mail, votre "
            "entreprise et votre message. Ils servent uniquement à vous répondre ; base légale : notre intérêt légitime à "
            "répondre aux demandes. Ils sont conservés trois ans après notre dernier échange, puis supprimés.")),
        ("Destinataires et sous-traitants", p(
            "Vos données ne sont ni vendues ni cédées. Elles sont accessibles aux seules personnes de l'Éditeur qui en ont besoin, "
            f"et à des prestataires techniques qui agissent sur nos instructions : hébergement ({HEBERGEURS[o['hebergement_site']]}), "
            f"{BASES}, {EMAILS}" + (", fournisseurs de modèles d'intelligence artificielle" if "Intelligence artificielle" in
                                     [t for t, _ in o["donnees_specifiques"]] else "") + ".",
            "Certains de ces prestataires sont établis hors de l'Union européenne ; les transferts sont alors encadrés par les "
            "clauses contractuelles types de la Commission européenne ou une décision d'adéquation.")),
        ("Sécurité", p(
            "Les échanges sont chiffrés (https), l'accès aux données est limité et journalisé, les secrets d'accès sont conservés "
            "chiffrés, et les bases sont sauvegardées régulièrement.")),
        ("Vos droits", p(
            "Vous pouvez demander l'accès à vos données, leur rectification, leur effacement, leur portabilité, la limitation de "
            f"leur traitement ou vous y opposer, en écrivant à {MAIL}. Nous répondons sous un mois. Vous pouvez aussi adresser une "
            'réclamation à la CNIL (<a class="link" href="https://www.cnil.fr" target="_blank" rel="noopener">cnil.fr</a>).')),
    ]
    intro = p(f"Dernière mise à jour : {MAJ}.",
              f"Cette page explique quelles données personnelles {nom} traite, pourquoi, combien de temps et comment exercer vos droits.")
    return f"Politique de confidentialité {nom}", "Politique de confidentialité", intro + "".join(f"<h2>{t}</h2>{c}" for t, c in blocs)


def cookies(o):
    nom = o["nom"]
    lignes = "".join(f"<tr><td><code>{html.escape(a)}</code></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in o["cookies"])
    corps = p(f"Dernière mise à jour : {MAJ}.",
              f"{nom} n'utilise ni cookie publicitaire, ni mesure d'audience, ni partage avec des réseaux sociaux. Il dépose "
              "seulement les éléments strictement nécessaires au fonctionnement du service et à vos préférences d'affichage, "
              "qui ne demandent pas de consentement préalable (article 82 de la loi Informatique et Libertés).")
    corps += ('<h2>Ce qui est déposé</h2><div class="table-scroll"><table class="legal-table"><thead><tr><th>Nom</th><th>Type</th>'
              f"<th>Rôle</th><th>Durée</th></tr></thead><tbody>{lignes}</tbody></table></div>")
    corps += "<h2>Polices de caractères</h2>" + p(
        "Les polices sont chargées depuis un service de polices en ligne, qui reçoit à cette occasion l'adresse IP de votre "
        "navigateur. Aucun cookie n'est déposé par ce service.")
    corps += "<h2>Gérer ces éléments</h2>" + p(
        "Vous pouvez les effacer à tout moment depuis les réglages de votre navigateur. Effacer la session vous déconnecte ; "
        "effacer la préférence de thème rétablit l'affichage par défaut.")
    return f"Cookies {nom}", "Cookies et stockage local", corps


def mentions(o):
    nom, dom = o["nom"], o["domaine"]
    corps = p(f"Dernière mise à jour : {MAJ}.")
    corps += "<h2>Éditeur</h2>" + p(
        f"Le site {dom} et le service {nom} sont édités par {editeur()}, immatriculée au RCS de "
        f"{champ('rcs_ville', 'ville du RCS')} sous le numéro {champ('siren', 'SIREN')}, dont le siège est situé "
        f"{champ('adresse', 'adresse du siège')}. TVA intracommunautaire : {champ('tva', 'numéro de TVA')}.",
        f"Contact : {MAIL} ou le {CONTACT}.")
    corps += "<h2>Directeur de la publication</h2>" + p(champ("directeur_publication", "nom du directeur de la publication"))
    corps += "<h2>Hébergement</h2>" + p(f"Site et application : {HEBERGEURS[o['hebergement_site']]}.", f"Données : {BASES}.")
    corps += "<h2>Propriété intellectuelle</h2>" + p(
        f"Les marques, logos, textes, interfaces et logiciels de {nom} et de Kovo sont protégés. Toute reproduction sans "
        "autorisation écrite est interdite.")
    corps += "<h2>Documents</h2>" + p(
        f'<a class="link" href="../cgv/">Conditions générales de vente</a> · '
        f'<a class="link" href="../confidentialite/">Politique de confidentialité</a> · '
        f'<a class="link" href="../cookies/">Cookies</a>')
    return f"Mentions légales {nom}", "Mentions légales", corps


PAGES = {"cgv": cgv, "confidentialite": confidentialite, "cookies": cookies, "mentions-legales": mentions}
LIBELLES = {"cgv": "CGV", "confidentialite": "CONFIDENTIALITÉ", "cookies": "COOKIES", "mentions-legales": "MENTIONS LÉGALES"}


def gabarit():
    t = (RACINE / "confidentialite" / "index.html").read_text()
    haut = t[:t.index('<main id="contenu">')]
    bas = t[t.index("</main>") + len("</main>"):]
    bas = bas.replace(' aria-current="page"', "")
    return haut, bas


def ecrire(chemin, titre_page, h1, eyebrow, corps, url, description, brouillon):
    haut, bas = gabarit()
    haut = re.sub(r"<title>.*?</title>", f"<title>{html.escape(titre_page)} — Kovo</title>", haut, flags=re.S)
    haut = re.sub(r'(<meta name="description" content=")[^"]*', rf"\g<1>{html.escape(description)}", haut)
    haut = re.sub(r'(<meta property="og:title" content=")[^"]*', rf"\g<1>{html.escape(titre_page)} — Kovo", haut)
    haut = re.sub(r'(<meta property="og:description" content=")[^"]*', rf"\g<1>{html.escape(description)}", haut)
    haut = re.sub(r'(<meta property="og:url" content=")[^"]*', rf"\g<1>{url}", haut)
    haut = re.sub(r'(<link rel="canonical" href=")[^"]*', rf"\g<1>{url}", haut)
    if brouillon:
        haut = haut.replace("</title>", '</title>\n<meta name="robots" content="noindex">', 1)
    bandeau = ('<p class="brouillon">Document en cours de finalisation : les éléments surlignés sont à compléter.</p>' if brouillon else "")
    main = (f'<main id="contenu">\n  <section class="section section--page">\n    <div class="wrap prose legal">\n'
            f'      <p class="mono eyebrow">{eyebrow}</p>\n      <h1 class="page-title">{html.escape(h1)}</h1>\n'
            f"      {bandeau}{corps}\n    </div>\n  </section>\n</main>")
    chemin.mkdir(parents=True, exist_ok=True)
    (chemin / "index.html").write_text(haut + main + bas)


def page_contact():
    sel = lambda nom, ident, options, lab: (
        f'<div class="field field--full"><label for="f-{ident}">{lab}</label><div class="select"><select id="f-{ident}" name="{nom}">'
        + "".join(f'<option value="{html.escape(v)}">{html.escape(l)}</option>' for v, l in options)
        + '</select><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></div></div>')
    champ_t = lambda nom, lab, typ, auto: (
        f'<div class="field"><label for="f-{nom}">{lab}</label><input id="f-{nom}" name="{nom}" type="{typ}" autocomplete="{auto}" '
        f'required aria-describedby="e-{nom}"><p class="field__err" id="e-{nom}"></p></div>')
    formulaire = (
        '<form class="form" id="contact-form" novalidate>'
        + champ_t("nom", "Nom et prénom", "text", "name") + champ_t("email", "E-mail professionnel", "email", "email")
        + champ_t("entreprise", "Entreprise", "text", "organization")
        + sel("outil", "outil", [("Kovo", "Kovo en général"), ("Signalz", "Signalz"), ("Productize", "Productize"),
                                ("Promote", "Promote"), ("Price Index", "Price Index")], "Outil concerné")
        + sel("sujet", "sujet", [("Question commerciale", "Question commerciale ou devis"), ("Assistance", "Assistance sur un outil"),
                                ("Facturation", "Facturation"), ("Données personnelles", "Données personnelles (exercer vos droits)"),
                                ("Autre", "Autre")], "Sujet")
        + '<div class="field field--full"><label for="f-message">Message</label><textarea id="f-message" name="message" rows="6" '
          'required aria-describedby="e-message"></textarea><p class="field__err" id="e-message"></p></div>'
        + '<div class="hp" aria-hidden="true"><label for="f-site">Site web</label><input id="f-site" name="site_web" type="text" tabindex="-1" autocomplete="off"></div>'
        + '<div class="alert" id="contact-alerte" role="alert" hidden><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
          '<path d="M12 8v5M12 16h.01"/></svg><span></span></div>'
        + '<div class="form__foot"><button class="btn btn--primary" type="submit">Envoyer le message</button>'
          f'<p class="form__note">Votre message est transmis à {EMAIL}. Vos informations servent uniquement à vous répondre '
          '(<a class="link" href="/confidentialite/">confidentialité</a>).</p></div></form>')
    corps = p("Une question sur Signalz, Productize, Promote ou Price Index, une demande de devis, d'assistance ou sur vos données : "
              f"écrivez-nous ici ou directement à {MAIL}. Nous répondons en général sous deux jours ouvrés.") + formulaire
    ecrire(RACINE / "contact", "Contact", "Nous contacter", "KOVO / CONTACT", corps, "https://bekovo.com/contact/",
           "Écrire à l'équipe Kovo : question commerciale, devis, assistance, données personnelles.", False)
    (RACINE / "contact" / "index.html").write_text((RACINE / "contact" / "index.html").read_text()
        .replace('<script src="/assets/site.js" defer></script>', '<script src="/assets/site.js" defer></script>\n<script src="/assets/contact.js" defer></script>'))


def main():
    produits = []
    for cle, o in OUTILS.items():
        for page, fn in PAGES.items():
            MANQUE.clear()
            titre, h1, corps = fn(o)
            url = f"https://bekovo.com/legal/{cle}/{page}/"
            ecrire(RACINE / "legal" / cle / page, titre, f"{h1} — {o['nom']}", f"KOVO / {o['nom'].upper()} / {LIBELLES[page]}",
                   corps, url, f"{h1} du service {o['nom']} ({o['domaine']}).", bool(MANQUE))
        produits.append((cle, o))
    MANQUE.clear()
    liste = "".join(
        f'<h2>{o["nom"]} <span class="muted">· {o["domaine"]}</span></h2><p>' +
        " · ".join(f'<a class="link" href="/legal/{cle}/{pg}/">{lib}</a>' for pg, lib in
                   (("cgv", "Conditions générales de vente"), ("confidentialite", "Confidentialité"), ("cookies", "Cookies"),
                    ("mentions-legales", "Mentions légales"))) + "</p>" for cle, o in produits)
    _ = editeur()
    ecrire(RACINE / "legal", "Informations légales", "Informations légales", "KOVO / INFORMATIONS LÉGALES",
           p(f"Les documents légaux de chaque outil Kovo. Une question : {MAIL} ou le {CONTACT}.") + liste,
           "https://bekovo.com/legal/", "Conditions générales de vente, confidentialité, cookies et mentions légales des outils Kovo.", bool(MANQUE))
    page_contact()
    manquants = sorted({k for k in ("raison_sociale", "forme", "siren", "rcs_ville", "tva", "adresse", "directeur_publication", "tribunal") if not S.get(k)})
    print(f"{len(OUTILS) * len(PAGES) + 1} pages écrites dans legal/." + (f" À compléter dans legal/societe.json : {', '.join(manquants)}." if manquants else " Complètes."))


if __name__ == "__main__":
    main()
