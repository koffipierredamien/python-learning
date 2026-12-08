# =====================================================================
#  LA TIRELIRE  -  CORRIGE, POUR L'ENSEIGNANT ET LES PARENTS
#
#  UNE solution, pas LA solution : l'eleve a recu un comportement a
#  obtenir, pas des instructions. Tout programme qui repond juste aux
#  essais est juste. On note L'ALGORITHME et LE RESULTAT.
#
#  Boite a outils : rien de plus que ce qui a ete vu.
#     print · variables · input · le + · int() et str()
#     le compteur · les operateurs · if / elif / else
#     la boucle while  et  !=
# =====================================================================

print("=" * 40)
print("            LA TIRELIRE")
print("=" * 40)
print("")

# --- LES BOITES DU DEPART ---------------------------------------------
#  Elles sont DEHORS, avant la boucle. C'est tout l'exercice :
#  total = 0 ecrit DANS la boucle remettrait la tirelire a zero
#  chaque jour, et le total final serait celui du dernier jour.
total = 0
jours = 7

print("Objectif : 10000 F en 7 jours.")
print("")

# --- LA BOUCLE --------------------------------------------------------
while jours != 0:

    montant = input("Combien tu mets aujourd'hui ? ")
    montant = int(montant)

    if montant < 0:
        print("   On ne retire rien d'une tirelire.")
    elif montant == 0:
        print("   Rien aujourd'hui.")
    else:
        total = total + montant
        print("   Total : " + str(total) + " F")

    #  CE QUI FAIT AVANCER. Un jour passe, quoi qu'on ait fait :
    #  ici, contrairement au climatiseur, la ligne est bien a gauche.
    jours = jours - 1
    print("   Il reste " + str(jours) + " jour(s).")
    print("")

# --- LE VERDICT, UNE SEULE FOIS, APRES LA BOUCLE ----------------------
print("=" * 40)
print("Dans la tirelire : " + str(total) + " F")

if total >= 10000:
    print("OBJECTIF ATTEINT ! Bravo.")
elif total >= 5000:
    print("Tu y es presque.")
elif total > 0:
    print("C'est un debut.")
else:
    print("Ta tirelire est vide.")

print("=" * 40)


# =====================================================================
#  LES CINQ ESSAIS DE L'ENONCE
#    1500 sept fois        -> 10500 F  ·  OBJECTIF ATTEINT
#     500 sept fois        ->  3500 F  ·  C'est un debut
#    1000 x6 puis -200     ->  6000 F  ·  Tu y es presque
#                             (le -200 ne doit RIEN changer)
#    1000 x6 puis 0        ->  6000 F  ·  Tu y es presque
#       0 sept fois        ->     0 F  ·  Ta tirelire est vide
#
#  LES TROIS ERREURS QU'ON VERRA
#    1. total = 0 ECRIT DANS LA BOUCLE. La tirelire se vide chaque
#       jour, et le total final est celui du dernier versement.
#       C'est la meme lecon que les boites du depart du Climatiseur.
#       Ne corrigez pas : faites mettre 1000 sept fois et lire 1000.
#    2. LE VERDICT DANS LA BOUCLE. Il s'affiche sept fois au lieu
#       d'une. Le decalage dit qui est dans qui.
#    3. jours = jours - 1 OUBLIE. Le programme redemande sans fin :
#       Ctrl + C, et on ajoute la ligne. C'est une bonne nouvelle, et
#       il faut le leur dire : ils ont fabrique une boucle infinie.
#
#  CE QU'ON REGARDE EN CORRIGEANT
#    - L'ALGORITHME EN VARIABLES EXISTE-T-IL ? Livrable n 1.
#    - total et jours sont-ils crees AVANT la boucle ?
#    - le int() est-il la ?
#    - la cascade finale va-t-elle du plus grand au plus petit ?
#    - le else final est-il la ? Sans lui, 0 F n'affiche rien.
# =====================================================================
