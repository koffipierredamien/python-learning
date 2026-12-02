# =====================================================================
#  LE CLIMATISEUR  -  CORRIGE, POUR L'ENSEIGNANT ET LES PARENTS
#
#  ATTENTION : ceci est UNE solution, pas LA solution. L'eleve a recu
#  un comportement a obtenir, pas des instructions. Tout programme qui
#  repond juste aux six essais est juste, meme s'il ne ressemble pas a
#  celui-ci. On note L'ALGORITHME et LE RESULTAT.
#
#  Boite a outils : rien de plus que ce qui a ete vu.
#     print · variables · input · le +  ·  int() et str()
#     les operateurs  ·  if / elif / else  ·  or
#  La boucle while n'est PAS demandee : elle est la question bonus.
# =====================================================================

print("=" * 40)
print("     LE CLIMATISEUR DE LA SALLE")
print("=" * 40)
print("")

# --- LES BOITES, AVANT DE POSER LA MOINDRE QUESTION ------------------
#  C'est la premiere question de la methode : de quoi le programme
#  doit-il se souvenir ? De deux choses, et elles existent AVANT
#  qu'on demande quoi que ce soit.
temperature = 25
reglage = 3

print("Temperature actuelle : " + str(temperature) + " degres")
print("Il te reste " + str(reglage) + " reglages.")
print("")

# --- LA BOITE QUI VIENT DE LA QUESTION -------------------------------
voulue = input("Quelle temperature veux-tu ? ")
voulue = int(voulue)

print("")

# --- LES QUATRE CHEMINS ----------------------------------------------
#  L'IMPOSSIBLE d'abord : on ne compare pas une temperature qui
#  n'existe pas. Puis le cas ou il n'y a rien a faire. Puis les deux
#  sens. Et le  reglage  ne descend QUE dans les deux derniers.
if voulue < 16 or voulue > 30:
    print("Ce reglage n'existe pas. La clim va de 16 a 30 degres.")
elif voulue == temperature:
    print("On y est deja.")
elif voulue < temperature:
    print("On refroidit de " + str(temperature - voulue) + " degres.")
    temperature = voulue
    reglage = reglage - 1
else:
    print("On rechauffe de " + str(voulue - temperature) + " degres.")
    temperature = voulue
    reglage = reglage - 1

print("")
print("Temperature : " + str(temperature) + " degres")
print("Il te reste " + str(reglage) + " reglages.")
print("=" * 40)


# =====================================================================
#  LES SIX ESSAIS DE L'ENONCE
#     18  ->  refroidit de 7     25 -> 18   ·  2 reglages
#     28  ->  rechauffe de 3     25 -> 28   ·  2 reglages
#     25  ->  on y est deja      25 -> 25   ·  3 reglages  <- LE PIEGE
#     50  ->  n'existe pas       25 -> 25   ·  3 reglages  <- LE PIEGE
#     15  ->  n'existe pas       25 -> 25   ·  3 reglages
#     16  ->  refroidit de 9     25 -> 16   ·  2 reglages  <- LA LIMITE
#
#  LE PIEGE PRINCIPAL : la ligne  reglage = reglage - 1  ecrite UNE
#  SEULE FOIS, a gauche, apres la cascade. Elle s'execute alors dans
#  TOUS les cas, et un reglage refuse coute un essai. C'est le meme
#  probleme que le compteur de tours de leur jeu.
#
#  LE SECOND : "16 n'existe pas" ou "30 n'existe pas", quand l'eleve
#  ecrit  < 17  ou  > 29 . Faites taper 16, puis 30.
#
#  CE QU'ON REGARDE EN CORRIGEANT
#    - L'ALGORITHME EN VARIABLES EXISTE-T-IL ? C'est le livrable n 1.
#      Les deux boites creees AVANT la question, la troisieme qui
#      vient de la question, et un chemin par cas.
#    - le int() est-il la ?
#    - les deux lignes qui changent la temperature sont-elles DANS
#      les chemins, et pas en dehors ?
#    - les deux soustractions sont-elles dans le bon sens ? Une
#      distance ne peut pas etre negative.
# =====================================================================
