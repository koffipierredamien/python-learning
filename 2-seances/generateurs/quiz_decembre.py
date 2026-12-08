# -*- coding: utf-8 -*-
"""Les QUATRE questionnaires du conge de decembre, un par mercredi.

   LA REGLE QUI LES GOUVERNE
   Chacun balaie TOUT ce qui a ete vu depuis septembre — jamais une
   notion de la semaine. On ne fait pas « ce mercredi la cascade,
   mercredi prochain la boucle » : chaque questionnaire reprend les
   sept parties, du texte jusqu'a l'algorithme. Ce qui change d'une
   semaine a l'autre, ce sont les QUESTIONS, et leur difficulte.

   LES SEPT PARTIES, A CHAQUE FOIS
     A  texte ou nombre          D  and / or         G  L'ALGORITHME
     B  if / else et le decalage E  la cascade elif
     C  la liste et l'indice     F  la boucle while

   LA PARTIE G N'EST PAS UN SUPPLEMENT : c'est la competence qu'on
   cherche a installer. Elle ne demande pas d'ecrire du code, mais de
   reflechir AVANT d'en ecrire — combien de boites, combien de chemins,
   dans quel ordre, et ou se cree ce qui doit se souvenir.

   REGLE DE FABRICATION : chaque formulaire se suffit a lui-meme.
   Aucune question ne renvoie a une seance, a un atelier, a un projet
   ni a une carte memo. Les listes sont redonnees, les programmes
   recopies en entier, et aucune question ne depend de la precedente.

   TOUS LES PROGRAMMES ONT ETE EXECUTES : les reponses sont celles de
   Python, pas celles qu'on croit."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quiz_hebdo import ecrire

SECTIONS = {
 0:  ("PARTIE A — Texte ou nombre",
      "Ce que fait l'ordinateur quand on melange du texte et des nombres."),
 3:  ("PARTIE B — Decider : if et else",
      "Une question, deux chemins. Et le decalage qui dit qui depend de qui."),
 6:  ("PARTIE C — La liste et le decalage",
      "Une boite a plusieurs compartiments, et le numero de chacun."),
 9:  ("PARTIE D — and et or",
      "Reunir plusieurs questions en une seule."),
 11: ("PARTIE E — La cascade : elif",
      "Plusieurs chemins, et l'ordre dans lequel on les ecrit."),
 14: ("PARTIE F — La boucle : while",
      "Repeter sans recopier. Et savoir s'arreter."),
 17: ("PARTIE G — L'ALGORITHME",
      "Reflechir AVANT de taper. Aucune de ces questions ne demande d'ecrire du code."),
}

RAPPELS = ["input rend TOUJOURS du texte",
           "dans une liste, les numeros commencent a ZERO",
           "le decalage dit QUI DEPEND DE QUI",
           "une cascade s'arrete au PREMIER chemin qui passe",
           "une boucle s'arrete parce que quelque chose AVANCE",
           "et avant tout : DE QUOI MON PROGRAMME DOIT-IL SE SOUVENIR ?"]


def envoyer(num, semaine, dossier, titre, intro, qs):
    ecrire(num, "suivi-de-decembre/" + dossier,
           titre=titre, sujet="tout le parcours, de l'affichage jusqu'a l'algorithme",
           intro=intro, rappels=RAPPELS, sections=SECTIONS, qs=qs,
           fichier="quiz-semaine-%d.gs" % semaine, sous_dossier="",
           remplacements=[
             (" *  AcProKids Coding Camp — Quiz de la semaine n°%d" % num,
              " *  AcProKids Coding Camp — QUESTIONNAIRE DE DECEMBRE n°%d" % semaine),
             (""" *  POUR LES ENFANTS QUI N'ONT PAS D'ORDINATEUR : ils le font A LA PLACE
 *  de l'exercice de maison. Un telephone suffit.""",
              """ *  POUR TOUT LE MONDE, ET CHAQUE MERCREDI. Un telephone suffit.
 *
 *  IL BALAIE TOUT LE PARCOURS, et non la notion de la semaine :
 *  texte et nombres, if/else, listes, and/or, cascade, boucle, et
 *  une partie entiere sur L'ALGORITHME — reflechir avant de taper.
 *
 *  LE FORMULAIRE SE SUFFIT A LUI-MEME : aucune question ne renvoie a
 *  une seance, a un atelier ni a un document. On peut le renvoyer tel
 *  quel plus tard, ou le donner a un enfant qui etait absent."""),
             ("""'C\\'est envoye ! Clique sur « Afficher le score » pour voir ta note et les explications. ' +
      'A samedi, 12 h !');""",
              """'C\\'est envoye ! Clique sur « Afficher le score » pour voir ta note et les explications. ' +
      'Refais-le autant de fois que tu veux : c\\'est fait pour.');"""),
           ])


# =====================================================================
#  SEMAINE 1
# =====================================================================
envoyer(13, 1, "semaine-1-la-tirelire",
 "Questionnaire de decembre n°1 — tout ce que tu sais",
 "Vingt questions pour garder la main. Chacune se repond avec ce qui est ecrit dedans : tu n'as besoin de rien d'autre, ni d'un cahier, ni d'un ordinateur. La derniere partie ne demande aucun code — seulement de reflechir. Tu peux le refaire autant de fois que tu veux.",
 [
 # ------------------------------------------------------------ A
 ('print("7" + "7")\n\nQu\'est-ce qui s\'affiche ?',
  "77", ["14", "7 + 7", "une erreur rouge"],
  "Entre guillemets, ce sont des TEXTES : le + les colle l'un derriere l'autre. Sans guillemets, il les additionnerait."),
 ('age = input("Ton age ? ")\nprint(age * 2)\n\nL\'enfant tape 12. Qu\'est-ce qui s\'affiche ?',
  "1212", ["24", "12", "une erreur rouge"],
  "input rend du TEXTE. Multiplier un texte par 2, ce n'est pas calculer : c'est l'ecrire deux fois de suite."),
 ('points = 100\nprint("Il te reste " + points)\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge", ["Il te reste 100", "Il te reste points", "100"],
  "points est un NOMBRE : on ne peut pas le coller a du texte. Il fallait ecrire str(points)."),
 # ------------------------------------------------------------ B
 ('note = 10\n\nif note > 10:\n    print("Admis")\nelse:\n    print("Refuse")\n\nQu\'est-ce qui s\'affiche ?',
  "Refuse", ["Admis", "rien du tout", "une erreur rouge"],
  "10 n'est pas PLUS GRAND que 10. Pour inclure le 10, il fallait ecrire >= au lieu de >."),
 ('reponse = "non"\n\nif reponse == "oui":\n    print("A")\nprint("B")\n\nQu\'est-ce qui s\'affiche ?',
  "B seulement", ["A puis B", "A seulement", "rien du tout"],
  "print(\"B\") est colle a gauche : il ne depend d'aucun if, et s'affiche toujours. Seul print(\"A\") est decale, donc soumis a la condition."),
 ('Je veux verifier si la boite  code  contient le mot  GEEK .\n\nJ\'ecris :',
  'if code == "GEEK":', ['if code = "GEEK":', 'if code == GEEK:', 'if code "GEEK":'],
  "Deux signes = pour COMPARER, un seul pour RANGER. Et GEEK sans guillemets serait le nom d'une boite, pas un mot."),
 # ------------------------------------------------------------ C
 ('equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[2])\n\nQu\'est-ce qui s\'affiche ?',
  "Sara", ["Kofi", "Ama", "une erreur rouge"],
  "On compte a partir de ZERO : Ama est 0, Kofi est 1, Sara est 2."),
 ('Les cases d\'un jeu portent les numeros 1 a 9, mais la liste qui les contient commence a zero.\n\nLe joueur annonce la case 5. Quel numero faut-il demander a la liste ?',
  "4", ["5", "6", "0"],
  "Le numero de la liste vaut toujours une unite de moins que le numero annonce : c'est le fameux  case - 1."),
 ('equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[3])\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge : IndexError", ["Sara", "rien du tout", "le chiffre 3"],
  "Une liste de trois elements va de 0 a 2. Le numero 3 n'existe pas : Python dit IndexError."),
 # ------------------------------------------------------------ D
 ('print(True and False)\n\nQu\'est-ce qui s\'affiche ?',
  "False", ["True", "une erreur rouge", "rien du tout"],
  "Avec and, il faut que TOUT soit vrai. Une seule reponse fausse suffit pour que tout soit faux."),
 ('Les cases d\'un jeu portent les numeros 1 a 9.\n\nPour REFUSER un numero qui n\'existe pas, j\'ecris :',
  "if case < 1 or case > 9:", ["if case < 1 and case > 9:", "if case >= 1 or case <= 9:", "if case > 1 or case < 9:"],
  "Une seule des deux raisons suffit pour refuser : c'est or. Avec and, il faudrait un nombre a la fois plus petit que 1 ET plus grand que 9 : ca n'existe pas."),
 # ------------------------------------------------------------ E
 ('Que veut dire le mot  elif  ?',
  "sinon, est-ce que...", ["sinon, dans tous les cas", "si et seulement si", "la fin du programme"],
  "elif, c'est else + if colles ensemble : « sinon, est-ce que... ». Il ne pose sa question QUE SI la precedente etait fausse."),
 ('note = 18\n\nif note >= 10:\n    print("Passable")\nelif note >= 16:\n    print("Tres bien")\n\nQu\'est-ce qui s\'affiche ?',
  "Passable", ["Tres bien", "Passable, puis Tres bien", "rien du tout"],
  "18 >= 10 est DEJA vrai : Python s'arrete la et n'ira jamais voir la ligne du 16. Un 20 sur 20 serait annonce « Passable »."),
 ('Dans une cascade de  if / elif / else , dans quel ordre faut-il ranger les questions ?',
  "De la plus PRECISE a la plus LARGE", ["De la plus LARGE a la plus PRECISE",
   "Dans n'importe quel ordre", "Par ordre alphabetique"],
  "Python s'arrete au premier chemin qui passe. La question la plus difficile a satisfaire passe donc en premier, et celle qui attrape tout le monde en dernier — souvent, c'est le else."),
 # ------------------------------------------------------------ F
 ('n = 3\n\nwhile n != 0:\n    print(n)\n    n = n - 1\n\nCombien de lignes s\'affichent ?',
  "3", ["2", "4", "sans fin"],
  "n vaut 3, puis 2, puis 1 : trois passages. A 0, la condition devient fausse et la boucle s'arrete AVANT d'afficher 0."),
 ('n = 3\n\nwhile n != 0:\n    print(n)\n\nQue se passe-t-il ?',
  "Ca affiche 3 sans fin", ["Ca affiche 3, 2, 1", "Ca affiche 3 une seule fois", "une erreur rouge"],
  "Rien ne fait avancer n : il vaut 3 pour toujours, donc la condition reste vraie pour toujours. Une boucle s'arrete parce que quelque chose AVANCE. Pour l'arreter : Ctrl + C."),
 ('total = 0\njours = 3\n\nwhile jours != 0:\n    total = 0\n    total = total + 100\n    jours = jours - 1\n\nprint(total)\n\nAttention. Qu\'est-ce qui s\'affiche ?',
  "100", ["300", "0", "sans fin"],
  "total = 0 est DANS la boucle : le total repart a zero a chaque tour, et il ne reste que le dernier. Sans cette ligne, il afficherait 300. Ce qui doit se souvenir d'un tour a l'autre se cree DEHORS."),
 # ------------------------------------------------------------ G
 ('Avant d\'ecrire la premiere ligne de code, la premiere chose a faire est :',
  "lister les boites dont le programme doit se souvenir, et leur donner un nom",
  ["ouvrir Thonny et commencer a taper", "choisir un joli titre pour le programme",
   "compter le nombre de lignes que ca va prendre"],
  "C'est la premiere des quatre questions. Un algorithme n'est pas une suite de phrases : c'est d'abord la liste des boites, avec leurs noms."),
 ('Un programme doit repondre « Gratuit » en dessous de 5 ans, « Tarif enfant » jusqu\'a 12 ans, et « Tarif normal » pour tous les autres.\n\nCombien de CHEMINS, et combien de CONDITIONS a ecrire ?',
  "3 chemins, 2 conditions", ["3 chemins, 3 conditions", "2 chemins, 2 conditions", "3 chemins, 1 condition"],
  "Trois chemins : if, elif, else. Mais le else n'a PAS de condition — il attrape tout ce qui reste. Deux conditions suffisent, et c'est le compte qu'on fait sur le papier."),
 ('Une boite doit se souvenir de quelque chose d\'un tour de boucle a l\'autre.\n\nOu faut-il la creer ?',
  "DEHORS, avant la boucle", ["DEDANS, au debut de la boucle",
   "DEDANS, a la fin de la boucle", "APRES la boucle"],
  "Creee dedans, elle serait remise a zero a chaque tour, et ne se souviendrait de rien. Ce qui doit traverser les tours se cree avant d'y entrer."),
])


# =====================================================================
#  SEMAINE 2
# =====================================================================
envoyer(14, 2, "semaine-2-l-appel",
 "Questionnaire de decembre n°2 — tout ce que tu sais",
 "Vingt questions, et aucune n'est celle de la semaine derniere. Chacune se repond avec ce qui est ecrit dedans. La derniere partie ne demande aucun code — seulement de reflechir avant d'en ecrire.",
 [
 # ------------------------------------------------------------ A
 ('note = input("Ta note ? ")\n\nif note > 10:\n    print("Bien")\n\nL\'enfant tape 15. Que se passe-t-il ?',
  "une erreur rouge", ["Ca affiche Bien", "Ca n'affiche rien", "Ca affiche 15"],
  "input rend du TEXTE. On ne peut pas comparer du texte avec un nombre. Il manquait  note = int(note)  avant le if."),
 ('print(str(2) + str(3))\n\nQu\'est-ce qui s\'affiche ?',
  "23", ["5", "2 3", "une erreur rouge"],
  "str() transforme les deux nombres en textes. Le + colle donc deux textes, au lieu d'additionner deux nombres."),
 ('print(int("7") + 1)\n\nQu\'est-ce qui s\'affiche ?',
  "8", ["71", "7 + 1", "une erreur rouge"],
  "int(\"7\") transforme le texte \"7\" en nombre 7. Le + additionne alors deux nombres."),
 # ------------------------------------------------------------ B
 ('x = 5\nif x > 3:\nprint("grand")\n\nLe print est colle a gauche. Que se passe-t-il ?',
  "une erreur rouge : IndentationError", ["Ca affiche grand", "Ca n'affiche rien", "une erreur rouge : SyntaxError"],
  "Apres les deux-points, il FAUT decaler de 4 espaces. Sans le decalage, Python reclame le bloc et dit IndentationError."),
 ('x = 5\n\nif x >= 5:\n    print("A")\nelse:\n    print("B")\n\nQu\'est-ce qui s\'affiche ?',
  "A", ["B", "A puis B", "rien du tout"],
  "5 n'est pas plus grand que 5, mais il est bien plus grand OU EGAL a 5. C'est toute la difference entre  >  et  >= ."),
 ('if note = 10:\n    print("pile la moyenne")\n\nQue se passe-t-il ?',
  "une erreur rouge", ["Ca affiche pile la moyenne", "Ca range 10 dans note", "Ca n'affiche rien"],
  "Un seul = sert a RANGER quelque chose dans une boite : on ne peut pas ranger dans un if. Pour COMPARER, il en faut deux : ==."),
 # ------------------------------------------------------------ C
 ('plateau = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]\ncase = 3\nplateau[case] = "X"\n\nLe  - 1  a ete oublie. Quelle case du joueur a change ?',
  "la case 4", ["la case 3", "la case 2", "aucune : il y a une erreur rouge"],
  "plateau[3] est la QUATRIEME case, puisqu'on compte a partir de zero. Sans le - 1, tout se decale d'une case — et Python ne dit RIEN."),
 ('Une liste contient neuf elements.\n\nQuel est le plus grand numero qu\'on puisse lui demander ?',
  "8", ["9", "10", "1"],
  "Neuf elements numerotes a partir de zero : de 0 a 8. Demander le 9 donne une erreur rouge, IndexError."),
 ('plateau = ["1", "2", "X", "4", "5", "6", "7", "8", "9"]\n\nDans ce jeu, une case LIBRE contient encore son numero.\nCombien de cases sont encore libres ?',
  "8", ["9", "1", "0"],
  "Une seule case a change : la troisieme contient \"X\" au lieu de \"3\". Les huit autres contiennent encore leur numero."),
 # ------------------------------------------------------------ D
 ('print(False or True)\n\nQu\'est-ce qui s\'affiche ?',
  "True", ["False", "une erreur rouge", "rien du tout"],
  "Avec or, il SUFFIT d'une seule reponse vraie. La premiere est fausse, mais la seconde est vraie : le resultat est vrai."),
 ('age = 18\nprint(age >= 12 and age <= 18)\n\nQu\'est-ce qui s\'affiche ?',
  "True", ["False", "18", "une erreur rouge"],
  "18 est plus grand ou egal a 12, ET plus petit ou egal a 18. Les deux bornes sont COMPRISES : c'est ce que veulent dire  >=  et  <= ."),
 # ------------------------------------------------------------ E
 ('elif note >= 10:\n    print("Passable")\n\nCette ligne est ecrite sans aucun  if  au-dessus. Que se passe-t-il ?',
  "une erreur rouge", ["Ca affiche Passable", "Ca n'affiche rien", "elif devient un if"],
  "elif veut dire « sinon, est-ce que... ». Sinon quoi ? Une cascade commence TOUJOURS par un if."),
 ('note = 5\n\nif note >= 16:\n    print("Tres bien")\nelif note >= 10:\n    print("Passable")\n\nQu\'est-ce qui s\'affiche ?',
  "rien du tout", ["Passable", "Tres bien", "une erreur rouge"],
  "Aucune des deux conditions n'est vraie, et il n'y a pas de else. Python ne dit rien — ce n'est pas une erreur, c'est un TROU."),
 ('points = 100\n\nif points >= 90:\n    print("Medaille d\'or")\nelif points == 100:\n    print("Sans faute !")\n\nQu\'est-ce qui s\'affiche ?',
  "Medaille d'or", ["Sans faute !", "Medaille d'or, puis Sans faute !", "rien du tout"],
  "100 est DEJA plus grand que 90 : le premier chemin passe, et le second n'est jamais regarde. Le cas le plus precis — exactement 100 — devait venir EN PREMIER."),
 # ------------------------------------------------------------ F
 ('jours = 0\n\nwhile jours != 0:\n    print("un jour")\n    jours = jours - 1\n\nprint("fini")\n\nQu\'est-ce qui s\'affiche ?',
  "fini, et rien d'autre", ["un jour, puis fini", "un jour sans fin", "une erreur rouge"],
  "La condition est testee AVANT le premier tour. Elle est deja fausse : la boucle ne tourne pas une seule fois. Une boucle peut tres bien faire ZERO tour."),
 ('Quelle touche arrete un programme qui s\'est mis a repeter sans fin ?',
  "Ctrl + C", ["Ctrl + S", "Entree", "Echap"],
  "Dans la zone du bas de Thonny, Ctrl + C est le bouton d'arret d'urgence. Ailleurs, oui, Ctrl + C sert a copier."),
 ('i = 0\n\nwhile i != 5:\n    print("tour")\n    i = i + 1\n\nCombien de tours la boucle fait-elle ?',
  "5", ["4", "6", "sans fin"],
  "i vaut 0, 1, 2, 3, 4 : cinq tours. A 5, la condition devient fausse. C'est exactement ce qu'il faut pour parcourir une liste de cinq elements."),
 # ------------------------------------------------------------ G
 ('Mon algorithme en francais tient en quatre lignes :\n\n   SI ...\n   SINON SI ...\n   SINON SI ...\n   SINON ...\n\nCombien de  elif  y aura-t-il dans le code ?',
  "2", ["3", "4", "1"],
  "Un  if  pour la premiere ligne, un  elif  pour chaque SINON SI — il y en a deux — et un  else  pour la derniere. Quatre chemins, deux elif."),
 ('Un programme doit refuser les valeurs impossibles, puis traiter les autres.\n\nQuel chemin faut-il ecrire EN PREMIER ?',
  "celui de l'impossible", ["celui du cas le plus frequent", "celui du else",
   "l'ordre n'a aucune importance"],
  "On elimine d'abord ce qui n'a pas de sens. Tant qu'on n'a pas ecarte l'impossible, on ne peut rien juger — et on risque meme d'aller regarder une case qui n'existe pas."),
 ('Mon algorithme dit :\n\n   creer la boite total\n   creer la boite jours\n   TANT QUE jours n\'est pas zero : ...\n   afficher le total\n\nOu s\'ecrit la derniere ligne, dans le code ?',
  "apres la boucle, collee a gauche", ["dans la boucle, decalee de 4 espaces",
   "avant la boucle, collee a gauche", "n'importe ou : ca ne change rien"],
  "Elle n'arrive qu'une fois, a la fin : elle ne doit donc pas etre decalee. Decalee, elle s'afficherait a chaque tour."),
])


# =====================================================================
#  SEMAINE 3
# =====================================================================
envoyer(15, 3, "semaine-3-le-code-secret",
 "Questionnaire de decembre n°3 — tout ce que tu sais",
 "Vingt questions, un peu plus techniques que la semaine derniere. Chacune se repond avec ce qui est ecrit dedans. Prends le temps de lire chaque programme en entier avant de repondre.",
 [
 # ------------------------------------------------------------ A
 ('print("5" * 3)\n\nQu\'est-ce qui s\'affiche ?',
  "555", ["15", "5 5 5", "une erreur rouge"],
  "\"5\" est un TEXTE. Multiplier un texte par 3, c'est l'ecrire trois fois de suite. Sans les guillemets, 5 * 3 donnerait 15."),
 ('print(int(10 / 3))\n\nQu\'est-ce qui s\'affiche ?',
  "3", ["3.3333333333333335", "4", "une erreur rouge"],
  "La division donne 3,333... et int() coupe tout ce qui vient apres la virgule. Il ne l'arrondit pas : il le coupe."),
 ('reponse = input("Combien font 7 x 8 ? ")\n\nif reponse == 56:\n    print("Juste !")\n\nL\'enfant tape 56. Qu\'est-ce qui s\'affiche ?',
  "rien du tout", ["Juste !", "une erreur rouge", "56"],
  "reponse contient le TEXTE \"56\", et on le compare au NOMBRE 56. Ce n'est pas la meme chose, donc c'est faux — et Python ne proteste meme pas. Il fallait comparer avec \"56\", ou transformer avec int()."),
 # ------------------------------------------------------------ B
 ('reponse = "non"\n\nif reponse == "oui":\n    print("D\'accord")\nelse:\n    print("Tant pis")\n    print("On se revoit")\n\nQu\'est-ce qui s\'affiche ?',
  "Tant pis, puis On se revoit", ["Tant pis seulement", "D'accord, puis On se revoit", "une erreur rouge"],
  "Les DEUX lignes sont decalees sous le else : elles lui appartiennent toutes les deux, et partent ensemble."),
 ('reponse = "non"\n\nif reponse != "oui":\n    print("A")\n\nQu\'est-ce qui s\'affiche ?',
  "A", ["rien du tout", "non", "une erreur rouge"],
  "Le  !=  veut dire « est DIFFERENT de ». \"non\" est bien different de \"oui\" : la condition est vraie."),
 ('Dans un  if  ecrit a l\'interieur d\'un autre  if , de combien d\'espaces faut-il decaler les deux niveaux ?',
  "4 espaces, puis 8", ["4 espaces, puis 4", "8 espaces, puis 8", "2 espaces, puis 4"],
  "Chaque niveau ajoute 4 espaces. C'est le decalage, et lui seul, qui dit a Python qui depend de qui."),
 # ------------------------------------------------------------ C
 ('classe = ["Ama", "Kofi", "Sara", "Yao", "Awa"]\nprint(classe[5])\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge : IndexError", ["Awa", "rien du tout", "le chiffre 5"],
  "Cinq elements numerotes de 0 a 4. Le numero 5 n'existe pas : Python dit IndexError."),
 ('Une liste de cinq prenoms. Je veux dire a quelle PLACE se trouve un prenom — la premiere place etant la place 1.\n\nJ\'ai trouve le prenom au numero  i  de la liste. J\'affiche :',
  "i + 1", ["i", "i - 1", "5 - i"],
  "Le numero de la liste commence a zero, la place commence a un. C'est le  case - 1  du plateau, lu dans l'autre sens."),
 ('Dans un jeu, une case contient du TEXTE, et le joueur annonce un NOMBRE.\n\nPour comparer les deux, j\'ecris :',
  "plateau[case - 1] == str(case)", ["plateau[case - 1] == case",
   "plateau[case] == str(case)", "plateau[case - 1] = str(case)"],
  "str(case) transforme le nombre en texte, pour comparer du texte avec du texte. Et le  - 1  reste indispensable."),
 # ------------------------------------------------------------ D
 ('case = 0\nprint(case >= 1 and case <= 9)\n\nQu\'est-ce qui s\'affiche ?',
  "False", ["True", "0", "une erreur rouge"],
  "0 n'est pas plus grand ou egal a 1. Avec and, une seule reponse fausse suffit pour que tout soit faux — et c'est ce qui permet de refuser la case 0."),
 ('Trois conditions sont reliees par  and . La premiere est vraie, la deuxieme est fausse, la troisieme est vraie.\n\nQue vaut l\'ensemble ?',
  "False", ["True", "ca depend de l'ordre", "une erreur rouge"],
  "Avec and, il faut que TOUT soit vrai. Une seule fausse condamne l'ensemble, quelle que soit sa place."),
 # ------------------------------------------------------------ E
 ('note = 95\n\nif note >= 60:\n    print("Recu")\nif note >= 90:\n    print("Felicitations")\n\nAttention, ce sont DEUX if separes. Qu\'est-ce qui s\'affiche ?',
  "Recu, puis Felicitations", ["Recu seulement", "Felicitations seulement", "une erreur rouge"],
  "Deux if separes, ce sont DEUX questions independantes : Python pose les deux. Avec elif, la deuxieme n'aurait meme pas ete regardee."),
 ('if prix >= 1000:\n    print("Cher")\nelif prix >= 5000:\n    print("Tres cher")\nelse:\n    print("Abordable")\n\nQuelle ligne ne s\'affichera JAMAIS, quel que soit le prix ?',
  "Tres cher", ["Cher", "Abordable", "aucune : tout va bien"],
  "Un prix de 8000 est deja plus grand que 1000 : il sort « Cher », et la ligne du 5000 n'est jamais regardee. C'est du code mort — et aucune erreur rouge ne le signale."),
 ('Le  else  final d\'une cascade a-t-il une condition ?',
  "non, jamais : il attrape tout le reste", ["oui, celle du dernier elif",
   "oui, l'inverse du premier if", "seulement s'il y a plus de trois chemins"],
  "C'est exactement a ca qu'il sert : attraper tous les cas auxquels on n'a pas pense. Sans lui, un cas oublie n'affiche rien du tout."),
 # ------------------------------------------------------------ F
 ('n = 5\n\nwhile n != 0:\n    print(n)\n    n = n - 2\n\nQue se passe-t-il ?',
  "Ca ne s'arrete jamais", ["Ca affiche 5, 3, 1", "Ca affiche 5, 3, 1, puis s'arrete a 0", "une erreur rouge"],
  "n vaut 5, 3, 1, puis -1, -3, -5... Il ne vaut JAMAIS exactement 0 : la condition reste vraie pour toujours. Avec  n > 0  au lieu de  n != 0 , la boucle s'arreterait."),
 ('Dans un programme qui compte les jours, ou faut-il ecrire la ligne qui AFFICHE LE RESULTAT FINAL ?',
  "apres la boucle, collee a gauche", ["dans la boucle, a la fin",
   "dans la boucle, au debut", "avant la boucle"],
  "Le resultat final n'arrive qu'une fois. Ecrit dans la boucle, il s'afficherait a chaque tour — sept fois pour sept jours."),
 ('total = 0\njours = 3\n\nwhile jours != 0:\n    total = total + 100\n    jours = jours - 1\n\nprint(total)\n\nQu\'est-ce qui s\'affiche ?',
  "300", ["100", "0", "sans fin"],
  "total est cree DEHORS : il se souvient d'un tour a l'autre. Trois tours a 100 font 300. Si  total = 0  etait dans la boucle, il afficherait 100."),
 # ------------------------------------------------------------ G
 ('Mon algorithme en francais fait 6 lignes. Mon code en fait 20.\n\nEst-ce normal ?',
  "oui : une ligne de francais peut demander plusieurs lignes de code",
  ["non : il doit y en avoir autant des deux cotes",
   "non : mon algorithme est trop court", "non : mon code est trop long"],
  "Une ligne comme « demander son age et le transformer en nombre » fait deux lignes de code. Ce qu'on compte a l'identique, ce sont les CHEMINS : autant de SI que de if."),
 ('Je cherche un prenom dans une liste. Je cree une boite  trouve  qui vaut 0 au depart.\n\nPourquoi 0 ?',
  "parce que 0 ne peut pas etre une reponse possible",
  ["parce que toutes les boites commencent a 0", "parce que 0 est le premier numero de la liste",
   "parce que c'est plus court a ecrire"],
  "Les places vont de 1 a 5 : 0 n'en est pas une. Il peut donc vouloir dire « je n'ai rien trouve » sans jamais se confondre avec une vraie reponse. C'est une idee de metier."),
 ('Un jeu doit repondre trois choses : « cette case n\'existe pas », « cette case est prise », et poser le symbole.\n\nPourquoi faut-il tester EN PREMIER si la case existe ?',
  "parce que sinon, on irait lire une case qui n'existe pas",
  ["parce que c'est le cas le plus frequent", "parce que c'est le plus facile a ecrire",
   "ce n'est pas obligatoire : les trois ordres marchent"],
  "Pour savoir si la case 12 est prise, il faudrait aller regarder dans la liste a la position 11 — qui n'existe pas. Python s'arreterait sur une erreur rouge, IndexError."),
])


# =====================================================================
#  SEMAINE 4
# =====================================================================
envoyer(16, 4, "semaine-4-le-quiz-de-la-famille",
 "Questionnaire de decembre n°4 — tout ce que tu sais",
 "Le dernier de l'annee, et le plus technique des quatre. Chacune des vingt questions se repond avec ce qui est ecrit dedans. Celui qui a fait les trois premiers reconnaitra des pieges — et il en trouvera de nouveaux.",
 [
 # ------------------------------------------------------------ A
 ('print("3" + str(4))\n\nQu\'est-ce qui s\'affiche ?',
  "34", ["7", "3 + 4", "une erreur rouge"],
  "str(4) transforme le nombre 4 en texte \"4\". Le + colle alors deux textes."),
 ('print(2 + 3 + "4")\n\nQu\'est-ce qui s\'affiche ?',
  "une erreur rouge", ["54", "234", "9"],
  "Python additionne d'abord 2 + 3, ce qui donne 5. Puis il essaie de coller un nombre a du texte : impossible. Il fallait str(5) + \"4\"."),
 ('age = int(input("Ton age ? "))\n\nQue fait cette seule ligne ?',
  "elle pose la question ET transforme la reponse en nombre",
  ["elle pose la question, mais garde du texte",
   "elle transforme age en texte", "elle affiche l'age"],
  "Les deux operations sont emboitees : input() pose la question et rend du texte, int() transforme ce texte en nombre. C'est l'ecriture courte de deux lignes."),
 # ------------------------------------------------------------ B
 ('x = 3\nprint(x > 3 and x < 10)\n\nQu\'est-ce qui s\'affiche ?',
  "False", ["True", "3", "une erreur rouge"],
  "3 n'est pas PLUS GRAND que 3. La premiere condition est fausse, donc tout est faux. Avec  >=  elle serait vraie."),
 ('if case > 9:\n    print("A")\nelse:\n    if plateau[case - 1] == str(case):\n        print("B")\n    else:\n        print("C")\n\nDe combien d\'espaces est decalee la ligne  print("B") ?',
  "8", ["4", "12", "2"],
  "Elle est a l'interieur du if, lui-meme a l'interieur du else : deux niveaux, donc 4 + 4 = 8 espaces."),
 ('points = 0\n\nif points > 0:\n    print("Tu as des points")\nprint("Fin de partie")\n\nQu\'est-ce qui s\'affiche ?',
  "Fin de partie, et rien d'autre", ["les deux lignes", "Tu as des points, et rien d'autre", "rien du tout"],
  "0 n'est pas plus grand que 0 : la ligne decalee est sautee. Mais la derniere est collee a gauche : elle ne depend d'aucun if."),
 # ------------------------------------------------------------ C
 ('plateau = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]\nplateau[4] = "O"\n\nQuelle case du joueur porte maintenant un O ?',
  "la case 5", ["la case 4", "la case 3", "aucune : il y a une erreur rouge"],
  "Le numero 4 de la liste est la CINQUIEME case, puisqu'on compte a partir de zero. Numero de liste + 1 = case du joueur."),
 ('i = 0\n\nwhile i != 5:\n    print(classe[i])\n    i = i + 1\n\nQuels numeros de la liste sont affiches ?',
  "0, 1, 2, 3, 4", ["1, 2, 3, 4, 5", "0, 1, 2, 3, 4, 5", "5, 4, 3, 2, 1"],
  "i part de 0 et s'arrete AVANT 5. C'est exactement ce qu'il faut pour parcourir une liste de cinq elements, qui va de 0 a 4."),
 ('Pourquoi ne peut-on pas ecrire  plateau[9]  dans une liste de neuf cases ?',
  "parce qu'elle va de 0 a 8", ["parce que 9 est trop grand pour Python",
   "parce qu'il faut ecrire plateau(9)", "on peut : ca donne la neuvieme case"],
  "Neuf elements numerotes a partir de zero s'arretent a 8. Demander le 9 donne une erreur rouge : IndexError."),
 # ------------------------------------------------------------ D
 ('fini = True\naide = False\nprint(fini or aide)\n\nQu\'est-ce qui s\'affiche ?',
  "True", ["False", "fini", "une erreur rouge"],
  "Avec or, il suffit d'UNE seule reponse vraie. La premiere l'est : le reste n'est meme plus regarde."),
 ('Les cases vont de 1 a 9. J\'ecris :\n\n   if case >= 1 and case <= 9 and plateau[case - 1] == str(case):\n\nQue faut-il pour que le coup passe ?',
  "il faut que les TROIS soient vraies", ["il suffit qu'une seule soit vraie",
   "il faut que les deux premieres soient vraies", "il faut que la derniere soit vraie"],
  "Elles sont reliees par and : il faut que tout soit vrai. Le numero est assez grand, ET assez petit, ET la case est libre."),
 # ------------------------------------------------------------ E
 ('Un cinema a quatre tarifs : moins de 5 ans, jusqu\'a 12 ans, jusqu\'a 17 ans, et adulte.\n\nCombien de  elif  faut-il dans la cascade ?',
  "2", ["3", "4", "1"],
  "Un  if  pour le premier tarif, un  elif  pour le deuxieme, un  elif  pour le troisieme, et un  else  pour les adultes. Quatre chemins, deux elif."),
 ('note = 20\n\nif note >= 10:\n    print("Passable")\nelif note == 20:\n    print("Parfait")\n\nQu\'est-ce qui s\'affiche ?',
  "Passable", ["Parfait", "Passable, puis Parfait", "rien du tout"],
  "20 est deja plus grand que 10 : Python s'arrete au premier chemin qui passe. Le cas « exactement 20 » est le plus precis — il devait venir en premier."),
 ('Dans une cascade sans  else , aucune condition n\'est vraie.\n\nQue se passe-t-il ?',
  "rien ne s'affiche, et il n'y a aucune erreur", ["une erreur rouge",
   "le dernier elif s'execute quand meme", "le premier if s'execute quand meme"],
  "C'est un TROU, pas une erreur. Le programme continue comme si de rien n'etait — et c'est a vous de vous en apercevoir."),
 # ------------------------------------------------------------ F
 ('Un coffre s\'ouvre avec un code, en 3 essais. La boucle doit s\'arreter POUR DEUX RAISONS : plus d\'essais, ou coffre ouvert.\n\nJ\'ecris :',
  "while essais != 0 and ouvert == 0:", ["while essais != 0 or ouvert == 0:",
   "while essais != 0:", "while ouvert == 0:"],
  "Il faut que les DEUX soient encore vraies pour continuer : il reste des essais ET le coffre est encore ferme. Avec or, le bon code n'arreterait rien."),
 ('total = 0\ntours = 4\n\nwhile tours != 0:\n    total = total + 25\n    tours = tours - 1\n\nprint(total)\n\nQu\'est-ce qui s\'affiche ?',
  "100", ["25", "0", "sans fin"],
  "Quatre tours a 25 font 100. total est cree dehors : il se souvient d'un tour a l'autre."),
 ('Une boucle ne s\'arrete plus. Quelle est la cause la plus frequente ?',
  "la ligne qui fait avancer a ete oubliee", ["la condition est mal ecrite avec and",
   "il manque un else", "la liste est trop longue"],
  "Une boucle s'arrete parce que quelque chose AVANCE vers la condition. Sans cette ligne, rien ne bouge, et la condition reste vraie pour toujours. Ctrl + C pour en sortir."),
 # ------------------------------------------------------------ G
 ('Les quatre questions de la methode, avant de taper.\n\nLaquelle vient EN PREMIER ?',
  "de quoi mon programme doit-il se souvenir ?",
  ["combien de chemins faut-il ?", "dans quel ordre les ecrire ?",
   "qu'est-ce qui se repete ?"],
  "On commence toujours par les boites : ce dont le programme doit se souvenir, et le nom qu'on leur donne. Les chemins viennent ensuite."),
 ('Un programme garde LE TOTAL de la tirelire, LE NOMBRE DE JOURS qui restent, et LE MONTANT du jour qu\'on vient de taper.\n\nCombien de boites faut-il creer AVANT la boucle ?',
  "2", ["3", "1", "0"],
  "Le total et les jours doivent traverser les tours : ils se creent dehors. Le montant du jour est redemande a chaque tour : il se cree dedans."),
 ('Quand doit-on rendre son algorithme ?',
  "avant le code : c'est le premier livrable", ["apres le code, pour l'expliquer",
   "en meme temps que le code", "seulement si le code ne marche pas"],
  "Un algorithme ecrit apres coup n'est plus un algorithme : c'est un resume. Ce qu'on cherche a installer, c'est de reflechir AVANT — et ca ne se verifie qu'en le rendant avant."),
])
