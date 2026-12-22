"""Build fr/index.html from index.html (English) and add the EN/FR switch to both."""
import re, pathlib
root = pathlib.Path('/home/claude/site')
en = (root / 'index.html').read_text(encoding='utf-8')

# ---------- language switch shared by both pages ----------
SW_CSS = '.lang{flex:none;display:flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;padding:0 12px;border-radius:999px;border:1px solid var(--line);text-decoration:none;font-weight:600;font-size:14px;color:var(--ink);background:var(--bg)}\n.lang:hover{border-color:var(--accent);color:var(--accent)}\n'
NAV_CTA = '<a class="cta" href="#contact">Start a project</a>'

def add_switch(s, href, label, title, hreflang):
    if '.lang{' not in s:
        s = s.replace('.cta{flex:none;', SW_CSS + '.cta{flex:none;', 1)
    link = f'<a class="lang" href="{href}" hreflang="{hreflang}" lang="{hreflang}" title="{title}">{label}</a>'
    s = re.sub(r'<a class="lang"[^>]*>[^<]*</a>', '', s)
    return s

def head_alts(s):
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', s)
    alts = ('<link rel="alternate" hreflang="en" href="https://kouteiba97.github.io/">\n'
            '<link rel="alternate" hreflang="fr" href="https://kouteiba97.github.io/fr/">\n')
    return s.replace('<link rel="preconnect"', alts + '<link rel="preconnect"', 1)

# English page: switch to FR
en2 = add_switch(en, 'fr/index.html', 'FR', 'Version française', 'fr')
en2 = en2.replace(NAV_CTA, '<a class="lang" href="fr/index.html" hreflang="fr" lang="fr" title="Version française">FR</a>' + NAV_CTA, 1)
en2 = head_alts(en2)
assert en2.count('class="lang"') == 1
(root / 'index.html').write_text(en2, encoding='utf-8')

# ---------- French page ----------
fr = en2
PAIRS = [
 ('<html lang="en">', '<html lang="fr">'),
 ('<title>Ahmed Kouteiba portfolio</title>', '<title>Portfolio d\'Ahmed Kouteiba</title>'),
 ('content="Ahmed Kouteiba, software engineer in Algiers. Web, mobile and desktop products in Arabic, French and English. Open to remote projects."',
  'content="Ahmed Kouteiba, ingénieur logiciel à Alger. Produits web, mobiles et desktop en arabe, en français et en anglais. Disponible pour des projets à distance."'),
 ('<meta property="og:url" content="https://kouteiba97.github.io/">', '<meta property="og:url" content="https://kouteiba97.github.io/fr/">'),
 ('content="Ahmed Kouteiba · Software engineer"', 'content="Ahmed Kouteiba · Ingénieur logiciel"'),
 ('content="Web, mobile and desktop products in Arabic, French and English. Two live products, real screenshots of every build. Open to remote projects."',
  'content="Produits web, mobiles et desktop en arabe, en français et en anglais. Deux produits en ligne et des captures réelles de chaque projet. Disponible pour des projets à distance."'),
 ('content="Portfolio of a software engineer who builds web, mobile and desktop products in Arabic, French and English. Visitors see a profile card and real screens of two live products first, then every project with screenshot galleries that open full size, the step-by-step way of working, education and contact details. Bright white design with a light glacier landscape, browser and phone frames, frosted glass panels and gentle scroll animations, like a modern personal site or online CV."',
  'content="Portfolio en français d\'un ingénieur logiciel qui conçoit des produits web, mobiles et desktop en arabe, en français et en anglais. On y voit une carte de profil, les écrans réels de deux produits en ligne, chaque projet avec une galerie de captures, la méthode de travail, le parcours et le contact. Design blanc lumineux avec un paysage de glacier et des animations douces, comme un CV en ligne moderne."'),
 # nav
 ('aria-label="Ahmed Kouteiba, back to top"', 'aria-label="Ahmed Kouteiba, retour en haut"'),
 ('<nav class="links" aria-label="Sections"><a href="#live">Live work</a><a href="#work">Projects</a><a href="#approach">Approach</a><a href="#about">About</a><a href="#contact">Contact</a></nav>',
  '<nav class="links" aria-label="Sections"><a href="#live">En ligne</a><a href="#work">Projets</a><a href="#approach">Méthode</a><a href="#about">Parcours</a><a href="#contact">Contact</a></nav>'),
 ('<a class="lang" href="fr/index.html" hreflang="fr" lang="fr" title="Version française">FR</a>',
  '<a class="lang" href="../index.html" hreflang="en" lang="en" title="English version">EN</a>'),
 ('<a class="cta" href="#contact">Start a project</a>', '<a class="cta" href="#contact">Lancer un projet</a>'),
 # hero
 ('<h1>Software that runs businesses, built in Arabic, French and English.</h1>',
  '<h1>Des logiciels qui font tourner les entreprises, en arabe, en français et en anglais.</h1>'),
 ("<p class=\"sub\">I'm Ahmed Kouteiba, a product manager and software engineer. I take products from a blank page to launch: the product decisions, the UX and interface design, the architecture and the build.</p>",
  "<p class=\"sub\">Je suis Ahmed Kouteiba, product manager et ingénieur logiciel. J'emmène un produit de la page blanche jusqu'au lancement : les décisions produit, l'UX et le design d'interface, l'architecture et le développement.</p>"),
 ('<a class="btn main" href="#live">See the live products</a><a class="btn ghost" href="#contact">Get in touch</a>',
  '<a class="btn main" href="#live">Voir les produits en ligne</a><a class="btn ghost" href="#contact">Me contacter</a>'),
 ('<span>Product manager &amp; software engineer</span><span>Algiers, Algeria · GMT+1</span><span class="av">Open to remote projects</span>',
  '<span>Product manager et ingénieur logiciel</span><span>Alger, Algérie · GMT+1</span><span class="av">Disponible pour des projets à distance</span>'),
 ('<div><strong>2 live</strong><span>products in production</span></div>', '<div><strong>2 en ligne</strong><span>produits en production</span></div>'),
 ('<span>products designed and built</span>', '<span>produits conçus et développés</span>'),
 ("<div><strong>Master's</strong><span>STIC, five years</span></div>", '<div><strong>Master</strong><span>STIC, cinq ans</span></div>'),
 ('<span>right-to-left done properly</span>', '<span>arabe de droite à gauche, bien fait</span>'),
 ('aria-label="Screens of TopDoc and Bayan Library"', 'aria-label="Écrans de TopDoc et de Bayan Library"'),
 ('aria-label="Open the TopDoc screens"', 'aria-label="Ouvrir les écrans de TopDoc"'),
 ('alt="TopDoc home page for residency exam preparation"', 'alt="Page d\'accueil de TopDoc, préparation au résidanat"'),
 ('aria-label="Open the Bayan Library screens"', 'aria-label="Ouvrir les écrans de Bayan Library"'),
 ('alt="Bayan Library store home on a phone, in Arabic"', 'alt="Accueil de la boutique Bayan Library sur téléphone, en arabe"'),
 ('<p class="note">Real screens from <a href="https://topdocdz.com">topdocdz.com</a> and <a href="https://maktabat-albayan.com">maktabat-albayan.com</a>, both live today. Tap any screen to see more.</p>',
  '<p class="note">Écrans réels de <a href="https://topdocdz.com">topdocdz.com</a> et <a href="https://maktabat-albayan.com">maktabat-albayan.com</a>, tous deux en ligne aujourd\'hui. Touchez un écran pour en voir plus.</p>'),
 # live
 ('<h2 class="rv">Two products already in daily use</h2>', '<h2 class="rv">Deux produits déjà utilisés au quotidien</h2>'),
 ('Both run in production with real users, orders and subscriptions. For each one I led the product, designed the interface and shipped the build.',
  "Les deux tournent en production avec de vrais utilisateurs, de vraies commandes et de vrais abonnements. Pour chacun, j'ai piloté le produit, conçu l'interface et livré le développement."),
 ('Continue to all projects ↓', 'Voir tous les projets ↓'),
 # work
 ('<h2 class="rv">Every project, at a glance</h2>', "<h2 class=\"rv\">Tous les projets, d'un coup d'œil</h2>"),
 ('Health, education, retail, beauty, food production, travel, sport and trade. Every product here was scoped and designed by me; some client names are left out until the client agrees.',
  "Santé, éducation, commerce, beauté, agroalimentaire, voyage, sport et import. J'ai défini et conçu chaque produit présenté ici ; certains noms de clients sont omis tant que le client n'a pas donné son accord."),
 ('Also in the works: a car rental platform for an agency in Algeria, with a public site, an owner dashboard and printable contracts.', "Également en cours : une plateforme de location de voitures pour une agence en Algérie, avec un site public, un tableau de bord gérant et des contrats imprimables."),
 ('Continue to how I work ↓', 'Voir ma méthode ↓'),
 # approach
 ('<h2 class="rv">A clear path from idea to release</h2>', "<h2 class=\"rv\">Un chemin clair de l'idée à la mise en ligne</h2>"),
 ('Every product goes through the same six steps, so you always know what comes next, what it costs and what you will get.',
  "Chaque produit passe par les mêmes six étapes : vous savez toujours ce qui vient ensuite, ce que cela coûte et ce que vous obtiendrez."),
 ('<h3>What I decide</h3></summary><ul><li>Scope, user roles, permissions and the data model</li><li>The stack, matched to the product rather than habit</li><li>The design system, including right-to-left layouts</li><li>Security rules such as row-level access and rate limits</li><li>What ships in version 1 and what waits</li></ul>',
  "<h3>Ce que je décide</h3></summary><ul><li>Le périmètre, les rôles, les permissions et le modèle de données</li><li>La stack, choisie pour le produit et non par habitude</li><li>Le design system, mises en page de droite à gauche comprises</li><li>Les règles de sécurité, comme l'accès par ligne et la limitation de débit</li><li>Ce qui sort en version 1 et ce qui attend</li></ul>"),
 ('<h3>What you get</h3></summary><ul><li>A fixed scope and price, paid in milestones</li><li>A written spec before any code</li><li>A change log you can read, phase by phase</li><li>Testing on desktop, tablet and phone, in every language</li><li>Contracts and documents in Arabic, French or English</li></ul>',
  '<h3>Ce que vous obtenez</h3></summary><ul><li>Un périmètre et un prix fixes, payés par étapes</li><li>Un cahier des charges écrit avant toute ligne de code</li><li>Un journal des modifications lisible, phase par phase</li><li>Des tests sur ordinateur, tablette et téléphone, dans chaque langue</li><li>Des contrats et documents en arabe, en français ou en anglais</li></ul>'),
 ('Continue to background ↓', 'Voir mon parcours ↓'),
 # about
 ('<h2 class="rv">From a blank page to a product people use</h2>', "<h2 class=\"rv\">De la page blanche à un produit qu'on utilise</h2>"),
 ("I lead products end to end: I learn the business, define the scope, design the screens and the design system, plan the architecture and ship. Every product on this page was taken from idea to release this way. Since 2023 I have also been deputy manager at a meat processing company, so I build around how a business really runs.",
  "Je pilote les produits de bout en bout : je comprends le métier, je définis le périmètre, je conçois les écrans et le design system, je planifie l'architecture et je livre. Chaque produit de cette page est passé de l'idée à la mise en ligne de cette façon. Depuis 2023, je suis aussi directeur adjoint dans une entreprise de transformation de viande, alors je construis autour du fonctionnement réel d'une entreprise."),
 ("<small>2016 to 2021</small><h3>Master's, Systèmes et technologies de l'information et de la communication</h3><p>Five years of study in information systems and software.</p>",
  "<small>2016 à 2021</small><h3>Master, Systèmes et technologies de l'information et de la communication</h3><p>Cinq ans d'études en systèmes d'information et logiciel.</p>"),
 ('<small>2023 to now</small><h3>Deputy manager, meat processing company</h3><p>Day-to-day operations and production planning for a food manufacturer in Algeria.</p>',
  "<small>2023 à aujourd'hui</small><h3>Directeur adjoint, transformation de viande</h3><p>Opérations quotidiennes et planification de la production pour un industriel agroalimentaire en Algérie.</p>"),
 ('<small>2026 to now</small><h3>Independent product studio</h3><p>Two products live, ten more designed and built, for clients in Algeria and Dubai.</p>',
  "<small>2026 à aujourd'hui</small><h3>Studio produit indépendant</h3><p>Deux produits en ligne et dix autres conçus et développés, pour des clients en Algérie et à Dubaï.</p>"),
 ('Continue to contact ↓', 'Passer au contact ↓'),
 # contact
 ("<h2>Let's build something steady.</h2><p>Tell me what the product should do, who uses it and which languages it needs. You get a written scope and a fixed price before any work starts.</p>",
  "<h2>Construisons quelque chose de solide.</h2><p>Dites-moi ce que le produit doit faire, qui l'utilise et dans quelles langues. Vous recevez un périmètre écrit et un prix fixe avant le début du travail.</p>"),
 ('>Message me on LinkedIn</a>', '>Écrivez-moi sur LinkedIn</a>'),
 ('<div><b>Based in</b><span>Algiers, Algeria · GMT+1</span></div>', '<div><b>Basé à</b><span>Alger, Algérie · GMT+1</span></div>'),
 ('<div><b>Works with</b><span>Remote clients, fixed scope</span></div>', '<div><b>Travaille avec</b><span>Des clients à distance, au forfait</span></div>'),
 ('<div><b>Languages</b><span>Arabic, French, English</span></div>', '<div><b>Langues</b><span>Arabe, français, anglais</span></div>'),
 # lightbox + footer
 ('aria-label="Close">✕</button>', 'aria-label="Fermer">✕</button>'),
 ('<button type="button" id="lbp">← Previous</button><button type="button" id="lbnx">Next →</button>', '<button type="button" id="lbp">← Précédent</button><button type="button" id="lbnx">Suivant →</button>'),
 ('<span>Designed and engineered by Ahmed Kouteiba</span>', '<span>Conçu et développé par Ahmed Kouteiba</span>'),
 # script: feature cards
 ('t:"Exam-prep platform for Algerian medical students preparing the residency exam (résidanat).",r:[["Students","Courses, past papers, practice MCQs, mock exams and spaced-repetition study cycles"],["Business","Subscriptions, teacher accounts, live sessions and a Telegram bot"],["Engineering","NestJS API with 50 Prisma models on PostgreSQL, Next.js apps, Cloudflare R2, cookie-based sign-in with refresh rotation"]]',
  't:"Plateforme de préparation au résidanat pour les étudiants en médecine algériens.",r:[["Étudiants","Cours, annales, QCM d\'entraînement, examens blancs et cycles de révision espacée"],["Business","Abonnements, comptes enseignants, sessions live et bot Telegram"],["Technique","API NestJS avec 50 modèles Prisma sur PostgreSQL, applications Next.js, Cloudflare R2, connexion par cookies avec rotation des jetons"]]'),
 ('t:"Arabic-first online bookstore with delivery across Algeria and cash on delivery.",r:[["Customers","Cart, delivery or shop pickup, order tracking and push alerts"],["Owner","Orders, counter sales, expenses, reports, Telegram alerts and a daily digest"],["Engineering","NestJS and PostgreSQL API, React web apps, two Flutter apps, automatic Facebook and Instagram posting"]]',
  't:"Librairie en ligne pensée d\'abord en arabe, avec livraison dans toute l\'Algérie et paiement à la livraison.",r:[["Clients","Panier, livraison ou retrait en boutique, suivi de commande et notifications"],["Gérant","Commandes, ventes au comptoir, dépenses, rapports, alertes Telegram et résumé quotidien"],["Technique","API NestJS et PostgreSQL, applications web React, deux applications Flutter, publication automatique sur Facebook et Instagram"]]'),
 # galleries
 ('"What students get: courses, past papers, MCQs, live sessions"', '"Ce que reçoivent les étudiants : cours, annales, QCM, sessions live"'),
 ('"Home page, live at topdocdz.com"', '"Page d\'accueil, en ligne sur topdocdz.com"'),
 ('"Plans: free trial, free MCQ cycle, full access"', '"Offres : essai gratuit, cycle QCM gratuit, accès complet"'),
 ('"Free preview lessons before subscribing"', '"Leçons gratuites avant de s\'abonner"'),
 ('"Why students sign up, and three steps to start"', '"Pourquoi les étudiants s\'inscrivent, et trois étapes pour commencer"'),
 ('"Most requested books, with stock status"', '"Livres les plus demandés, avec disponibilité"'),
 ('"Store home, Arabic first"', '"Accueil de la boutique, en arabe"'),
 ('"The store on a phone"', '"La boutique sur téléphone"'),
 ('"Search results on a phone"', '"Résultats de recherche sur téléphone"'),
 ('"Book page with ordering"', '"Fiche livre avec commande"'),
 ('"Owner dashboard: revenue, orders, conversion"', '"Tableau de bord du gérant : chiffre d\'affaires, commandes, conversion"'),
 ('"Orders with status and delivery area"', '"Commandes avec statut et zone de livraison"'),
 ('"Posts generated for Facebook and Instagram"', '"Publications générées pour Facebook et Instagram"'),
 ('"Owner dashboard on a phone"', '"Tableau de bord du gérant sur téléphone"'),
 ('"Welcome screen"', '"Écran d\'accueil"'),
 ('"Home: prescriptions, certificates, calculators, pregnancy"', '"Accueil : ordonnances, certificats, calculateurs, grossesse"'),
 ('"Onboarding by role: doctor, resident, student"', '"Inscription par profil : médecin, résident, étudiant"'),
 ('"Identity check with national ID card or passport"', '"Vérification d\'identité par carte nationale ou passeport"'),
 ('"Profile, subscription and verification"', '"Profil, abonnement et vérification"'),
 ('"Settings: theme, French or English"', '"Réglages : thème, français ou anglais"'),
 ('"Dashboard: revenue, outstanding, overdue, pipeline"', '"Tableau de bord : chiffre d\'affaires, impayés, retards, pipeline"'),
 ('"Leads board by stage"', '"Prospects par étape"'),
 ('"Clients with status and outstanding balance"', '"Clients avec statut et solde dû"'),
 ('"Invoice with payments and scheduled reminders"', '"Facture avec paiements et relances programmées"'),
 ('"Reports: collected versus invoiced, win rate, ageing"', '"Rapports : encaissé contre facturé, taux de conversion, ancienneté des créances"'),
 ('dubai:{n:"Property inspection platform",', 'dubai:{n:"Plateforme d\'inspection immobilière",'),
 ('"Home page with published prices"', '"Page d\'accueil avec prix affichés"'),
 ('"The same page in Arabic, right to left"', '"La même page en arabe, de droite à gauche"'),
 ('"Pricing and what the service does not cover"', '"Tarifs et ce que le service ne couvre pas"'),
 ('"Two-step inspection request"', '"Demande d\'inspection en deux étapes"'),
 ('"Admin call queue ordered by deadline"', '"File d\'appels de l\'admin, triée par échéance"'),
 ('"Admin console in Arabic"', '"Console d\'administration en arabe"'),
 ('"Sample inspection report (illustrative content)"', '"Exemple de rapport d\'inspection (contenu illustratif)"'),
 ('"Home page, live on Vercel"', '"Page d\'accueil, en ligne sur Vercel"'),
 ('"Services with published prices"', '"Prestations avec prix affichés"'),
 ('"Bridal packages"', '"Forfaits mariée"'),
 ('"Full price list with search"', '"Carte complète des tarifs avec recherche"'),
 ('"The same site in Arabic, right to left"', '"Le même site en arabe, de droite à gauche"'),
 ('"Services in Arabic"', '"Prestations en arabe"'),
 ('"Booking, step 1: choose a service or a gown fitting"', '"Réservation, étape 1 : choisir une prestation ou un essai de robe"'),
 ('"Booking, step 3: date and time"', '"Réservation, étape 3 : date et heure"'),
 ('"Production calculation from available casing"', '"Calcul de production à partir du boyau disponible"'),
 ('"Shopping list of ingredients that will run short"', '"Liste d\'achats des ingrédients qui vont manquer"'),
 ('"Printable A4 production sheet"', '"Fiche de production A4 imprimable"'),
 ('"Production statistics"', '"Statistiques de production"'),
 ('"Dark mode"', '"Mode sombre"'),
 ('"Landing page"', '"Page d\'accueil"'),
 ('"Company dashboard"', '"Tableau de bord entreprise"'),
 ('"Recruitment analytics"', '"Statistiques de recrutement"'),
 ('"Messages between companies and candidates"', '"Messages entre entreprises et candidats"'),
 ('"Student dashboard"', '"Tableau de bord étudiant"'),
 ('"Sign-up by profile: student, company, university"', '"Inscription par profil : étudiant, entreprise, université"'),
 ('"Home: search the marketplace, doors for importers and traders"', '"Accueil : recherche dans la place de marché, accès importateurs et commerçants"'),
 ('"Marketplace with filters"', '"Place de marché avec filtres"'),
 ('"Product page with the seller\'s record"', '"Fiche produit avec l\'historique du vendeur"'),
 ('"Compliance checker: can I import this?"', '"Vérificateur de conformité : puis-je importer ceci ?"'),
 ('"Importer home: next trip and demand"', '"Accueil importateur : prochain voyage et demande"'),
 ('"Trader home: offers and decisions"', '"Accueil commerçant : offres et décisions"'),
 ('"Records and ledger"', '"Historique et registre"'),
 ('"Admin console: verification requests"', '"Console admin : demandes de vérification"'),
 ('n:"Akadimia · football academies"', 'n:"Akadimia · académies de football"'),
 ('"Welcome and language choice"', '"Accueil et choix de la langue"'),
 ('"Coach home: today\'s sessions and attendance"', '"Accueil entraîneur : séances du jour et présences"'),
 ('"Monthly fees: paid, due and late"', '"Cotisations du mois : payées, dues et en retard"'),
 ('"Academy setup: name, logo and age groups"', '"Configuration de l\'académie : nom, logo et catégories"'),
 ('"Group schedule and players"', '"Planning du groupe et joueurs"'),
 ('"Parent invitation by SMS"', '"Invitation des parents par SMS"'),
 # projects
 ('a:"Health",t:"Clinical tools for doctors, residents and medical students, in French and English.",d:"Flutter app for iOS and Android, Next.js admin with two-step sign-in and a NestJS API in one monorepo. Calculator results are checked against shared test vectors in TypeScript and Dart."',
  'a:"Santé",t:"Outils cliniques pour médecins, résidents et étudiants en médecine, en français et en anglais.",d:"Application Flutter pour iOS et Android, administration Next.js avec double authentification et API NestJS dans un seul monorepo. Les résultats des calculateurs sont vérifiés par des jeux de tests partagés en TypeScript et en Dart."'),
 ('t:"A CRM for independent developers, in English, French and Arabic.",d:"Leads, projects, quotes, invoices with reminders, payments, expenses and profit reports. Teams and roles, two-step login, audit log, tested in 3 languages and 2 themes."',
  't:"Un CRM pour développeurs indépendants, en anglais, en français et en arabe.",d:"Prospects, projets, devis, factures avec relances, paiements, dépenses et rapports de rentabilité. Équipes et rôles, double authentification, journal d\'audit, testé en 3 langues et 2 thèmes."'),
 ('n:"Property inspection platform",a:"Real estate · Dubai client",t:"Bilingual English and Arabic site and admin console for an inspection firm.",d:"Two-step service request flow feeding an admin call queue, right-to-left Arabic throughout, Row Level Security and rate limiting."',
  'n:"Plateforme d\'inspection immobilière",a:"Immobilier · client à Dubaï",t:"Site bilingue anglais-arabe et console d\'administration pour un cabinet d\'inspection.",d:"Demande en deux étapes qui alimente une file d\'appels côté admin, arabe de droite à gauche partout, Row Level Security et limitation de débit."'),
 ('a:"Food production",t:"Offline Windows app that plans raw materials for a cured-meat producer.",d:"Enter the casing available and it calculates cutters, finished product, kilograms of each ingredient and a shopping list of what will run short. Backups and Excel export."',
  'a:"Agroalimentaire",t:"Application Windows hors ligne qui planifie les matières premières d\'un producteur de charcuterie.",d:"On saisit le boyau disponible et elle calcule les cutters, le produit fini, les kilos de chaque ingrédient et la liste d\'achats de ce qui va manquer. Sauvegardes et export Excel."'),
 ('a:"Beauty and bridal",t:"Booking site and staff console for a salon and bridal atelier in Constantine.",d:"Clients browse services and gowns, see every price and book in five steps. Reception books, everyone sees the day, owners manage gowns and brand deals. French, Arabic and English, built for mid-range phones on 4G."',
  'a:"Beauté et mariage",t:"Site de réservation et console équipe pour un salon et atelier de mariée à Constantine.",d:"Les clientes parcourent les prestations et les robes, voient chaque prix et réservent en cinq étapes. L\'accueil prend les rendez-vous, toute l\'équipe voit la journée, les gérantes gèrent les robes et les partenariats. Français, arabe et anglais, pensé pour des téléphones milieu de gamme en 4G."'),
 ('a:"Education",t:"Internship platform linking students, universities and companies.",d:"Offers, matching, internship agreements, student groups and challenges, with separate spaces for students, companies and admins."',
  'a:"Éducation",t:"Plateforme de stages qui relie étudiants, universités et entreprises.",d:"Offres, mise en relation, conventions de stage, groupes d\'étudiants et défis, avec des espaces séparés pour les étudiants, les entreprises et les administrateurs."'),
 ('travel:{n:"Travel agency platform"', 'travel:{n:"Plateforme pour agence de voyages"'),
 ('"Public site: departures with their prices"', '"Site public : les départs et leurs prix"'),
 ('"Omra prices by room and by period"', '"Prix de l\'Omra par chambre et par période"'),
 ('"Visa dossiers by country"', '"Dossiers de visa par pays"'),
 ('"Back office: today\'s requests and balances"', '"Back-office : demandes du jour et soldes"'),
 ('"Client file: travellers, documents and payments"', '"Dossier client : voyageurs, documents et paiements"'),
 ('"Partner agencies book seats at net price"', '"Les agences partenaires réservent au prix net"'),
 ('"Phone home in French"', '"Accueil mobile en français"'),
 ('"Phone home in Arabic, right to left"', '"Accueil mobile en arabe, de droite à gauche"'),
 ('"Omra programme on the phone"', '"Programme Omra sur mobile"'),
 ('n:"Travel agency platform",a:"Travel · client",t:"Public site, back office and partner portal for a travel agency in Algeria.",d:"Organised trips, Omra, visas, tickets and hotels, with prices and seats left shown for every departure. A client space, a daily view of requests and payments for the agency, and net-price booking for partner agencies. Arabic and French, right to left.",k:["Product architecture","UX","RTL"]',
  'n:"Plateforme pour agence de voyages",a:"Voyage · client",t:"Site public, back-office et portail partenaires pour une agence de voyages en Algérie.",d:"Voyages organisés, Omra, visas, billets et hôtels, avec les prix et les places restantes affichés pour chaque départ. Un espace client, une vue du jour des demandes et des encaissements pour l\'agence, et la réservation au prix net pour les agences partenaires. Arabe et français, de droite à gauche.",k:["Architecture produit","UX","RTL"]'),
 ('a:"Trade",t:"A trust and records network for Algeria\'s legal micro-import trade.",d:"Arabic, French and English as equals, role-based onboarding, identity checks and a separate admin console.",k:["Product architecture","UX","i18n"]',
  'a:"Import",t:"Un réseau de confiance et de traçabilité pour la micro-importation légale en Algérie.",d:"Arabe, français et anglais à égalité, inscription selon le rôle, vérification d\'identité et console d\'administration séparée.",k:["Architecture produit","UX","i18n"]'),
 ('n:"Football academy platform",a:"Sport · client",t:"Akadimia: sessions, attendance, fees and parents for football academies in Algeria.",d:"Phone-first app for directors, coaches and parents in Arabic and French, with offline attendance and a web back office on self-hosted Supabase."',
  'n:"Plateforme pour académies de football",a:"Sport · client",t:"Akadimia : séances, présences, cotisations et parents pour les académies de football en Algérie.",d:"Application pensée pour le téléphone, pour directeurs, entraîneurs et parents, en arabe et en français, avec appel hors ligne et back-office web sur un Supabase auto-hébergé."'),
 # route + stack
 ('const R=[["Business","Who uses it, who pays, and what the owner must control."],["Spec","Site map, screens, roles and data model, written down."],["Design system","Colours, type and components, with RTL planned in."],["Architecture","Stack, security rules and what version 1 includes."],["Build in phases","Audit, review, fix plan, then approved batches, one change at a time.",1],["Review and ship","I read the code and test every flow, screen and language."]];',
  'const R=[["Business","Qui l\'utilise, qui paie et ce que le gérant doit contrôler."],["Cahier des charges","Plan du site, écrans, rôles et modèle de données, par écrit."],["Design system","Couleurs, typographie et composants, avec la droite-à-gauche prévue."],["Architecture","Stack, règles de sécurité et contenu de la version 1."],["Développement par phases","Audit, revue, plan de correction, puis lots validés, un changement à la fois.",1],["Revue et mise en ligne","Je lis le code et je teste chaque parcours, écran et langue."]];'),
 ('const S=[["Frontend","React, Next.js, Vite, Tailwind CSS"],["Backend","NestJS, Prisma, PostgreSQL, Supabase, Django"],["Mobile","Flutter and Dart"],["Desktop","C#, Visual Basic, Tauri"],["Infrastructure","Cloudflare, Render, Vercel, Neon"],["Product and design","Specs, design systems, RTL layouts, Claude Design"]];',
  'const S=[["Frontend","React, Next.js, Vite, Tailwind CSS"],["Backend","NestJS, Prisma, PostgreSQL, Supabase, Django"],["Mobile","Flutter et Dart"],["Desktop","C#, Visual Basic, Tauri"],["Infrastructure","Cloudflare, Render, Vercel, Neon"],["Produit et design","Cahiers des charges, design systems, mises en page RTL, Claude Design"]];'),
 # script UI words
 ("'<span class=\"pill wip\">Product design</span>'", "'<span class=\"pill wip\">Design produit</span>'"),
 ('aria-label="Open ${c} ${esc(x.n)} screens">${inner}<span class="n">${c} screens</span>', 'aria-label="Ouvrir les ${c} écrans de ${esc(x.n)}">${inner}<span class="n">${c} écrans</span>'),
 ('<span class="pill live">Live</span>', '<span class="pill live">En ligne</span>'),
 ('href="${esc(f.u)}">Visit the site</a>', 'href="${esc(f.u)}">Visiter le site</a>'),
 ("'<span class=\"pill live\">Online</span>'", "'<span class=\"pill live\">En ligne</span>'"),
 ("'<span class=\"pill built\">Built</span>'", "'<span class=\"pill built\">Développé</span>'"),
 ('lbc.textContent=`${idx()+1} of ${G[cur].s.length}`', 'lbc.textContent=`${idx()+1} sur ${G[cur].s.length}`'),
 ('lbc.textContent=`${i+1} of ${n}`', 'lbc.textContent=`${i+1} sur ${n}`'),
 # salon link to French site already /fr; image paths
 ('const sm=k=>`img/${k}-s.webp`;', 'const sm=k=>`../img/${k}-s.webp`;'),
 ('<img src="img/${t[0]}.webp"', '<img src="../img/${t[0]}.webp"'),
]
for a, b in PAIRS:
    n = fr.count(a)
    assert n >= 1, ('MISSING', a[:90])
    fr = fr.replace(a, b)
# static image paths in the hero
fr = fr.replace('src="img/', 'src="../img/').replace('srcset="img/', 'srcset="../img/').replace(', img/', ', ../img/')
(root / 'fr').mkdir(exist_ok=True)
(root / 'fr' / 'index.html').write_text(fr, encoding='utf-8')
print('ok', len(fr))
