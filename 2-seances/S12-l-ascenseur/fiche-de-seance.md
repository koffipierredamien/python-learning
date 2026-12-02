# Séance 12 — « L'ascenseur, et la boucle qui arrive toute seule »

> **Compte rendu.** Cette fiche n'a pas été écrite avant la séance : elle raconte ce qui s'y est
> réellement passé. La séance qui était préparée pour ce samedi n'a pas été jouée — elle attend son
> tour, [ici](../S13-le-jeu-dit-pourquoi/fiche-de-seance.md).

---

## 0. Carte d'identité

| | |
|---|---|
| **Numéro** | 12 / 22 |
| **Date** | samedi 28 novembre 2026 · **12 h - 14 h** |
| **Ce qui était prévu** | la cascade pratiquée, puis la brique du jeu (« il dit laquelle des deux ») |
| **Ce qui a eu lieu** | **la mission de l'ascenseur, reprise avec toute la classe** — et **la boucle `while`, introduite dans la foulée** |
| **Notion nouvelle** | **`while`** · et, plus important encore : **écrire un algorithme en pensant aux variables** |

---

## 1. Ce qui s'est passé

La classe est revenue sur **la mission autonome n°1, l'ascenseur de la tour** — celle qui avait été
écrite pour Sara. Elle a été reprise **avec tout le monde, au tableau**, et elle a servi à enseigner
quelque chose que ni la fiche ni le diaporama n'avaient jamais formalisé :

> **Rédiger un algorithme, ce n'est pas écrire des phrases. C'est nommer ses boîtes.**

L'algorithme a été construit au tableau dans cet ordre — et **c'est l'ordre qui compte** :

| | Ce qu'on écrit | Ce que ça apprend |
|---|---|---|
| 1 | afficher le titre | on commence par ce qui ne dépend de rien |
| 2 – 7 | **créer la variable `tour`**, l'afficher · **créer `position`**, l'afficher · **créer `voyage`**, l'afficher | **les boîtes du départ existent AVANT la première question** |
| 8 | demander « Quel étage ? », **stocker dans `etage`**, **changer `etage` en nombre** | la boîte qui **vient** de la question — et le `int()` qui va avec |
| puis | `SI (etage > 5)` … `SINON SI (etage == position)` … `SINON SI (etage > position)` … `SINON SI (etage < position)` … `SINON` | **un chemin par cas**, du plus précis au plus large |

Dans chaque chemin, deux lignes reviennent : **`position = etage`** et **« on affiche `position` »**.
C'est là que la méthode se voit : *dans quel chemin ma boîte change-t-elle, et dans lequel ne
change-t-elle pas ?*

### Puis la boucle, introduite sans l'avoir prévu

Pour que le choix de l'étage se fasse **trois fois** sans recopier le bloc, `while` est arrivé
de lui-même :

```python
while voyage != 0:
    ...
    voyage = voyage - 1
```

Deux mots ont été donnés au tableau : **`while` = tant que**, et **`!=` = différent**.

**C'est la bonne manière dont cette notion pouvait arriver** : non pas parce qu'elle était au
programme, mais parce que recopier trois fois le même bloc était devenu absurde — et que les élèves
l'avaient sous les yeux.

Le code transcrit : [`code/ascenseur-en-classe.py`](code/ascenseur-en-classe.py).

---

## 2. Deux choses à reprendre — vérifiées en exécutant le code

| Quoi | Ce qui se passe, exactement |
|---|---|
| **La borne basse n'est pas testée** | Avec `if etage > 5` seul, **taper `0` fait « descendre » l'ascenseur à l'étage 0**. Et comme les quatre cas couvrent déjà tout ce qui est ≤ 5, **le dernier `SINON` du tableau n'est jamais atteint** : c'est du code mort. Il faut `if etage > 5 or etage < 1:` pour qu'il serve |
| **Un voyage refusé coûte un voyage** | `voyage = voyage - 1` est collée à gauche : elle s'exécute **dans tous les cas**, même quand l'étage n'existe pas. **C'est exactement le compteur de tours de leur jeu XO** |

> **Ne les corrigez pas d'autorité.** Faites taper `0`, et faites lire l'écran à voix haute. Les deux
> points se voient en dix secondes, et ils donnent la matière de la prochaine séance.

---

## 3. Ce que la classe sait faire depuis ce samedi

`print` · les variables · `input` · le `+` qui colle · `int()` et `str()` · le compteur ·
les opérateurs · `if` / `else` · le `if` dans le `if` · `and` / `or` · la liste et l'indice ·
**`elif` et la règle du premier vrai** · **`while` et `!=`** ·
**écrire un algorithme en nommant ses variables**.

**Ce qui manque encore :** la cascade n'a toujours pas été posée **dans leur jeu** — le jeu continue
de dire « la case n'existe pas **ou** elle est déjà prise » sans dire laquelle. C'est la brique de la
[séance 13](../S13-le-jeu-dit-pourquoi/fiche-de-seance.md).

---

## 4. Le travail envoyé derrière

🌡️ **[Le Climatiseur](a-envoyer/exercice-le-climatiseur.pdf)** — même forme que l'ascenseur : aucune
consigne de code, un comportement à obtenir, et **la méthode des quatre questions** rappelée en haut
de la feuille. Avec, à la fin, **la question bonus : et si on utilisait `while` ?**

Le mode d'emploi et le message aux familles :
[`a-envoyer/travail-de-la-semaine.md`](a-envoyer/travail-de-la-semaine.md).
