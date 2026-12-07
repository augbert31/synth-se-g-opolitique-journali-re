# École Trading — apprendre à trader

Projet pédagogique **totalement séparé** de « Agent meridian » (agent de trading Alpaca Paper).
Objectif : apprendre le trading par la pratique réfléchie — constitution d'un portefeuille varié,
vocabulaire et protocoles de marché, observation des effets du contexte géo-économique.

## Chartes (non négociables)
- **Aucun ordre réel.** Le portefeuille est fictif, sur papier. Aucun compte de courtier n'est utilisé.
- **Pédagogie, pas de conseil.** Les contenus sont éducatifs, jamais des recommandations personnalisées d'investissement.
- **Sources gratuites uniquement**, citées avec lien et date. Aucun abonnement payant, aucun secret, aucune clé API dans le dépôt.
- Chaque agent travaille dans son périmètre, committe dans le dépôt git local, et tient son journal à jour.

## Les trois rôles
| Rôle | Mission | Périmètre |
|---|---|---|
| **Professeur** — pédagogie finance | Vocabulaire, protocoles de marché, plan de leçons progressif, quiz | `docs/vocabulaire`, `docs/protocoles`, `docs/lecons` |
| **Collecteur** — synthèse d'actualités | Collecte quotidienne d'actualités géo-économiques gratuites et synthèse datée | `sources`, `syntheses`, `scripts` |
| **Assistant portefeuille** | Méthode de diversification, portefeuille fictif, journal des décisions et de leurs raisons | `portefeuille`, `docs/contexte` |

## Rythme
- Chaque jour : synthèse d'actualités du Collecteur, mise à jour du portefeuille fictif par l'Assistant.
- Chaque jour : une leçon ou un thème du Professeur, relié aux événements de la synthèse du jour.

Voir `AGENTS.md` pour les règles de collaboration détaillées.
