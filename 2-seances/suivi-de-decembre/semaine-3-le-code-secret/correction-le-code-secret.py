# =====================================================================
#  LE CODE SECRET  -  CORRIGE, POUR L'ENSEIGNANT ET LES PARENTS
#
#  UNE solution, pas LA solution.
#
#  Boite a outils : rien de plus que ce qui a ete vu.
#     print · variables · input · le + · int() et str()
#     le compteur · if / elif / else · and / or · la boucle while
#
#  CE QUI EST NOUVEAU ICI : la boucle a DEUX raisons de s'arreter.
#  C'est exactement ce dont leur jeu XO aura besoin — il s'arretera
#  parce que le plateau est plein OU parce que quelqu'un a gagne.
# =====================================================================

print("=" * 40)
print("           LE COFFRE")
print("=" * 40)
print("")

# --- LES BOITES DU DEPART ---------------------------------------------
secret = "GEEK2026"
essais = 3
ouvert = 0          # la boite temoin : 0 = toujours ferme

print("Tu as 3 essais pour ouvrir le coffre.")
print("")

# --- LA BOUCLE A DEUX RAISONS DE S'ARRETER ----------------------------
#  TANT QU'il reste des essais ET que le coffre n'est pas ouvert.
#  Avec  or  a la place du  and , la boucle ne s'arreterait jamais
#  quand le code est juste : il suffirait d'une des deux pour continuer.
while essais != 0 and ouvert == 0:

    propose = input("Ton code : ")

    if propose == secret:
        ouvert = 1
        print("   OUVERT ! Bravo.")
    else:
        essais = essais - 1
        if essais == 0:
            print("   Non. Plus aucun essai.")
        else:
            print("   Non. Il te reste " + str(essais) + " essai(s).")

    print("")

# --- LE VERDICT, APRES LA BOUCLE --------------------------------------
print("=" * 40)
if ouvert == 1:
    print("Le coffre est ouvert.")
else:
    print("Le coffre est bloque.")
print("=" * 40)


# =====================================================================
#  LES CINQ ESSAIS DE L'ENONCE
#    GEEK2026 du premier coup   -> OUVERT, et le programme S'ARRETE
#    rate, rate, GEEK2026       -> OUVERT au troisieme essai
#    rate, rate, rate           -> "Plus aucun essai", puis BLOQUE
#    geek2026                   -> refuse : la minuscule compte
#    GEEK2026 au 2e essai       -> OUVERT, et il ne redemande PAS
#
#  LES TROIS ERREURS QU'ON VERRA
#    1. LE  or  A LA PLACE DU  and . Le code juste n'arrete plus rien :
#       le programme redemande jusqu'a epuisement des essais. Faites
#       taper le bon code du premier coup, et regarder l'ecran.
#    2. essais = essais - 1 ECRIT A GAUCHE, donc hors du else : le bon
#       code coute aussi un essai. C'est le meme probleme que le
#       compteur du Climatiseur et celui de l'ascenseur.
#    3. PAS DE BOITE TEMOIN. Sans  ouvert , on ne peut pas dire a la
#       fin si le coffre est ouvert ou bloque : le programme devine, et
#       se trompe. La boite temoin est la reponse.
#
#  LE POINT DE METHODE A FAIRE DIRE
#    DEUX raisons d'arreter, donc DEUX choses a regarder dans la
#    condition, reliees par  and  : il faut que les DEUX soient encore
#    vraies pour continuer. Des que l'une devient fausse, on sort.
# =====================================================================
