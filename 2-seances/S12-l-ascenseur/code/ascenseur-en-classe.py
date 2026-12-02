# =====================================================================
#  L'ASCENSEUR  -  CE QU'ON A ECRIT ENSEMBLE, AU TABLEAU PUIS AU CLAVIER
#
#  Ce fichier est la transcription de l'algorithme du tableau, mis en
#  Python. Il sert de reference : c'est l'etat du travail de la classe,
#  pas un corrige a distribuer.
#
#  CE QUI A ETE ENSEIGNE CE JOUR-LA
#    1. REFLECHIR EN TERMES DE VARIABLES avant d'ecrire une ligne :
#         - de quoi le programme doit-il se souvenir ? -> une boite
#         - lesquelles existent AVANT la question ?
#         - laquelle vient de la question ?
#         - dans quel chemin chaque boite change-t-elle ?
#    2. LA BOUCLE while, introduite ici, pour que le choix de l'etage
#       se fasse trois fois sans recopier le bloc.
# =====================================================================

print("=" * 42)
print("        L'ASCENSEUR DE LA TOUR")
print("=" * 42)
print("")

# --- LES BOITES DU DEPART (etape 2 a 7 de l'algorithme du tableau) ---
tour = 0
print("Tour : " + str(tour))

position = 1
print("Position : etage " + str(position))

voyage = 3
print("Voyages restants : " + str(voyage))
print("")


# --- LA BOUCLE, INTRODUITE CE JOUR-LA --------------------------------
#  « TANT QUE voyage est DIFFERENT de 0 »
#  Le  !=  se lit « est different de ».
while voyage != 0:

    # --- LA BOITE QUI VIENT DE LA QUESTION (etape 8) ---
    etage = input("Quel etage ? ")
    etage = int(etage)

    # --- LA CASCADE DU TABLEAU ---
    #  ATTENTION, LE POINT A FINIR : la borne basse n'est pas testee.
    #  Avec  etage > 5  seul, taper 0 ou -3 tombe dans « on descend »,
    #  et le dernier SINON du tableau n'est JAMAIS atteint : il faut
    #  ecrire  if etage > 5 or etage < 1:  pour qu'il serve.
    if etage > 5:
        print("   Cet etage n'existe pas.")
        print("   On a les etages 1 a 5.")
    elif etage == position:
        print("   On y est deja.")
    elif etage > position:
        print("   On monte de " + str(etage - position) + " etage(s).")
        position = etage
        print("   Position : etage " + str(position))
    elif etage < position:
        print("   On descend de " + str(position - etage) + " etage(s).")
        position = etage
        print("   Position : etage " + str(position))
    else:
        print("   Veuillez renseigner une valeur valide.")

    # --- CE QUI FAIT AVANCER LA BOUCLE ---
    #  Sans cette ligne, le programme redemande sans fin : Ctrl + C.
    voyage = voyage - 1
    tour = tour + 1
    print("   Voyages restants : " + str(voyage))
    print("")

print("=" * 42)
print("L'ascenseur s'arrete a l'etage " + str(position) + ".")
print("Tours effectues : " + str(tour))
print("=" * 42)


# =====================================================================
#  LES DEUX CHOSES A REPRENDRE LA PROCHAINE FOIS
#
#  1. LA BORNE BASSE. Tapez 0 : l'ascenseur « descend » a l'etage 0.
#     C'est le meme or que dans leur jeu :  etage > 5 or etage < 1.
#     Et c'est la demonstration vivante du « chemin jamais atteint ».
#
#  2. UN VOYAGE REFUSE COUTE UN VOYAGE. La ligne  voyage = voyage - 1
#     est collee a gauche, donc elle s'execute dans TOUS les cas, meme
#     quand l'etage n'existe pas. C'est exactement le compteur de tours
#     de leur jeu XO. A deplacer DANS les chemins qui bougent vraiment.
# =====================================================================
