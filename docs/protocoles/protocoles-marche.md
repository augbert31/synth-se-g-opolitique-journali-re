# Protocoles de marché — École Trading

> Document **pédagogique** de référence. Aucun conseil en investissement, aucune donnée en temps réel.
> Les horaires et règles ci-dessous sont ceux en vigueur à la dernière mise à jour (2026-12-07) ;
> les places peuvent les changer — toute valeur citée est un repère, pas une donnée du jour.
> Vocabulaire détaillé : voir `docs/vocabulaire/glossaire.md`.

---

## 1. Les types d'ordres

Un ordre répond toujours à deux questions : **à quel prix** veux-je traiter, et **dans quel but**. Les deux familles : ordres *au marché* (priorité à l'exécution) et ordres *conditionnels* (priorité au prix ou au déclenchement).

| Ordre | Ce qu'il fait | Quand il sert | Risque principal |
|---|---|---|---|
| **Au marché** | Exécute immédiatement au meilleur prix disponible | Sortir vite d'une position, entrer sur un titre très liquide | Payer plus cher que prévu (slippage) |
| **À cours limité** | S'exécute seulement au prix demandé ou mieux | Fixer son prix d'entrée ou de sortie à l'avance | Ne jamais être exécuté si le cours n'atteint pas la limite |
| **Stop (seuil)** | Devient un ordre au marché quand le cours franchit le seuil | Couper une perte (stop-loss) ou entrer sur une cassure | Le déclenchement ne garantit pas le prix (gaps) |
| **Stop-limit** | Au franchissement du seuil, devient un ordre à cours limité | Protger à la fois le déclenchement ET le prix | Aucune exécution si le cours traverse la limite sans s'y arrêter |
| **Take-profit** | Vente à cours limité placée au-dessus du cours, pour encaisser un objectif | Consolider un gain atteint sans guetter l'écran | Le cours approche l'objectif puis repart sans l'atteindre |

### 1.1 Ordre au marché — exemple pas à pas

Fictif. Le carnet affiche :

- Vendeurs : 100 actions à 50,02 €, puis 500 à 50,05 €
- Acheteurs : 200 actions à 49,98 €, puis 300 à 49,95 €

Un ordre d'achat au marché de 600 actions absorbe 100 actions à 50,02 €, puis 500 à 50,05 €. Prix moyen payé : ~50,045 €, alors que « le cours » affiché était 50,00 €. **Leçon** : un ordre au marché paie la moitié du spread, et davantage si l'ordre est gros face à la liquidité.

### 1.2 Stop-loss — ce qu'il garantit et ce qu'il ne garantit pas

- Garanti : l'ordre **se déclenchera** si le seuil est franchi (au sens de la place).
- **Non garanti** : le prix. Si le titre clôture à 50 € et ouvre demain à 42 € (mauvaise annonce nocturne), le stop à 45 € se déclenche sur un cours déjà à 42 €. La perte réelle est supérieure au seuil.

C'est la première leçon d'honnêteté de marché : un outil de protection réduit le risque, il ne l'annule pas.

## 2. Fonctionnement des places

### 2.1 Horaires de cotation (repères usuels)

| Place | Séance continue (heure locale) | Remarque |
|---|---|---|
| Euronext Paris | 9 h 00 – 17 h 30 | Fixing d'ouverture ~9 h, clôture ~17 h 30 |
| NYSE / Nasdaq | 9 h 30 – 16 h 00 | Séance américaine la plus suivie au monde |
| Marchés « pre-market » / « after-hours » (US) | ~4 h 00 – 9 h 30 et 16 h 00 – 20 h 00 | Liquidité faible, spreads larges, prix erratiques |

Repères de chevauchement : la séance européenne est déjà ouverte à l'ouverture américaine (15 h 30 heure de Paris en horaire d'hiver) ; les annonces majeures des banques centrales tombent souvent en pleine séance européenne ou à l'ouverture US.

**Incertitude visible** : les horaires peuvent changer (heures d'été/hiver, jours fériés locaux, décisions des places). Avant un exercice, vérifier la source officielle de la place (ex. site d'Euronext).

### 2.2 Pré-ouverture et fixing

Avant 9 h 00 (Paris) ou 9 h 30 (US), les ordres s'accumulent **sans être exécutés**. À l'ouverture, la place calcule un prix d'équilibre qui maximise les échanges : c'est le fixing. Conséquences pédagogiques :

- Le cours d'ouverture peut être très différent de la clôture de la veille (gap).
- Les volumes d'ouverture sont souvent élevés : beaucoup d'ordres attendaient ce moment.
- Un ordre au marché passé avant l'ouverture s'exécutera **au prix d'ouverture, inconnu à l'avance**.

### 2.3 Halts et circuit breakers

Un **halt** est une interruption temporaire de cotation décidée par la place. Causes usuelles : annonce majeure en attente, mouvement violent du cours, doute sur l'information disponible.

Côté américain, il existe des **circuit breakers** à l'échelle de l'indice : des pauses automatiques de la cotation si l'indice phare chute de certains seuils dans la journée (les paliers historiques sont de l'ordre de −7 %, −13 %, −20 % sur le S&P 500 — repères, à re-vérifier auprès de la place concernée).

**Pour le projet** : un halt n'est pas une panne, c'est un protocole conçu pour laisser l'information circuler avant que les prix ne se forment. Un ordre placé pendant un halt attend la reprise.

## 3. Lire un graphique

### 3.1 OHLC : la matière première

Toute bougie ou barre résume quatre prix d'une période : **O**uverture, plus **H**aut, plus **B**as, **C**lôture.

```text
   |    ← plus haut (mèche haute)
   █
   █    ← corps : de l'ouverture à la clôture
   █
   |    ← plus bas (mèche basse)
```

- Clôture > ouverture : bougie **haussière** (souvent verte ou pleine).
- Clôture < ouverture : bougie **baissière** (souvent rouge ou creuse).
- Les mèches montrent jusqu'où le prix est allé **sans** s'y installer.

### 3.2 Volumes

Sous le prix, une deuxième courbe : le volume échangé par période. Règle de lecture (heuristique, pas une loi) :

- Un mouvement de prix **accompagné de volumes élevés** est plus « signifiant » qu'un mouvement sur volumes faibles.
- Une cassure de support/résistance sur faible volume est plus souvent remise en question.

### 3.3 Unités de temps (UT)

Le même titre, en UT 5 minutes, journalière ou hebdomadaire, raconte des histoires différentes. Protocole de lecture recommandé pour débuter :

1. Commencer par l'UT **journalière** : une bougie = une séance, le bruit y est le plus lisible.
2. Regarder l'UT hebdomadaire pour la tendance de fond.
3. Ne descendre vers les UT courtes qu'avec un objectif précis (heure d'entrée, comportement autour d'un niveau).
4. Toujours noter sur quel UT repose une observation — « le titre est haussier » n'a de sens que **relativement à une UT**.

## 4. Indicateurs de base

Aucun indicateur ne prédit l'avenir ; ils **résument** le passé pour poser des questions utiles. C'est l'encadrement permanent de ce projet.

### 4.1 Moyennes mobiles (MM)

- **MM simple (SMA)** : moyenne arithmétique des N dernières clôtures, recalculée à chaque clôture.
- Usages : direction (la MM monte, descend, s'aplatit), zones de référence (MM 50 et 200 jours sont très regardées).
- Limite : retard. Une MM 200 jours réagit lentement ; sur un retournement vif, elle est en retard sur le prix — c'est voulu, elle lisse.

### 4.2 RSI (14 périodes, réglage usuel)

- Borne 0-100, compare la force des hausses et des baisses récentes.
- Convention de lecture : > 70 dit « suracheté », < 30 « survendu ». Ces seuils décrivent un état de momentum, **pas** un signal d'achat ou de vente mécanique : un RSI à 75 peut rester à 75 pendant des semaines sur une valeur en forte tendance.
- Le vrai usage pédagogique : repérer les **divergences** (le prix fait un nouveau sommet, le RSI non) et s'interroger, pas agir par réflexe.

### 4.3 Volatilité

- **Règle empirique de base** : regarder l'amplitude des bougies récentes. Des mèches longues et des gaps fréquents = volatilité élevée.
- **ATR (Average True Range)** : moyenne de l'étendue vraie de chaque période (high-low, en tenant compte des gaps). L'ATR sert à dimensionner stops et objectifs **proportionnellement au comportement du titre** : le même stop à −5 % est très large pour un ETF d'indice et très étroit pour une small cap.
- La volatilité est symétrique : elle amplifie les gains et les pertes.

## 5. Vocabulaire d'un broker type

L'écran d'un courtier (interface **simulée** dans ce projet) affiche une liste de mots récurrents :

| Élément d'interface | Signification |
|---|---|
| **Ticker / symbole** | Code abrégé du titre (ex. `AAPL`, `MC` pour LVMH sur Euronext) |
| **Bid / Ask** | Meilleur prix acheteur / meilleur prix vendeur ; le « dernier » cours est le dernier échange |
| **Qté / Quantité** | Nombre de titres demandé dans l'ordre |
| **Type** | Marché / Limite / Stop / Stop-limit |
| **TIF (Time In Force)** | Durée de vie de l'ordre : *Day* (jour), *GTC* (annulé jusqu'à révocation), etc. |
| **Valeur liquidative / solde espèces** | Cash disponible dans le compte (fictif ici) sur 100 % du projet |
| **Positions ouvertes** | Lignes détenues : titre, quantité, prix moyen d'achat, P&L latent |
| **P&L (profit and loss)** | Gains/pertes réalisés et latents, en € et en % |
| **Frais** | Commission éventuelle par ordre — toujours la compter dans les exercices, elle change le résultat réel |

**Rappel du périmètre** : ce vocabulaire sert à décrire l'interface **simulée** du projet. Aucune ouverture de compte réel, aucun identifiant, aucune donnée privée dans le dépôt.

## 6. Hors périmètre (pour être explicite)

- Pas de données temps réel : les exercices s'appuient sur des cours de démonstration, historiques publics ou fictifs et signalés comme tels.
- Pas d'ordres réels, pas de levier, pas de produits dérivés dans les exercices de base.
- Pas de recommandation : « le titre X semble en tendance haussière sur l'UT journalière » est une **observation** ; « il faut acheter X » ne doit jamais apparaître dans ce dépôt.
