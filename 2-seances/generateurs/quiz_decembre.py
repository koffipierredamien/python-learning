# -*- coding: utf-8 -*-
"""Le questionnaire du mois de decembre : tout le parcours, boucle comprise.

   REGLE DE CE FICHIER : le formulaire se suffit a lui-meme. Aucune
   question ne renvoie a une seance, a un atelier, a un projet ni a une
   carte memo. Les listes sont redonnees a chaque question, les
   programmes recopies en entier, et aucune question ne depend de la
   precedente. On peut le renvoyer tel quel dans un mois.

   C'EST LE PREMIER QUI CONTIENT LA BOUCLE : elle a ete introduite sur
   l'ascenseur, et elle est donc demandee ici."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quiz_hebdo import ecrire

PROG_TIRELIRE = ('total = 0\n'
                 'jours = 3\n'
                 '\n'
                 'while jours != 0:\n'
                 '    total = 0\n'
                 '    total = total + 100\n'
                 '    jours = jours - 1\n'
                 '\n'
                 'print(total)')

ecrire(13, "suivi-de-decembre/semaine-1-quiz",
 titre="Le questionnaire de decembre — tout ce que tu sais",
 sujet="texte et nombres, if / elif / else, listes, and / or, et la boucle",
 intro="Vingt questions pour garder la main pendant les conges. Chacune se repond avec ce qui est ecrit dedans : tu n'as besoin de rien d'autre, ni d'un cahier, ni d'un ordinateur. Tu peux le refaire autant de fois que tu veux, et tu vois ta note tout de suite.",
 rappels=["input rend TOUJOURS du texte",
          "dans une liste, les numeros commencent a ZERO",
          "le decalage dit QUI DEPEND DE QUI",
          "une cascade s'arrete au PREMIER chemin qui passe",
          "une boucle s'arrete parce que quelque chose AVANCE"],
 fichier="quiz-decembre.gs",
 sous_dossier="",
 remplacements=[
   (" *  AcProKids Coding Camp — Quiz de la semaine n°13",
    " *  AcProKids Coding Camp — LE QUESTIONNAIRE DE DECEMBRE"),
   (""" *  POUR LES ENFANTS QUI N'ONT PAS D'ORDINATEUR : ils le font A LA PLACE
 *  de l'exercice de maison. Un telephone suffit.""",
    """ *  POUR TOUT LE MONDE, PENDANT LES CONGES. Un telephone suffit.
 *
 *  LE FORMULAIRE SE SUFFIT A LUI-MEME : aucune question ne renvoie a
 *  une seance, a un atelier ni a un projet. On peut donc le renvoyer
 *  tel quel plus tard, ou le donner a un enfant qui etait absent.
 *
 *  IL CONTIENT LA BOUCLE (partie F) : c'est le premier."""),
   ("""'C\\'est envoye ! Clique sur « Afficher le score » pour voir ta note et les explications. ' +
      'A samedi, 12 h !');""",
    """'C\\'est envoye ! Clique sur « Afficher le score » pour voir ta note et les explications. ' +
      'Refais-le autant de fois que tu veux : c\\'est fait pour.');"""),
 ],
 sections={0:  ("PARTIE A — Texte ou nombre",
                "Ce que fait l'ordinateur quand on melange du texte et des nombres."),
           4:  ("PARTIE B — Decider : if et else",
                "Une question, deux chemins. Et le decalage qui dit qui depend de qui."),
           8:  ("PARTIE C — La liste et le decalage",
                "Une boite a plusieurs compartiments, et le numero de chacun."),
           11: ("PARTIE D — and et or",
                "Reunir plusieurs questions en une seule."),
           13: ("PARTIE E — La cascade : elif",
                "Plusieurs chemins, et l'ordre dans lequel on les ecrit."),
           17: ("PARTIE F — La boucle : while",
                "Repeter sans recopier. Et savoir s'arreter.")},
 qs=[
 # ---------------------------------------------------------- A
 ('print("7" + "7")\n\nQu\'est-ce qui s\'affiche ?',
  "77", ["14", "7 + 7", "une erreur rouge"],
  "Entre guillemets, ce sont des TEXTES : le + les colle l'un derriere l'autre. Sans guillemets, il les additionnerait."),
 ('age = input("Ton age ? ")\nprint(age * 2)\n\nL\'enfant tape 12. Qu\'est-ce qui s\'affiche ?',
  "1212", ["24", "12", "une erreur rouge"],
  "input rend du TEXTE. Multiplier un texte par 2, ce n'est pas calculer : c'est l'ecrire deux fois de suite."),
 ('points = 100\nprint("Il te reste " + points)\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge", ["Il te reste 100", "Il te reste points", "100"],
  "points est un NOMBRE : on ne peut pas le coller a du texte. Il fallait ecrire str(points)."),
 ('L\'enfant a tape sa note, et elle est rangee dans la boite  note .\n\nQuelle ligne transforme ce texte en NOMBRE, pour pouvoir le comparer ?',
  "note = int(note)", ["note = str(note)", "note = input(note)", "note = print(note)"],
  "int() transforme du texte en nombre, pour calculer ou comparer. str() fait l'inverse, pour afficher."),

 # ---------------------------------------------------------- B
 ('note = 10\n\nif note > 10:\n    print("Admis")\nelse:\n    print("Refuse")\n\nQu\'est-ce qui s\'affiche ?',
  "Refuse", ["Admis", "rien du tout", "une erreur rouge"],
  "10 n'est pas PLUS GRAND que 10. Pour inclure le 10, il fallait ecrire >= au lieu de >."),
 ('reponse = "non"\n\nif reponse == "oui":\n    print("A")\nprint("B")\n\nQu\'est-ce qui s\'affiche ?',
  "B seulement", ["A puis B", "A seulement", "rien du tout"],
  "print(\"B\") est colle a gauche : il ne depend d'aucun if, et s'affiche toujours. Seul print(\"A\") est decale, donc soumis a la condition."),
 ('Je veux verifier si la boite  code  contient le mot  GEEK .\n\nJ\'ecris :',
  'if code == "GEEK":', ['if code = "GEEK":', 'if code == GEEK:', 'if code "GEEK":'],
  "Deux signes = pour COMPARER, un seul pour RANGER. Et GEEK sans guillemets serait le nom d'une boite, pas un mot."),
 ('x = 5\nif x > 3:\nprint("grand")\n\nLe print est colle a gauche. Que se passe-t-il ?',
  "une erreur rouge : IndentationError", ["Ca affiche grand", "Ca n'affiche rien", "une erreur rouge : SyntaxError"],
  "Apres les deux-points, il FAUT decaler de 4 espaces. Sans le decalage, Python reclame le bloc et dit IndentationError."),

 # ---------------------------------------------------------- C
 ('equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[2])\n\nQu\'est-ce qui s\'affiche ?',
  "Sara", ["Kofi", "Ama", "une erreur rouge"],
  "On compte a partir de ZERO : Ama est 0, Kofi est 1, Sara est 2."),
 ('Les cases d\'un jeu portent les numeros 1 a 9, mais la liste qui les contient commence a zero.\n\nLe joueur annonce la case 5. Quel numero faut-il demander a la liste ?',
  "4", ["5", "6", "0"],
  "Le numero de la liste vaut toujours une unite de moins que le numero annonce : c'est le fameux  case - 1."),
 ('equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[3])\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge : IndexError", ["Sara", "rien du tout", "le chiffre 3"],
  "Une liste de trois elements va de 0 a 2. Le numero 3 n'existe pas : Python dit IndexError."),

 # ---------------------------------------------------------- D
 ('print(True and False)\n\nQu\'est-ce qui s\'affiche ?',
  "False", ["True", "une erreur rouge", "rien du tout"],
  "Avec and, il faut que TOUT soit vrai. Une seule reponse fausse suffit pour que tout soit faux."),
 ('Les cases d\'un jeu portent les numeros 1 a 9.\n\nPour REFUSER un numero qui n\'existe pas, j\'ecris :',
  "if case < 1 or case > 9:", ["if case < 1 and case > 9:", "if case >= 1 or case <= 9:", "if case > 1 or case < 9:"],
  "Une seule des deux raisons suffit pour refuser : c'est or. Avec and, il faudrait un nombre a la fois plus petit que 1 ET plus grand que 9 : ca n'existe pas."),

 # ---------------------------------------------------------- E
 ('Que veut dire le mot  elif  ?',
  "sinon, est-ce que...", ["sinon, dans tous les cas", "si et seulement si", "la fin du programme"],
  "elif, c'est else + if colles ensemble : « sinon, est-ce que... ». Il ne pose sa question QUE SI la precedente etait fausse."),
 ('note = 18\n\nif note >= 10:\n    print("Passable")\nelif note >= 16:\n    print("Tres bien")\n\nQu\'est-ce qui s\'affiche ?',
  "Passable", ["Tres bien", "Passable, puis Tres bien", "rien du tout"],
  "18 >= 10 est DEJA vrai : Python s'arrete la et n'ira jamais voir la ligne du 16. Un 20 sur 20 serait annonce « Passable »."),
 ('note = 95\n\nif note >= 60:\n    print("Recu")\nif note >= 90:\n    print("Felicitations")\n\nAttention, ce sont DEUX if separes. Qu\'est-ce qui s\'affiche ?',
  "Recu, puis Felicitations", ["Recu seulement", "Felicitations seulement", "une erreur rouge"],
  "Deux if separes, ce sont DEUX questions independantes : Python pose les deux. Avec elif, la deuxieme n'aurait meme pas ete regardee."),
 ('Dans une cascade de  if / elif / else , dans quel ordre faut-il ranger les questions ?',
  "De la plus PRECISE a la plus LARGE", ["De la plus LARGE a la plus PRECISE",
   "Dans n'importe quel ordre", "Par ordre alphabetique"],
  "Python s'arrete au premier chemin qui passe. La question la plus difficile a satisfaire passe donc en premier, et celle qui attrape tout le monde en dernier — souvent, c'est le else."),

 # ---------------------------------------------------------- F
 ('n = 3\n\nwhile n != 0:\n    print(n)\n    n = n - 1\n\nCombien de lignes s\'affichent ?',
  "3", ["2", "4", "sans fin"],
  "n vaut 3, puis 2, puis 1 : trois passages. A 0, la condition devient fausse et la boucle s'arrete AVANT d'afficher 0."),
 ('n = 3\n\nwhile n != 0:\n    print(n)\n\nQue se passe-t-il ?',
  "Ca affiche 3 sans fin", ["Ca affiche 3, 2, 1", "Ca affiche 3 une seule fois", "une erreur rouge"],
  "Rien ne fait avancer n : il vaut 3 pour toujours, donc la condition reste vraie pour toujours. Une boucle s'arrete parce que quelque chose AVANCE. Pour l'arreter : Ctrl + C."),
 (PROG_TIRELIRE + '\n\nAttention. Qu\'est-ce qui s\'affiche ?',
  "100", ["300", "0", "sans fin"],
  "total = 0 est DANS la boucle : le total repart a zero a chaque tour, et il ne reste que le dernier. Sans cette ligne, il afficherait 300. Ce qui doit se souvenir d'un tour a l'autre se cree DEHORS."),
])
