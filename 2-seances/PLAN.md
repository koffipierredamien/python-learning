# 🗺️ Où nous en sommes, et ce qui vient

> **Ce document dit la vérité du terrain, pas le programme rêvé.** Il est refait à chaque fois que
> la réalité s'écarte du plan — c'est-à-dire souvent, et c'est normal.
>
> **Dernière mise à jour : mardi 8 décembre 2026.**

---

## 1. Ce qui a réellement eu lieu

| Séance | Date | Ce qui s'est passé | Acquis |
|---|---|---|---|
| **[S01](S01-decollage/compte-rendu.md)** | 12 sept | Décollage — la théorie, les missions | ✅ |
| **[S02](S02-premier-contact/fiche-de-seance.md)** | 19 sept | `print`, la variable, `input` | ✅ |
| **[S03](S03-tp-les-joueurs/a-imprimer/quantites-et-formats.md)** | 26 sept | **TP n°1** — les deux joueurs | ✅ |
| **[S04](S04-le-jeu-compte/fiche-de-seance.md)** | 3 oct | `int()` / `str()` · *(le compteur et la décision n'ont pas été finis)* | ⚠️ partiel |
| **[S05](S05-la-decision/fiche-de-seance.md)** | 10 oct | Le compteur, les opérateurs, `if` / `else` | ✅ |
| **[S06](S06-le-plateau-se-souvient/fiche-de-seance.md)** | 17 oct | **La liste**, l'indice, `plateau[case - 1]` | ✅ |
| **[S07](S07-la-case-occupee/fiche-de-seance.md)** | 24 oct | Le `if` dans le `if`, la case déjà prise | ✅ |
| **[S08](S08-tp-le-plateau/fiche-de-seance.md)** | 31 oct | **TP n°2 — le plateau vivant** | ✅ |
| **[S09](S09-et-ou/fiche-de-seance.md)** | 7 nov | `and` / `or`, la condition unique | ✅ |
| **[S10](S10-revision-generale/revision-generale.md)** | 14 nov | **Révision générale** — *non terminée : deux manches sur cinq n'ont pas été faites* | ⚠️ partiel |
| **[S11](S11-les-trois-chemins/fiche-de-seance.md)** | 21 nov | **`elif`** — *arrêtée à la page de l'algorithme : les apprenants n'avaient ni papier ni stylo* | ⚠️ partiel |
| **[S12](S12-l-ascenseur/fiche-de-seance.md)** | 28 nov | **L'ascenseur repris avec toute la classe** — l'algorithme écrit **en nommant ses variables**, et **`while` introduit dans la foulée** | ✅ |
| 🎄 | **décembre** | **Congé.** Les séances s'arrêtent, [le suivi continue](suivi-de-decembre/LISEZ-MOI.md) — chaque mercredi, un questionnaire et un exercice | ✅ **prêt** |
| **[S13](S13-le-jeu-dit-pourquoi/fiche-de-seance.md)** | **au retour** | La cascade dans **leur jeu** : il dira enfin **laquelle** des deux raisons | 🔜 **prête, non jouée** |

### Ce que la classe sait faire, au 2 décembre

`print` · les variables · `input` · le `+` qui colle · **`int()` et `str()`** · le compteur ·
les opérateurs `>` `<` `>=` `<=` `==` `!=` · **`if` / `else`** · **le `if` dans le `if`** ·
**`and` et `or`** · **la liste et l'indice `case - 1`** · lire un message rouge ·
**`elif` et la règle du premier vrai** · **`while` et `!=`** ·
**écrire un algorithme en nommant ses variables** — *la vraie acquisition du 28 novembre.*

**Leur jeu :** il accueille les deux joueurs, affiche un plateau qui se souvient des coups, refuse
une case qui n'existe pas et une case déjà prise — mais sans dire laquelle des deux.

### Ce que la classe ne sait PAS encore faire

| | |
|---|---|
| **La cascade dans LEUR JEU** | l'atelier n'a toujours pas eu lieu : c'est la séance 13 |
| **La boucle dans LEUR JEU** | `while` est connu — sur l'ascenseur. Le jeu, lui, ne joue qu'**un seul coup** |
| **Détecter le gagnant** | elle suppose la boucle dans le jeu |
| **Les fonctions, le graphique** | plus tard |

---

## 2. Pourquoi ce dépôt a été réordonné le 20 novembre

Un parcours de sept séances avait été préparé d'avance, d'octobre à fin novembre. **La réalité en a
décidé autrement** : la révision du 14 novembre n'a pas pu aller à son terme, la répétition n'a pas
été commencée, et le `if` / `else` manquait encore d'exercices.

Les séances préparées pour la boucle, le gagnant et le tournoi **ont donc été retirées du parcours
actif** : elles annonçaient des dates fausses et un ordre qui ne tient plus.

> **Rien n'est perdu.** Tout ce qui a été retiré est dans l'historique Git, au commit
> `65667c2`, et **les générateurs sont restés en place** : une séance se reconstruit en quelques
> secondes le jour où elle reprendra sa place. Voir
> [`generateurs/LISEZ-MOI.md`](generateurs/LISEZ-MOI.md).

> **Et le 28 novembre, l'écart s'est reproduit — en mieux.** La séance préparée n'a pas été jouée :
> la classe est revenue sur l'ascenseur, et `while` y est arrivé **parce que recopier trois fois le
> même bloc était devenu absurde**. C'est exactement la règle n°4 d'en bas, appliquée sans l'avoir
> cherché. La séance préparée **n'a rien perdu** : elle est simplement devenue la 13.

**La règle qu'on se donne désormais : on prépare la séance suivante, pas le trimestre.**
Le parcours d'ensemble reste celui du [README](../README.md) ; le calendrier, lui, se décide
chaque semaine, sur ce qui a été réellement compris.

---

## 3. La séance 13 — [« Le jeu dit enfin pourquoi »](S13-le-jeu-dit-pourquoi/fiche-de-seance.md)

> ℹ️ **Elle n'a pas été jouée le 5 décembre, et le congé a commencé avant.** Elle attend telle
> quelle : rien n'y périme, puisqu'elle n'apporte aucune notion nouvelle. **C'est la première
> séance au retour** — il n'y aura que la date à changer, dans la fiche et dans le déroulé.

### ⚠️ D'où elle part

**La brique du jeu n'a jamais été posée.** La séance 11 a donné `elif` sans la pratique ; la 12 est
partie sur l'ascenseur. Le jeu continue donc de dire « la case n'existe pas **ou** elle est déjà
prise », sans dire laquelle.

| Ce qui est déjà acquis | Ce que la séance 13 ajoute |
|---|---|
| `elif`, la règle du premier vrai, l'ordre des conditions | **La cascade dans LEUR JEU** — la brique, enfin posée |
| La cascade pratiquée sur l'ascenseur, et à la maison sur Le Climatiseur | L'exercice **Le Bulletin** |
| `while`, sur l'ascenseur | ⭐ **Le Prix du Ticket** |

**Elle n'apporte rien de neuf**, et c'est voulu : elle finit ce qui traîne depuis trois semaines.
Les élèves arrivant avec la cascade déjà pratiquée, **la manche 1 ira plus vite** — ne la
rallongez pas pour autant, gardez le temps gagné pour la manche 4.

### Son programme

| Horaire | Séquence |
|---|---|
| 12 h 00 | Prière et accueil |
| 12 h 15 | **Manche 1** — quiz de reprise, 7 cartes |
| 12 h 27 | **Manche 2** — La Médaille : le papier, puis le clavier |
| 12 h 45 | **Manche 3** — l'erreur qui ne fait pas d'erreur |
| 12 h 50 | **Manche 4** — et maintenant, VOTRE JEU |
| 13 h 10 | Pause |
| 13 h 20 | **L'exercice** : Le Bulletin |
| 13 h 42 | ⭐ **L'exercice étoile** : Le Prix du Ticket |
| 13 h 50 | Clôture |

| J'ai besoin de… | C'est ici |
|---|---|
| **Tout projeter** | [`a-projeter/cours-en-quiz.pptx`](S13-le-jeu-dit-pourquoi/a-projeter/cours-en-quiz.pptx) — **38 diapos**, de la prière à la clôture |
| Animer | [📖 la fiche de séance](S13-le-jeu-dit-pourquoi/fiche-de-seance.md) |
| Les corrigés | [La Médaille](S13-le-jeu-dit-pourquoi/code/corrige-la-medaille.py) · [Le Bulletin](S13-le-jeu-dit-pourquoi/code/corrige-exercice.py) · [⭐ Le Prix du Ticket](S13-le-jeu-dit-pourquoi/code/corrige-exercice-etoile.py) |
| Imprimer | 🖨️ [la liste du jour](S13-le-jeu-dit-pourquoi/a-imprimer/quantites-et-formats.md) · [l'aide-mémoire](S13-le-jeu-dit-pourquoi/a-imprimer/1-aide-memoire.pdf) · [la feuille d'exercice](S13-le-jeu-dit-pourquoi/a-envoyer/exercice-le-bulletin.pdf) |
| Préparer les postes | [`code/depart_eleves.py`](S13-le-jeu-dit-pourquoi/code/depart_eleves.py) · le Filet : [`code_officiel_fin_de_seance.py`](S13-le-jeu-dit-pourquoi/code/code_officiel_fin_de_seance.py) |
| Transmettre à Pasteur Eli | [📋 le déroulé](S13-le-jeu-dit-pourquoi/a-envoyer/deroule-seance-13.pdf) · [version Word](S13-le-jeu-dit-pourquoi/a-envoyer/deroule-seance-13.docx) |

### 🔴 La seule chose à ne pas oublier

**Une feuille de papier et un stylo sur chaque poste, vérifiés avant qu'ils entrent.**
C'est ce qui a coûté la séance précédente, et c'est la chose la moins chère à prévoir.
À défaut : l'algorithme s'écrit **dans Thonny, en commentaires** — ce n'est pas un pis-aller,
c'est une vraie méthode de programmeur.

### Les deux autres choses à ne pas lâcher

1. **Le clavier se refuse à qui n'a pas écrit son algorithme.** Trois minutes, et pour tout le
   monde — sans exception, sinon la règle ne vaut rien.
2. **La manche 4.** C'est la brique, et elle attend depuis trois semaines. Si le temps manque, on
   sacrifie Le Bulletin, jamais la manche 4.

### Pour les rapides, comme Sara

Trois niveaux, dans cet ordre : les ⭐ **à l'intérieur de chaque atelier** · l'**exercice étoile**
(Le Prix du Ticket, deux pièges cachés) · et, si elle a tout fini, la
[**mission autonome n°1**](missions-autonomes/LISEZ-MOI.md), qui s'écrit entièrement avec ce qu'elle sait.

---

## 4. 🎄 Le congé de décembre

**Les séances s'arrêtent, le suivi continue.** Quatre envois, un par semaine, prêts dans
[**`suivi-de-decembre/`**](suivi-de-decembre/LISEZ-MOI.md) : à chaque fois **une carte mémo**
(une image, une notion, à garder) et **une chose à faire**, en alternant téléphone et ordinateur
pour que personne ne soit exclu deux semaines de suite.

| Mercredi | 🧠 Le questionnaire | ✍️ L'exercice |
|---|---|---|
| 9 déc | n° 1 — le plus simple | 💰 **La Tirelire** — la boucle, et les boîtes qui se créent dehors |
| 16 déc | n° 2 | 📋 **L'Appel** — chercher dans une liste, et la boîte témoin |
| 23 déc | n° 3 | 🔒 **Le Code secret** — une boucle à **deux raisons de s'arrêter** |
| 30 déc | n° 4 — le plus technique | 🏆 **Le Quiz de ta famille** — tout assembler |

🔴 **Les quatre questionnaires balaient TOUT le parcours**, jamais la notion de la semaine :
mêmes sept parties à chaque fois, seules les questions changent. **La septième est l'algorithme**,
et elle ne demande aucun code. Les exercices, eux, ont chacun leur angle — et tous les quatre
exigent **deux photos : l'algorithme d'abord, l'écran ensuite.**

**Rien de neuf n'y est enseigné.** Et les quatre messages aux familles sont déjà rédigés.

> **La règle du mois :** à chaque enfant qui renvoie quelque chose, on répond **personnellement, le
> jour même, en deux phrases**. C'est ça, le suivi — pas les documents.

---

## 5. Le travail envoyé entre les séances

### Cette semaine — 🌡️ [**Le Climatiseur**](S12-l-ascenseur/a-envoyer/exercice-le-climatiseur.pdf)

Même forme que l'ascenseur : **aucune consigne de code**, un comportement à obtenir, six essais à
faire tomber juste — et **la méthode des quatre questions rappelée en haut de la feuille**, dans les
termes du tableau. La page 2 est **la question bonus sur `while`**, en quatre temps.
Mode d'emploi et message aux familles :
[`travail-de-la-semaine.md`](S12-l-ascenseur/a-envoyer/travail-de-la-semaine.md) ·
corrigé : [`correction-le-climatiseur.pdf`](S12-l-ascenseur/a-envoyer/correction-le-climatiseur.pdf),
**qui ne part pas aux élèves**.

> **Le piège principal est le même que celui de l'ascenseur et du jeu XO** : `reglage = reglage - 1`
> collée à gauche fait payer un essai pour un réglage refusé. **Trois contextes, un seul et même
> problème** — dites-le en classe, c'est ce qui fait tenir la notion.

### La semaine d'avant

| | Quoi | Pour qui |
|---|---|---|
| 🧠 | [**Le quiz de rappel**](S11-les-trois-chemins/a-envoyer/quiz-rappel-general.gs) — 20 questions, corrigées automatiquement, de la première séance jusqu'à l'ordre des conditions | tout le monde, depuis un téléphone |
| 🏅 | [**L'exercice — La Médaille**](S11-les-trois-chemins/a-envoyer/exercice-la-medaille.pdf) — trois questions de réflexion, puis un programme **sans aucune consigne de code** | ceux qui ont un ordinateur |

**Pourquoi La Médaille :** la question du quiz qui dit *« du plus précis au plus large »* ne vaut
que si on l'a pratiquée. Ici, le cas « exactement 100 » placé après `>= 90` n'est jamais atteint —
l'enfant le découvre en tapant 100, et personne ne le lui aura dit.
Le corrigé est dans
[`correction-la-medaille.py`](S11-les-trois-chemins/a-envoyer/correction-la-medaille.py) : **il ne
part pas aux élèves.**

---

## 6. Le format des séances a changé

Depuis le 14 novembre, **le cours lui-même est un quiz**. On ne fait plus « je montre / vous
faites » :

| | |
|---|---|
| 🃏 **La carte** | On projette une question, tout le monde lève sa carte **en même temps**, au signal |
| ⌨️ **Le clavier** | On tape le code projeté, **on prédit** ce qu'il va faire, **et seulement après on lance** |
| ⭐ **Plus loin** | Chaque atelier porte une ligne ⭐ pour ceux qui finissent avant les autres |
| ✍️ **L'algorithme** | Au moins une fois par séance : en français, sur le cahier, **avant** le clavier |
| 📦 **En variables** | *(depuis le 28 novembre)* Écrire un algorithme, c'est **nommer ses boîtes** : de quoi le programme doit-il se souvenir · lesquelles existent avant la question · combien de chemins · **et dans quels chemins ma boîte ne change-t-elle pas** |

**La notion du jour arrive toujours après le constat de son absence**, jamais avant.

Et **la fiche de séance continue d'exister** : c'est elle qui produit
[le déroulé transmis à Pasteur Eli](S13-le-jeu-dit-pourquoi/a-envoyer/deroule-seance-13.pdf),
rédigé sans code ni jargon.

---

## 7. Ce qui reste prêt et attend son tour

| Ce qui existe déjà | Où |
|---|---|
| **La révision générale** (46 diapos) et son formulaire de 20 questions | [`S10-revision-generale/`](S10-revision-generale/revision-generale.md) |
| **L'affiche du trimestre**, les sept cases du Mur de Mission | [`a-afficher/`](a-afficher/LISEZ-MOI.md) |
| **La mission autonome n°1** — l'ascenseur, pour les élèves en avance | [`missions-autonomes/`](missions-autonomes/LISEZ-MOI.md) |
| **Les exercices de maison** du Coffre-Fort, de la Bataille Navale et du Club Geek | `S06/`, `S09/` · `a-envoyer/` |
| **Tous les générateurs** — diaporamas, quiz, fiches, déroulés, aide-mémoires | [`generateurs/`](generateurs/LISEZ-MOI.md) |

---

## 8. Les règles qui ne changent pas

1. **Le Filet** — à la fin de chaque séance, le code officiel est distribué à tout le monde, fini ou
   pas. Personne ne commence la séance suivante en retard.
2. **Un seul exercice pour tous** — des défis ⭐ pour ceux qui finissent avant, de l'aide (pas un
   exercice plus facile) pour ceux qui bloquent.
3. **Le jeu doit marcher à la fin de chaque samedi.** Un jeu qui fait moins mais qui marche vaut
   mieux qu'un jeu à moitié écrit.
4. **On ne devance jamais le besoin.** Chaque notion arrive quand le projet la réclame — et on
   accepte que le calendrier en souffre.
