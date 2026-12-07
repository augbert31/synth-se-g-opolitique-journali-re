# Sources d'actualité géo-économique — Collecteur

> **Charte** : uniquement des sources **gratuites et publiques**, accessibles par **flux RSS officiel**. Aucun scraping agressif, aucun contournement de paywall. Chaque information reprise dans une synthèse cite : **source, lien, date de publication**.
>
> La liste technique des flux (celle que lit `scripts/collecte_synthese.py`) est [`sources/flux.json`](flux.json). Pour ajouter ou retirer une source, voir [`sources/mode-emploi.md`](mode-emploi.md).

## Flux retenus (12)

| # | Nom | Langue | Angle | Fréquence | URL du flux | Vérifié le |
|---|---|---|---|---|---|---|
| 1 | Le Monde – Économie | FR | Macro-économie France & monde | Continue | https://www.lemonde.fr/economie/rss_full.xml | 2026-12-07 |
| 2 | Le Figaro – Économie | FR | Macro-économie, politique économique | Continue | https://www.lefigaro.fr/rss/figaro_economie.xml | 2026-12-07 |
| 3 | France 24 – Économie | FR | Macro-économie, économie internationale | Continue | https://www.france24.com/fr/economie/rss | 2026-12-07 |
| 4 | Challenges | FR | Entreprises, marchés, finance | Continue | https://www.challenges.fr/rss.xml | 2026-12-07 |
| 5 | Federal Reserve – communiqués | EN | Banque centrale US (décisions, discours) | Quelques fois/semaine | https://www.federalreserve.gov/feeds/press_all.xml | 2026-12-07 |
| 6 | BCE (ECB) – communiqués | EN | Banque centrale eurozone (décisions, discours) | Quelques fois/semaine | https://www.ecb.europa.eu/rss/press.html | 2026-12-07 |
| 7 | BBC News – Business | EN | Macro-économie, marchés, entreprises | Continue | https://feeds.bbci.co.uk/news/business/rss.xml | 2026-12-07 |
| 8 | The Guardian – Business | EN | Macro-économie UK & monde | Continue | https://www.theguardian.com/uk/business/rss | 2026-12-07 |
| 9 | CNBC – Markets | EN | Marchés financiers US | Continue | https://www.cnbc.com/id/100003114/device/rss/rss.html | 2026-12-07 |
| 10 | MarketWatch – Top Stories | EN | Marchés, actions, économie US | Continue | https://feeds.content.dowjones.io/public/rss/mw_topstories | 2026-12-07 |
| 11 | The New York Times – Business | EN | Macro-économie, marchés, entreprises | Continue | https://rss.nytimes.com/services/xml/rss/nyt/Business.xml | 2026-12-07 |
| 12 | Al Jazeera – Tous les titres | EN | Géopolitique internationale | Continue | https://www.aljazeera.com/xml/rss/all.xml | 2026-12-07 |

## Pourquoi cette sélection

- **Équilibre francophone / anglophone** (4 FR / 8 EN) : l'actualité de marché est dominée par les sources anglophones, mais le projet est francophone — il faut pouvoir citer dans les deux langues.
- **Deux banques centrales officielles** (Fed, BCE) : les communiqués sont des **faits de première main** — taux directeurs, décisions de politique monétaire — sans filtre journalistique.
- **Grands médias économiques généralistes** (Le Monde, Figaro, BBC, Guardian, NYT, France 24, Challenges) : couverture large de la macro et des entreprises.
- **Médias spécialisés marchés** (CNBC, MarketWatch, Challenges) : pour la section « marchés » de la synthèse quotidienne.
- **Al Jazeera** : fenêtre géopolitique non occidentale, utile pour la section « géopolitique » et pour éviter un biais de source purement occidental.
- Tous les flux ont été **testés par récupération réelle** (HTTP 200 + entrées parsées) le 2026-12-07.

## Sources écartées (et pourquoi)

| Source | Raison d'exclusion |
|---|---|
| Les Échos (flux RSS) | Le serveur refuse les requêtes automatisées (HTTP 403). On ne contourne pas — on s'appuie sur les autres sources FR. |
| La Tribune | Flux RSS economie introuvable (HTTP 404 sur les URLs testées). |
| Boursorama | Pas de flux RSS public identifié (404). |
| INSEE | Page RSS en erreur (HTTP 500) au moment du test ; à retester plus tard. |
| RFI, Eurostat, ONU Info | URLs de flux non fonctionnelles lors du test (404 ou contenu non-RSS). |
| Reuters, Bloomberg | Pas de flux RSS public gratuit ; contenu largement payant. |

## Rappels honnêteté

- Certains articles liés depuis un flux gratuit peuvent être en **lecture limitée** (Le Monde, NYT) : on cite le **titre, la source, le lien et la date**, on ne recopie jamais l'intégralité d'un article payant.
- Les flux reflètent les choix éditoriaux de chaque source : l'exhaustivité est impossible (voir `mode-emploi.md`, § Limites).
