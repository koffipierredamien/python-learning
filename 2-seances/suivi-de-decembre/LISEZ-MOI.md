# 🎄 Le suivi du mois de décembre

> **Le problème d'un mois de congé n'est pas qu'on arrête d'enseigner. C'est qu'on arrête
> d'exister.** Un enfant à qui l'on n'écrit pas pendant quatre semaines revient en janvier avec
> l'impression d'avoir tout oublié — et il a raison, parce que personne ne lui a rien demandé.
>
> Ce dossier contient **quatre envois, un par semaine**, pour que le fil ne casse pas.
> Tout est prêt : il n'y a rien à écrire, seulement à envoyer, et à répondre.

---

## 1. Le principe des quatre semaines

**Un envoi par semaine, le mercredi.** Chaque envoi comporte **deux choses** :

| | |
|---|---|
| 🃏 **Une carte mémo** | Une image, une notion, à garder. Elle se lit en deux minutes sur un téléphone, **et elle se lit même par ceux qui ne feront rien d'autre** |
| 🎯 **Une chose à faire** | Qui alterne : téléphone / ordinateur / téléphone / ordinateur. **Personne n'est exclu deux semaines de suite** |

**Rien de neuf n'est enseigné** : tout tient dans ce qui a été vu jusqu'à la boucle `while`.

---

## 2. Le calendrier

| Quand | La carte mémo | La chose à faire | Pour qui | Durée |
|---|---|---|---|---|
| **Semaine 1** | 📝 [n°1 — Texte ou nombre ?](cartes-memo/carte-1-texte-ou-nombre-1.png) | 🧠 [**Le questionnaire de décembre**](semaine-1-quiz/) — 20 questions, corrigées automatiquement | tout le monde | 20 min, téléphone |
| **Semaine 2** | 🚩 [n°2 — La cascade](cartes-memo/carte-2-la-cascade-1.png) | 💰 [**La Tirelire**](semaine-2-la-tirelire/exercice-la-tirelire.pdf) — un programme à écrire, aucune consigne de code | ordinateur | 45 min |
| **Semaine 3** | 📦 [n°3 — La liste et l'indice](cartes-memo/carte-3-la-liste-et-l-indice-1.png) | ⚡ [**Le Défi express**](semaine-3-defi-express/defi-express-1.png) — 5 programmes, « qu'est-ce qui s'affiche ? » | tout le monde | 10 min, téléphone |
| **Semaine 4** | 🔄 [n°4 — La boucle](cartes-memo/carte-4-la-boucle-1.png) | 🏆 [**Le Quiz de ta famille**](semaine-4-projet-des-vacances/projet-le-quiz-de-la-famille.pdf) — le projet des vacances | ordinateur | libre |

> **L'ordre des cartes n'est pas innocent.** La n° 4 (la boucle) arrive **la semaine du projet**,
> parce que c'est là qu'ils en auront besoin pour aller plus loin. Et la n° 2 (la cascade) arrive
> **la semaine de la Tirelire**, qui en est pleine.

---

## 3. Semaine 1 — 🧠 le questionnaire

| | |
|---|---|
| **Le script** | [`semaine-1-quiz/quiz-decembre.gs`](semaine-1-quiz/quiz-decembre.gs) — à coller dans [script.google.com](https://script.google.com) |
| **Format** | **20 questions à choix multiples, 20 points** |
| **Correction** | **100 % automatique** |

**Six parties :** texte ou nombre · `if` / `else` et le décalage · la liste et l'indice ·
`and` / `or` · la cascade `elif` · **et la boucle `while`** — c'est le premier questionnaire qui
la contient.

### Les trois réglages, comme d'habitude

1. **[script.google.com](https://script.google.com)** → Nouveau projet → effacer le code présent →
   coller **tout** le `.gs` → **▶ Exécuter** (autoriser à la première utilisation).
   Le journal affiche **le lien à envoyer**.
2. 🔴 **L'ÉTAPE QU'ON OUBLIE.** Formulaire → **⚙ Paramètres → Questionnaires** :
   « Publier les notes » sur **Immédiatement après chaque envoi**, et cochez **les trois cases**
   de « Le participant peut voir ». *Sans ces quatre clics, l'élève n'a ni note ni correction.*
3. **Recette :** répondez vous-même. Le bouton **« Afficher le score »** doit apparaître.

---

## 4. Semaine 2 — 💰 La Tirelire

**[L'énoncé](semaine-2-la-tirelire/exercice-la-tirelire.pdf)** (2 images) ·
**[le corrigé](semaine-2-la-tirelire/correction-la-tirelire.pdf)**, qui **ne part pas aux élèves** ·
**[le `.py`](semaine-2-la-tirelire/correction-la-tirelire.py)**

Sept jours, une tirelire, un objectif de 10 000 F. Aucune consigne de code : un comportement, un
écran, cinq essais. **Un seul piège, et il est magnifique :** si `total = 0` est écrit **dans** la
boucle, la tirelire se vide chaque jour — et aucune erreur rouge ne le signale.

> **Ne corrigez pas la ligne.** Faites mettre **1000 sept fois**, et faites lire **1000** à voix
> haute. C'est la leçon des « boîtes du départ » en une seconde.

La page 2 est **une question bonus**, qui demande comment s'arrêter **sans savoir à l'avance combien
de tours** — et qui fait buter sur un vrai problème : si `0` veut dire « j'ai fini », il ne peut plus
vouloir dire « je ne mets rien aujourd'hui ». *Celui qui voit ça tout seul a compris ce qu'est un
cas particulier.*

---

## 5. Semaine 3 — ⚡ Le Défi express

**[Une seule image](semaine-3-defi-express/defi-express-1.png)** ·
**[les réponses](semaine-3-defi-express/correction-defi-express-1.png)**, pour vous

Cinq programmes, cinq fois la même question : *qu'est-ce qui s'affiche ?* Ils répondent **par
message**, de tête. Dix minutes, et personne n'a besoin d'ordinateur.

Les quatre premiers vérifient une carte mémo chacun. **Le cinquième les vérifie toutes à la fois** :
c'est le piège du total qui repart à zéro.

> **Comment s'en servir :** ne renvoyez pas la feuille des réponses. Répondez à chacun
> **individuellement**, en citant seulement le numéro qu'il a manqué et la carte qui va avec.
> **Celui qui trouve le n° 5 a compris la boucle — dites-le-lui.**

---

## 6. Semaine 4 — 🏆 Le projet des vacances

**[L'énoncé](semaine-4-projet-des-vacances/projet-le-quiz-de-la-famille.pdf)** ·
**[une solution](semaine-4-projet-des-vacances/correction-le-quiz-de-la-famille.py)**, pour vous

Ils écrivent **leur propre quiz**, cinq questions de leur choix, et **le font jouer à quelqu'un de
la maison**. Rien de neuf : des variables, `input`, un compteur, une cascade.

**C'est le seul document du mois où il n'y a pas de bonne réponse.** Ce qu'on demande n'est pas un
programme parfait : c'est que quelqu'un y joue pour de vrai, et que l'enfant sache expliquer
**une ligne au hasard** si on la lui montre.

> **Pourquoi la famille :** pendant les congés, l'enfant qui montre son programme à sa mère obtient
> quelque chose qu'aucun exercice ne donne — **la preuve que ça sert à quelque chose.** Et la
> famille voit ce que fait le camp.

Le prolongement ⭐ est un vrai test de compréhension : pour enchaîner deux parties, les points se
remettent à zéro **dedans** — **l'inverse de la tirelire.** Celui qui le trouve sans qu'on le lui
dise ne recopie pas : il a compris.

---

## 7. Ce qu'on fait des réponses — c'est ça, le suivi

**La règle est simple, et elle tient en une ligne : à chaque enfant qui renvoie quelque chose, on
répond personnellement, le jour même, en deux phrases.**

| Ce qui revient | Ce qu'on répond |
|---|---|
| Une note au questionnaire | *« 16 sur 20, bravo. Regarde la question 19, c'est la seule du lot sur la boucle. »* |
| Une photo d'écran qui marche | **On le dit à toute la classe** au retour, nommément. C'est la monnaie du camp |
| Une photo d'écran qui plante | On ne donne **jamais** la ligne corrigée. On donne **un essai à faire** : *« tape 1000 sept fois et dis-moi ce que tu lis »* |
| Rien du tout, deux semaines de suite | **Un message à la famille**, pas à l'enfant. Sans reproche : on demande juste si tout va bien |

**Notez qui renvoie quoi** dans l'onglet `Révisions maison` du
[classeur de suivi](../../3-suivi/LISEZ-MOI.md). Au retour, ce tableau vaut tous les discours :
on sait qui a tenu, et on sait qui a besoin d'être repris en main **dès la première séance**.

> ⚠️ **Et la règle qui compte le plus :** si personne ne renvoie rien une semaine, **ce n'est pas
> l'enfant qui a lâché, c'est l'envoi qui était trop long.** Raccourcissez la semaine suivante :
> une carte mémo seule vaut mieux qu'un exercice que personne n'ouvre.

---

## 8. Les quatre messages, prêts à coller

### Semaine 1 — le questionnaire

```
Bonjour à tous, et que la paix soit avec vous.

Les cours sont en congé, mais nous restons avec vos enfants.
Chaque semaine de ce mois, ils recevront deux choses : une fiche
à garder, et un petit travail. Rien n'est noté, et rien ne prend
plus de vingt minutes.

Cette semaine :
- la fiche n° 1, en image : TEXTE OU NOMBRE ? Qu'il la garde.
- un questionnaire de vingt questions, depuis un téléphone. Il
  voit sa note et les explications tout de suite, et il peut le
  refaire autant de fois qu'il veut.
  Le lien : <COLLER LE LIEN ICI>

Bonnes fêtes à toute la famille.
```

### Semaine 2 — La Tirelire

```
Bonjour à tous.

Voici le travail de cette semaine.

- la fiche n° 2, en image : LA CASCADE. Qu'il la garde avec la
  première.
- un programme à écrire, pour ceux qui ont un ordinateur : une
  tirelire, sept jours, un objectif. Deux images jointes.

Comme d'habitude, on ne lui dit pas quoi écrire : on lui dit ce
que le programme doit faire. Qu'il réfléchisse d'abord sur papier,
c'est la partie la plus importante.

Quand ça marche, qu'il nous envoie une photo de son écran.
```

### Semaine 3 — Le Défi express

```
Bonjour à tous.

Cette semaine, c'est court, et c'est pour tout le monde : pas
besoin d'ordinateur.

- la fiche n° 3, en image : LA LISTE ET L'INDICE.
- LE DÉFI EXPRESS : cinq petits programmes, une image. Pour
  chacun, une seule question : qu'est-ce qui s'affiche ?

Qu'il réponde de tête, et qu'il nous renvoie ses cinq réponses
par message. Dix minutes suffisent. Le dernier est un piège :
nous verrons qui le repère.
```

### Semaine 4 — Le projet des vacances

```
Bonjour à tous.

Pour terminer l'année, quelque chose d'un peu différent.

- la fiche n° 4, en image : LA BOUCLE.
- LE QUIZ DE TA FAMILLE : votre enfant écrit son propre jeu de
  questions - les siennes, sur ce qu'il veut - et le fait jouer
  à quelqu'un de la maison.

Prenez cinq minutes pour y jouer avec lui. C'est le meilleur
moment de tout le mois, et c'est tout ce qu'on lui demande :
que son programme tourne devant vous, et qu'il sache vous
expliquer ce qu'il a écrit.

Qu'il nous envoie une photo de l'écran, en nous disant qui a
joué et quel score il a eu.

Merci pour cette année, et bonnes fêtes à toute la famille.
```

---

## 9. Ce qui est volontairement absent

| | Pourquoi |
|---|---|
| **Aucune notion nouvelle** | Un congé ne s'apprend pas tout seul. On consolide, on n'avance pas |
| **Aucune date sur les documents des élèves** | Ils se lisent sur un téléphone, et ils doivent pouvoir resservir tels quels |
| **Rien à imprimer** | Tout part en image. Personne n'a d'imprimante pendant les congés |
| **Aucun classement, aucune note qui compte** | Ce qui est recherché, c'est qu'ils ouvrent le message. Rien d'autre |
