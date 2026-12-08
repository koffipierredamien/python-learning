# =====================================================================
#  LE QUIZ DE LA FAMILLE  -  UNE solution, pour l'enseignant
#
#  C'EST UN PROJET, PAS UN EXERCICE. L'eleve choisit SES questions,
#  SES messages, SON bareme. Deux programmes ne se ressembleront pas,
#  et c'est le but. On regarde : est-ce que ca tourne devant quelqu'un
#  de la maison, et est-ce que l'eleve sait expliquer son code.
#
#  Boite a outils : rien de plus que ce qui a ete vu.
#     print · variables · input · le + · int() et str()
#     le compteur · if / elif / else · la boucle while
# =====================================================================

print("=" * 44)
print("         LE QUIZ DE LA FAMILLE")
print("=" * 44)
print("")

joueur = input("Comment t'appelles-tu ? ")
points = 0

print("")
print("Bonjour " + joueur + " ! Cinq questions t'attendent.")
print("")

# --- QUESTION 1 : un nombre -------------------------------------------
print("Question 1 : combien font 7 x 8 ?")
reponse = input("   Ta reponse : ")
#  input rend du TEXTE : on compare donc avec du texte, "56".
#  On pourrait aussi ecrire  int(reponse) == 56  : les deux marchent.
if reponse == "56":
    print("   Juste !")
    points = points + 1
else:
    print("   Non : c'etait 56.")
print("")

# --- QUESTION 2 : un mot ----------------------------------------------
print("Question 2 : quelle est la capitale du Togo ?")
reponse = input("   Ta reponse : ")
if reponse == "Lome":
    print("   Juste !")
    points = points + 1
else:
    print("   Non : c'etait Lome.")
print("")

# --- QUESTION 3 : oui ou non ------------------------------------------
print("Question 3 : un ordinateur peut-il calculer sans electricite ?")
reponse = input("   oui ou non : ")
if reponse == "non":
    print("   Juste !")
    points = points + 1
else:
    print("   Non : sans courant, il ne fait rien du tout.")
print("")

# --- QUESTION 4 : un nombre -------------------------------------------
print("Question 4 : combien de cases a un plateau de morpion ?")
reponse = input("   Ta reponse : ")
if reponse == "9":
    print("   Juste !")
    points = points + 1
else:
    print("   Non : neuf.")
print("")

# --- QUESTION 5 : un piege --------------------------------------------
print("Question 5 : dans une liste, le premier element porte le numero...")
reponse = input("   Ta reponse : ")
if reponse == "0":
    print("   Juste ! Et bravo, presque personne ne trouve.")
    points = points + 1
else:
    print("   Non : ZERO. C'est la premiere chose qu'on apprend au camp.")
print("")

# --- LE VERDICT : la cascade ------------------------------------------
print("=" * 44)
print(joueur + ", ton score : " + str(points) + " / 5")

if points == 5:
    print("SANS FAUTE ! Tu peux venir au camp.")
elif points >= 3:
    print("Pas mal du tout.")
elif points >= 1:
    print("Il va falloir reviser...")
else:
    print("Aie. On recommence ?")

print("=" * 44)


# =====================================================================
#  CE QU'ON REGARDE
#    - le programme TOURNE-T-IL devant quelqu'un de la maison ?
#      C'est le seul critere obligatoire.
#    - points = 0 est-il AVANT la premiere question, et une seule fois ?
#    - points = points + 1 est-il DANS le if de la bonne reponse ?
#    - la cascade finale va-t-elle du plus grand au plus petit ?
#    - l'eleve sait-il EXPLIQUER une ligne qu'on lui montre au hasard ?
#
#  LES DEUX PROLONGEMENTS ETOILE
#    1. Faire rejouer quelqu'un d'autre sans relancer le programme :
#       il faut une boucle autour de tout, et remettre points a 0
#       DEDANS, au debut de chaque partie. C'est exactement l'inverse
#       de la tirelire — et c'est ce qui prouve que la notion est
#       comprise, et pas recopiee.
#    2. Garder le MEILLEUR score : une boîte  record  creee DEHORS,
#       et  if points > record: record = points  a la fin de chaque
#       partie.
# =====================================================================
