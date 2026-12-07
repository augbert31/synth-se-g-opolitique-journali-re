# Glossaire — École Trading

> Document **pédagogique**. Aucun contenu ici n'est un conseil en investissement.
> Chaque terme : définition simple + exemple concret. Les exemples chiffrés sont
> illustratifs (souvent fictifs), jamais des données de marché en temps réel.
> Ce fichier est **croissable** : tout nouveau terme rencontré dans le projet
> (synthèses, leçons, décisions de portefeuille) est ajouté ici, dans le thème
> qui convient — ou dans un nouveau thème créé pour l'occasion.

État : 60 termes, 6 thèmes. Dernière mise à jour : 2026-12-07.

---

## 1. Marchés et actions

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **Action** | Part de propriété d'une entreprise. En détenir une signifie être propriétaire d'une fraction de cette entreprise, avec les droits attachés (vote en assemblée, dividende). | Acheter 10 actions d'une société valorisée 1 Md€ = posséder une part infime mais réelle de cette société. |
| **Marché boursier (place de cotation)** | Endroit organisé où acheteurs et vendeurs se rencontrent pour échanger des titres, selon des règles communes (horaires, supervision). | Euronext Paris, NYSE, Nasdaq. |
| **Capitalisation boursière** | Valeur totale d'une société cotée : cours de l'action × nombre d'actions. | Société avec 1 M d'actions cotées à 50 € = capitalisation de 50 M€. |
| **Indice boursier** | Panier de valeurs choisi pour représenter un marché ou un ensemble d'entreprises ; sa variation résume la tendance d'ensemble. | Le CAC 40 regroupe 40 grandes sociétés cotées à Paris ; le S&P 500 en regroupe 500 aux États-Unis. |
| **Cours (prix de marché)** | Dernier prix auquel un titre s'est échangé ; il résulte de la rencontre entre acheteurs et vendeurs. | « Le cours est passé de 48 € à 51 € » : le dernier échange s'est fait à un prix supérieur. |
| **Dividende** | Partie du bénéfice qu'une entreprise distribue volontairement à ses actionnaires. | Une société verse 1,50 € par action et par an : qui détient 100 actions reçoit 150 € brut. |
| **Bénéfice par action (BPA)** | Bénéfice net de l'entreprise divisé par son nombre d'actions ; mesure sa rentabilité par action détenue. | 10 M€ de bénéfice net pour 2 M d'actions = BPA de 5 €. |
| **Secteur** | Regroupement d'entreprises dont l'activité principale est semblable. | Technologie, énergie, banques, santé, industrie. |
| **Blue chip** | Grande entreprise réputée solide et échangée sur de longs volumes. | Les composantes majeures d'un grand indice sont souvent appelées ainsi — ce n'est **pas** une garantie de performance. |
| **Large / mid / small cap** | Classement des entreprises par taille de capitalisation (grande, moyenne, petite). | Une société cotant 500 M€ est plutôt « small cap » face à une valeur de 200 Md€. |
| **Introduction en bourse (IPO)** | Première mise en vente des actions d'une société au public. | Une société familiale vend 20 % de son capital en bourse pour financer sa croissance. |
| **Liquidité** | Facilité d'acheter ou vendre vite, sans faire bouger le prix. Un titre très échangé est liquide ; un titre rare peut être difficile à revendre. | Sur une grande valeur, vendre 1 000 actions se fait en secondes ; sur une petite valeur, cela peut faire chuter le prix à lui seul. |

## 2. Ordres et exécution

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **Ordre au marché** | Ordre d'acheter ou vendre immédiatement, quel que soit le prix. Priorité : la certitude d'exécution. | Le cours est à 49,80 € ; l'ordre s'exécute aussitôt, peut-être à 49,82 € si le prix bouge entre-temps. |
| **Ordre à cours limité** | Ordre qui ne s'exécute qu'à un prix fixé (ou mieux). Priorité : le prix, au risque de ne pas être exécuté. | « Achat limite 48 € » : si le cours ne descend jamais à 48 €, l'ordre reste sans effet. |
| **Ordre stop (seuil de déclenchement)** | Ordre qui ne devient actif que lorsque le cours franchit un seuil. Sert souvent à couper une perte. | Détention à 50 € avec stop à 45 € : si le cours tombe à 45 €, un ordre de vente se déclenche. |
| **Stop-loss** | Ordre stop de vente destiné à limiter la perte d'une position. | Un stop-loss ne **garantit** pas le prix : sur un gap d'ouverture à 42 €, la vente se fera vers 42 €, pas à 45 €. |
| **Take-profit (limite de sortie)** | Ordre de vente à cours limité placé pour encaisser un gain atteint. | Achat à 50 €, take-profit à 55 € : la vente s'exécute si le cours monte à 55 €. |
| **Ordre stop-limit** | Combinaison : au franchissement du seuil, l'ordre devient un ordre à cours limité (et non au marché). Protège le prix, risque de non-exécution. | Stop à 45 €, limite à 44,90 € : si le cours plonge plus vite, l'ordre peut ne pas être exécuté du tout. |
| **Spread (bid-ask)** | Écart entre le meilleur prix acheteur (bid) et le meilleur prix vendeur (ask). C'est un coût invisible d'entrée et de sortie. | Bid 49,95 € / ask 50,05 € : un achat immédiat paie 50,05 €, une vente immédiate ne rapporte que 49,95 €. |
| **Slippage** | Écart entre le prix espéré au moment de l'ordre et le prix réellement obtenu. | Stop déclenché à 45 € dans un marché qui tombe vite : exécution à 44,10 €. |
| **Carnet d'ordres** | Liste, à un instant donné, de tous les ordres d'achat et de vente en attente avec leurs prix et quantités. | Côté vente : 200 actions à 50,05 €. Côté achat : 150 actions à 49,95 €. Le prix se forme entre les deux. |
| **Courtier (broker)** | Intermédiaire qui transmet les ordres au marché. Dans ce projet, on **simule** son interface, aucun compte réel n'est utilisé. | Un broker type affiche : ticker, cours, bid/ask, boutons achat/vente, types d'ordres, frais. |

## 3. Analyse graphique et technique

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **OHLC** | Pour une période donnée : prix d'**O**uverture, le plus **H**aut, le plus **B**as, de **C**lôture. La base de toute bougie. | Bougie du jour : ouverture 50 €, plus haut 51,20 €, plus bas 49,40 €, clôture 50,80 €. |
| **Chandelier japonais (candlestick)** | Représentation graphique de l'OHLC : un corps (ouverture-clôture) et des mèches (haut-bas). | Corps vert (ou plein) = clôture > ouverture ; corps rouge (ou creux) = clôture < ouverture. |
| **Unité de temps (UT)** | Durée que représente chaque bougie ou chaque point du graphique. Le même titre raconte des histoires différentes selon l'UT. | En UT 5 min, le titre fait des zigzags ; en UT hebdomadaire, il montre une tendance de fond. |
| **Tendance** | Direction générale du cours : haussière (hausse des creux et des sommets), baissière (l'inverse), ou range (pas de direction nette). | Si chaque repli s'arrête plus haut que le précédent, la tendance est haussière. |
| **Support** | Zone de prix où les acheteurs ont, par le passé, arrêté la baisse. Ce sont des zones probables, jamais des certitudes. | Le cours a rebondi trois fois vers 45 € : les traders parlent de support à 45 €. |
| **Résistance** | Zone de prix où les vendeurs ont, par le passé, arrêté la hausse. | Chaque tentative au-dessus de 55 € a échoué : résistance à 55 €. |
| **Moyenne mobile (MM)** | Moyenne des cours sur une fenêtre glissante (20, 50, 200 séances…) ; elle lisse le bruit pour montrer la tendance. | La MM 50 jours additionne les 50 dernières clôtures et se recalcule chaque jour. |
| **RSI (indice de force relative)** | Indicateur borné 0-100 qui compare l'ampleur des hausses et des baisses récentes. Traditions de lecture : > 70 « suracheté », < 30 « survendu » — à utiliser avec prudence. | RSI à 75 sur une valeur en forte hausse : le momentum est fort, mais rien ne dit que le cours « doit » baisser. |
| **Volume** | Nombre de titres échangés sur une période. Sert à mesurer la force d'un mouvement. | Hausse de 3 % avec un volume triple de la moyenne = mouvement plus « crédible » qu'une hausse de 3 % sur volume faible. |
| **Gap (trou de cotation)** | Espace entre le cours de clôture d'une période et le cours d'ouverture de la suivante, sans échange entre les deux. | Clôture à 50 €, ouverture le lendemain à 47 € après une annonce : gap baissier. |

## 4. Risque et portefeuille

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **Volatilité** | Amplitude des variations d'un actif. Plus un titre bouge fort et vite, plus il est volatil, dans les deux sens. | Une action qui fait ±5 % par jour est bien plus volatile qu'une qui fait ±0,5 %. |
| **Écart-type** | Mesure statistique de la dispersion autour d'une moyenne ; c'est une façon chiffrée de la volatilité. | Un titre dont les variations quotidiennes s'écartent typiquement de ±2 % de leur moyenne a un écart-type élevé face à ±0,3 %. |
| **Drawdown** | Baisse subie depuis un sommet, jusqu'au creux qui suit. | Un portefeuille passe de 10 000 € à 8 500 € : drawdown de 15 %. |
| **Exposition** | Part du portefeuille engagée sur un actif, un secteur ou une idée. | 40 % du portefeuille en valeurs technologiques = exposition tech de 40 %. |
| **Taille de position (position sizing)** | Méthode qui décide combien investir dans une idée, en fonction du risque accepté, avant même d'entrer. | Risque maximal 1 % du capital par idée avec stop à -10 % → position ≤ 10 % du capital. |
| **Ratio gain/perte (risk-reward)** | Comparaison entre ce qu'on espère gagner et ce qu'on accepte de perdre sur une position. | Entrée à 50 €, stop à 45 € (risque 5 €), objectif 60 € (gain 10 €) → ratio 2:1. |
| **Corrélation** | Tendance de deux actifs à bouger ensemble. Une forte corrélation réduit l'intérêt de les combiner. | Deux valeurs bancaires très corrélées : détenir les deux ne diversifie presque rien. |
| **Diversification** | Répartir le capital sur des actifs et secteurs peu corrélés pour qu'une seule erreur ne soit pas fatale. | 10 lignes sur 5 secteurs : la chute d'une ligne fait perdre ~10 % du capital au plus, pas 100 %. |
| **Levier** | Investir plus que son capital en empruntant. Amplifie les gains **et** les pertes — dangereux pour un débutant. | Avec un levier 5, une baisse de 10 % du sous-jacent = perte de 50 % de la mise. |
| **Biais cognitif** | Erreur de jugement systématique (peur de manquer une hausse, refus de couper une perte…). | Vendre gagnant trop vite et garder les perdants « pour se refaire » est un biais classique. |

## 5. Macroéconomie

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **Banque centrale** | Institution qui régit la monnaie et le crédit d'une zone : taux directeurs, création monétaire. | La Réserve fédérale américaine (Fed), la Banque centrale européenne (BCE). |
| **Taux directeur** | Taux auquel la banque centrale prête aux banques ; il se répercute sur tous les taux de l'économie. | Taux directeurs relevés : crédit plus cher, consommation et investissement freinés. |
| **Inflation** | Hausse générale et durable des prix, qui érode le pouvoir d'achat. | Une inflation de 3 % par an : ce qui coûtait 100 € en coûte 103 un an plus tard. |
| **Obligation** | Titre de dette : le détenteur prête de l'argent à un État ou à une entreprise contre des intérêts réguliers. | Une obligation d'État à 10 ans verse un coupon annuel et rembourse le capital à l'échéance. |
| **Rendement (taux d'une obligation)** | Rendement annuel d'une obligation, qui varie en sens inverse de son prix. | Les investisseurs vendent des obligations → leur prix baisse → leur taux monte. |
| **PIB** | Somme des richesses produites par un pays sur une période ; mesure principale de l'activité. | Un PIB en croissance signale une économie qui produit plus qu'avant. |
| **Récession** | Période de repli prolongé de l'activité économique (définitions usuelles : deux trimestres consécutifs de baisse du PIB, aux États-Unis). | En récession, les bénéfices des entreprises baissent souvent, ce qui pèse sur les cours. |
| **Devise / taux de change** | Valeur d'une monnaie contre une autre ; elle influence les exportations, importations et résultats des sociétés. | Dollar plus fort : les exportateurs européens voient leurs ventes aux États-Unis rapporter moins en euros. |
| **Emplois (ex. NFP)** | Statistique mensuelle de création d'emplois (les « non-farm payrolls » américains), très suivie par les marchés comme thermomètre de l'économie. | Des créations d'emplois très supérieures aux attentes peuvent renchérir les paris sur les taux. |
| **Cycle économique** | Alternance de phases d'expansion et de ralentissement de l'économie. | Les valeurs « cycliques » (industrie, luxe) suivent le cycle ; d'autres y sont moins sensibles. |

## 6. Géopolitique de la finance

| Terme | Définition simple | Exemple concret |
|---|---|---|
| **Valeur refuge** | Actif vers lequel l'argent se tourne en période de peur : or, dollar (historiquement), dette d'État sûre. | En tension géopolitique, le prix de l'or monte souvent — tendance passée, pas une loi. |
| **Matière première (commodity)** | Ressource brute cotée en bourse : pétrole, gaz, métaux, blé… | Le pétrole Brent et le WTI sont les deux repères mondiaux du baril. |
| **OPEP+** | Alliance de pays producteurs de pétrole qui coordonnent leur production pour influencer le prix du baril. | Une annonce de baisse de production fait souvent monter le prix du baril. |
| **Sanctions** | Mesures économiques (gel d'avoirs, embargos, exclusion financière) prises par des États contre un pays ou des entités. | Des sanctions sur un producteur d'énergie réduisent l'offre mondiale et peuvent faire grimper les prix. |
| **Droit de douane / guerre commerciale** | Taxe sur les importations ; l'escalade des droits de douane entre pays brouille le commerce et les chaînes de production. | Des droits de douane sur l'acier rendent les importations plus chères et touchent les industriels qui en dépendent. |
| **Chaîne d'approvisionnement** | Ensemble des étapes qui mènent un produit de ses composants au consommateur ; sensible aux événements géopolitiques. | Un blocage d'un canal ou d'un détroit majeur retarde les livraisons et renchérit le fret. |
| **Risque pays / prime de risque** | Surcoût de rendement que demandent les investisseurs pour accepter le risque d'un pays instable. | Face à une incertitude, les investisseurs peuvent exiger un rendement plus élevé pour prêter ou investir. |
| **Incertitude** | Situation où l'on ne peut pas chiffrer les probabilités. En finance, l'incertitude pèse souvent autant que les mauvaises nouvelles certaines. | Un conflit dont on ignore l'issue : les marchés baissent non pas parce que le pire est sûr, mais parce qu'on ne peut pas l'exclure. |

---

## Règles de ce glossaire

1. **Un terme = une ligne** : définition simple + exemple. Si ça ne tient pas, c'est une leçon, pas un terme.
2. **Honnêteté** : les termes qui sonnent comme des certitudes (« suracheté », « refuge ») gardent leur marge de doute dans la définition.
3. **Croissance** : lors de l'ajout d'un terme, mettre à jour le compte en tête de fichier et la date.
