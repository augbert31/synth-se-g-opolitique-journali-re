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

1. Ouvrir `syntheses/AAAA-MM-JJ.md`, corriger d'éventuels classements erronés (l'heuristique par mots-clés est approximative — marquer les reclassements « *(reclassé manuellement)* »).
2. Compléter la section **« Synthèse du jour »** : analyse des principaux thèmes en distinguant **fait / interprétation / opinion**, chaque affirmation citant **source + lien + date**.
3. Compléter la section **« Impact sur les cours — lecture qualitative »** : pour chaque société/actif coté concerné par les actualités du jour, décrire l'impact sur le cours **tel que rapporté par les sources** (souvent intraday). Règles : **aucun chiffre inventé** — si nos flux gratuits ne rapportent pas de cotation ou de mouvement, l'écrire explicitement ; rappeler qu'il ne s'agit pas d'un conseil d'investissement ; les sociétés non cotées (ex. SpaceX) n'ont pas de cours de Bourse.
4. Compléter **« Points à observer demain »** (2–3 points).
5. Committer : `git add` + `git commit` (message daté et explicite).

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
