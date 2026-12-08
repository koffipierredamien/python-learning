/**
 * =====================================================================
 *  AcProKids Coding Camp — QUESTIONNAIRE DE DECEMBRE n°3
 *  tout le parcours, de l'affichage jusqu'a l'algorithme
 *
 *  POUR TOUT LE MONDE, ET CHAQUE MERCREDI. Un telephone suffit.
 *
 *  IL BALAIE TOUT LE PARCOURS, et non la notion de la semaine :
 *  texte et nombres, if/else, listes, and/or, cascade, boucle, et
 *  une partie entiere sur L'ALGORITHME — reflechir avant de taper.
 *
 *  LE FORMULAIRE SE SUFFIT A LUI-MEME : aucune question ne renvoie a
 *  une seance, a un atelier ni a un document. On peut le renvoyer tel
 *  quel plus tard, ou le donner a un enfant qui etait absent.
 *
 *  20 questions a choix multiples = 20 points.
 *  TOUT EST CORRIGE AUTOMATIQUEMENT : aucun corrige a coller a la main.
 * =====================================================================
 *
 *  MODE D'EMPLOI :
 *   1. script.google.com  →  Nouveau projet
 *   2. Effacez le code present, collez TOUT ce fichier
 *   3. Bouton ▶ Executer  →  autorisez a la premiere utilisation
 *   4. Le journal affiche le lien a envoyer
 *
 *  ⚠⚠ ETAPE 5, SANS LAQUELLE L'ELEVE NE VERRA AUCUNE CORRECTION :
 *     formulaire → ⚙ Parametres → Questionnaires :
 *        « Publier les notes »  →  IMMEDIATEMENT APRES CHAQUE ENVOI
 *        « Le participant peut voir » → cochez les TROIS cases
 *     Apps Script n'expose pas ces reglages : quatre clics, une fois.
 *
 *  RECETTE : repondez vous-meme. Le bouton « Afficher le score » doit
 *  apparaitre, avec la note et les corriges.
 * =====================================================================
 */

function creerLeQuiz() {

  var form = FormApp.create('Questionnaire de decembre n°3 — tout ce que tu sais');

  form.setDescription(
      'AcProKids Coding Camp — Jeremiah Geeks\n\n' +
      'Vingt questions, un peu plus techniques que la semaine derniere. Chacune se repond avec ce qui est ecrit dedans. Prends le temps de lire chaque programme en entier avant de repondre.\n\n' +
      'RAPPELS A GARDER SOUS LES YEUX :\n' +
      '    input rend TOUJOURS du texte\n    dans une liste, les numeros commencent a ZERO\n    le decalage dit QUI DEPEND DE QUI\n    une cascade s\'arrete au PREMIER chemin qui passe\n    une boucle s\'arrete parce que quelque chose AVANCE\n    et avant tout : DE QUOI MON PROGRAMME DOIT-IL SE SOUVENIR ?\n\n' +
      '20 questions, 20 points. Tu as ta note et les explications a la fin. ' +
      'Se tromper n\'est pas grave : c\'est comme ca qu\'on apprend.');

  form.setIsQuiz(true);
  form.setShowLinkToRespondAgain(false);
  form.setConfirmationMessage(
      'C\'est envoye ! Clique sur « Afficher le score » pour voir ta note et les explications. ' +
      'Refais-le autant de fois que tu veux : c\'est fait pour.');

  form.addTextItem().setTitle('Ton prenom et ton nom').setRequired(true);
  form.addMultipleChoiceItem()
      .setTitle('Ta classe')
      .setChoiceValues(['Jerusalem Geeks (9 – 12 ans)', 'Jeremiah Geeks (12 – 18 ans)'])
      .setRequired(true);

  var questions = [
    ['print("5" * 3)\n\nQu\'est-ce qui s\'affiche ?',
     ['555', '15', '5 5 5', 'une erreur rouge'], '555',
     '"5" est un TEXTE. Multiplier un texte par 3, c\'est l\'ecrire trois fois de suite. Sans les guillemets, 5 * 3 donnerait 15.'],

    ['print(int(10 / 3))\n\nQu\'est-ce qui s\'affiche ?',
     ['3.3333333333333335', '3', '4', 'une erreur rouge'], '3',
     'La division donne 3,333... et int() coupe tout ce qui vient apres la virgule. Il ne l\'arrondit pas : il le coupe.'],

    ['reponse = input("Combien font 7 x 8 ? ")\n\nif reponse == 56:\n    print("Juste !")\n\nL\'enfant tape 56. Qu\'est-ce qui s\'affiche ?',
     ['Juste !', 'une erreur rouge', 'rien du tout', '56'], 'rien du tout',
     'reponse contient le TEXTE "56", et on le compare au NOMBRE 56. Ce n\'est pas la meme chose, donc c\'est faux — et Python ne proteste meme pas. Il fallait comparer avec "56", ou transformer avec int().'],

    ['reponse = "non"\n\nif reponse == "oui":\n    print("D\'accord")\nelse:\n    print("Tant pis")\n    print("On se revoit")\n\nQu\'est-ce qui s\'affiche ?',
     ['Tant pis seulement', 'D\'accord, puis On se revoit', 'une erreur rouge', 'Tant pis, puis On se revoit'], 'Tant pis, puis On se revoit',
     'Les DEUX lignes sont decalees sous le else : elles lui appartiennent toutes les deux, et partent ensemble.'],

    ['reponse = "non"\n\nif reponse != "oui":\n    print("A")\n\nQu\'est-ce qui s\'affiche ?',
     ['A', 'rien du tout', 'non', 'une erreur rouge'], 'A',
     'Le  !=  veut dire « est DIFFERENT de ». "non" est bien different de "oui" : la condition est vraie.'],

    ['Dans un  if  ecrit a l\'interieur d\'un autre  if , de combien d\'espaces faut-il decaler les deux niveaux ?',
     ['4 espaces, puis 4', '8 espaces, puis 8', '4 espaces, puis 8', '2 espaces, puis 4'], '4 espaces, puis 8',
     'Chaque niveau ajoute 4 espaces. C\'est le decalage, et lui seul, qui dit a Python qui depend de qui.'],

    ['classe = ["Ama", "Kofi", "Sara", "Yao", "Awa"]\nprint(classe[5])\n\nQu\'est-ce qui s\'affiche ?',
     ['Awa', 'rien du tout', 'le chiffre 5', 'une erreur rouge : IndexError'], 'une erreur rouge : IndexError',
     'Cinq elements numerotes de 0 a 4. Le numero 5 n\'existe pas : Python dit IndexError.'],

    ['Une liste de cinq prenoms. Je veux dire a quelle PLACE se trouve un prenom — la premiere place etant la place 1.\n\nJ\'ai trouve le prenom au numero  i  de la liste. J\'affiche :',
     ['i', 'i + 1', 'i - 1', '5 - i'], 'i + 1',
     'Le numero de la liste commence a zero, la place commence a un. C\'est le  case - 1  du plateau, lu dans l\'autre sens.'],

    ['Dans un jeu, une case contient du TEXTE, et le joueur annonce un NOMBRE.\n\nPour comparer les deux, j\'ecris :',
     ['plateau[case - 1] == str(case)', 'plateau[case - 1] == case', 'plateau[case] == str(case)', 'plateau[case - 1] = str(case)'], 'plateau[case - 1] == str(case)',
     'str(case) transforme le nombre en texte, pour comparer du texte avec du texte. Et le  - 1  reste indispensable.'],

    ['case = 0\nprint(case >= 1 and case <= 9)\n\nQu\'est-ce qui s\'affiche ?',
     ['True', '0', 'une erreur rouge', 'False'], 'False',
     '0 n\'est pas plus grand ou egal a 1. Avec and, une seule reponse fausse suffit pour que tout soit faux — et c\'est ce qui permet de refuser la case 0.'],

    ['Trois conditions sont reliees par  and . La premiere est vraie, la deuxieme est fausse, la troisieme est vraie.\n\nQue vaut l\'ensemble ?',
     ['True', 'ca depend de l\'ordre', 'False', 'une erreur rouge'], 'False',
     'Avec and, il faut que TOUT soit vrai. Une seule fausse condamne l\'ensemble, quelle que soit sa place.'],

    ['note = 95\n\nif note >= 60:\n    print("Recu")\nif note >= 90:\n    print("Felicitations")\n\nAttention, ce sont DEUX if separes. Qu\'est-ce qui s\'affiche ?',
     ['Recu seulement', 'Recu, puis Felicitations', 'Felicitations seulement', 'une erreur rouge'], 'Recu, puis Felicitations',
     'Deux if separes, ce sont DEUX questions independantes : Python pose les deux. Avec elif, la deuxieme n\'aurait meme pas ete regardee.'],

    ['if prix >= 1000:\n    print("Cher")\nelif prix >= 5000:\n    print("Tres cher")\nelse:\n    print("Abordable")\n\nQuelle ligne ne s\'affichera JAMAIS, quel que soit le prix ?',
     ['Tres cher', 'Cher', 'Abordable', 'aucune : tout va bien'], 'Tres cher',
     'Un prix de 8000 est deja plus grand que 1000 : il sort « Cher », et la ligne du 5000 n\'est jamais regardee. C\'est du code mort — et aucune erreur rouge ne le signale.'],

    ['Le  else  final d\'une cascade a-t-il une condition ?',
     ['oui, celle du dernier elif', 'oui, l\'inverse du premier if', 'seulement s\'il y a plus de trois chemins', 'non, jamais : il attrape tout le reste'], 'non, jamais : il attrape tout le reste',
     'C\'est exactement a ca qu\'il sert : attraper tous les cas auxquels on n\'a pas pense. Sans lui, un cas oublie n\'affiche rien du tout.'],

    ['n = 5\n\nwhile n != 0:\n    print(n)\n    n = n - 2\n\nQue se passe-t-il ?',
     ['Ca affiche 5, 3, 1', 'Ca affiche 5, 3, 1, puis s\'arrete a 0', 'Ca ne s\'arrete jamais', 'une erreur rouge'], 'Ca ne s\'arrete jamais',
     'n vaut 5, 3, 1, puis -1, -3, -5... Il ne vaut JAMAIS exactement 0 : la condition reste vraie pour toujours. Avec  n > 0  au lieu de  n != 0 , la boucle s\'arreterait.'],

    ['Dans un programme qui compte les jours, ou faut-il ecrire la ligne qui AFFICHE LE RESULTAT FINAL ?',
     ['apres la boucle, collee a gauche', 'dans la boucle, a la fin', 'dans la boucle, au debut', 'avant la boucle'], 'apres la boucle, collee a gauche',
     'Le resultat final n\'arrive qu\'une fois. Ecrit dans la boucle, il s\'afficherait a chaque tour — sept fois pour sept jours.'],

    ['total = 0\njours = 3\n\nwhile jours != 0:\n    total = total + 100\n    jours = jours - 1\n\nprint(total)\n\nQu\'est-ce qui s\'affiche ?',
     ['100', '300', '0', 'sans fin'], '300',
     'total est cree DEHORS : il se souvient d\'un tour a l\'autre. Trois tours a 100 font 300. Si  total = 0  etait dans la boucle, il afficherait 100.'],

    ['Mon algorithme en francais fait 6 lignes. Mon code en fait 20.\n\nEst-ce normal ?',
     ['non : il doit y en avoir autant des deux cotes', 'non : mon algorithme est trop court', 'oui : une ligne de francais peut demander plusieurs lignes de code', 'non : mon code est trop long'], 'oui : une ligne de francais peut demander plusieurs lignes de code',
     'Une ligne comme « demander son age et le transformer en nombre » fait deux lignes de code. Ce qu\'on compte a l\'identique, ce sont les CHEMINS : autant de SI que de if.'],

    ['Je cherche un prenom dans une liste. Je cree une boite  trouve  qui vaut 0 au depart.\n\nPourquoi 0 ?',
     ['parce que toutes les boites commencent a 0', 'parce que 0 est le premier numero de la liste', 'parce que c\'est plus court a ecrire', 'parce que 0 ne peut pas etre une reponse possible'], 'parce que 0 ne peut pas etre une reponse possible',
     'Les places vont de 1 a 5 : 0 n\'en est pas une. Il peut donc vouloir dire « je n\'ai rien trouve » sans jamais se confondre avec une vraie reponse. C\'est une idee de metier.'],

    ['Un jeu doit repondre trois choses : « cette case n\'existe pas », « cette case est prise », et poser le symbole.\n\nPourquoi faut-il tester EN PREMIER si la case existe ?',
     ['parce que sinon, on irait lire une case qui n\'existe pas', 'parce que c\'est le cas le plus frequent', 'parce que c\'est le plus facile a ecrire', 'ce n\'est pas obligatoire : les trois ordres marchent'], 'parce que sinon, on irait lire une case qui n\'existe pas',
     'Pour savoir si la case 12 est prise, il faudrait aller regarder dans la liste a la position 11 — qui n\'existe pas. Python s\'arreterait sur une erreur rouge, IndexError.']
  ];

  var sections = {0: ['PARTIE A — Texte ou nombre', 'Ce que fait l\'ordinateur quand on melange du texte et des nombres.'], 3: ['PARTIE B — Decider : if et else', 'Une question, deux chemins. Et le decalage qui dit qui depend de qui.'], 6: ['PARTIE C — La liste et le decalage', 'Une boite a plusieurs compartiments, et le numero de chacun.'], 9: ['PARTIE D — and et or', 'Reunir plusieurs questions en une seule.'], 11: ['PARTIE E — La cascade : elif', 'Plusieurs chemins, et l\'ordre dans lequel on les ecrit.'], 14: ['PARTIE F — La boucle : while', 'Repeter sans recopier. Et savoir s\'arreter.'], 17: ['PARTIE G — L\'ALGORITHME', 'Reflechir AVANT de taper. Aucune de ces questions ne demande d\'ecrire du code.']};

  questions.forEach(function (q, i) {
    if (sections[i]) {
      form.addSectionHeaderItem().setTitle(sections[i][0]).setHelpText(sections[i][1]);
    }
    var item = form.addMultipleChoiceItem();
    item.setTitle(q[0]);
    item.setPoints(1);
    item.setRequired(true);
    item.setChoices(q[1].map(function (texte) {
      return item.createChoice(texte, texte === q[2]);
    }));
    item.setFeedbackForCorrect(FormApp.createFeedback().setText('Bravo !').build());
    item.setFeedbackForIncorrect(FormApp.createFeedback().setText(q[3]).build());
  });

  try { form.setPublished(true); } catch (e) {
    Logger.log('A faire a la main : ouvrez le formulaire et cliquez sur « Publier ».');
  }

  Logger.log('#######################################################');
  Logger.log('##  A FAIRE MAINTENANT, SINON L\'ELEVE NE VERRA RIEN  ##');
  Logger.log('#######################################################');
  Logger.log('⚙ Parametres > Questionnaires :');
  Logger.log('   « Publier les notes » -> Immediatement apres chaque envoi');
  Logger.log('   « Le participant peut voir » -> les TROIS cases');
  Logger.log('Puis repondez vous-meme pour verifier.');
  Logger.log('');
  Logger.log('LIEN A ENVOYER AUX PARENTS :');
  Logger.log(form.getPublishedUrl());
  Logger.log('LIEN POUR MODIFIER :');
  Logger.log(form.getEditUrl());
  Logger.log('20 questions a choix multiples = 20 points, 100 % automatique.');
}
