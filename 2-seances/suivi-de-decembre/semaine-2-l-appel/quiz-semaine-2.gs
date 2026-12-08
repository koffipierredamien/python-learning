/**
 * =====================================================================
 *  AcProKids Coding Camp — QUESTIONNAIRE DE DECEMBRE n°2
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

  var form = FormApp.create('Questionnaire de decembre n°2 — tout ce que tu sais');

  form.setDescription(
      'AcProKids Coding Camp — Jeremiah Geeks\n\n' +
      'Vingt questions, et aucune n\'est celle de la semaine derniere. Chacune se repond avec ce qui est ecrit dedans. La derniere partie ne demande aucun code — seulement de reflechir avant d\'en ecrire.\n\n' +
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
    ['note = input("Ta note ? ")\n\nif note > 10:\n    print("Bien")\n\nL\'enfant tape 15. Que se passe-t-il ?',
     ['Ca affiche Bien', 'Ca n\'affiche rien', 'Ca affiche 15', 'une erreur rouge'], 'une erreur rouge',
     'input rend du TEXTE. On ne peut pas comparer du texte avec un nombre. Il manquait  note = int(note)  avant le if.'],

    ['print(str(2) + str(3))\n\nQu\'est-ce qui s\'affiche ?',
     ['5', '2 3', '23', 'une erreur rouge'], '23',
     'str() transforme les deux nombres en textes. Le + colle donc deux textes, au lieu d\'additionner deux nombres.'],

    ['print(int("7") + 1)\n\nQu\'est-ce qui s\'affiche ?',
     ['71', '8', '7 + 1', 'une erreur rouge'], '8',
     'int("7") transforme le texte "7" en nombre 7. Le + additionne alors deux nombres.'],

    ['x = 5\nif x > 3:\nprint("grand")\n\nLe print est colle a gauche. Que se passe-t-il ?',
     ['une erreur rouge : IndentationError', 'Ca affiche grand', 'Ca n\'affiche rien', 'une erreur rouge : SyntaxError'], 'une erreur rouge : IndentationError',
     'Apres les deux-points, il FAUT decaler de 4 espaces. Sans le decalage, Python reclame le bloc et dit IndentationError.'],

    ['x = 5\n\nif x >= 5:\n    print("A")\nelse:\n    print("B")\n\nQu\'est-ce qui s\'affiche ?',
     ['B', 'A puis B', 'rien du tout', 'A'], 'A',
     '5 n\'est pas plus grand que 5, mais il est bien plus grand OU EGAL a 5. C\'est toute la difference entre  >  et  >= .'],

    ['if note = 10:\n    print("pile la moyenne")\n\nQue se passe-t-il ?',
     ['Ca affiche pile la moyenne', 'une erreur rouge', 'Ca range 10 dans note', 'Ca n\'affiche rien'], 'une erreur rouge',
     'Un seul = sert a RANGER quelque chose dans une boite : on ne peut pas ranger dans un if. Pour COMPARER, il en faut deux : ==.'],

    ['plateau = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]\ncase = 3\nplateau[case] = "X"\n\nLe  - 1  a ete oublie. Quelle case du joueur a change ?',
     ['la case 4', 'la case 3', 'la case 2', 'aucune : il y a une erreur rouge'], 'la case 4',
     'plateau[3] est la QUATRIEME case, puisqu\'on compte a partir de zero. Sans le - 1, tout se decale d\'une case — et Python ne dit RIEN.'],

    ['Une liste contient neuf elements.\n\nQuel est le plus grand numero qu\'on puisse lui demander ?',
     ['9', '10', '8', '1'], '8',
     'Neuf elements numerotes a partir de zero : de 0 a 8. Demander le 9 donne une erreur rouge, IndexError.'],

    ['plateau = ["1", "2", "X", "4", "5", "6", "7", "8", "9"]\n\nDans ce jeu, une case LIBRE contient encore son numero.\nCombien de cases sont encore libres ?',
     ['9', '1', '0', '8'], '8',
     'Une seule case a change : la troisieme contient "X" au lieu de "3". Les huit autres contiennent encore leur numero.'],

    ['print(False or True)\n\nQu\'est-ce qui s\'affiche ?',
     ['True', 'False', 'une erreur rouge', 'rien du tout'], 'True',
     'Avec or, il SUFFIT d\'une seule reponse vraie. La premiere est fausse, mais la seconde est vraie : le resultat est vrai.'],

    ['age = 18\nprint(age >= 12 and age <= 18)\n\nQu\'est-ce qui s\'affiche ?',
     ['False', 'True', '18', 'une erreur rouge'], 'True',
     '18 est plus grand ou egal a 12, ET plus petit ou egal a 18. Les deux bornes sont COMPRISES : c\'est ce que veulent dire  >=  et  <= .'],

    ['elif note >= 10:\n    print("Passable")\n\nCette ligne est ecrite sans aucun  if  au-dessus. Que se passe-t-il ?',
     ['Ca affiche Passable', 'Ca n\'affiche rien', 'une erreur rouge', 'elif devient un if'], 'une erreur rouge',
     'elif veut dire « sinon, est-ce que... ». Sinon quoi ? Une cascade commence TOUJOURS par un if.'],

    ['note = 5\n\nif note >= 16:\n    print("Tres bien")\nelif note >= 10:\n    print("Passable")\n\nQu\'est-ce qui s\'affiche ?',
     ['Passable', 'Tres bien', 'une erreur rouge', 'rien du tout'], 'rien du tout',
     'Aucune des deux conditions n\'est vraie, et il n\'y a pas de else. Python ne dit rien — ce n\'est pas une erreur, c\'est un TROU.'],

    ['points = 100\n\nif points >= 90:\n    print("Medaille d\'or")\nelif points == 100:\n    print("Sans faute !")\n\nQu\'est-ce qui s\'affiche ?',
     ['Medaille d\'or', 'Sans faute !', 'Medaille d\'or, puis Sans faute !', 'rien du tout'], 'Medaille d\'or',
     '100 est DEJA plus grand que 90 : le premier chemin passe, et le second n\'est jamais regarde. Le cas le plus precis — exactement 100 — devait venir EN PREMIER.'],

    ['jours = 0\n\nwhile jours != 0:\n    print("un jour")\n    jours = jours - 1\n\nprint("fini")\n\nQu\'est-ce qui s\'affiche ?',
     ['un jour, puis fini', 'fini, et rien d\'autre', 'un jour sans fin', 'une erreur rouge'], 'fini, et rien d\'autre',
     'La condition est testee AVANT le premier tour. Elle est deja fausse : la boucle ne tourne pas une seule fois. Une boucle peut tres bien faire ZERO tour.'],

    ['Quelle touche arrete un programme qui s\'est mis a repeter sans fin ?',
     ['Ctrl + S', 'Entree', 'Echap', 'Ctrl + C'], 'Ctrl + C',
     'Dans la zone du bas de Thonny, Ctrl + C est le bouton d\'arret d\'urgence. Ailleurs, oui, Ctrl + C sert a copier.'],

    ['i = 0\n\nwhile i != 5:\n    print("tour")\n    i = i + 1\n\nCombien de tours la boucle fait-elle ?',
     ['4', '6', '5', 'sans fin'], '5',
     'i vaut 0, 1, 2, 3, 4 : cinq tours. A 5, la condition devient fausse. C\'est exactement ce qu\'il faut pour parcourir une liste de cinq elements.'],

    ['Mon algorithme en francais tient en quatre lignes :\n\n   SI ...\n   SINON SI ...\n   SINON SI ...\n   SINON ...\n\nCombien de  elif  y aura-t-il dans le code ?',
     ['3', '2', '4', '1'], '2',
     'Un  if  pour la premiere ligne, un  elif  pour chaque SINON SI — il y en a deux — et un  else  pour la derniere. Quatre chemins, deux elif.'],

    ['Un programme doit refuser les valeurs impossibles, puis traiter les autres.\n\nQuel chemin faut-il ecrire EN PREMIER ?',
     ['celui de l\'impossible', 'celui du cas le plus frequent', 'celui du else', 'l\'ordre n\'a aucune importance'], 'celui de l\'impossible',
     'On elimine d\'abord ce qui n\'a pas de sens. Tant qu\'on n\'a pas ecarte l\'impossible, on ne peut rien juger — et on risque meme d\'aller regarder une case qui n\'existe pas.'],

    ['Mon algorithme dit :\n\n   creer la boite total\n   creer la boite jours\n   TANT QUE jours n\'est pas zero : ...\n   afficher le total\n\nOu s\'ecrit la derniere ligne, dans le code ?',
     ['dans la boucle, decalee de 4 espaces', 'avant la boucle, collee a gauche', 'n\'importe ou : ca ne change rien', 'apres la boucle, collee a gauche'], 'apres la boucle, collee a gauche',
     'Elle n\'arrive qu\'une fois, a la fin : elle ne doit donc pas etre decalee. Decalee, elle s\'afficherait a chaque tour.']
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
