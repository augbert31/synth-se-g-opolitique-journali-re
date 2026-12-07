# Leçon 001 — Le marché et l'action : qui fixe le prix ?

> **Module 1 · Fondations** · Durée estimée : 45 min · Prérequis : aucun.
> Projet **pédagogique** : portefeuille fictif, aucun ordre réel, aucune recommandation d'investissement.
> Les exemples chiffrés de cette leçon sont **fictifs et construits pour apprendre** — aucun ne décrit un titre réel du jour.

**Objectif.** À la fin de cette leçon, tu sais :
1. expliquer ce qu'est une action et ce que possède réellement son détenteur ;
2. expliquer pourquoi le cours d'une action monte ou descend (la rencontre offre/demande) ;
3. lire un carnet d'ordres simplifié et expliquer le spread bid-ask ;
4. nommer les trois verrous d'honnêteté qui serviront dans tout le projet.

---

## 1. Qu'est-ce qu'une action ?

Une entreprise a besoin d'argent pour investir. Elle peut l'emprunter, ou **vendre des parts d'elle-même** : ces parts sont des actions. Acheter une action, ce n'est pas « parier sur un numéro » : c'est **devenir propriétaire d'une fraction de l'entreprise**.

Concrètement, être actionnaire donne en général :
- une part de la valeur de l'entreprise (si elle vaut 1 Md€ et qu'il existe 10 M d'actions, chaque action « porte » 100 € de valeur, en première approximation) ;
- une part des bénéfices distribués, s'il y en a : le **dividende** ;
- un vote en assemblée, proportionnel au nombre d'actions.

Ce que l'action **n'est pas** : une promesse. L'entreprise peut perdre de la valeur, suspendre son dividende, voire disparaître. Le prix de l'action reflète ce que le marché **croit** qu'elle vaut — c'est le sujet de la section 2.

> 📖 Glossaire : `action`, `dividende`, `capitalisation boursière`.

## 2. Qui fixe le prix ? Personne — et tout le monde

Le point le plus contre-intuitif du cours : **il n'existe pas de « prix officiel » d'une action**, décidé par une autorité. Il existe uniquement **des acheteurs et des vendeurs qui se mettent d'accord, échange par échange**.

Deux façons d'acheter :
1. **Au marché** : un acheteur accepte de payer ce que demandent les vendeurs en attente → échange immédiat.
2. **À cours limité** : l'acheteur annonce son prix et attend qu'un vendeur l'accepte → échange seulement s'il y a accord.

Le « cours » affiché partout n'est que le **dernier prix accepté par les deux parties**. Si aucun échange n'a lieu, le cours ne bouge pas — même si la situation de l'entreprise a changé.

### Pourquoi le prix bouge : la logique du carnet

Imaginons une entreprise fictive, *Aurora SA*, et le carnet de ses ordres en attente :

```text
            VENDEURS (ask)
  Prix   | Quantité
  51,00 €|   100
  50,10 €|   200
  50,05 €|   150   ← meilleur prix vendeur (ask)
  ------ + --------  ← le cours « vivant » se forme ici
  49,95 €|   300   ← meilleur prix acheteur (bid)
  49,90 €|   400
  49,50 €|   500
            ACHETEURS (bid)
```

Trois lectures de ce carnet :

- **Le spread** : 49,95 € / 50,05 €. Écart de 0,10 €. Un acheteur impatient paie 50,05 € ; un vendeur impatient encaisse 49,95 €. Ce dixième d'euro perdu à chaque aller-retour est un **coût invisible** — il est faible sur les grandes valeurs, large sur les petites.
- **La profondeur** : 1 350 actions sont en vente jusqu'à 51 €, 1 200 en achat jusqu'à 49,50 €. Un ordre énorme épuise ces quantités et déplace le prix : c'est la notion de **liquidité**.
- **Le prix bouge quand les accords changent de zone**. Si une mauvaise nouvelle arrive et que les acheteurs retirent leurs ordres, le prochain échange pourra se conclure à 49 €, puis 48 € — le cours « tombe » sans que personne l'ait décidé.

### L'analogie du marché aux puces

Un marché boursier fonctionne comme un marché aux puces : le prix d'un même objet n'est écrit nulle part ; il émerge des négociations. Si dix acheteurs veulent la même vieille carte et un seul la vend, son prix monte. Si personne n'en veut, il descend. Les cours de bourse sont **exactement ça**, avec des règles en plus (horaires, supervision, transparence du carnet).

> 📖 Glossaire : `cours`, `carnet d'ordres`, `spread (bid-ask)`, `liquidité` · Protocoles : section 2.

## 3. Pourquoi les acheteurs et les vendeurs changent d'avis ?

Le carnet est la mécanique ; les **raisons** de ses mouvements sont le cœur de la finance. Elles se rangent en trois familles — et tout le projet s'attachera à les distinguer :

| Famille | Exemple | Ce que c'est |
|---|---|---|
| **Faits** | Une entreprise publie ses résultats : chiffres vérifiables | Une donnée vérifiable, sourcée, datée |
| **Interprétations** | « Ces résultats sont meilleurs que prévu, donc le titre mérite un prix plus élevé » | Un raisonnement — solide ou fragile — sur un fait |
| **Sentiments / anticipations** | « Tout le monde pense que ça va monter » ; peur de manquer une hausse | Des émotions collectives, qui peuvent déplacer les prix **indépendamment** des faits |

**Fait important** : le prix agrège tout ça en permanence. C'est pour cela qu'un titre peut chuter sur une bonne nouvelle (le marché attendait mieux) ou monter sur une mauvaise (elle était moins mauvaise que crainte).

## 4. Les trois verrous d'honnêteté du projet

Ces trois règles nous suivront dans toutes les leçons, synthèses et décisions de portefeuille fictif :

1. **Le prix n'est pas la vérité.** Il reflète un consensus momentané, qui peut être rationnel, émotif, ou les deux. On ne dit jamais « le titre vaut 50 € » mais « le titre s'échange à 50 € ».
2. **Une incertitude reste visible.** « On ne sait pas si la hausse continuera » est une phrase acceptable et même recherchée. Un chiffre inventé, un certitude de façade : jamais.
3. **Fait ≠ interprétation ≠ opinion.** Toute analyse distingue ce qui est arrivé, ce qu'on en déduit, et ce qu'on en pense.

## 5. Exercice guidé (10 min)

*Fictif.* La société *Borealis SA* (1 M d'actions en circulation) affiche ce carnet :

```text
  Vendeurs : 300 à 20,10 € · 200 à 20,00 €
  Acheteurs : 100 à 19,90 € · 400 à 19,80 €
```

1. Quel est le spread bid-ask ? → **0,10 €** (de 19,90 € à 20,00 €).
2. Tu passes un ordre d'achat **au marché** de 400 actions : à quel(s) prix s'exécute-t-il ? → 200 actions à 20,00 €, puis 300 à 20,10 € (l'ordre dépasse la première ligne du carnet). Prix moyen ≈ 20,04 €.
3. Que constates-tu sur la liquidité ? → Un ordre de 400 actions, modeste, a déjà monté le prix d'exécution de 0,10 € : le titre n'est pas très liquide.
4. La capitalisation de Borealis est-elle de 20 M€ ? → C'est une **première approximation** : 1 M d'actions × 20 € = 20 M€ si le dernier cours est 20 €. C'est l'ordre de grandeur usuel ; la valeur réelle dépendrait du nombre exact d'actions et du dernier échange.

## 6. Mini-quiz corrigé

*Réponds sans regarder les réponses, puis corrige-toi. 1 point par bonne réponse.*

**Q1.** Acheter une action, c'est :
- a) prêter de l'argent à l'entreprise
- b) devenir propriétaire d'une fraction de l'entreprise
- c) parier sur un numéro

> **Réponse : b.** Prêter de l'argent à une entreprise, c'est détenir une obligation, pas une action (leçon 020).

**Q2.** Le « cours » affiché d'une action représente :
- a) la valeur officielle calculée par la bourse
- b) le dernier prix auquel un acheteur et un vendeur se sont mis d'accord
- c) le prix minimum auquel elle s'échangera demain

> **Réponse : b.** Il n'y a pas de valeur officielle ni de garantie sur demain — le cours émergera de nouveau des échanges.

**Q3.** Le spread bid-ask est :
- a) un impôt prélevé par la bourse
- b) l'écart entre le meilleur prix acheteur et le meilleur prix vendeur
- c) la commission du courtier

> **Réponse : b.** Ce n'est ni un impôt ni une commission : c'est le **coût invisible** de l'impatience (acheter/aller vite au prix proposé par l'autre camp).

**Q4.** Une entreprise publie de bons résultats et son action baisse de 6 %. Laquelle de ces explications est **honnête** :
- a) c'est impossible, de bons résultats font toujours monter le cours
- b) le marché attendait probablement mieux, ou d'autres raisons pèsent — à vérifier avant de conclure
- c) le cours est « faux », la bourse va le corriger

> **Réponse : b.** Le prix agrège des anticipations ; un fait bon « en soi » peut décevoir face à l'attendu. On garde l'incertitude visible au lieu de forcer une explication.

**Q5.** Vrai ou faux : si tous les acheteurs retiraient leurs ordres d'un coup, le cours affiché baisserait immédiatement.

> **Réponse : Faux — subtilement.** Tant qu'**aucun échange** n'a lieu, le dernier cours affiché ne bouge pas. Ce qui change est le prix du **prochain** échange : un vendeur impatient devra descendre vers les ordres d'achat restants (ou attendre). Le cours affiché ne bouge que lorsqu'un échange a lieu.

**Barème indicatif** : 5/5 — prêt pour la leçon 002 · 3–4 — refaire l'exercice guidé · ≤ 2 — relire les sections 2 et 3.

## 7. Pour la suite

- 📖 Avant la leçon 002 : relire les entrées `indice boursier` et `capitalisation` du glossaire.
- Prochaine leçon : **002 — Les indices : CAC 40, S&P 500 et compagnie**.
- Le monde réel : ouvre gratuitement le site d'une place (ex. euronext.com ou une source publique d'indices) et retrouve le niveau d'un indice au moment de ta lecture. Note la valeur, l'heure et la source : c'est ta première donnée sourcée du projet.
