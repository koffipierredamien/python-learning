# 🌡️ Le travail de la semaine — Le Climatiseur

Un seul document cette fois, dans la lignée de ce qui a été fait en classe : **un comportement à
obtenir, aucune consigne de code**, et la méthode des quatre questions rappelée en haut de la feuille.

| | |
|---|---|
| **À envoyer** | [`exercice-le-climatiseur-1.png`](exercice-le-climatiseur-1.png) et [`exercice-le-climatiseur-2.png`](exercice-le-climatiseur-2.png) — **les deux images, dans l'ordre** |
| **En PDF** | [`exercice-le-climatiseur.pdf`](exercice-le-climatiseur.pdf) |
| **Le corrigé** | [en image](correction-le-climatiseur-1.png) · [PDF](correction-le-climatiseur.pdf) · [`.py`](correction-le-climatiseur.py) — **il ne part pas aux élèves** |
| **Boîte à outils** | rien de plus que ce qui a été vu. `while` **n'est pas demandé** : c'est la question bonus |

**La feuille ne demande d'écrire nulle part dessus** : elle se lit sur un téléphone, et tout se fait
dans le cahier puis dans Thonny.

---

## Ce qu'elle contient

**La page 1 — le programme.** Le climatiseur de la salle est à 25 degrés, la télécommande a 3
réglages. On demande la température voulue, le programme annonce ce qu'il fait. Six essais doivent
tomber juste. **Aucune étape n'est donnée** : seulement le barème, l'écran attendu, et la méthode.

**La page 2 — la question bonus sur `while`**, en quatre temps : la condition · ce qui est dedans et
ce qui est dehors · ce qui fait avancer · et la plus difficile, *que se passe-t-il si quelqu'un tape
50 indéfiniment ?*

> **La méthode est rappelée en haut de la feuille**, dans les mêmes termes qu'au tableau :
> de quoi le programme doit-il se souvenir · lesquelles de ces boîtes existent avant la question ·
> combien de chemins · et **dans quels chemins ma boîte ne change-t-elle pas**.

---

## Les deux pièges, à ne pas annoncer

| L'essai | Ce qui se passe |
|---|---|
| **50** et **25** | Si `reglage = reglage - 1` est écrite **une seule fois, collée à gauche** après la cascade, elle s'exécute **dans tous les cas** : un réglage refusé coûte un essai. **C'est exactement le compteur de tours de leur jeu**, et le compteur de voyages de l'ascenseur |
| **16** et **30** | Qui écrit `< 17` ou `> 29` exclut les bornes. Elles sont **comprises** |

**Ne corrigez pas la ligne fautive.** Faites taper `50`, puis faites lire « il te reste… ».

---

## Le message à envoyer aux familles

```
Bonjour à tous, et que la paix soit avec vous.

Voici le travail de la semaine. Il est dans la continuité directe
de ce que nous avons fait samedi.

Ce que nous avons appris : à écrire un programme AVANT de
toucher au clavier, en commençant par se demander de quoi le
programme doit se souvenir. Nos enfants ont aussi découvert la
boucle, qui permet de répéter sans tout recopier.

L'exercice est en deux images jointes. Comme samedi, on ne dit
pas à l'enfant quoi écrire : on lui dit ce que son programme
doit faire, et c'est à lui de trouver comment.

Qu'il commence par écrire, en français, ce que le programme doit
faire - dans son cahier, ou directement dans l'ordinateur. C'est
la partie la plus importante, et c'est celle que nous notons.

La deuxième image est une question de réflexion, pour ceux qui
veulent aller plus loin. Il n'y a rien à programmer : juste à
réfléchir, et à savoir expliquer sa réponse.

Quand son programme marche, il peut nous envoyer une photo de
son écran.

Merci de votre accompagnement.
```
