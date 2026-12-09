# Mode d'emploi — collecte quotidienne du Collecteur

> **Automatisation active** : une boucle planifiée dans la session Vibe du Collecteur déclenche la chaîne complète (script + complétion de la synthèse + commit) **tous les jours à 8h30** (heure locale). Limite : la boucle ne s'exécute que si la session/app est ouverte et inactive ; un jour manqué n'est pas rattrapé automatiquement (relancer le script manuellement, éventuellement avec `--heures 48`).

## Lancer la collecte

### Préparation (une seule fois)

Le script utilise de préférence `feedparser` (et `certifi` pour les certificats SSL) dans un environnement virtuel local du projet :

```bash
cd C:\Users\User\Desktop\ecole-trading
python -m venv .venv
.venv/Scripts/python -m pip install feedparser certifi
```

Sans ces bibliothèques, le script fonctionne aussi en **mode repli** : il parse les flux RSS 2.0 et Atom avec la seule bibliothèque standard (`xml.etree`). Seul `certifi` est vraiment utile (certains flux échouent avec les certificats SSL par défaut de Windows).

### Exécution quotidienne

```bash
cd C:\Users\User\Desktop\ecole-trading
.venv/Scripts/python scripts/collecte_synthese.py
```

Ce que fait le script :

1. lit les flux déclarés dans [`sources/flux.json`](flux.json) ;
2. effectue **une seule requête HTTP par flux** (User-Agent explicite, timeout 25 s) ;
3. garde les items publiés dans les **24 dernières heures** (`--heures 48` pour élargir, p. ex. un lundi matin) ;
4. élimine les doublons (titre normalisé sans accents/majuscules, ou lien identique) ;
5. classe chaque item en trois sections — **Macro-économie, Géopolitique, Marchés** — par mots-clés sur le titre, avec une section par défaut par flux ;
6. écrit l'ébauche `syntheses/AAAA-MM-JJ.md` (date du jour). Le fichier n'est **jamais écrasé** sans l'option `--force`.

### Après le script : la partie humaine

La chaîne quotidienne utilise désormais **4 commandes canoniques** (toutes couvertes par la liste blanche d'approbation du projet, `.vibe/config.toml` — voir ci-dessous) :

1. **Collecte** : `.venv/Scripts/python scripts/collecte_synthese.py` → génère l'ébauche `syntheses/AAAA-MM-JJ.md`.
2. **Lecture des articles majeurs** : sélectionner les 6–8 articles les plus pertinents du jour, puis `.venv/Scripts/python scripts/lire_articles.py URL1 URL2 ...` → extrait le texte complet dans `syntheses/_sources_du_jour.txt`. Les articles payants/inaccessibles y sont signalés : ne pas les contourner — les mentionner brièvement d'après leur titre en signalant la limite d'accès.
3. **Rédaction du bloc** : écrire la synthèse détaillée (un sous-titre par article, résumé en profondeur : faits, chiffres, citations, mécanismes, chaque article citant **source + lien + date**, avec une **Lecture** finale distincte de l'interprétation du Collecteur) + le tableau « Impact sur les cours » (mouvements rapportés uniquement, aucun chiffre inventé, sociétés non cotées sans cours, mention « pas un conseil d'investissement ») + « Points à observer demain » (2–3 points), dans un fichier temporaire `syntheses/_bloc_AAAA-MM-JJ.md`.
4. **Assemblage et commit** : `.venv/Scripts/python scripts/assembler.py syntheses/AAAA-MM-JJ.md syntheses/_bloc_AAAA-MM-JJ.md --reclass "sous-chaine=macro" ...` → reclasse les items mal classés (marqués « *(reclassé manuellement)* »), insère le bloc rédigé et déplace la collecte brute en **annexe** ; puis `git add` + `git commit`.

### Approbations (liste blanche du projet)

`.vibe/config.toml` autorise **uniquement** les commandes de cette chaîne : les scripts Python du venv local, `git add/commit/status/log/diff` (jamais `git push`), et quelques lectures (`grep`, `awk`, `wc`, `head`, `tail`). Tout autre appel continue de demander une validation. Limites :
- La config n'est lue qu'aux **nouvelles sessions** : une session déjà ouverte (et sa boucle planifiée) continue de demander les approbations jusqu'à ce qu'elle soit remplacée.
- Elle ne s'applique que si le dossier du projet est **de confiance** (Vibe le propose à l'ouverture d'une session suivante).
- Le périmètre reste local : `git push` et toute commande hors liste demandent toujours une validation, quoi qu'il arrive.

## Ajouter ou retirer une source

1. **Vérifier** que le flux est **gratuit, public, et accessible par RSS officiel** — le tester avant tout : une URL de flux doit renvoyer du XML, pas une page HTML ou une erreur.
2. **Ajouter** (ou retirer) l'entrée correspondante dans `sources/flux.json` (champs : `nom`, `url`, `langue`, `angle`, `section_defaut` parmi `macro`/`geopolitique`/`marches`, `frequence`).
3. **Mettre à jour** le tableau dans [`sources/sources.md`](sources.md) (et, si besoin, la liste des sources écartées avec la raison).
4. Relancer la collecte pour vérifier que le nouveau flux répond, puis committer.

Règles de charte pour toute source : pas de flux derrière un paywall dur, pas de contournement de blocage anti-robot (si un serveur renvoie 403 aux requêtes automatisées, on l'abandonne — voir Les Échos), pas de scraping de pages web (RSS uniquement).

## Limites connues

- **Pas d'exhaustivité.** Les flux RSS reflètent les choix éditoriaux de chaque source ; une actualité absente de ces flux reste invisible pour le projet. Les sources gratuites ne couvrent pas tout (Reuters, Bloomberg, Les Échos sont exclus ou payants).
- **Pas de cotations en temps réel.** Les sources gratuites du projet ne fournissent pas de cours de marché : l'analyse d'impact sur les cours ne peut s'appuyer que sur les mouvements **rapportés par les articles** (le plus souvent intraday), sans aucune donnée chiffrée inventée. Les cours de clôture et les volumes ne sont pas vérifiables avec ces sources.
- **Classement approximatif.** Le tri par mots-clés se trompe parfois (cf. reclassements manuels dans les synthèses) : l'ébauche doit toujours être relue par un humain.
- **Fenêtre de 24 h.** Les items plus anciens disparaissent ; les jours sans publication (week-end, jours fériés) donnent des synthèses maigres — utiliser `--heures 48` si besoin.
- **Fiabilité variable des flux.** Un flux peut tomber en panne ou changer d'URL : le rapport de collecte en bas de chaque synthèse indique les flux qui échouent (⚠️) ; retester l'URL et corriger `flux.json` si l'échec persiste.
- **Lecture limitée.** Certains articles (Le Monde, NYT…) sont en accès metered : on cite titre/source/lien/date, on ne recopie jamais le contenu intégral.
- **Risque éditorial.** La sélection actuelle est majoritairement occidentale (Al Jazeera atténue ce biais sans l'éliminer) : les faits sont inégalement éclairés selon les zones géographiques.
