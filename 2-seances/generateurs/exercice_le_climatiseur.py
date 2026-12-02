# -*- coding: utf-8 -*-
"""La feuille « Le Climatiseur » — dans la lignée de l'ascenseur.

   On ne donne AUCUNE consigne de code : on donne le comportement, l'écran
   attendu et les essais à réussir. Ce qui est enseigné ici, c'est la
   MÉTHODE du tableau : réfléchir en termes de variables avant de taper.

   La feuille n'est pas imprimée : elle part en image. Donc pas de cadre à
   remplir, pas de date, pas de numéro de séance, pas de durée.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import feuille_simple as F

DOSSIER = os.path.join(F.RACINE, "S12-l-ascenseur", "a-envoyer")

PAGE = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Le Climatiseur</title>
<style>%s
 body{font-size:9.9pt}
 .row > div{min-width:0}
 .bareme table{table-layout:fixed} .bareme td.n{width:44%%}
 .methode ol{padding:1.9mm 3.4mm 1.9mm 8.4mm} .methode li{margin-bottom:1.1mm}
 .essais table{font-size:9.3pt} .essais td,.essais th{padding:.95mm 3.4mm}
 .bareme table{font-size:9.2pt} .bareme td{padding:.95mm 3mm}
 .ctx{padding:2.1mm 3.4mm;margin-bottom:2.5mm}
</style></head><body>

<div class="band">
  <h1>&#127777;&#65039; LE CLIMATISEUR</h1>
  <div class="s">Comme l'ascenseur : <b>personne ne te dit quoi taper</b>. On te dit seulement ce
    que le programme doit faire, et c'est à toi de trouver comment.
    <b>L'algorithme d'abord</b> — avec la méthode qu'on a mise au tableau.</div>
</div>

<div class="methode"><div class="t">&#9997; LA MÉTHODE — les quatre questions, avant la première ligne de code</div>
<ol>
  <li><b>De quoi mon programme doit-il se souvenir ?</b> Une boîte par chose, nommée tout de suite.</li>
  <li><b>Lesquelles existent déjà au départ, et laquelle vient de la question ?</b> Celles du départ
      s'écrivent <b>avant</b> le premier <span class="mono">input</span>.</li>
  <li><b>Combien de chemins ?</b> Un par cas, en français :
      <span class="mono">SI… SINON SI… SINON</span>, du plus précis au plus large.</li>
  <li><b>Dans chaque chemin, quelle boîte change ?</b> Et surtout :
      <b>dans quels chemins est-ce qu'elle ne change pas ?</b></li>
</ol></div>

<div class="ctx">Le climatiseur de la salle est réglé sur une température. Tu demandes celle que
tu veux, et le programme annonce <b>ce qu'il fait</b>, puis la nouvelle température.
<b>Au départ :</b> la salle est à <b>25 degrés</b>, et la télécommande a encore <b>3 réglages</b>
avant de s'éteindre.</div>

<div class="row">
  <div class="bareme"><div class="t">&#10052;&#65039; CE QUE LE PROGRAMME DOIT FAIRE</div>
    <table>
      <tr><td class="n">en dehors de 16 à 30</td><td>Ce reglage n'existe pas.<br>La clim va de 16 a 30 degres.</td></tr>
      <tr><td class="n">déjà cette température</td><td>On y est deja.</td></tr>
      <tr><td class="n">plus froid</td><td>On refroidit de <b>N</b> degres.</td></tr>
      <tr><td class="n">plus chaud</td><td>On rechauffe de <b>N</b> degres.</td></tr>
      <tr><td class="n">un réglage <b>réussi</b></td><td>coûte un essai sur les trois</td></tr>
      <tr><td class="n">un réglage <b>refusé</b></td><td><b>ne coûte rien</b> — pas plus qu'une température déjà atteinte</td></tr>
    </table></div>
  <div class="ecran"><div class="t">&#9989; CE QUE ÇA DONNE À L'ÉCRAN</div>
<pre>========================================
     LE CLIMATISEUR DE LA SALLE
========================================

Temperature actuelle : 25 degres
Il te reste 3 reglages.

Quelle temperature veux-tu ? <b>18</b>

On refroidit de 7 degres.

Temperature : 18 degres
Il te reste 2 reglages.
========================================</pre></div>
</div>

<div class="essais"><div class="t">&#127919; LES SIX ESSAIS QUI DOIVENT TOMBER JUSTE</div>
<table>
  <tr><th style="width:14%%">Je tape</th><th>Ce que le programme répond</th><th style="width:21%%">Il reste</th></tr>
  <tr><td class="n">18</td><td>On refroidit de 7 degres. &nbsp;&rarr;&nbsp; 18 degres</td><td>2 reglages</td></tr>
  <tr><td class="n">28</td><td>On rechauffe de 3 degres. &nbsp;&rarr;&nbsp; 28 degres</td><td>2 reglages</td></tr>
  <tr><td class="n">25</td><td>On y est deja. &nbsp;&rarr;&nbsp; 25 degres</td><td><b>3 reglages</b></td></tr>
  <tr><td class="n">50</td><td>Ce reglage n'existe pas. &nbsp;&rarr;&nbsp; 25 degres</td><td><b>3 reglages</b></td></tr>
  <tr><td class="n">15</td><td>Ce reglage n'existe pas. &nbsp;&rarr;&nbsp; 25 degres</td><td>3 reglages</td></tr>
  <tr><td class="n">16</td><td>On refroidit de 9 degres. &nbsp;&rarr;&nbsp; 16 degres</td><td>2 reglages</td></tr>
</table></div>

<div class="saut"></div>

<div class="fin" style="font-size:9.2pt;padding:2mm 3mm">
<b>Deux de ces six essais piègent presque tout le monde</b> — à toi de voir lesquels, et pourquoi.
L'algorithme s'écrit <b>dans ton cahier</b> ou <b>dans Thonny en commentaires</b>, le code dessous.
Quand les six essais tombent juste, <b>envoie une photo de ton écran</b>.
</div>

<h2 class="o">&#11088; LA QUESTION BONUS — et si on utilisait <span style="font-family:'Courier New',monospace">while</span> ?</h2>

<div class="ctx" style="border-color:#d79a00">Ton programme ne fait <b>qu'un seul</b> réglage, et
pourtant la télécommande en a trois. Avec la boucle vue en classe, on pourrait les enchaîner tous
les trois sans recopier une seule ligne.<br>
<b>Tu n'as pas à écrire le programme entier.</b> Réponds aux quatre questions ci-dessous, dans ton
cahier ou en commentaires.</div>

<div class="q"><div class="h"><span class="n">1</span> La condition</div>
<div class="c"><p><span class="demande">Écris la ligne du <span class="mono">while</span>.</span>
Quelle boîte faut-il regarder, et jusqu'à quelle valeur ?</p></div></div>

<div class="q"><div class="h"><span class="n">2</span> Dedans ou dehors ?</div>
<div class="c">
<p><span class="demande">Fais deux listes.</span> Ce qui doit se retrouver <b>DANS</b> la boucle
(donc décalé de 4 espaces), et ce qui reste <b>DEHORS</b>, collé à gauche.</p>
<p>Pense bien aux <b>deux boîtes du départ</b> : que se passerait-il si elles étaient
<b>dans</b> la boucle ?</p></div></div>

<div class="q"><div class="h"><span class="n">3</span> Ce qui fait avancer</div>
<div class="c"><p><span class="demande">Quelle ligne fait avancer la boucle vers sa fin ?</span>
Sans elle, le programme ne s'arrête <b>jamais</b> — et il faut <b>Ctrl + C</b> pour le tuer.</p></div></div>

<div class="q" style="border-color:#d79a00"><div class="h" style="background:#d79a00">
<span class="n" style="background:#fff">&#11088;</span> Et la plus difficile des quatre</div>
<div class="c">
<p>Rappelle-toi la règle : <b>un réglage refusé ne coûte rien.</b></p>
<p><span class="demande">Alors que se passe-t-il si quelqu'un tape 50, puis 50, puis encore
50 ?</span> Le programme s'arrête-t-il un jour ? Et si non — <b>est-ce que c'est un bug, ou
est-ce que c'est exactement ce qu'on veut ?</b></p>
<p>Il n'y a pas une seule bonne réponse à cette dernière question. <b>Ce qu'on attend, c'est que
tu saches dire pourquoi.</b></p></div></div>

</body></html>
""" % F.STYLE

F.construire(DOSSIER, "exercice-le-climatiseur", PAGE)


# =====================================================================
#  LE CORRIGE  -  une page, pour l'enseignant et les parents
# =====================================================================
CORRIGE = u"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Correction — Le Climatiseur</title>
<style>%s
 body{font-size:9.2pt;line-height:1.33}
 .band{background:#0c5c29}
 .band .k{font-size:8.6pt;letter-spacing:1.2pt;color:#a8e6bd;font-weight:bold}
 .band h1{font-size:19pt;margin:.8mm 0 1mm}
 .band .s{color:#d8f0e2;font-size:9.6pt}
 pre{margin:0 0 2.2mm;background:#12122a;color:#e8e8f2;border-radius:2.4mm;padding:2.4mm 3.2mm;
     font-family:"Courier New",monospace;font-size:7.6pt;line-height:1.27;white-space:pre}
 pre .c{color:#7f7f9c} pre .s{color:#ffb74d} pre .k{color:#4fc3f7;font-weight:bold}
 .note{background:#fffaf0;border:.6mm solid #d79a00;border-radius:2.4mm;padding:2mm 2.8mm;
       margin-bottom:2.2mm;line-height:1.35}
 .note h3{margin:0 0 1mm;font-size:10pt;color:#a65d00}
 .note b{color:#a65d00}
 .vert{background:#f2faf5;border:.6mm solid #2fb765;border-radius:2.4mm;padding:2mm 2.8mm;
       margin-bottom:2.2mm}
 .vert h3{margin:0 0 1mm;font-size:10pt;color:#0c5c29}
 .duo{display:flex;gap:2.6mm}
 .duo > div{flex:1;min-width:0}
</style></head><body>

<div class="band">
  <div class="k">CORRECTION · POUR L'ENSEIGNANT ET LES PARENTS — NE PAS DONNER AUX ÉLÈVES</div>
  <h1>&#9989; LE CLIMATISEUR</h1>
  <div class="s">Ceci est <b>une</b> solution, pas <b>la</b> solution : l'élève a reçu un
    comportement à obtenir, pas des instructions. Tout programme qui répond juste aux six essais
    est juste. <b>On note l'algorithme et le résultat.</b></div>
</div>

<pre><span class="c"># les boites du depart, AVANT toute question</span>
temperature = 25
reglage = 3

<span class="k">print</span>(<span class="s">"Temperature actuelle : "</span> + <span class="k">str</span>(temperature) + <span class="s">" degres"</span>)
<span class="k">print</span>(<span class="s">"Il te reste "</span> + <span class="k">str</span>(reglage) + <span class="s">" reglages."</span>)

<span class="c"># la boite qui vient de la question</span>
voulue = <span class="k">int</span>(<span class="k">input</span>(<span class="s">"Quelle temperature veux-tu ? "</span>))

<span class="c"># l'IMPOSSIBLE d'abord, puis le cas sans effet,</span>
<span class="c"># puis les deux sens</span>
<span class="k">if</span> voulue &lt; 16 <span class="k">or</span> voulue &gt; 30:
    <span class="k">print</span>(<span class="s">"Ce reglage n'existe pas. La clim va de 16 a 30 degres."</span>)
<span class="k">elif</span> voulue == temperature:
    <span class="k">print</span>(<span class="s">"On y est deja."</span>)
<span class="k">elif</span> voulue &lt; temperature:
    <span class="k">print</span>(<span class="s">"On refroidit de "</span> + <span class="k">str</span>(temperature - voulue) + <span class="s">" degres."</span>)
    temperature = voulue
    reglage = reglage - 1
<span class="k">else</span>:
    <span class="k">print</span>(<span class="s">"On rechauffe de "</span> + <span class="k">str</span>(voulue - temperature) + <span class="s">" degres."</span>)
    temperature = voulue
    reglage = reglage - 1

<span class="k">print</span>(<span class="s">"Temperature : "</span> + <span class="k">str</span>(temperature) + <span class="s">" degres"</span>)
<span class="k">print</span>(<span class="s">"Il te reste "</span> + <span class="k">str</span>(reglage) + <span class="s">" reglages."</span>)</pre>

<div class="duo">
<div>
<div class="note"><h3>&#9888; Le piège principal</h3>
La ligne <b>reglage = reglage - 1</b> écrite <b>une seule fois</b>, collée à gauche après la
cascade. Elle s'exécute alors <b>dans tous les cas</b>, et un réglage refusé coûte un essai.
<b>C'est exactement le compteur de tours de leur jeu</b> : un coup refusé ne doit pas faire
avancer le compteur.<br>
Ne corrigez pas la ligne : faites taper <b>50</b>, puis lire « il te reste… ».</div>

</div>
<div>
<div class="note"><h3>&#9888; Le second</h3>
<b>« 16 n'existe pas »</b> ou <b>« 30 n'existe pas »</b>, quand l'élève écrit
<b>&lt; 17</b> ou <b>&gt; 29</b>. Les bornes sont <b>comprises</b>. Faites taper 16, puis 30.</div>

<div class="vert"><h3>Ce qu'on regarde en corrigeant</h3>
<b>L'algorithme en variables existe-t-il ?</b> C'est le livrable n°1 : les deux boîtes créées
<b>avant</b> la question, la troisième qui <b>vient</b> de la question, et un chemin par cas.
&nbsp;·&nbsp; Le <b>int()</b> est-il là ? &nbsp;·&nbsp; Les lignes qui changent la température
sont-elles <b>dans</b> les chemins ? &nbsp;·&nbsp; Les deux soustractions sont-elles dans le
<b>bon sens</b> — une distance n'est jamais négative ?</div>

<div class="vert" style="background:#f3f3f8;border-color:#6b2d8f">
<h3 style="color:#6b2d8f">À dire à voix haute, à la fin</h3>
Les <b>deux lignes</b> <span class="mono">temperature = voulue</span> et
<span class="mono">reglage = reglage - 1</span> sont écrites <b>deux fois</b>. C'est agaçant, et
c'est normal pour l'instant : <b>gardez cet agacement</b>, il sert la suite.</div>
</div>
</div>

<div class="note" style="border-color:#6b2d8f;background:#faf7fd">
<h3 style="color:#6b2d8f">&#11088; La question bonus — les quatre réponses</h3>
<b>1. La condition :</b> <span class="mono">while reglage != 0:</span> — on regarde la boîte
<b>reglage</b>, et on s'arrête quand elle vaut 0. <span class="mono">while reglage &gt; 0:</span>
convient tout aussi bien.<br>
<b>2. Dedans / dehors :</b> <b>DEHORS</b> — les deux boîtes du départ (sinon la température
reviendrait à 25 et le compteur à 3 <b>à chaque tour</b> : la boucle ne finirait jamais) et le
message final. <b>DEDANS</b> — la question, la cascade entière, et l'affichage de l'état.<br>
<b>3. Ce qui fait avancer :</b> <span class="mono">reglage = reglage - 1</span>. Elle existe déjà,
<b>et elle est au bon endroit</b> : dans les deux chemins qui changent vraiment la température.<br>
<b>4. La plus difficile :</b> si l'élève tape 50 indéfiniment, <b>la boucle ne s'arrête jamais</b> —
et <b>ce n'est pas un bug</b> : une télécommande ne doit pas s'épuiser parce qu'on a appuyé sur un
bouton qui n'existe pas. <b>Acceptez les deux réponses</b>, à condition que l'élève sache dire
pourquoi. Celui qui répond « il faudrait quand même une sortie de secours » a raison aussi : c'est
exactement ce qu'on verra plus tard.</div>

</body></html>
""" % F.STYLE

F.construire(DOSSIER, "correction-le-climatiseur", CORRIGE)
