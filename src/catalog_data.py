"""
Catalogue statique par défaut des applications pour AppHub.
Sert de source de données infaillible et de fallback en mémoire
dans les environnements serverless Vercel lorsque le fichier apps.json n'est pas bundlé.
"""
from typing import List, Dict, Any

DEFAULT_APPS_CATALOG: List[Dict[str, Any]] = [
  {
    "id": "cryptoplatform",
    "name": "CryptoPlatform",
    "tagline": "Plateforme d'investissement crypto & dashboards paramétrables",
    "description": "Plateforme complète de gestion de portefeuille crypto, détection d'opportunités de marché (RSI, Dips 24h), alertes WhatsApp en temps réel et tableaux de bord financiers interactifs.",
    "category": "Finance & Crypto",
    "icon": "trending-up",
    "color": "emerald",
    "vercel_url": "https://crypto-platform-blue.vercel.app",
    "github_url": "https://github.com/TheBigBad31/CryptoPlatform",
    "is_private": True,
    "language": "Python",
    "stack": [
      "FastAPI",
      "Python 3.11",
      "Google Sign-In SSO",
      "Kraken API",
      "Nexo API",
      "WhatsApp API",
      "Chart.js",
      "Tailwind CSS"
    ],
    "features": [
      "Authentification unifiée Google Sign-In & SSO depuis AppHub",
      "Connecteurs modulaires CEX & CeFi (Kraken read-only, Nexo Pro, mode démo sans clés)",
      "Moteur d'indicateurs techniques (RSI de Wilder, Moyennes mobiles SMA/EMA, variations 24h/7j)",
      "Alertes instantanées WhatsApp (CallMeBot, Meta Cloud API, Twilio) avec règles anti-spam",
      "Tableaux de bord interactifs paramétrables (conversion multi-devises EUR/USD/BTC, sliders RSI à la volée)",
      "Suivi des rendements passifs (Staking Kraken & Fixed Terms Nexo, calcul APY en direct)"
    ],
    "latest_summary": "Intégration du calibrage des alertes, profils de dashboard 1-clic, pipelines CI/CD et déploiement Vercel Serverless.",
    "last_updated": "2026-11-02T20:50:18Z",
    "commits": [
      {
        "sha": "f6fa42c",
        "full_sha": "f6fa42cb777d6f58847ac1edf8a333bc842df645",
        "message": "test(dashboard): ajouter test de non-régression syntaxe JS et handlers navigation (BALI-178)",
        "author": "TheBigBad31",
        "date": "2026-11-02T20:50:18Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/f6fa42cb777d6f58847ac1edf8a333bc842df645"
      },
      {
        "sha": "d04fad8",
        "full_sha": "d04fad826f5d2b0c69b816c4dc53fb14ca98ac44",
        "message": "fix(ui): corriger l'erreur de syntaxe JS bloquant Google Sign-In et la navigation (BALI-178)",
        "author": "TheBigBad31",
        "date": "2026-11-02T20:45:32Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/d04fad826f5d2b0c69b816c4dc53fb14ca98ac44"
      },
      {
        "sha": "e1d9552",
        "full_sha": "e1d9552c6421f4f8ff11b459b582443fa2a48941",
        "message": "feat(db): support PostgreSQL Neon via DATABASE_URL with connection pooling and fail-fast Vercel config (BALI-177)",
        "author": "TheBigBad31",
        "date": "2026-11-02T17:32:14Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/e1d9552c6421f4f8ff11b459b582443fa2a48941"
      },
      {
        "sha": "564cb86",
        "full_sha": "564cb8634c7976bad5391fb0353bec8f80d3c7e8",
        "message": "fix(dashboard): synchronisation static/index.html et tests automatises pour L5 dropdowns/empty-state (BALI-173)",
        "author": "TheBigBad31",
        "date": "2026-11-02T16:45:17Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/564cb8634c7976bad5391fb0353bec8f80d3c7e8"
      },
      {
        "sha": "51361b8",
        "full_sha": "51361b818333e5fdcf2e4a63e51025c7931be620",
        "message": "BALI-173 L5: dynamic dropdowns (/api/assets /api/accounts /api/wallets), empty-state guidance, tests pass",
        "author": "TheBigBad31",
        "date": "2026-11-02T16:39:35Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/51361b818333e5fdcf2e4a63e51025c7931be620"
      },
      {
        "sha": "dca1cee",
        "full_sha": "dca1cee4cd6cfe1cc17db9256325d5c01a79b671",
        "message": "BALI-176 L6 : BaseConnector consolidé, CcxtConnector lecture seule (clés chiffrées), Wallet/Onchain multi-chaînes (Polygon, Arbitrum, Base, Cosmos, Cardano). Tests 48 pass.",
        "author": "TheBigBad31",
        "date": "2026-11-02T16:39:58Z",
        "url": "https://github.com/TheBigBad31/CryptoPlatform/commit/dca1cee4cd6cfe1cc17db9256325d5c01a79b671"
      }
    ]
  },
  {
    "id": "cognistim",
    "name": "CogniStim",
    "tagline": "Générateur en ligne d'exercices de stimulation cognitive",
    "description": "Application web avancée dédiée à l'entraînement cérébral et aux professionnels de santé. Génération d'exercices variés (chiffres, symboles, labyrinthes, sudokus visuels, mémoire) avec fiches d'exercices prêtes à imprimer ou à pratiquer.",
    "category": "Santé & Cognition",
    "icon": "brain",
    "color": "indigo",
    "vercel_url": "https://cognistim.vercel.app",
    "github_url": "https://github.com/TheBigBad31/CogniStim",
    "is_private": True,
    "language": "TypeScript",
    "stack": [
      "Next.js 15",
      "React 19",
      "TypeScript",
      "Google Sign-In SSO",
      "Tailwind CSS",
      "Drizzle ORM",
      "PostgreSQL"
    ],
    "features": [
      "Authentification unifiée Google Sign-In & SSO depuis AppHub",
      "Générateur d'exercices cognitifs paramétrables (Chiffrement, Lettres manquantes, Sudoku à symboles)",
      "Labyrinthes de lettres et grilles de mots avec réglage fin de linéarité et difficulté",
      "Calculs codés, suites logiques et mémorisation de tables de correspondance",
      "Impression et export de feuilles d'exercices prêtes pour la pratique en atelier clinique ou personnel",
      "Architecture full-stack Next.js avec base de données PostgreSQL via Drizzle ORM"
    ],
    "latest_summary": "Intégration de l'authentification Google (Account Chooser GIS), compatibilité SSO AppHub (?google_user) et optimisations ESLint.",
    "last_updated": "2026-10-25T11:07:00Z",
    "commits": [
      {
        "sha": "df278dc",
        "full_sha": "df278dcc83dc423121c016c10abf9fdadeacafe0",
        "message": "feat(auth): ajout du SSO AppHub (?google_user), Google Account Chooser (GIS) et nettoyage ESLint",
        "author": "TheBigBad31",
        "date": "2026-10-25T11:07:00Z",
        "url": "https://github.com/TheBigBad31/CogniStim/commit/df278dcc83dc423121c016c10abf9fdadeacafe0"
      },
      {
        "sha": "f8bd2e4",
        "full_sha": "f8bd2e462334a85a52a7805f8c71af1458330df4",
        "message": "Ajout d'un parametre Linearité pour le Labyrinthe de lettres",
        "author": "TheBigBad31",
        "date": "2026-10-09T16:32:05Z",
        "url": "https://github.com/TheBigBad31/CogniStim/commit/f8bd2e462334a85a52a7805f8c71af1458330df4"
      },
      {
        "sha": "bc7a80e",
        "full_sha": "bc7a80e4f76945fd7163fd603f0b44ece98f6293",
        "message": "Initial commit: CogniStim Next.js project",
        "author": "TheBigBad31",
        "date": "2026-10-05T09:46:26Z",
        "url": "https://github.com/TheBigBad31/CogniStim/commit/bc7a80e4f76945fd7163fd603f0b44ece98f6293"
      }
    ]
  },
  {
    "id": "galaxydefenders",
    "name": "GalaxyDefenders",
    "tagline": "Shoot'em up spatial rétro-futuriste avec IA taunts & graphismes HD",
    "description": "Shoot'em up d'arcade frénétique développé avec HTML5 Canvas et React. Pilotez 6 vaisseaux uniques, affrontez une armada ennemie cyber-militaire en vue 2D Top-Down avec des visuels HD générés par IA et des effets de particules rétro néon.",
    "category": "Jeux & Arcade",
    "icon": "rocket",
    "color": "cyan",
    "vercel_url": "https://galaxy-defenders-ecru.vercel.app",
    "github_url": "https://github.com/TheBigBad31/GalaxyDefenders",
    "is_private": False,
    "language": "TypeScript",
    "stack": [
      "React",
      "HTML5 Canvas",
      "Vite",
      "Google Sign-In SSO",
      "TypeScript",
      "Tailwind CSS",
      "Gemini AI"
    ],
    "features": [
      "Authentification unifiée Google Sign-In & SSO depuis AppHub",
      "Moteur de jeu 60 FPS Canvas avec gestion physique des inclinaisons et tirs multi-canons",
      "Armada ennemie complète avec 12 visuels HD PNG transparents (moteur Cyber-Militaire Style 2)",
      "6 vaisseaux jouables distincts (Bolton, Jeff, Micka, etc.) aux caractéristiques uniques",
      "Système de particules rétro néon, explosions lumineuses et textes flottants",
      "Provocations et réactions dynamiques des boss extraterrestres générées par IA"
    ],
    "latest_summary": "Intégration du service d'authentification Google (Account Chooser) et synchronisation SSO AppHub (?google_user).",
    "last_updated": "2026-11-14T14:56:13Z",
    "commits": [
      {
        "sha": "f0b29d4",
        "full_sha": "f0b29d4b465098e8ed79782ead7272b84728cd4e",
        "message": "feat(devops): clean index.html and setup CI GitHub Actions (BALI-272)",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:56:13Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/f0b29d4b465098e8ed79782ead7272b84728cd4e"
      },
      {
        "sha": "7fb013f",
        "full_sha": "7fb013f7ea79237a42f63b5fbea6c8a544f6ff70",
        "message": "merge: integrate BALI-270 and BALI-268 features",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:54:37Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/7fb013f7ea79237a42f63b5fbea6c8a544f6ff70"
      },
      {
        "sha": "9194b10",
        "full_sha": "9194b10be19d9542f9fefa1432b24950c4a62eac",
        "message": "merge: BALI-271 (High scores localStorage & Hall of Fame UI)",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:46:04Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/9194b10be19d9542f9fefa1432b24950c4a62eac"
      },
      {
        "sha": "8e6cbfa",
        "full_sha": "8e6cbfa72e8eb6b30923d914aa63fd8a14c1cb1c",
        "message": "merge: BALI-269",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:43:45Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/8e6cbfa72e8eb6b30923d914aa63fd8a14c1cb1c"
      },
      {
        "sha": "0b581ec",
        "full_sha": "0b581ecf0c285d41a6edbb53c92e3ad06a029784",
        "message": "merge: BALI-267 (Zero-alloc, POO Aliens, Vitest)",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:41:27Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/0b581ecf0c285d41a6edbb53c92e3ad06a029784"
      },
      {
        "sha": "7b8a19e",
        "full_sha": "7b8a19e6c126f3cf759c9fea3e9ac6a589067821",
        "message": "merge: BALI-266",
        "author": "TheBigBad31",
        "date": "2026-11-14T14:41:02Z",
        "url": "https://github.com/TheBigBad31/GalaxyDefenders/commit/7b8a19e6c126f3cf759c9fea3e9ac6a589067821"
      }
    ]
  },
  {
    "id": "elvishscout",
    "name": "ElvishScout",
    "tagline": "L'Éclaireur Elfe : La Forêt des Gobelins — Déineur tactique & RPG",
    "description": "Jeu de réflexion et de tactique inspiré du démineur dans un univers de dark fantasy. Incarnez un éclaireur elfe explorant une forêt enchantée regorgeant de pièges, de gobelins embusqués, de racines de mandragore et de fleurs magiques.",
    "category": "Jeux & Tactique",
    "icon": "shield",
    "color": "amber",
    "vercel_url": "https://elvish-scout.vercel.app",
    "github_url": "https://github.com/TheBigBad31/ElvishScout",
    "is_private": True,
    "language": "TypeScript",
    "stack": [
      "React",
      "Vite",
      "TypeScript",
      "Google Sign-In SSO",
      "Tailwind CSS",
      "Google GenAI API"
    ],
    "features": [
      "Authentification unifiée Google Sign-In & SSO depuis AppHub",
      "Mécaniques tactiques de démineur revisitées avec système de points de vie et d'armure",
      "Artefacts et plantes légendaires (Fleurs de Gaïa, Racines de Mandragore à déterrer)",
      "Composants de tuiles interactives avec badges de statut et niveaux de menace gobelin",
      "Mode plein écran responsive adapté pour ordinateurs et mobiles (support tactile & drag)",
      "Dialogues et événements narratifs immersifs générés via Google GenAI"
    ],
    "latest_summary": "Intégration de l'authentification Google (Account Chooser) et synchronisation SSO AppHub (?google_user).",
    "last_updated": "2026-11-21T09:30:13Z",
    "commits": [
      {
        "sha": "e04cbdb",
        "full_sha": "e04cbdb3de5edff171e60d0f1731469873d657f9",
        "message": "merge: integration complete Stages 1 a 4 (BALI-279, BALI-280, BALI-281, BALI-282, BALI-283, BALI-284)",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:30:13Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/e04cbdb3de5edff171e60d0f1731469873d657f9"
      },
      {
        "sha": "c7af4d7",
        "full_sha": "c7af4d73f6a48173aee4c3e530b05b1d86ab8925",
        "message": "fix(types): deduplicate sealedChestId and support overload signatures in getLevelConfig",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:30:08Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/c7af4d73f6a48173aee4c3e530b05b1d86ab8925"
      },
      {
        "sha": "553ef23",
        "full_sha": "553ef2350887ce620595ff8c669e5c50e771bcc4",
        "message": "merge: BALI-284 Stage 4 codex & seed & ascensions",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:28:09Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/553ef2350887ce620595ff8c669e5c50e771bcc4"
      },
      {
        "sha": "1b29e74",
        "full_sha": "1b29e74dde10ad44b09a76482e113f4dbfd451c5",
        "message": "merge: BALI-283 Stage 3 biomes",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:25:37Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/1b29e74dde10ad44b09a76482e113f4dbfd451c5"
      },
      {
        "sha": "124fcc0",
        "full_sha": "124fcc0f7904d7026bbb6e4318578458c2cb5f31",
        "message": "merge: BALI-282 Stage 2 roguelite & camp",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:24:28Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/124fcc0f7904d7026bbb6e4318578458c2cb5f31"
      },
      {
        "sha": "5525ede",
        "full_sha": "5525eded52535b16f7644e94fee1ac0b60dfa575",
        "message": "merge: BALI-281 sealed chest visual",
        "author": "TheBigBad31",
        "date": "2026-11-21T09:24:04Z",
        "url": "https://github.com/TheBigBad31/ElvishScout/commit/5525eded52535b16f7644e94fee1ac0b60dfa575"
      }
    ]
  },
  {
    "id": "vitaltrack",
    "name": "VitalTrack",
    "tagline": "PWA Mobile-First de suivi poids, nutrition photo IA & objets connectés",
    "description": "Application web PWA de suivi quotidien du poids (moyenne glissante 7j), bilans énergétiques BMR/TDEE, estimation calorique et macronutritionnelle par photo d'assiette (Gemini Vision + OpenFoodFacts), profil persistant et synchronisation bague RingConn Gen 3, Google Health Connect, Oura et balances Withings.",
    "category": "Santé & Nutrition",
    "icon": "activity",
    "color": "emerald",
    "vercel_url": "https://vital-track-one.vercel.app",
    "github_url": "https://github.com/TheBigBad31/VitalTrack",
    "is_private": True,
    "language": "Python",
    "stack": [
      "FastAPI",
      "Python 3.11",
      "Google Sign-In SSO",
      "Gemini Vision",
      "OpenFoodFacts API",
      "Chart.js",
      "Tailwind CSS",
      "RingConn Gen 3",
      "Google Health Connect",
      "Withings API",
      "Oura API"
    ],
    "features": [
      "Authentification unifiée Google Sign-In & SSO depuis AppHub",
      "Tableaux de bord biométriques avancés (hypnogramme RingConn, FC 24h, tendances HRV & passerelle Health Connect)",
      "Suivi quotidien du poids (moyenne glissante 7j) & bilans énergétiques BMR/TDEE",
      "Estimateur de calories & macros par photo d'assiette (Gemini Vision + OpenFoodFacts)",
      "Profil complet persistant (sauvegarde/restauration JSON 1-clic + auto-sync navigateur)",
      "Assistant de connexion & webhooks pour bague RingConn Gen 3, Google Health Connect, Oura Ring et balances Withings",
      "Architecture PWA responsive Mobile-First déployée sur Vercel Serverless avec fallback de données garanti"
    ],
    "latest_summary": "Visualisations biométriques avancées, hypnogramme RingConn, passerelle Android Health Connect et résilience Vercel Serverless (BALI-72, 73, 74).",
    "last_updated": "2026-12-06T10:36:12Z",
    "commits": [
      {
        "sha": "6cfa6e0",
        "full_sha": "6cfa6e03864af8a3357f98a5740ef548177069cf",
        "message": "Merge pull request #8 from TheBigBad31/agent/mike/a6694d51b639",
        "author": "TheBigBad31",
        "date": "2026-12-06T10:36:12Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/6cfa6e03864af8a3357f98a5740ef548177069cf"
      },
      {
        "sha": "ddb2b26",
        "full_sha": "ddb2b2603bedc7402f382a46fcb2e63c15490ee0",
        "message": "fix: resolve PR #5 (BALI-345), backend regressions, vitest & CI startup_failure (BALI-341)",
        "author": "TheBigBad31",
        "date": "2026-12-06T10:35:54Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/ddb2b2603bedc7402f382a46fcb2e63c15490ee0"
      },
      {
        "sha": "4eb7270",
        "full_sha": "4eb72707b6fc9d2f283b31008ac27b1784f904e7",
        "message": "fix(ui): wire real metrics/dashboard data and purge hardcoded fallbacks (BALI-340) (#7)",
        "author": "TheBigBad31",
        "date": "2026-12-06T08:56:48Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/4eb72707b6fc9d2f283b31008ac27b1784f904e7"
      },
      {
        "sha": "107a6e4",
        "full_sha": "107a6e45a325b01300b8c19f4b30a62eba8bbd1a",
        "message": "fix(db): BALI-339 NULL vs 0.0, filtrage demo, migration colonnes fantomes et backup 11/11 (#6)",
        "author": "TheBigBad31",
        "date": "2026-12-06T08:56:44Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/107a6e45a325b01300b8c19f4b30a62eba8bbd1a"
      },
      {
        "sha": "0257acb",
        "full_sha": "0257acb5c16211d82a40f027f3d967d85d8b276b",
        "message": "fix(BALI-338): remove IoT/Android fake fallbacks, fix Withings, Recovery Score & Data Map (#4)",
        "author": "TheBigBad31",
        "date": "2026-12-06T08:56:38Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/0257acb5c16211d82a40f027f3d967d85d8b276b"
      },
      {
        "sha": "c01e857",
        "full_sha": "c01e85707d5dd9dcd42e1006b488d0809d2e8f3f",
        "message": "fix(nutrition): remove silent demo fallbacks, fix barcode/macros/plateau (BALI-344) (#3)",
        "author": "TheBigBad31",
        "date": "2026-12-06T08:56:34Z",
        "url": "https://github.com/TheBigBad31/VitalTrack/commit/c01e85707d5dd9dcd42e1006b488d0809d2e8f3f"
      }
    ]
  },
  {
    "id": "epicycleslab",
    "name": "EpicyclesLab",
    "tagline": "Atelier interactif d'épicycles & séries de Fourier (60 fps PWA)",
    "description": "Application web interactive PWA Mobile-First inspirée des cercles tournants de Fourier complexes (Transcendental Space / 3Blue1Brown). Manipulation d'épicycles à 60 fps, synthèse directe en mode Atelier et analyse inverse de contours (DFT/FFT) en Web Worker.",
    "category": "Maths & Animation",
    "icon": "disc",
    "color": "cyan",
    "vercel_url": "https://epicycles-lab.vercel.app",
    "github_url": "https://github.com/TheBigBad31/EpicyclesLab",
    "is_private": True,
    "language": "TypeScript",
    "stack": [
      "TypeScript",
      "Vite",
      "HTML5 Canvas",
      "Web Workers",
      "Fourier DFT/FFT",
      "Vitest",
      "PWA"
    ],
    "features": [
      "Mode Atelier de cercles : réglage dynamique des rayons, fréquences, phases et sens de rotation",
      "Mode Dessin Inverse par DFT/FFT : décomposition automatique en Web Worker dédié",
      "Modèle π de référence, formes géométriques et import de contour SVG vectoriel",
      "Rendu fluide 60 fps sur Canvas 2D avec caméra orbitale, zoom/pan et suivi de pointe",
      "Export haute définition PNG/SVG/JSON & partage direct de configurations par lien URL",
      "3 thèmes visuels soignés (Cosmos Neon, Blueprint Mathématique, Papier & Encre) et raccourcis studio"
    ],
    "latest_summary": "Stage 5 : Mise en place du pipeline CI/CD GitHub Actions, déploiement Vercel Serverless et référencement officiel dans AppHub.",
    "last_updated": "2026-10-24T11:35:13Z",
    "commits": [
      {
        "sha": "3602582",
        "full_sha": "3602582fadf1554725d7f50e52da545d9c331e2d",
        "message": "BALI-51: Add README documentation and inverse drawing RMSE threshold tests",
        "author": "TheBigBad31",
        "date": "2026-10-24T11:35:13Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/3602582fadf1554725d7f50e52da545d9c331e2d"
      },
      {
        "sha": "014836f",
        "full_sha": "014836ff33b5b263aa2b133f5fe632185abd8424",
        "message": "ci(devops): pipeline GitHub Actions CI et configuration Vercel SPA/PWA",
        "author": "TheBigBad31",
        "date": "2026-10-24T11:21:12Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/014836ff33b5b263aa2b133f5fe632185abd8424"
      },
      {
        "sha": "6e93a18",
        "full_sha": "6e93a1814f6c0852d074698ffb72131e4e294e80",
        "message": "feat(ui): stage 4 - thèmes configurables, ergonomie mobile-first, desktop studio & PWA",
        "author": "TheBigBad31",
        "date": "2026-10-24T11:11:55Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/6e93a1814f6c0852d074698ffb72131e4e294e80"
      },
      {
        "sha": "36ab865",
        "full_sha": "36ab865882fc7da1ff24e7fdcea7ae0acb43ff93",
        "message": "feat(inverse, worker, share): mode dessin inverse, worker FFT, indicateurs RMSE et export/partage URL",
        "author": "TheBigBad31",
        "date": "2026-10-24T11:02:35Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/36ab865882fc7da1ff24e7fdcea7ae0acb43ff93"
      },
      {
        "sha": "02a1d83",
        "full_sha": "02a1d831549abf8e706f0bee6f81b84f35672911",
        "message": "feat(render, workshop): moteur de rendu 60 fps, caméra interactive zoom/suivi, mode atelier et exports PNG/SVG",
        "author": "TheBigBad31",
        "date": "2026-10-24T10:52:51Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/02a1d831549abf8e706f0bee6f81b84f35672911"
      },
      {
        "sha": "9faeb08",
        "full_sha": "9faeb08165a79cabaa12757dcffa8493e9467756",
        "message": "feat(math): socle TypeScript/Vite/Vitest et moteur mathématique pur (DFT/FFT, rééchantillonnage, Gibbs, presets)",
        "author": "TheBigBad31",
        "date": "2026-10-24T10:45:00Z",
        "url": "https://github.com/TheBigBad31/EpicyclesLab/commit/9faeb08165a79cabaa12757dcffa8493e9467756"
      }
    ]
  },
  {
    "id": "planifgantt",
    "name": "Planif — Planning Gantt",
    "tagline": "Planning Gantt hebdomadaire interactif & gestion de tâches",
    "description": "Application web de planification de projet en diagramme de Gantt hebdomadaire. Créez, organisez et ajustez vos tâches, jalons et dépendances avec une interface moderne et réactive développée en React 19, TypeScript, Vite 7 et Tailwind CSS v4.",
    "category": "Productivité & Gestion",
    "icon": "calendar",
    "color": "indigo",
    "vercel_url": "https://planif-gantt.vercel.app",
    "github_url": "https://github.com/TheBigBad31/PlanifGantt",
    "is_private": True,
    "language": "TypeScript",
    "stack": [
      "React 19",
      "TypeScript",
      "Vite 7",
      "Tailwind CSS v4",
      "Vercel"
    ],
    "features": [
      "Vue diagramme de Gantt hebdomadaire interactive et claire",
      "Création, édition et réorganisation rapide des tâches et jalons",
      "Interface responsive moderne propulsée par React 19 et Tailwind CSS v4",
      "Build ultra-rapide Vite 7 et déploiement continu sur Vercel"
    ],
    "latest_summary": "Mise en production initiale sur Vercel de Planif — Planning Gantt (React 19, TypeScript, Vite 7, Tailwind CSS v4).",
    "last_updated": "2026-12-06T08:44:27Z",
    "commits": [
      {
        "sha": "1d1ddd5",
        "full_sha": "1d1ddd5430b128afecde33975aa287e65cbf53a1",
        "message": "Initial commit: Planif — Planning Gantt (React 19, TypeScript, Vite 7, Tailwind CSS v4)",
        "author": "TheBigBad31",
        "date": "2026-12-06T08:44:27Z",
        "url": "https://github.com/TheBigBad31/PlanifGantt/commit/1d1ddd5430b128afecde33975aa287e65cbf53a1"
      }
    ]
  },
  {
    "id": "bullethellloot",
    "name": "Forge Bullet Hell Loot",
    "tagline": "Rogue-like Bullet Hell & Loot développé sous Godot 4.7 (WebAssembly)",
    "description": "Jeu d'action rogue-like Bullet Hell jouable directement dans le navigateur (export Web HTML5/WASM Godot 4.7). Affrontez des vagues d'ennemis avec un moteur de projectiles haute performance, un rendu shader SDF, un arbre de talents modulaire et la Forge des Âmes.",
    "category": "Jeux & Arcade",
    "icon": "flame",
    "color": "amber",
    "vercel_url": "https://bullet-hell-loot.vercel.app",
    "github_url": "https://github.com/TheBigBad31/BulletHellLoot",
    "is_private": True,
    "language": "GDScript",
    "stack": [
      "Godot 4.7",
      "GDScript",
      "HTML5 / WebAssembly",
      "GL Compatibility",
      "SDF Shaders",
      "Vercel"
    ],
    "features": [
      "Export Web HTML5/WebAssembly jouable en 1 clic directement dans le navigateur",
      "Moteur de projectiles haute performance (DOD) et rendu personnalisé par shaders SDF",
      "Arbre de talents modulaire, Forge des Âmes et sauvegarde persistante JSON",
      "Effets de juiciness avancés : screen shake, hit flashes et plus de 25 effets sonores"
    ],
    "latest_summary": "Export Web HTML5/WASM Godot 4.7, configuration Vercel dédiée et déploiement en production.",
    "last_updated": "2026-12-06T09:07:23Z",
    "commits": [
      {
        "sha": "28698a9",
        "full_sha": "28698a93ef4d45ae9f976046660619e8508a5535",
        "message": "chore(devops): add Godot 4.7 Web export preset and Vercel config",
        "author": "TheBigBad31",
        "date": "2026-12-06T09:07:23Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/28698a93ef4d45ae9f976046660619e8508a5535"
      },
      {
        "sha": "d36f7b4",
        "full_sha": "d36f7b4a114c21f3f30e0e8166096de1400256b0",
        "message": "feat: implement high-performance DOD projectile manager and custom SDF shader renderer",
        "author": "TheBigBad31",
        "date": "2026-09-07T07:36:35Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/d36f7b4a114c21f3f30e0e8166096de1400256b0"
      },
      {
        "sha": "9549859",
        "full_sha": "9549859eb9dfffc9d0ed813b1ce55f4cb20f7419",
        "message": "fix(core): remove duplicate take_damage in Player.gd and track script uids",
        "author": "TheBigBad31",
        "date": "2026-09-03T15:14:15Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/9549859eb9dfffc9d0ed813b1ce55f4cb20f7419"
      },
      {
        "sha": "ca4bb43",
        "full_sha": "ca4bb437a2f2bd4b840fe586f5086d0b6a9cb716",
        "message": "feat(meta): phase 4 - persistent JSON save, massive modular talent tree, Forge of Souls menu, and run summary screen",
        "author": "TheBigBad31",
        "date": "2026-09-03T06:12:45Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/ca4bb437a2f2bd4b840fe586f5086d0b6a9cb716"
      },
      {
        "sha": "56423ba",
        "full_sha": "56423ba22bf29ca87f2adef124c208bcdfb26f28",
        "message": "feat(juiciness): phase 3 - trauma screen shake, all 25+ skill sounds mapped, hit flashes, and punchy impact feedbacks",
        "author": "TheBigBad31",
        "date": "2026-09-03T06:00:05Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/56423ba22bf29ca87f2adef124c208bcdfb26f28"
      },
      {
        "sha": "93e7fa0",
        "full_sha": "93e7fa093e0286716eaaec5a5818ad87e22cbb4c",
        "message": "feat(core-loop): phase 2 - level up system with 3-card upgrade screen, merchant shop and rest shrine",
        "author": "TheBigBad31",
        "date": "2026-09-02T19:31:38Z",
        "url": "https://github.com/TheBigBad31/BulletHellLoot/commit/93e7fa093e0286716eaaec5a5818ad87e22cbb4c"
      }
    ]
  },
  {
    "id": "teamvote",
    "name": "TeamVote",
    "tagline": "Application web de vote configurable en français (Condorcet, Préférence ordonnée, Majoritaire à 2 tours)",
    "description": "Application web de vote configurable en français : méthodes de scrutin Condorcet (duels), préférence ordonnée (éliminations successives) et majoritaire à deux tours, avec authentification par rôles (admin/voter), workflow de scrutin (draft → open → runoff → closed → published) et résultats détaillés.",
    "category": "Productivité & Gestion",
    "icon": "vote",
    "color": "indigo",
    "vercel_url": "https://teamvote-kohl.vercel.app",
    "github_url": "https://github.com/TheBigBad31/TeamVote",
    "is_private": True,
    "language": "TypeScript",
    "stack": [
      "Next.js 16",
      "React 19",
      "TypeScript",
      "Tailwind CSS v4",
      "PostgreSQL Neon",
      "Drizzle ORM"
    ],
    "features": [
      "3 méthodes de scrutin : Condorcet (duels), Préférence ordonnée et Majoritaire à deux tours",
      "Workflow complet de scrutin : draft → open → runoff → closed → published",
      "Authentification par rôles (admin / voter) avec sessions sécurisées (SHA-256) et rate-limiting",
      "Base PostgreSQL Neon avec Drizzle ORM et transactions multi-tables",
      "Headers HTTP de sécurité renforcés (CSP, X-Frame-Options, nosniff) et mode démo configurable"
    ],
    "latest_summary": "Durcissement sécurité pré-prod (BALI-374..379) : mode démo conditionnel, hash SHA-256 des sessions, scrypt async + rate-limiting, headers HTTP, transactions DB et agrégation SQL.",
    "last_updated": "2026-12-13T20:30:04Z",
    "commits": [
      {
        "sha": "6fecb7e",
        "full_sha": "6fecb7ec99b801e9419acb816ddb17ffd48d60ac",
        "message": "security(auth): async scrypt, dummy timing check, and sliding-window rate limit (BALI-376)",
        "author": "TheBigBad31",
        "date": "2026-12-13T20:30:04Z",
        "url": "https://github.com/TheBigBad31/TeamVote/commit/6fecb7ec99b801e9419acb816ddb17ffd48d60ac"
      },
      {
        "sha": "24ab3f1",
        "full_sha": "24ab3f1c4a0821befc8639f1f9150b2cdb49be1f",
        "message": "fix(db): wrap multi-table mutations in transactions and handle PG 23505",
        "author": "TheBigBad31",
        "date": "2026-12-13T20:26:44Z",
        "url": "https://github.com/TheBigBad31/TeamVote/commit/24ab3f1c4a0821befc8639f1f9150b2cdb49be1f"
      }
    ]
  }
]
