/**
 * =====================================================================
 *  AcProKids Coding Camp — QUESTIONNAIRE DE DECEMBRE n°1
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

  var form = FormApp.create('Questionnaire de decembre n°1 — tout ce que tu sais');

  form.setDescription(
      'AcProKids Coding Camp — Jeremiah Geeks\n\n' +
      'Vingt questions pour garder la main. Chacune se repond avec ce qui est ecrit dedans : tu n\'as besoin de rien d\'autre, ni d\'un cahier, ni d\'un ordinateur. La derniere partie ne demande aucun code — seulement de reflechir. Tu peux le refaire autant de fois que tu veux.\n\n' +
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
    ['print("7" + "7")\n\nQu\'est-ce qui s\'affiche ?',
     ['14', '77', '7 + 7', 'une erreur rouge'], '77',
     'Entre guillemets, ce sont des TEXTES : le + les colle l\'un derriere l\'autre. Sans guillemets, il les additionnerait.'],

    ['age = input("Ton age ? ")\nprint(age * 2)\n\nL\'enfant tape 12. Qu\'est-ce qui s\'affiche ?',
     ['1212', '24', '12', 'une erreur rouge'], '1212',
     'input rend du TEXTE. Multiplier un texte par 2, ce n\'est pas calculer : c\'est l\'ecrire deux fois de suite.'],

    ['points = 100\nprint("Il te reste " + points)\n\nQu\'est-ce qui s\'affiche ?',
     ['Il te reste 100', 'Il te reste points', '100', 'une erreur rouge'], 'une erreur rouge',
     'points est un NOMBRE : on ne peut pas le coller a du texte. Il fallait ecrire str(points).'],

    ['note = 10\n\nif note > 10:\n    print("Admis")\nelse:\n    print("Refuse")\n\nQu\'est-ce qui s\'affiche ?',
     ['Admis', 'rien du tout', 'Refuse', 'une erreur rouge'], 'Refuse',
     '10 n\'est pas PLUS GRAND que 10. Pour inclure le 10, il fallait ecrire >= au lieu de >.'],

    ['reponse = "non"\n\nif reponse == "oui":\n    print("A")\nprint("B")\n\nQu\'est-ce qui s\'affiche ?',
     ['A puis B', 'B seulement', 'A seulement', 'rien du tout'], 'B seulement',
     'print("B") est colle a gauche : il ne depend d\'aucun if, et s\'affiche toujours. Seul print("A") est decale, donc soumis a la condition.'],

    ['Je veux verifier si la boite  code  contient le mot  GEEK .\n\nJ\'ecris :',
     ['if code = "GEEK":', 'if code == GEEK:', 'if code "GEEK":', 'if code == "GEEK":'], 'if code == "GEEK":',
     'Deux signes = pour COMPARER, un seul pour RANGER. Et GEEK sans guillemets serait le nom d\'une boite, pas un mot.'],

    ['equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[2])\n\nQu\'est-ce qui s\'affiche ?',
     ['Kofi', 'Ama', 'Sara', 'une erreur rouge'], 'Sara',
     'On compte a partir de ZERO : Ama est 0, Kofi est 1, Sara est 2.'],

    ['Les cases d\'un jeu portent les numeros 1 a 9, mais la liste qui les contient commence a zero.\n\nLe joueur annonce la case 5. Quel numero faut-il demander a la liste ?',
     ['4', '5', '6', '0'], '4',
     'Le numero de la liste vaut toujours une unite de moins que le numero annonce : c\'est le fameux  case - 1.'],

    ['equipe = ["Ama", "Kofi", "Sara"]\nprint(equipe[3])\n\nQu\'est-ce qui s\'affiche ?',
     ['Sara', 'une erreur rouge : IndexError', 'rien du tout', 'le chiffre 3'], 'une erreur rouge : IndexError',
     'Une liste de trois elements va de 0 a 2. Le numero 3 n\'existe pas : Python dit IndexError.'],

    ['print(True and False)\n\nQu\'est-ce qui s\'affiche ?',
     ['True', 'une erreur rouge', 'False', 'rien du tout'], 'False',
     'Avec and, il faut que TOUT soit vrai. Une seule reponse fausse suffit pour que tout soit faux.'],

    ['Les cases d\'un jeu portent les numeros 1 a 9.\n\nPour REFUSER un numero qui n\'existe pas, j\'ecris :',
     ['if case < 1 and case > 9:', 'if case >= 1 or case <= 9:', 'if case > 1 or case < 9:', 'if case < 1 or case > 9:'], 'if case < 1 or case > 9:',
     'Une seule des deux raisons suffit pour refuser : c\'est or. Avec and, il faudrait un nombre a la fois plus petit que 1 ET plus grand que 9 : ca n\'existe pas.'],

    ['Que veut dire le mot  elif  ?',
     ['sinon, est-ce que...', 'sinon, dans tous les cas', 'si et seulement si', 'la fin du programme'], 'sinon, est-ce que...',
     'elif, c\'est else + if colles ensemble : « sinon, est-ce que... ». Il ne pose sa question QUE SI la precedente etait fausse.'],

    ['note = 18\n\nif note >= 10:\n    print("Passable")\nelif note >= 16:\n    print("Tres bien")\n\nQu\'est-ce qui s\'affiche ?',
     ['Tres bien', 'Passable', 'Passable, puis Tres bien', 'rien du tout'], 'Passable',
     '18 >= 10 est DEJA vrai : Python s\'arrete la et n\'ira jamais voir la ligne du 16. Un 20 sur 20 serait annonce « Passable ».'],

    ['Dans une cascade de  if / elif / else , dans quel ordre faut-il ranger les questions ?',
     ['De la plus LARGE a la plus PRECISE', 'Dans n\'importe quel ordre', 'De la plus PRECISE a la plus LARGE', 'Par ordre alphabetique'], 'De la plus PRECISE a la plus LARGE',
     'Python s\'arrete au premier chemin qui passe. La question la plus difficile a satisfaire passe donc en premier, et celle qui attrape tout le monde en dernier — souvent, c\'est le else.'],

    ['n = 3\n\nwhile n != 0:\n    print(n)\n    n = n - 1\n\nCombien de lignes s\'affichent ?',
     ['2', '4', 'sans fin', '3'], '3',
     'n vaut 3, puis 2, puis 1 : trois passages. A 0, la condition devient fausse et la boucle s\'arrete AVANT d\'afficher 0.'],

    ['n = 3\n\nwhile n != 0:\n    print(n)\n\nQue se passe-t-il ?',
     ['Ca affiche 3, 2, 1', 'Ca affiche 3 sans fin', 'Ca affiche 3 une seule fois', 'une erreur rouge'], 'Ca affiche 3 sans fin',
     'Rien ne fait avancer n : il vaut 3 pour toujours, donc la condition reste vraie pour toujours. Une boucle s\'arrete parce que quelque chose AVANCE. Pour l\'arreter : Ctrl + C.'],

    ['total = 0\njours = 3\n\nwhile jours != 0:\n    total = 0\n    total = total + 100\n    jours = jours - 1\n\nprint(total)\n\nAttention. Qu\'est-ce qui s\'affiche ?',
     ['100', '300', '0', 'sans fin'], '100',
     'total = 0 est DANS la boucle : le total repart a zero a chaque tour, et il ne reste que le dernier. Sans cette ligne, il afficherait 300. Ce qui doit se souvenir d\'un tour a l\'autre se cree DEHORS.'],

    ['Avant d\'ecrire la premiere ligne de code, la premiere chose a faire est :',
     ['ouvrir Thonny et commencer a taper', 'choisir un joli titre pour le programme', 'compter le nombre de lignes que ca va prendre', 'lister les boites dont le programme doit se souvenir, et leur donner un nom'], 'lister les boites dont le programme doit se souvenir, et leur donner un nom',
     'C\'est la premiere des quatre questions. Un algorithme n\'est pas une suite de phrases : c\'est d\'abord la liste des boites, avec leurs noms.'],

    ['Un programme doit repondre « Gratuit » en dessous de 5 ans, « Tarif enfant » jusqu\'a 12 ans, et « Tarif normal » pour tous les autres.\n\nCombien de CHEMINS, et combien de CONDITIONS a ecrire ?',
     ['3 chemins, 3 conditions', '2 chemins, 2 conditions', '3 chemins, 2 conditions', '3 chemins, 1 condition'], '3 chemins, 2 conditions',
     'Trois chemins : if, elif, else. Mais le else n\'a PAS de condition — il attrape tout ce qui reste. Deux conditions suffisent, et c\'est le compte qu\'on fait sur le papier.'],

    ['Une boite doit se souvenir de quelque chose d\'un tour de boucle a l\'autre.\n\nOu faut-il la creer ?',
     ['DEDANS, au debut de la boucle', 'DEHORS, avant la boucle', 'DEDANS, a la fin de la boucle', 'APRES la boucle'], 'DEHORS, avant la boucle',
     'Creee dedans, elle serait remise a zero a chaque tour, et ne se souviendrait de rien. Ce qui doit traverser les tours se cree avant d\'y entrer.']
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
