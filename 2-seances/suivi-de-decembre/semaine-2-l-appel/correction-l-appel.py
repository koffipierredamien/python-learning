# =====================================================================
#  L'APPEL  -  CORRIGE, POUR L'ENSEIGNANT ET LES PARENTS
#
#  UNE solution, pas LA solution. L'eleve a recu un comportement a
#  obtenir, pas des instructions.
#
#  Boite a outils : rien de plus que ce qui a ete vu.
#     print · variables · input · le + · int() et str()
#     la liste et l'indice · if / elif / else · la boucle while
# =====================================================================

print("=" * 40)
print("              L'APPEL")
print("=" * 40)
print("")

# --- LES BOITES DU DEPART ---------------------------------------------
classe = ["Ama", "Kofi", "Sara", "Yao", "Awa"]

#  La boite temoin : elle vaut 0 tant qu'on n'a rien trouve.
#  Zero ne peut pas etre une place : les places vont de 1 a 5.
#  C'est ce qui permet de s'en servir comme d'un "pas trouve".
place = 0

#  L'indice qui parcourt la liste. Il commence a ZERO, comme toujours.
i = 0

print("La classe compte 5 eleves.")
print("")

nom = input("Quel nom cherches-tu ? ")
print("")

# --- LA RECHERCHE -----------------------------------------------------
#  On regarde les cases 0, 1, 2, 3, 4 — une par une.
while i != 5:
    if classe[i] == nom:
        place = i + 1          # la PLACE, pas l'indice : i + 1
    i = i + 1

# --- LA REPONSE -------------------------------------------------------
if place != 0:
    print(nom + " est dans la classe, a la place " + str(place) + ".")
else:
    print(nom + " n'est pas dans la classe.")

print("=" * 40)


# =====================================================================
#  LES CINQ ESSAIS DE L'ENONCE
#    Ama   -> est dans la classe, a la place 1   (la PREMIERE)
#    Awa   -> est dans la classe, a la place 5   (la DERNIERE)
#    Sara  -> est dans la classe, a la place 3
#    Zoe   -> n'est pas dans la classe
#    ama   -> n'est pas dans la classe  (la minuscule compte !)
#
#  LES TROIS ERREURS QU'ON VERRA
#    1. AFFICHER L'INDICE AU LIEU DE LA PLACE. Ama sort "a la place 0".
#       C'est le  - 1  du plateau, dans l'autre sens :  i + 1 .
#    2. while i != 5  ecrit  while i != 4  : la derniere case n'est
#       jamais regardee, et Awa reste introuvable. Faites chercher Awa.
#    3. REPONDRE DANS LA BOUCLE. Le programme repond cinq fois, dont
#       quatre fois "pas dans la classe". La reponse se donne APRES.
#
#  LE POINT DE METHODE A FAIRE DIRE
#    Pourquoi  place = 0  au depart ? Parce que 0 n'est PAS une place
#    possible : il peut donc vouloir dire "je n'ai rien trouve" sans
#    jamais se confondre avec une vraie reponse. C'est exactement la
#    question du signal de la Tirelire, et c'est une idee de metier.
# =====================================================================
