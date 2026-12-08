# -*- coding: utf-8 -*-
"""Le pack de suivi du mois de décembre : quatre cartes mémo, un exercice,
   un défi express et un projet de vacances.

   RÈGLES DE CES DOCUMENTS
   - rien n'est imprimé : tout part en image, et se lit sur un téléphone.
     Donc gros caractères, pas de cadre à remplir, et jamais de date ;
   - les énoncés ne donnent aucune consigne de code : un comportement à
     obtenir, un écran attendu, des essais à réussir ;
   - rien au-delà de ce qui a été vu : jusqu'à la boucle while incluse.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feuille_simple as F

BASE = os.path.join(F.RACINE, "suivi-de-decembre")

# =====================================================================
#  LE BLOC COMMUN A TOUTES LES FEUILLES D'EXERCICE
#  L'algorithme n'est pas un conseil : c'est le PREMIER livrable, et il
#  se rend AVANT le code. C'est la seule facon de verifier qu'il a bien
#  ete ecrit avant, et non reconstitue apres coup.
# =====================================================================
RENDU = u"""<div class="fin" style="background:#f2faf5;border-color:#2fb765">
<b style="color:#0c5c29">&#128248; DEUX PHOTOS, ET DANS CET ORDRE.</b><br>
<b>1. Ton algorithme</b>, en français — <b>envoyé avant d'avoir écrit la moindre ligne de code.</b>
Dans ton cahier, ou dans Thonny en commentaires.<br>
<b>2. Ton écran</b>, quand le programme marche.<br>
<b style="color:#0c5c29">La première compte autant que la seconde.</b> Un algorithme écrit après le
code n'est plus un algorithme : c'est un résumé.
</div>"""

METHODE = u"""<div class="methode"><div class="t">&#9997; LA MÉTHODE — les quatre questions, avant la première ligne de code</div>
<ol>
  <li><b>De quoi mon programme doit-il se souvenir ?</b> Une boîte par chose, nommée tout de suite.</li>
  <li><b>Lesquelles existent au départ ?</b> Celles-là s'écrivent <b>avant</b> la boucle.</li>
  <li><b>Combien de chemins ?</b> Un par cas, en français, du plus précis au plus large.</li>
  <li><b>Qu'est-ce qui se répète, et qu'est-ce qui n'arrive qu'une fois ?</b></li>
</ol></div>"""



# =====================================================================
#  LES CARTES MEMO
# =====================================================================
STYLE_CARTE = """
 html,*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}
 @page{size:A4 portrait;margin:0}
 body{margin:0;padding:9mm 10mm;font-family:"Trebuchet MS",Verdana,sans-serif;
      font-size:13pt;color:#14142b;background:#fff;line-height:1.42}
 .mono{font-family:"Courier New",monospace;font-weight:bold;background:#f0f0f6;
       padding:.4mm 1.4mm;border-radius:1mm}
 .band{color:#fff;border-radius:4mm;padding:5mm 7mm;margin-bottom:5mm}
 .band .n{font-size:11pt;letter-spacing:2.4pt;font-weight:bold;opacity:.75}
 .band h1{font-size:30pt;margin:1.5mm 0 0;line-height:1.1}
 .regle{border-radius:3.4mm;padding:4.4mm 5.4mm;margin-bottom:5mm;font-size:15pt;
        font-weight:bold;line-height:1.36;text-align:center}
 .code{font-family:"Courier New",monospace;font-size:12.4pt;background:#12122a;color:#4fc3f7;
       padding:4.4mm 5mm;border-radius:3mm;white-space:pre;line-height:1.46;margin-bottom:5mm}
 .code i{color:#ffb74d;font-style:normal}
 .code b{color:#9ccc65;font-weight:normal}
 .bloc{border-radius:3.4mm;padding:4mm 5mm;margin-bottom:4.4mm;line-height:1.42}
 .bloc .t{font-weight:bold;font-size:13.6pt;margin-bottom:1.8mm;display:block}
 .piege{background:#fdeaea;border:.7mm solid #c0392b}
 .piege .t{color:#c0392b}
 .faire{background:#f2faf5;border:.7mm solid #2fb765}
 .faire .t{color:#0c5c29}
 .pied{text-align:center;font-size:11pt;color:#777;margin-top:6mm}
"""

CARTES = [
 dict(n=1, couleur="#1a6fb5", fond="#e8f2fb", emoji="&#128221;",
      slug="texte-ou-nombre",
      titre="TEXTE OU NOMBRE ?",
      regle="<span style='font-size:17pt'>input</span> rend <u>TOUJOURS</u> du texte.",
      code="""age = input("Ton age ? ")   <i>le joueur tape 15</i>
                           <i>age contient "15", du TEXTE</i>

age = int(age)             <i>age contient 15, un NOMBRE</i>


"2" + "3"   <b>-&gt;  "23"</b>   <i>le + COLLE deux textes</i>
 2  +  3    <b>-&gt;   5</b>     <i>le + ADDITIONNE deux nombres</i>""",
      piege="""<span class="mono">print("Tu as " + age)</span> plante si <span class="mono">age</span>
       est un nombre.<br>Pour coller un nombre à du texte, il faut
       <span class="mono">str(age)</span>.<br>
       <b>int() pour calculer · str() pour afficher.</b>""",
      faire="""Ouvre Thonny et tape ces deux lignes, l'une après l'autre :<br>
       <span class="mono">print("2" + "3")</span> &nbsp;puis&nbsp;
       <span class="mono">print(2 + 3)</span><br>
       Deux réponses différentes, pour les mêmes chiffres."""),

 dict(n=2, couleur="#6b2d8f", fond="#f5edfa", emoji="&#128681;",
      slug="la-cascade",
      titre="LA CASCADE",
      regle="Python s'arrête au <u>PREMIER</u> chemin qui passe.<br>Pas au meilleur : au premier.",
      code="""if   note &gt;= 16:
    mention = "Tres bien"
elif note &gt;= 14:
    mention = "Bien"
elif note &gt;= 10:
    mention = "Passable"
else:
    mention = "A revoir"        <i>le else n'a PAS de condition :</i>
                                <i>il attrape tout le reste</i>""",
      piege="""<b>L'ordre décide de tout.</b> Avec
       <span class="mono">if age &gt;= 18</span> écrit <b>avant</b>
       <span class="mono">elif age &gt;= 65</span>, une personne de 70 ans
       sort « Adulte » — et <b>aucune erreur rouge</b> ne le signale.<br>
       <b>Du plus PRÉCIS au plus LARGE.</b>""",
      faire="""Tape cette cascade avec <span class="mono">note = 18</span>, puis recommence en
       mettant la ligne du 10 <b>en premier</b>.<br>
       Le même 18 va changer de mention. <b>Regarde bien pourquoi.</b>"""),

 dict(n=3, couleur="#0c7a5a", fond="#e8f6f1", emoji="&#128230;",
      slug="la-liste-et-l-indice",
      titre="LA LISTE ET L'INDICE",
      regle="Dans une liste, on compte à partir de <u>ZÉRO</u>.",
      code="""plateau = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
            <i>0    1    2    3    4    5    6    7    8</i>

plateau[0]   <b>-&gt;  "1"</b>    <i>la PREMIERE case</i>
plateau[8]   <b>-&gt;  "9"</b>    <i>la DERNIERE</i>


<b>plateau[case - 1]</b>        <i>la case que le joueur annonce</i>""",
      piege="""Oublier le <span class="mono">- 1</span> ne provoque
       <b>aucune erreur</b> : le symbole se pose simplement <b>à côté</b>.
       C'est le bug le plus traître de tous.<br>
       Et <span class="mono">plateau[9]</span> dans une liste de neuf →
       <span class="mono">IndexError</span>, parce qu'elle s'arrête à 8.""",
      faire="""Crée une liste avec les prénoms de trois camarades, puis affiche
       <span class="mono">liste[0]</span>, <span class="mono">liste[1]</span>,
       <span class="mono">liste[2]</span>.<br>
       Enfin, essaie <span class="mono">liste[3]</span> : lis le message rouge en entier."""),

 dict(n=4, couleur="#c2410c", fond="#fdeee4", emoji="&#128260;",
      slug="la-boucle",
      titre="LA BOUCLE",
      regle="<span style='font-size:17pt'>while</span> = TANT QUE &nbsp;·&nbsp; <span style='font-size:17pt'>!=</span> = est DIFFÉRENT de",
      code="""total = 0            <i>LES BOITES DU DEPART</i>
jours = 7            <i>sont DEHORS, avant la boucle</i>

while jours != 0:
    <i>... ce qui se repete est DECALE ...</i>
    jours = jours - 1   <b>&lt;- SANS ELLE, ca ne s'arrete JAMAIS</b>

print(total)         <i>le verdict : DEHORS, une seule fois</i>""",
      piege="""<span class="mono">total = 0</span> écrit <b>dans</b> la boucle remet le total
       à zéro <b>à chaque tour</b> : à la fin, il ne reste que le dernier.<br>
       <b>Ce qui doit se souvenir d'un tour à l'autre se crée DEHORS.</b>""",
      faire="""<b>Ctrl + C</b> arrête un programme devenu fou. Essaie-le pour de vrai :
       écris une boucle <b>sans</b> la ligne qui fait avancer, lance-la, et arrête-la.<br>
       Tu auras fabriqué ta première boucle infinie — <b>et tu sauras la tuer.</b>"""),
]

GAB_CARTE = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Carte mémo {n}</title>
<style>{style}</style></head><body>
<div class="band" style="background:{couleur}">
  <div class="n">CARTE MÉMO N° {n}</div>
  <h1>{emoji} {titre}</h1>
</div>
<div class="regle" style="background:{fond};color:{couleur}">{regle}</div>
<div class="code">{code}</div>
<div class="bloc piege"><span class="t">&#9888;&#65039; LE PIÈGE</span>{piege}</div>
<div class="bloc faire"><span class="t">&#9989; À ESSAYER, MAINTENANT</span>{faire}</div>
<div class="pied">AcProKids Coding Camp &nbsp;·&nbsp; garde cette carte, tu en auras besoin</div>
</body></html>
"""

for c in CARTES:
    page = GAB_CARTE.format(style=STYLE_CARTE, **c)
    F.construire(os.path.join(BASE, "cartes-memo"), "carte-%d-%s" % (c["n"], c["slug"]), page)


# =====================================================================
#  SEMAINE 2  -  L'EXERCICE : LA TIRELIRE
# =====================================================================
TIRELIRE = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>La Tirelire</title>
<style>%s
 body{font-size:10.2pt}
 .row > div{min-width:0}
 .bareme table{table-layout:fixed} .bareme td.n{width:40%%}
</style></head><body>

<div class="band">
  <h1>&#128176; LA TIRELIRE</h1>
  <div class="s">Sept jours, une tirelire, et un objectif. <b>Personne ne te dit quoi taper</b> :
    on te dit ce que le programme doit faire. <b>L'algorithme d'abord</b> — avec la méthode des
    quatre questions.</div>
</div>

<div class="methode"><div class="t">&#9997; LES QUATRE QUESTIONS, AVANT LA PREMIÈRE LIGNE DE CODE</div>
<ol>
  <li><b>De quoi mon programme doit-il se souvenir ?</b> Une boîte par chose.</li>
  <li><b>Lesquelles existent au départ ?</b> Celles-là s'écrivent <b>avant</b> la boucle —
      <b>et c'est tout l'exercice.</b></li>
  <li><b>Combien de chemins ?</b> Un par cas, en français, du plus précis au plus large.</li>
  <li><b>Qu'est-ce qui se répète, et qu'est-ce qui n'arrive qu'une fois ?</b></li>
</ol></div>

<div class="ctx">Pendant les <b>sept jours</b> de vacances, tu mets chaque jour un peu d'argent de
côté. Le programme te demande combien tu mets, ajoute à la tirelire, et te dit où tu en es.
<b>L'objectif : 10 000 F.</b> À la fin des sept jours, il annonce le résultat.</div>

<div class="row">
  <div class="bareme"><div class="t">&#128181; CE QUE LE PROGRAMME DOIT FAIRE</div>
    <table>
      <tr><td class="n">chaque jour</td><td>il demande combien tu mets</td></tr>
      <tr><td class="n">un montant négatif</td><td>On ne retire rien d'une tirelire.<br><b>rien n'est ajouté</b></td></tr>
      <tr><td class="n">un montant de 0</td><td>Rien aujourd'hui.</td></tr>
      <tr><td class="n">sinon</td><td>on ajoute, et on affiche le nouveau total</td></tr>
      <tr><td class="n">après les 7 jours<br>10 000 F ou plus</td><td>OBJECTIF ATTEINT ! Bravo.</td></tr>
      <tr><td class="n">5 000 F ou plus</td><td>Tu y es presque.</td></tr>
      <tr><td class="n">plus de 0</td><td>C'est un debut.</td></tr>
      <tr><td class="n">rien du tout</td><td>Ta tirelire est vide.</td></tr>
    </table></div>
  <div class="ecran"><div class="t">&#9989; CE QUE ÇA DONNE À L'ÉCRAN</div>
<pre>========================================
            LA TIRELIRE
========================================

Objectif : 10000 F en 7 jours.

Combien tu mets aujourd'hui ? <b>1500</b>
   Total : 1500 F
   Il reste 6 jour(s).

Combien tu mets aujourd'hui ? <b>-200</b>
   On ne retire rien d'une tirelire.
   Il reste 5 jour(s).

         ... et ainsi de suite ...

========================================
Dans la tirelire : 10500 F
OBJECTIF ATTEINT ! Bravo.
========================================</pre></div>
</div>

<div class="essais"><div class="t">&#127919; LES CINQ ESSAIS QUI DOIVENT TOMBER JUSTE</div>
<table>
  <tr><th style="width:38%%">Ce que tu tapes, les sept jours</th><th>Ce que le programme doit annoncer</th></tr>
  <tr><td class="n" style="text-align:left">1500 sept fois</td><td>10500 F &nbsp;·&nbsp; OBJECTIF ATTEINT !</td></tr>
  <tr><td class="n" style="text-align:left">500 sept fois</td><td>3500 F &nbsp;·&nbsp; C'est un debut.</td></tr>
  <tr><td class="n" style="text-align:left">1000 six fois, puis <b>-200</b></td><td>6000 F &nbsp;·&nbsp; Tu y es presque. <b>Le -200 ne change rien.</b></td></tr>
  <tr><td class="n" style="text-align:left">1000 six fois, puis <b>0</b></td><td>6000 F &nbsp;·&nbsp; Tu y es presque.</td></tr>
  <tr><td class="n" style="text-align:left">0 sept fois</td><td>0 F &nbsp;·&nbsp; Ta tirelire est vide.</td></tr>
</table></div>

<div class="saut"></div>

<div class="fin" style="font-size:9.6pt">
<b>Un piège, un seul, et il est redoutable</b> : si ton total repart à zéro chaque jour, tu finiras
avec le montant du dernier jour au lieu de la somme. <b>Relis la carte mémo n° 4.</b>
</div>

__RENDU__

<h2 class="o">&#11088; LA QUESTION BONUS — et si on ne savait pas combien de jours ?</h2>

<div class="ctx" style="border-color:#d79a00">Ton programme compte sept jours parce qu'on te l'a dit.
Mais une vraie tirelire, <b>on ne sait pas quand on s'arrête</b> : on y met de l'argent jusqu'au
jour où on décide que c'est fini.<br>
<b>Tu n'as pas à écrire le programme entier.</b> Réponds aux trois questions, dans ton cahier ou en
commentaires.</div>

<div class="q"><div class="h"><span class="n">1</span> S'arrêter sur un signal</div>
<div class="c"><p>On décide que <b>taper 0 veut dire « j'ai fini »</b>.
<span class="demande">Quelle serait alors la condition du <span class="mono">while</span> ?</span>
Sur quelle boîte faut-il la poser ?</p></div></div>

<div class="q"><div class="h"><span class="n">2</span> Le piège du signal</div>
<div class="c"><p>Attention : <b>0 veut dire deux choses différentes</b> dans ton programme — « je ne
mets rien aujourd'hui », et maintenant « j'ai fini ».
<span class="demande">Est-ce que ça pose un problème ?</span> Lequel, exactement ?</p>
<p>Et si oui : <b>quel autre signal choisirais-tu</b>, pour que les deux ne se mélangent plus ?</p></div></div>

<div class="q" style="border-color:#d79a00"><div class="h" style="background:#d79a00">
<span class="n" style="background:#fff">&#11088;</span> Et la plus difficile</div>
<div class="c">
<p>Avec un signal, <b>on ne sait plus à l'avance combien de tours la boucle va faire.</b></p>
<p><span class="demande">Alors comment compter le nombre de versements ?</span>
Et comment afficher, à la fin, <b>la moyenne</b> de ce que tu as mis par jour ?</p>
<p><b>Indice :</b> tu sais déjà tout faire. Il te manque seulement une boîte de plus, et elle se
crée au même endroit que les autres.</p></div></div>

</body></html>
""" % F.STYLE

F.construire(os.path.join(BASE, "semaine-1-la-tirelire"), "exercice-la-tirelire",
             TIRELIRE.replace("__RENDU__", RENDU))


# =====================================================================
#  SEMAINE 3  -  LE DEFI EXPRESS  (et son corrige)
# =====================================================================
STYLE_DEFI = """
 body{font-size:10pt;line-height:1.32;padding:5mm 8mm}
 .band{padding:3mm 5mm;margin-bottom:3mm} .band h1{font-size:19pt} .band .s{font-size:10pt}
 .defi{border:.5mm solid #14142b;border-radius:2.6mm;margin-bottom:2.2mm;overflow:hidden;
       page-break-inside:avoid}
 .defi .h{background:#14142b;color:#fff;padding:1.2mm 3.4mm;font-size:11pt;font-weight:bold;
          display:flex;gap:3mm;align-items:center}
 .defi .h .n{background:#ffb74d;color:#14142b;border-radius:50%;width:6.4mm;height:6.4mm;
             line-height:6.4mm;text-align:center;font-size:11pt;display:inline-block}
 .defi .c{padding:0}
 .defi pre{margin:0;padding:2mm 3.6mm;font-family:"Courier New",monospace;font-size:9.5pt;
           line-height:1.3;background:#12122a;color:#4fc3f7;white-space:pre}
 .defi .q{padding:1.5mm 3.6mm;font-weight:bold;color:#6b2d8f;font-size:10pt}
 .rep{background:#f2faf5;border-left:3mm solid #2fb765;padding:1.8mm 3.6mm;font-size:10pt}
 .rep b{color:#0c5c29}
"""

DEFIS = [
 ('print("2" + "3")', u"Qu'est-ce qui s'affiche&nbsp;?", u"23",
  u"Entre guillemets, ce sont des <b>textes</b> : le <span class='mono'>+</span> les colle. Sans guillemets, il les additionnerait."),
 (u'age = 70\n\nif age &gt;= 18:\n    print("Adulte")\nelif age &gt;= 65:\n    print("Senior")',
  u"Qu'est-ce qui s'affiche&nbsp;?", u"Adulte",
  u"70 est <b>déjà</b> plus grand que 18 : Python s'arrête au premier chemin qui passe, et la ligne du 65 n'est <b>jamais</b> regardée."),
 (u'fruits = ["mangue", "ananas", "papaye"]\n\nprint(fruits[1])',
  u"Qu'est-ce qui s'affiche&nbsp;?", u"ananas",
  u"On compte à partir de <b>zéro</b> : mangue est 0, ananas est 1, papaye est 2."),
 (u'n = 3\n\nwhile n != 0:\n    print(n)\n    n = n - 1',
  u"Qu'est-ce qui s'affiche&nbsp;?", u"3, puis 2, puis 1",
  u"n vaut 3, 2, 1 — et à 0 la condition devient fausse : la boucle s'arrête <b>avant</b> d'afficher 0."),
 (u'total = 0\njours = 3\n\nwhile jours != 0:\n    total = 0\n    total = total + 100\n    jours = jours - 1\n\nprint(total)',
  u"Attention. Qu'est-ce qui s'affiche&nbsp;?", u"100",
  u"<b>Le piège de la carte n° 4.</b> <span class='mono'>total = 0</span> est <b>dans</b> la boucle : le total repart à zéro à chaque tour. Sans cette ligne, il afficherait <b>300</b>."),
]

GAB_DEFI = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<style>{style}{extra}</style></head><body>
<div class="band"{bandstyle}>
  <h1>{emoji} {titre}</h1>
  <div class="s">{chapo}</div>
</div>
{corps}
{pied}
</body></html>
"""

corps = u""
for i, (code, q, _rep, _pq) in enumerate(DEFIS, start=1):
    corps += (u'<div class="defi"><div class="h"><span class="n">%d</span> &nbsp;</div>'
              u'<div class="c"><pre>%s</pre><div class="q">%s</div></div></div>\n' % (i, code, q))

F.construire(os.path.join(BASE, "en-reserve-defi-express"), "defi-express",
 GAB_DEFI.format(style=F.STYLE, extra=STYLE_DEFI, titre=u"LE DÉFI EXPRESS", emoji=u"&#9889;",
   bandstyle=u"",
   chapo=u"Cinq programmes. Pour chacun : <b>qu'est-ce qui s'affiche&nbsp;?</b> "
         u"Réponds <b>de tête</b>, puis renvoie tes cinq réponses par message. "
         u"<b>Tu peux vérifier dans Thonny ensuite</b> — mais seulement ensuite.",
   corps=corps,
   pied=u'<div class="fin" style="font-size:11pt"><b>Le dernier est un piège.</b> '
        u'Si tu hésites, relis la <b>carte mémo n° 4</b>.</div>'))

corps_cor = u""
for i, (code, q, rep, pq) in enumerate(DEFIS, start=1):
    corps_cor += (u'<div class="defi"><div class="h"><span class="n">%d</span> &nbsp;</div>'
                  u'<div class="c"><pre>%s</pre>'
                  u'<div class="rep"><b>%s</b> &nbsp;—&nbsp; %s</div></div></div>\n'
                  % (i, code, rep, pq))

F.construire(os.path.join(BASE, "en-reserve-defi-express"), "correction-defi-express",
 GAB_DEFI.format(style=F.STYLE, extra=STYLE_DEFI + " .band{background:#0c5c29}"
                                  " .band .s{color:#d8f0e2}",
   titre=u"LE DÉFI EXPRESS", emoji=u"&#9989;", bandstyle=u"",
   chapo=u"<b>Les cinq réponses — pour vous, pas pour eux.</b> Chacune a été obtenue en exécutant "
         u"le programme. Les quatre premières vérifient une carte mémo ; la cinquième les vérifie "
         u"toutes à la fois.",
   corps=corps_cor,
   pied=u'<div class="fin" style="font-size:10.4pt"><b>Comment s\'en servir :</b> ne renvoyez pas '
        u'cette feuille. Répondez à chacun <b>individuellement</b>, en citant seulement le numéro '
        u'qu\'il a manqué et la carte mémo qui va avec. Celui qui trouve le n° 5 a compris la boucle '
        u'— <b>dites-le-lui.</b></div>'))


# =====================================================================
#  LE CORRIGE DE LA TIRELIRE
# =====================================================================
COR_TIRELIRE = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Correction — La Tirelire</title>
<style>%s
 body{font-size:9.3pt;line-height:1.34}
 .band{background:#0c5c29}
 .band .k{font-size:8.6pt;letter-spacing:1.2pt;color:#a8e6bd;font-weight:bold}
 .band h1{font-size:19pt;margin:.8mm 0 1mm}
 .band .s{color:#d8f0e2;font-size:9.6pt}
 pre{margin:0 0 2.4mm;background:#12122a;color:#e8e8f2;border-radius:2.4mm;padding:2.6mm 3.4mm;
     font-family:"Courier New",monospace;font-size:8pt;line-height:1.3;white-space:pre}
 pre .c{color:#7f7f9c} pre .s{color:#ffb74d} pre .k{color:#4fc3f7;font-weight:bold}
 .note{background:#fffaf0;border:.6mm solid #d79a00;border-radius:2.4mm;padding:2mm 2.8mm;
       margin-bottom:2.2mm;line-height:1.35}
 .note h3{margin:0 0 1mm;font-size:10pt;color:#a65d00}
 .note b{color:#a65d00}
 .vert{background:#f2faf5;border:.6mm solid #2fb765;border-radius:2.4mm;padding:2mm 2.8mm;
       margin-bottom:2.2mm}
 .vert h3{margin:0 0 1mm;font-size:10pt;color:#0c5c29}
 .duo{display:flex;gap:2.6mm} .duo > div{flex:1;min-width:0}
</style></head><body>

<div class="band">
  <div class="k">CORRECTION · POUR L'ENSEIGNANT ET LES PARENTS — NE PAS DONNER AUX ÉLÈVES</div>
  <h1>&#9989; LA TIRELIRE</h1>
  <div class="s">Une solution parmi d'autres : l'élève a reçu un comportement à obtenir, pas des
    instructions. <b>On note l'algorithme et le résultat.</b></div>
</div>

<pre><span class="c"># LES BOITES DU DEPART : DEHORS, avant la boucle. C'est tout l'exercice.</span>
total = 0
jours = 7

<span class="k">while</span> jours != 0:
    montant = <span class="k">int</span>(<span class="k">input</span>(<span class="s">"Combien tu mets aujourd'hui ? "</span>))

    <span class="k">if</span> montant &lt; 0:
        <span class="k">print</span>(<span class="s">"   On ne retire rien d'une tirelire."</span>)
    <span class="k">elif</span> montant == 0:
        <span class="k">print</span>(<span class="s">"   Rien aujourd'hui."</span>)
    <span class="k">else</span>:
        total = total + montant
        <span class="k">print</span>(<span class="s">"   Total : "</span> + <span class="k">str</span>(total) + <span class="s">" F"</span>)

    jours = jours - 1          <span class="c"># un jour passe, quoi qu'on ait fait</span>
    <span class="k">print</span>(<span class="s">"   Il reste "</span> + <span class="k">str</span>(jours) + <span class="s">" jour(s)."</span>)

<span class="c"># LE VERDICT : DEHORS, une seule fois</span>
<span class="k">print</span>(<span class="s">"Dans la tirelire : "</span> + <span class="k">str</span>(total) + <span class="s">" F"</span>)
<span class="k">if</span>   total &gt;= 10000: <span class="k">print</span>(<span class="s">"OBJECTIF ATTEINT ! Bravo."</span>)
<span class="k">elif</span> total &gt;= 5000:  <span class="k">print</span>(<span class="s">"Tu y es presque."</span>)
<span class="k">elif</span> total &gt; 0:     <span class="k">print</span>(<span class="s">"C'est un debut."</span>)
<span class="k">else</span>:               <span class="k">print</span>(<span class="s">"Ta tirelire est vide."</span>)</pre>

<div class="duo">
<div>
<div class="note"><h3>&#9888; L'erreur n° 1 — et elle est magnifique</h3>
<b>total = 0 écrit DANS la boucle.</b> La tirelire se vide chaque jour, et le total final est celui
du dernier versement. <b>Aucune erreur rouge.</b><br>
Ne corrigez pas : faites mettre <b>1000 sept fois</b>, et faites lire <b>1000</b> à voix haute.
C'est la leçon des « boîtes du départ », en une seconde.</div>

<div class="note"><h3>&#9888; L'erreur n° 2</h3>
<b>Le verdict écrit dans la boucle</b> : il s'affiche sept fois au lieu d'une. C'est le décalage
qui dit qui est dans qui.</div>
</div>
<div>
<div class="note"><h3>&#9888; L'erreur n° 3 — la bonne nouvelle</h3>
<b>jours = jours - 1 oublié</b> : le programme redemande sans fin. <b>Ctrl + C</b>, et on ajoute la
ligne.<br><b>Dites-leur que c'est une réussite</b> : ils viennent de fabriquer leur première boucle
infinie, et de savoir la tuer. C'est exactement ce que demande la carte mémo n° 4.</div>

<div class="vert"><h3>Ce qu'on regarde</h3>
<b>L'algorithme en variables existe-t-il ?</b> Livrable n°1. &nbsp;·&nbsp; <b>total</b> et
<b>jours</b> sont-ils créés avant la boucle ? &nbsp;·&nbsp; Le <b>int()</b> est-il là ?
&nbsp;·&nbsp; La cascade finale va-t-elle du plus grand au plus petit ? &nbsp;·&nbsp; Le
<b>else</b> final est-il là — sans lui, 0 F n'affiche rien.</div>
</div>
</div>

<div class="note" style="border-color:#6b2d8f;background:#faf7fd">
<h3 style="color:#6b2d8f">&#11088; La question bonus — les trois réponses</h3>
<b>1.</b> <span class="mono">while montant != 0:</span> — la condition se pose sur le montant qu'on
vient de taper, et non plus sur un compteur. Il faut alors que <span class="mono">montant</span>
existe <b>avant</b> la boucle (par exemple <span class="mono">montant = 1</span>), et que la question
soit posée <b>au début</b> du bloc.<br>
<b>2.</b> <b>Oui, ça pose un problème</b>, et c'est la vraie question : <b>0 voudrait dire deux choses
à la fois</b> — « je ne mets rien aujourd'hui » et « j'ai fini ». On ne peut plus distinguer les deux.
Toute autre valeur impossible fait un meilleur signal : <b>-1</b>, par exemple, puisqu'on ne retire
jamais rien. <b>Un élève qui voit ça tout seul a compris ce qu'est un cas particulier.</b><br>
<b>3.</b> Une boîte de plus, <span class="mono">versements</span>, créée <b>dehors avec les autres</b>,
et <span class="mono">versements = versements + 1</span> <b>dans le chemin où l'on ajoute vraiment</b>
— pas ailleurs. La moyenne s'écrit ensuite <span class="mono">int(total / versements)</span>…
<b>et il faut se méfier du cas où versements vaut 0</b> : diviser par zéro est une erreur rouge.
Celui qui y pense mérite qu'on le dise devant tout le monde.</div>

</body></html>
""" % F.STYLE

F.construire(os.path.join(BASE, "semaine-1-la-tirelire"), "correction-la-tirelire", COR_TIRELIRE)


# =====================================================================
#  SEMAINE 4  -  LE PROJET DES VACANCES
# =====================================================================
PROJET = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Le quiz de ta famille</title>
<style>%s
 body{font-size:10.4pt}
 .band{background:#6b2d8f}
</style></head><body>

<div class="band">
  <h1>&#127942; LE QUIZ DE TA FAMILLE</h1>
  <div class="s">Le projet des vacances. Pas un exercice : <b>un programme à toi</b>, que tu vas
    faire jouer à quelqu'un de ta maison. Il n'y a <b>aucune bonne réponse</b> — il y a le tien.</div>
</div>

<div class="ctx">Tu écris un programme qui <b>pose cinq questions</b> à un membre de ta famille,
compte ses bonnes réponses, et lui annonce son score à la fin avec un petit commentaire.<br>
<b>Les questions sont les tiennes :</b> sur la famille, le quartier, l'école, le football, la Bible,
ce que tu veux. Au moins une doit porter sur ce que tu as appris au camp.</div>

<div class="row">
  <div class="bareme"><div class="t">&#128221; LES CINQ RÈGLES</div>
    <table>
      <tr><td class="n">1</td><td>il demande d'abord <b>le prénom du joueur</b>, et s'en sert dans les messages</td></tr>
      <tr><td class="n">2</td><td><b>cinq questions</b>, posées l'une après l'autre</td></tr>
      <tr><td class="n">3</td><td>après chaque réponse, il dit <b>si c'est juste</b>, et donne la bonne réponse sinon</td></tr>
      <tr><td class="n">4</td><td>il <b>compte les points</b> — un par bonne réponse</td></tr>
      <tr><td class="n">5</td><td>à la fin : le score sur 5, et <b>un commentaire différent</b> selon le score</td></tr>
    </table></div>
  <div class="ecran"><div class="t">&#9989; UN EXEMPLE D'ÉCRAN</div>
<pre>============================================
         LE QUIZ DE LA FAMILLE
============================================

Comment t'appelles-tu ? <b>Ama</b>

Bonjour Ama ! Cinq questions t'attendent.

Question 1 : combien font 7 x 8 ?
   Ta reponse : <b>56</b>
   Juste !

Question 2 : quelle est la capitale du Togo ?
   Ta reponse : <b>Accra</b>
   Non : c'etait Lome.

         ... trois autres questions ...

============================================
Ama, ton score : 3 / 5
Pas mal du tout.
============================================</pre></div>
</div>

<div class="fin">
<b>Tout ce qu'il te faut, tu l'as déjà</b> : les variables, <span class="mono">input</span>,
le compteur, et la cascade <span class="mono">if</span> / <span class="mono">elif</span> /
<span class="mono">else</span>. <b>Rien de nouveau à apprendre</b> — seulement à assembler.
<br><br>
<b>Attention à une chose :</b> <span class="mono">input</span> rend du <b>texte</b>. Si la bonne
réponse est 56, tu compares avec <span class="mono">"56"</span>, entre guillemets — ou bien tu
transformes d'abord en nombre. <b>Les deux marchent, à condition de choisir.</b>
<br><br>
L'algorithme d'abord, comme toujours : <b>de quoi mon programme doit-il se souvenir ?</b>
Puis le code, dans un fichier <span class="mono">quiz_tonprenom.py</span>.
</div>

<div class="saut"></div>

<h2 class="o">&#11088; SI TU VEUX ALLER PLUS LOIN</h2>

<div class="q"><div class="h"><span class="n">&#11088;</span> Faire jouer deux personnes de suite</div>
<div class="c">
<p>Pour l'instant, il faut relancer le programme pour chaque joueur.
<span class="demande">Fais en sorte qu'on puisse enchaîner les parties sans relancer.</span></p>
<p><b>Une question à se poser avant de taper :</b> les points, faut-il les remettre à zéro
<b>dedans</b> ou <b>dehors</b> ? <b>Attention — ce n'est pas la même réponse que pour la
tirelire.</b> Cherche pourquoi : c'est toute la différence entre comprendre et recopier.</p></div></div>

<div class="q"><div class="h"><span class="n">&#11088;&#11088;</span> Garder le meilleur score</div>
<div class="c">
<p><span class="demande">À la fin de chaque partie, retiens le <b>record</b></span> — le meilleur
score obtenu depuis le début de la soirée — et affiche-le, avec le prénom de celui qui le détient.</p></div></div>

<div class="fin">
<b>Ce qu'on te demande vraiment, ce n'est pas un programme parfait.</b> C'est que quelqu'un de ta
maison y joue pour de vrai, et que tu saches lui expliquer <b>une ligne au hasard</b> si on te la
montre. <b>Dis-nous qui a joué et quel score il a eu.</b>
</div>

__RENDU__

</body></html>
""" % F.STYLE

F.construire(os.path.join(BASE, "semaine-4-le-quiz-de-la-famille"),
             "projet-le-quiz-de-la-famille", PROJET.replace("__RENDU__", RENDU))


# =====================================================================
#  SEMAINE 2  -  L'APPEL
# =====================================================================
APPEL = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>L'Appel</title>
<style>%s
 body{font-size:10.2pt}
 .row > div{min-width:0}
 .bareme table{table-layout:fixed} .bareme td.n{width:34%%}
</style></head><body>

<div class="band">
  <h1>&#128203; L'APPEL</h1>
  <div class="s">Chercher un nom dans une liste, et dire <b>à quelle place</b> il se trouve.
    <b>Personne ne te dit quoi taper</b> : on te dit ce que le programme doit faire.</div>
</div>

%s

<div class="ctx">La classe compte cinq élèves, et le programme les connaît déjà :<br>
<span class="mono">classe = ["Ama", "Kofi", "Sara", "Yao", "Awa"]</span><br>
Tu demandes un prénom, et le programme répond s'il est dans la classe — <b>et à quelle place</b>.
La première place est la <b>place 1</b>, pas la place 0.</div>

<div class="row">
  <div class="bareme"><div class="t">&#128221; CE QUE LE PROGRAMME DOIT FAIRE</div>
    <table>
      <tr><td class="n">le prénom est dans la liste</td><td><b>Ama</b> est dans la classe, a la place <b>1</b>.</td></tr>
      <tr><td class="n">il n'y est pas</td><td><b>Zoe</b> n'est pas dans la classe.</td></tr>
      <tr><td class="n">la place</td><td>c'est le <b>rang de l'élève</b>, de 1 à 5 — pas le numéro de la liste</td></tr>
    </table></div>
  <div class="ecran"><div class="t">&#9989; CE QUE ÇA DONNE À L'ÉCRAN</div>
<pre>========================================
              L'APPEL
========================================

La classe compte 5 eleves.

Quel nom cherches-tu ? <b>Sara</b>

Sara est dans la classe, a la place 3.
========================================</pre></div>
</div>

<div class="essais"><div class="t">&#127919; LES CINQ ESSAIS QUI DOIVENT TOMBER JUSTE</div>
<table>
  <tr><th style="width:16%%">Je cherche</th><th>Ce que le programme doit répondre</th></tr>
  <tr><td class="n">Ama</td><td>est dans la classe, a la place <b>1</b> &nbsp;·&nbsp; <i>la première</i></td></tr>
  <tr><td class="n">Awa</td><td>est dans la classe, a la place <b>5</b> &nbsp;·&nbsp; <i>la dernière</i></td></tr>
  <tr><td class="n">Sara</td><td>est dans la classe, a la place <b>3</b></td></tr>
  <tr><td class="n">Zoe</td><td>n'est pas dans la classe</td></tr>
  <tr><td class="n">ama</td><td>n'est pas dans la classe &nbsp;·&nbsp; <b>la minuscule compte</b></td></tr>
</table></div>

<div class="fin" style="font-size:9.8pt">
<b>Deux de ces cinq essais piègent presque tout le monde</b> — à toi de voir lesquels.
<br><br>
<b>Une question à te poser avant de taper :</b> comment ton programme fera-t-il pour se souvenir,
à la fin, qu'il a trouvé quelque chose — ou qu'il n'a rien trouvé du tout ?
<b>Il lui faut une boîte pour ça.</b> À toi de décider ce qu'elle contient au départ.
</div>

<div class="saut"></div>

<h2 class="o">&#11088; SI TU AS FINI</h2>

<div class="q"><div class="h"><span class="n">&#11088;</span> Toute la liste d'un coup</div>
<div class="c"><p><span class="demande">Affiche l'appel complet</span>, une ligne par élève :
<span class="mono">1 - Ama</span>, <span class="mono">2 - Kofi</span>, et ainsi de suite jusqu'à
<span class="mono">5 - Awa</span>.</p>
<p><b>Sans recopier cinq fois la même ligne</b>, bien sûr.</p></div></div>

<div class="q"><div class="h"><span class="n">&#11088;&#11088;</span> Compter les absents</div>
<div class="c"><p>On demande cinq prénoms à la suite, et le programme annonce à la fin
<b>combien étaient dans la classe</b> et <b>combien n'y étaient pas</b>.</p>
<p><span class="demande">Où créer les deux compteurs ?</span> Tu connais déjà la réponse —
et tu sais pourquoi.</p></div></div>

%s

</body></html>
""" % (F.STYLE, METHODE, RENDU)

F.construire(os.path.join(BASE, "semaine-2-l-appel"), "exercice-l-appel", APPEL)


# =====================================================================
#  SEMAINE 3  -  LE CODE SECRET
# =====================================================================
SECRET = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Le Code secret</title>
<style>%s
 body{font-size:10.2pt}
 .row > div{min-width:0}
 .bareme table{table-layout:fixed} .bareme td.n{width:40%%}
</style></head><body>

<div class="band">
  <h1>&#128274; LE CODE SECRET</h1>
  <div class="s">Un coffre, un code, et <b>trois essais</b>. Celui-là est le plus technique du mois :
    la boucle devra s'arrêter pour <b>deux raisons différentes</b>.</div>
</div>

%s

<div class="ctx">Le coffre s'ouvre avec le code <span class="mono">GEEK2026</span>. On a droit à
<b>trois essais</b>.<br>
Le programme demande le code, et recommence tant qu'il reste des essais — <b>mais il s'arrête
immédiatement si le coffre s'ouvre</b>. À la fin, il annonce si le coffre est ouvert ou bloqué.</div>

<div class="row">
  <div class="bareme"><div class="t">&#128273; CE QUE LE PROGRAMME DOIT FAIRE</div>
    <table>
      <tr><td class="n">le code est juste</td><td>OUVERT ! Bravo. <b>et on s'arrête là</b></td></tr>
      <tr><td class="n">le code est faux</td><td>Non. Il te reste <b>N</b> essai(s).</td></tr>
      <tr><td class="n">au dernier essai raté</td><td>Non. Plus aucun essai.</td></tr>
      <tr><td class="n">à la fin</td><td>Le coffre est <b>ouvert</b>, ou il est <b>bloque</b></td></tr>
    </table></div>
  <div class="ecran"><div class="t">&#9989; CE QUE ÇA DONNE À L'ÉCRAN</div>
<pre>========================================
           LE COFFRE
========================================

Tu as 3 essais pour ouvrir le coffre.

Ton code : <b>GEEK2025</b>
   Non. Il te reste 2 essai(s).

Ton code : <b>GEEK2026</b>
   OUVERT ! Bravo.

========================================
Le coffre est ouvert.
========================================</pre></div>
</div>

<div class="essais"><div class="t">&#127919; LES CINQ ESSAIS QUI DOIVENT TOMBER JUSTE</div>
<table>
  <tr><th style="width:42%%">Ce que je tape</th><th>Ce qui doit se passer</th></tr>
  <tr><td class="n" style="text-align:left">le bon code, du premier coup</td><td>OUVERT &nbsp;·&nbsp; <b>et il ne redemande rien</b></td></tr>
  <tr><td class="n" style="text-align:left">faux, faux, puis le bon</td><td>OUVERT au troisième essai</td></tr>
  <tr><td class="n" style="text-align:left">faux, faux, faux</td><td>Plus aucun essai, puis <b>BLOQUE</b></td></tr>
  <tr><td class="n" style="text-align:left"><span class="mono">geek2026</span> en minuscules</td><td>refusé &nbsp;·&nbsp; <b>la majuscule compte</b></td></tr>
  <tr><td class="n" style="text-align:left">faux, puis le bon</td><td>OUVERT &nbsp;·&nbsp; <b>et il ne pose pas la troisième question</b></td></tr>
</table></div>

<div class="fin" style="font-size:9.8pt">
<b>Toute la difficulté est dans une seule ligne :</b> celle du <span class="mono">while</span>.
Ta boucle doit s'arrêter pour <b>deux raisons</b> — ou bien les essais sont épuisés, ou bien le
coffre est ouvert. <b>Comment écrit-on une condition qui surveille deux choses à la fois ?</b>
Tu le sais déjà.
<br><br>
<b>Et une deuxième question, plus discrète :</b> un essai <b>réussi</b> doit-il coûter un essai ?
Regarde bien où tu écris la ligne qui décompte.
</div>

<div class="saut"></div>

<h2 class="o">&#11088; SI TU AS FINI</h2>

<div class="q"><div class="h"><span class="n">&#11088;</span> L'indice</div>
<div class="c"><p>Au dernier essai, <span class="demande">donne un indice</span> : affiche
<b>la première lettre</b> du code. <span class="mono">secret[0]</span> te la donne — une chaîne de
caractères se numérote <b>exactement comme une liste</b>, à partir de zéro.</p></div></div>

<div class="q"><div class="h"><span class="n">&#11088;&#11088;</span> Le compteur de tentatives</div>
<div class="c"><p>À la fin, <span class="demande">annonce en combien d'essais le coffre a été
ouvert</span> — « ouvert au 2e essai ». <b>Attention :</b> tu comptes les essais faits, pas les
essais restants. Ce n'est pas la même boîte.</p></div></div>

<div class="q" style="border-color:#d79a00"><div class="h" style="background:#d79a00">
<span class="n" style="background:#fff">&#11088;</span> Et la question qui prépare la suite</div>
<div class="c"><p>Ta boucle s'arrête pour <b>deux raisons</b>. <b>Ton jeu de morpion aura
exactement le même problème</b> : il devra s'arrêter quand le plateau est plein <b>ou</b> quand
quelqu'un a gagné.</p>
<p><span class="demande">Écris, en français, la condition de cette boucle-là.</span>
Pas le code : la phrase.</p></div></div>

%s

</body></html>
""" % (F.STYLE, METHODE, RENDU)

F.construire(os.path.join(BASE, "semaine-3-le-code-secret"), "exercice-le-code-secret", SECRET)
