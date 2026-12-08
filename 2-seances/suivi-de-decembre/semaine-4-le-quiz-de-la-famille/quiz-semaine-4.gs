/**
 * =====================================================================
 *  AcProKids Coding Camp — QUESTIONNAIRE DE DECEMBRE n°4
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

  var form = FormApp.create('Questionnaire de decembre n°4 — tout ce que tu sais');

  form.setDescription(
      'AcProKids Coding Camp — Jeremiah Geeks\n\n' +
      'Le dernier de l\'annee, et le plus technique des quatre. Chacune des vingt questions se repond avec ce qui est ecrit dedans. Celui qui a fait les trois premiers reconnaitra des pieges — et il en trouvera de nouveaux.\n\n' +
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
    ['print("3" + str(4))\n\nQu\'est-ce qui s\'affiche ?',
     ['7', '3 + 4', '34', 'une erreur rouge'], '34',
     'str(4) transforme le nombre 4 en texte "4". Le + colle alors deux textes.'],

    ['print(2 + 3 + "4")\n\nQu\'est-ce qui s\'affiche ?',
     ['54', '234', '9', 'une erreur rouge'], 'une erreur rouge',
     'Python additionne d\'abord 2 + 3, ce qui donne 5. Puis il essaie de coller un nombre a du texte : impossible. Il fallait str(5) + "4".'],

    ['age = int(input("Ton age ? "))\n\nQue fait cette seule ligne ?',
     ['elle pose la question, mais garde du texte', 'elle pose la question ET transforme la reponse en nombre', 'elle transforme age en texte', 'elle affiche l\'age'], 'elle pose la question ET transforme la reponse en nombre',
     'Les deux operations sont emboitees : input() pose la question et rend du texte, int() transforme ce texte en nombre. C\'est l\'ecriture courte de deux lignes.'],

    ['x = 3\nprint(x > 3 and x < 10)\n\nQu\'est-ce qui s\'affiche ?',
     ['False', 'True', '3', 'une erreur rouge'], 'False',
     '3 n\'est pas PLUS GRAND que 3. La premiere condition est fausse, donc tout est faux. Avec  >=  elle serait vraie.'],

    ['if case > 9:\n    print("A")\nelse:\n    if plateau[case - 1] == str(case):\n        print("B")\n    else:\n        print("C")\n\nDe combien d\'espaces est decalee la ligne  print("B") ?',
     ['4', '12', '8', '2'], '8',
     'Elle est a l\'interieur du if, lui-meme a l\'interieur du else : deux niveaux, donc 4 + 4 = 8 espaces.'],

    ['points = 0\n\nif points > 0:\n    print("Tu as des points")\nprint("Fin de partie")\n\nQu\'est-ce qui s\'affiche ?',
     ['les deux lignes', 'Fin de partie, et rien d\'autre', 'Tu as des points, et rien d\'autre', 'rien du tout'], 'Fin de partie, et rien d\'autre',
     '0 n\'est pas plus grand que 0 : la ligne decalee est sautee. Mais la derniere est collee a gauche : elle ne depend d\'aucun if.'],

    ['plateau = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]\nplateau[4] = "O"\n\nQuelle case du joueur porte maintenant un O ?',
     ['la case 5', 'la case 4', 'la case 3', 'aucune : il y a une erreur rouge'], 'la case 5',
     'Le numero 4 de la liste est la CINQUIEME case, puisqu\'on compte a partir de zero. Numero de liste + 1 = case du joueur.'],

    ['i = 0\n\nwhile i != 5:\n    print(classe[i])\n    i = i + 1\n\nQuels numeros de la liste sont affiches ?',
     ['1, 2, 3, 4, 5', '0, 1, 2, 3, 4, 5', '5, 4, 3, 2, 1', '0, 1, 2, 3, 4'], '0, 1, 2, 3, 4',
     'i part de 0 et s\'arrete AVANT 5. C\'est exactement ce qu\'il faut pour parcourir une liste de cinq elements, qui va de 0 a 4.'],

    ['Pourquoi ne peut-on pas ecrire  plateau[9]  dans une liste de neuf cases ?',
     ['parce que 9 est trop grand pour Python', 'parce qu\'il faut ecrire plateau(9)', 'parce qu\'elle va de 0 a 8', 'on peut : ca donne la neuvieme case'], 'parce qu\'elle va de 0 a 8',
     'Neuf elements numerotes a partir de zero s\'arretent a 8. Demander le 9 donne une erreur rouge : IndexError.'],

    ['fini = True\naide = False\nprint(fini or aide)\n\nQu\'est-ce qui s\'affiche ?',
     ['True', 'False', 'fini', 'une erreur rouge'], 'True',
     'Avec or, il suffit d\'UNE seule reponse vraie. La premiere l\'est : le reste n\'est meme plus regarde.'],

    ['Les cases vont de 1 a 9. J\'ecris :\n\n   if case >= 1 and case <= 9 and plateau[case - 1] == str(case):\n\nQue faut-il pour que le coup passe ?',
     ['il suffit qu\'une seule soit vraie', 'il faut que les TROIS soient vraies', 'il faut que les deux premieres soient vraies', 'il faut que la derniere soit vraie'], 'il faut que les TROIS soient vraies',
     'Elles sont reliees par and : il faut que tout soit vrai. Le numero est assez grand, ET assez petit, ET la case est libre.'],

    ['Un cinema a quatre tarifs : moins de 5 ans, jusqu\'a 12 ans, jusqu\'a 17 ans, et adulte.\n\nCombien de  elif  faut-il dans la cascade ?',
     ['3', '4', '1', '2'], '2',
     'Un  if  pour le premier tarif, un  elif  pour le deuxieme, un  elif  pour le troisieme, et un  else  pour les adultes. Quatre chemins, deux elif.'],

    ['note = 20\n\nif note >= 10:\n    print("Passable")\nelif note == 20:\n    print("Parfait")\n\nQu\'est-ce qui s\'affiche ?',
     ['Parfait', 'Passable, puis Parfait', 'Passable', 'rien du tout'], 'Passable',
     '20 est deja plus grand que 10 : Python s\'arrete au premier chemin qui passe. Le cas « exactement 20 » est le plus precis — il devait venir en premier.'],

    ['Dans une cascade sans  else , aucune condition n\'est vraie.\n\nQue se passe-t-il ?',
     ['rien ne s\'affiche, et il n\'y a aucune erreur', 'une erreur rouge', 'le dernier elif s\'execute quand meme', 'le premier if s\'execute quand meme'], 'rien ne s\'affiche, et il n\'y a aucune erreur',
     'C\'est un TROU, pas une erreur. Le programme continue comme si de rien n\'etait — et c\'est a vous de vous en apercevoir.'],

    ['Un coffre s\'ouvre avec un code, en 3 essais. La boucle doit s\'arreter POUR DEUX RAISONS : plus d\'essais, ou coffre ouvert.\n\nJ\'ecris :',
     ['while essais != 0 or ouvert == 0:', 'while essais != 0 and ouvert == 0:', 'while essais != 0:', 'while ouvert == 0:'], 'while essais != 0 and ouvert == 0:',
     'Il faut que les DEUX soient encore vraies pour continuer : il reste des essais ET le coffre est encore ferme. Avec or, le bon code n\'arreterait rien.'],

    ['total = 0\ntours = 4\n\nwhile tours != 0:\n    total = total + 25\n    tours = tours - 1\n\nprint(total)\n\nQu\'est-ce qui s\'affiche ?',
     ['25', '0', '100', 'sans fin'], '100',
     'Quatre tours a 25 font 100. total est cree dehors : il se souvient d\'un tour a l\'autre.'],

    ['Une boucle ne s\'arrete plus. Quelle est la cause la plus frequente ?',
     ['la condition est mal ecrite avec and', 'il manque un else', 'la liste est trop longue', 'la ligne qui fait avancer a ete oubliee'], 'la ligne qui fait avancer a ete oubliee',
     'Une boucle s\'arrete parce que quelque chose AVANCE vers la condition. Sans cette ligne, rien ne bouge, et la condition reste vraie pour toujours. Ctrl + C pour en sortir.'],

    ['Les quatre questions de la methode, avant de taper.\n\nLaquelle vient EN PREMIER ?',
     ['combien de chemins faut-il ?', 'de quoi mon programme doit-il se souvenir ?', 'dans quel ordre les ecrire ?', 'qu\'est-ce qui se repete ?'], 'de quoi mon programme doit-il se souvenir ?',
     'On commence toujours par les boites : ce dont le programme doit se souvenir, et le nom qu\'on leur donne. Les chemins viennent ensuite.'],

    ['Un programme garde LE TOTAL de la tirelire, LE NOMBRE DE JOURS qui restent, et LE MONTANT du jour qu\'on vient de taper.\n\nCombien de boites faut-il creer AVANT la boucle ?',
     ['2', '3', '1', '0'], '2',
     'Le total et les jours doivent traverser les tours : ils se creent dehors. Le montant du jour est redemande a chaque tour : il se cree dedans.'],

    ['Quand doit-on rendre son algorithme ?',
     ['apres le code, pour l\'expliquer', 'en meme temps que le code', 'avant le code : c\'est le premier livrable', 'seulement si le code ne marche pas'], 'avant le code : c\'est le premier livrable',
     'Un algorithme ecrit apres coup n\'est plus un algorithme : c\'est un resume. Ce qu\'on cherche a installer, c\'est de reflechir AVANT — et ca ne se verifie qu\'en le rendant avant.']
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
