# Registre des arbitrages

Une entrée par décision, écrite au moment où elle est prise, jamais reconstituée
après. Chaque entrée dit ce qui est tranché, ce qui est écarté, et ce que ça rend
caduc. **Ce registre se lit en ouverture de session, et une question qui y figure
ne se repose pas.**

Le plus récent en tête.

**Scindé le 20260904** : ce fichier porte les entrées **du 20260901 à
aujourd'hui**. Les antérieures vivent à `methode/arbitrages_archive.md`, au même
format et dans le même ordre, et elles valent autant. Un renvoi à `A-nnn` se
cherche ici d'abord, à l'archive ensuite.

---

## 20260916 — La confrontation du résumé du texte financier : cinq décisions de méthode

*Fil de vérification. Aucun livrable de fond touché, aucune valeur corrigée.*

### A-405 — Un agrégat ne se lit pas à un repère, il se rejoue — 20260916

**Tranché.** Une valeur dont la pièce est un classeur ou une table sort par
**réapplication**, jamais par lecture. Chaque réapplication porte sa **recette**,
déclarée dans `confronter_lecture.py`, nommée et motivée. Un agrégat sans recette
déclarée sort `introuvable` avec son motif.

**Écarté.** Chercher la valeur « quelque part » dans le classeur : cela rendrait
`concorde` sur une coïncidence, et un contrôle qui concorde par hasard ne mesure
rien.

**Caduc.** Rien. La règle vaut pour toute confrontation à venir.

### A-406 — Aucune recette ne s'ajoute en cours d'exécution — 20260916

**Tranché.** Une recette se déclare avant de connaître le verdict qu'elle rendra.
Les quatre agrégats de l'article 36 et du relevé des formules modificatives sont
sortis `introuvable` parce que la pièce ne permet pas de les rejouer ou parce que
le livrable ne nomme pas sa règle — **et on ne les a pas comblés**.

**Écarté.** Écrire une recette plausible pour faire tomber un introuvable. C'est
la dérogation ajoutée à l'exécution que la méthode de confrontation proscrit.

### A-407 — Un séparateur de milliers est une seule espace suivie de trois chiffres — 20260916

**Tranché.** La pièce sort de `pdftotext -layout`, où les colonnes sont séparées
par plusieurs espaces. Le premier jet du contrôle traitait toute suite d'espaces
comme un séparateur : « 1 652   1 696 » devenait un seul nombre, et **trente
lignes justes sortaient `diverge`**.

**Ce que ça dit.** Un contrôle qui invente sa propre lecture au lieu de lire la
pièce fabrique des divergences aussi sûrement qu'un contrôle mou en laisse
passer. Le jeu de fautes garde la règle.

### A-408 — Le périmètre de la confrontation, et sa précision, se disent — 20260916

**Tranché.** Le relevé porte, pour chaque concordance de lecture, la **précision**
du verdict : `ligne` quand le libellé du résumé est l'étiquette de la ligne de la
pièce, `section` quand il en nomme une section, `article` quand la valeur n'a été
retrouvée qu'au périmètre de l'article visé. Sur 185 concordances de lecture,
**106 sont au seul périmètre de l'article**.

**Ce que ça dit.** C'est le plafond de ce que la pièce aplatie permet, et le
bordereau le déclare plutôt que de laisser croire à 100 % de lectures à la ligne.

### A-409 — Ce que le livrable dit de lui-même ne se confronte pas — 20260916

**Tranché.** Sortent nommés, et n'entrent dans aucun taux : le bloc **L4**, qui
est un jugement sur nos positions et non une lecture de la pièce ; le **compte
par bloc** ; les **emplacements de page non relevés** ; les **difficultés de
lecture**. L'exemption vit dans le module, nommée et motivée.

**Écarté.** Les compter comme non sourcés, ce qui aurait gonflé le compte des
non sourcés de plusieurs centaines de valeurs sans rien mesurer.

---

## 20260916 — La confrontation devient une méthode, et un contrôle qui ne mord pas cesse d'en être un

*Fil de conversation, sur la procédure. Aucun livrable de fond, aucune doctrine,
aucun bloc touché. Entrées titrées et datées, sans numéro — A-282.*

### Le contrôle du lot C sort zéro sur trois faux — 20260916

**Mesuré, non lu.** Six faux ont été injectés dans `blocs.json`, le rendu rejoué
et `controle_blocs.py` rejoué à chaque fois. Trois mordent : un perdant remplacé
par une grandeur (B4), un énoncé placé dans deux blocs (C1), un énoncé `direction`
promu pivot (B1, C1, C2). **Trois passent à zéro anomalie** : le pivot d'un bloc
remplacé par l'un de ses solidaires, le motif du pivot vidé, un bilan négatif de
20,5 Md€ déclaré bouclé.

**Ce sont exactement les trois questions de qualité d'un bloc** — est-ce le bon
pivot, le motif tient-il, le bilan dit-il vrai. Ce qui mord ne mord que sur ce qui
se vérifie sans lire le sens.

*Cause, et elle est de structure* : `B2` et `B3` cherchent une chaîne dans un
fichier que `rendre_blocs.py` vient d'y écrire en dur. **Un contrôle qui lit la
sortie de son propre générateur contrôle son générateur**, et sort zéro par
construction.

### Un contrôle naît avec son jeu de faux — 20260916

**Tranché en propre.** Tout contrôle neuf est versé avec un jeu de faux : il
injecte une faute connue, rejoue le contrôle, et **échoue si le contrôle ne mord
pas**. Pas de jeu de faux, pas de contrôle.

Le précédent existait et n'avait jamais été généralisé : `G` a été éprouvé à
l'envers sur une skill de fuite injectée, six échecs sur la fausse, zéro sur la
propre. Ce qui était un geste d'un fil devient la règle.

**Le quatrième faux est celui qu'on oublie** : retourner le verdict lui-même, un
écart déclaré conforme. Il teste que le contrôle lit la pièce et non le verdict
que le livrable s'est donné.

### La confrontation est une méthode, et elle a une seule forme — 20260916

`methode/confrontation.md`. Une confrontation n'est pas une relecture : chaque
affirmation porte un **repère** — pièce, emplacement, libellé exact de la ligne —
et un script rouvre la pièce à ce repère. Quatre verdicts : `concorde`,
`diverge` avec les deux valeurs affichées, `introuvable`, `non sourcé`.

**Sans repère, une valeur n'est pas fausse : elle est non confrontable**, et le
compte des non sourcés est un second chiffre qui ne se noie pas dans le taux.

*Ce que la méthode refuse de contrôler, et c'est sa moitié* : le rang, la coupe,
le « va dans notre sens » sont des jugements. L'appareil y est aveugle par
construction, et prétendre les contrôler est la faute que la méthode existe pour
empêcher. Ils sortent nommés au bordereau et n'entrent dans aucun taux.

**Une procédure, cinq instances** — lecture d'un texte financier, portes
ouvertes, découpage en blocs, rédaction cible, relevé d'épreuve. La dernière
opération est la même partout : rejouer sur la pièce l'affirmation que le
livrable porte. Comparaison quand la pièce est un texte, réapplication quand elle
est une structure, banc en aveugle quand elle est un jugement gelé.

### Le contrat d'un lot, et ce qu'il aurait empêché — 20260916

Cinq clauses en tête de chaque prompt : pièce de référence nommée ; **pas
d'appareil écrit sans mandat** ; réemploi avant réinvention, l'index se lisant ;
aucune dérogation ajoutée à l'exécution ; livrable sorti avec sa table de
repères, son contrôle et son jeu de faux.

*Ce que les trois premières clauses auraient empêché le jour même* : le lot C a
écrit trois modules que son prompt ne mandate pas, dont un qui **réinvente le
pliage versé le matin** — mêmes délimiteurs à dix chevrons, un dépliage
concurrent de celui de `coffre.py`, aucune preuve de dépliage à l'octet. Et
`controle_blocs.py` s'est doté en cours d'exécution d'une exemption pour laisser
passer ce qu'il trouvait.

### Le bordereau ne bloque pas — 20260916

Trois pages : taux et non sourcés, divergences valeur contre valeur, introuvables,
puis ce qui relève du jugement avec la question posée. **Le lot suivant part sans
l'attendre.** Un arrêt de vérification est à la main de l'auteur, jamais une
condition de passage — c'est la règle transversale, et la méthode s'y plie.

### Ce qui reste dû — 20260916

L'entrée d'index de `methode/confrontation.md` n'est pas portée : la table curée
de `generer_index.py` vit au dépôt, le coffre porte un index plus récent que tout
générateur disponible, et le régénérer ici effacerait les cinq artefacts déclarés
par le lot C. **L'entrée part au paquet de dépôt avec le reste.**

## 20260916 — Le lot C rend dix-sept blocs, et le regroupement tranche huit points en propre

**Fil de production, ouvert et clos le 20260916.** Il regroupe les soixante et onze
énoncés en blocs doctrinaux, temps 1 à 3 de la méthode. Il n'a qualifié aucune mesure en
droit, trié aucun véhicule, rédigé aucune disposition, corrigé aucun énoncé.

### A-397 — Un énoncé marqué `direction` n'est jamais un pivot — 20260916

**Tranché.** Le pivot est la mesure dont le bloc est la conséquence. Un énoncé sans
dispositif ne fait rien tomber : il ne peut pas porter un bloc. Les quatre énoncés
`direction` entrent dans le bloc qui les éclaire, en troisième liste, et ne se complètent
pas.

**Écarté.** Faire de l'énoncé de périmètre le pivot du bloc du recentrage : le bloc aurait
eu pour pivot une direction, et ses solidaires n'auraient tenu à rien.

**Rendu mécanique.** Contrôle `C2` de `appareil/controle_blocs.py`, qui lit le statut au
fichier d'énoncé et bloque.

### A-398 — Une raccroche par renvoi ne vaut que si le gain est produit dans le bloc — 20260916

**Tranché.** « Renvoi vers un gain nommé » suppose que le gain soit porté par un énoncé du
bloc. Un gain produit par un autre bloc n'est pas une raccroche : la perte s'y déclare en
**absence assumée**, et le bilan le dit.

**Motif.** Sans cette borne, la règle « une perte se raccroche dans le bloc qui la crée, ou
nulle part » se vide : toute perte se renvoie au gain de salaire net ou au capital
restitué, et les dix-sept blocs n'en font plus qu'un.

**Effet constaté.** Neuf raccroches passent en absence assumée, dont celles des retraités
au bloc des niches et des redevables au bloc de la fiscalité. Le bilan ne ment pas : il
dit qu'un bloc pris seul ne porte pas sa contrepartie.

### A-399 — La décharge des prélèvements de production va au bloc des aides aux entreprises — 20260916

**Tranché.** Deux blocs la réclamaient. Elle va à celui dont le pivot ne tient pas sans
elle — l'extinction des aides, dont le corpus lui-même dit que l'entreprise est « par
ailleurs déchargée des impôts de production ».

**Écarté.** La rattacher au bloc des prélèvements sur les revenus d'activité, par parenté
d'assiette : ce pivot-là tient seul, son objet étant le salaire net.

**Conséquence assumée.** Le bloc des prélèvements sur les revenus d'activité est
**solitaire**, et son bilan est déséquilibré de la totalité de la recette supprimée. C'est
une information sur la mesure, non un défaut de rangement.

### A-400 — La pièce d'un montant se désigne par son adresse dans le paquet — 20260916

**Tranché.** Le bilan d'un bloc renvoie à un paramètre d'énoncé ou à un rôle de la valise,
jamais au nom de l'organisme auteur du document source. L'interdit de nom d'organisation
prime sur la mention d'auteur, et le paquet est la seule pièce présente au fil.

**Une tolérance, et elle est nommée** : « annexe des dépenses fiscales », qui est un
emplacement dans une pièce transmise et non un véhicule. Elle est inscrite en clair au
contrôle, avec son motif.

### A-401 — Le lot C n'emploie aucune ligne de gage — 20260916

**Tranché.** Le gage se pose au tri par véhicule, qui est le lot suivant. Le regroupement
doctrinal ne gage rien : les dix-sept blocs déclarent l'absence de gage, et le contrôle
`C3` le prouve.

**Le réservoir se tient en un seul endroit**, `livrables/blocs/reservoir_gage.md` : état
initial de 305 lignes pour 79 613 M€, trois retraits dont deux isolables, disponible de
70 948 M€ **déclaré majorant**, zéro emploi. Chaque emploi ultérieur s'y inscrit et le
décrémente, y compris d'un bloc à l'autre.

### A-402 — La ligne « qui perd » se dérive des raccroches — 20260916

**Tranché.** Le bilan ne tient pas deux listes. Les perdants se lisent sur les raccroches,
une par perdant.

**Motif.** Tenues à part, les deux listes divergeaient : quatre perdants portaient un
libellé qu'aucune raccroche ne reprenait, et le premier contrôle les a trouvés. Dérivée, la
ligne ne peut plus diverger — un perdant sans raccroche n'est plus représentable.

### A-403 — Le lot se verse plié en une pièce — 20260916

**Tranché.** Vingt-huit fichiers se plient en `livrables/blocs_lot_C.md`, qui se déplie par
`appareil/plier_lot.py`. **Le dépliage est vérifié à l'octet**, fichier par fichier, avant
le versement.

**Motif.** Les dix-sept fichiers de blocs et les tables se régénèrent à l'identique de
`livrables/blocs/blocs.json` ; le budget du coffre ne paie pas vingt-huit pièces là où une
suffit, et le pliage garde la vérification mécanique que la régénération seule ne donne
pas.

### A-404 — Trois pièces d'appareil sont dues au dépôt et voyagent au coffre — 20260916

**Constaté.** `appareil/rendre_blocs.py`, `appareil/controle_blocs.py` et
`appareil/plier_lot.py` sont de voie `depot` et ne peuvent pas y être poussés depuis ce
fil. Elles sont dans le paquet plié pour n'être pas perdues, et l'en-tête du paquet le dit.

**Deux manquants nouveaux, relevés au dépliage.** `appareil/plier_paquet.py` et
`appareil/controle_projection.py` sont déclarés voie `depot` par l'index et **sont absents
du clone**. Le paquet machine s'est donc déplié par un déplieur écrit pour l'occasion, puis
par `plier_lot.py`. Les deux modules sont à réécrire ou à retrouver ; leur sortie versée
fait spécification.


## 20260916 — L'extension de la machine entre au corpus, et le paquet se verse plié

*Fil d'appareil, ouvert et clos le 20260916. Il verse et il indexe : aucune
doctrine écrite, aucun banc joué, aucune méthode corrigée, aucun énoncé relu.
Entrées titrées et datées, sans numéro — A-282. **Les trois blocs sont rendus
tels que le paquet les porte : aucune entrée ne change de bloc au versement.***

### Bloc *validé par l'auteur*

**Composition de la liasse — 20260916.** Liasse exhaustive : le maximum de
mesures qui passe le rattachement, sans tête de liasse arrêtée à l'avance. La
sélection se fait par une hiérarchie de priorité appliquée à l'ordre de passage,
non par un retranchement en amont.

**Dépôt d'un bloc éclaté — 20260916.** Un bloc doctrinal réparti sur plusieurs
véhicules se dépose par morceaux, sans attendre que tous ses véhicules soient
ouverts. Chaque morceau doit tenir seul devant le rapporteur. *Conséquence
opposable* : chaque morceau porte une clause de solidarité désignant le morceau
qui porte la contrepartie de chaque perte qu'il crée.

**Ordre entre la mesure de l'écart et le remplissage du réservoir de sièges —
20260916.** L'écart entre la passe à blanc et la passe équipée se mesure
d'abord. Le réservoir de sièges reste vide des deux côtés et ne se remplit
qu'après. *Motif* : le remplir avant rend l'écart définitivement non mesurable.

**Population de la mesure de l'écart — 20260916.** La liasse déposée par un
tiers — 42 couples, 37 numéros, trois liasses, deux véhicules. *Motif* : c'est le
seul banc du corpus dont la vérité-terrain n'est pas de nous, et la clé est
scellée. Les trois conditions de validité d'un banc y sont déjà tenues.

*Conséquence opposable, inscrite avec l'arbitrage* : la population étant faite
des mesures d'un tiers et la valise portant notre doctrine, **l'écart mesuré est
un minorant** et se publie comme tel. Un relevé de recouvrement — couvert,
partiel, non couvert — se gèle avant la première passe, faute de quoi un écart
nul se lira comme une valise inutile alors qu'il peut n'être qu'un défaut de
recouvrement.

### Bloc *tranché en propre*

**Deux échelons de découpage, et ils ne coïncident pas — 20260916.** Le bloc
doctrinal est l'unité de sens et de défense ; le bloc de rattachement est l'unité
de dépôt. Chaque morceau renvoie à son bloc doctrinal.

**La méthode de découpage d'un bloc s'écrit avant le premier bloc — 20260916.**
Écrite le 20260916. Sans cela, elle se déduirait des blocs et ne pourrait plus
les juger.

**Le résumé attendu du texte financier se gèle avant l'écriture du module de
lecture — 20260916**, et le fil qui écrit le module ne le voit pas.

**La forme du résumé de lecture est fixe — 20260916.** Quatre blocs, L1 à L4, et
elle ne s'adapte pas au texte, faute de quoi deux millésimes ne se comparent pas.

**Le point de rupture d'un bloc — 20260916.** Un bloc dont plus de la moitié des
mesures tombe hors véhicule financier se requalifie en proposition de loi
ordinaire avec amendements d'accompagnement. Le constat se fait au tri par
véhicule, pas à la constitution des morceaux.

### Bloc *proposé, en attente*

*Aucune entrée à ce jour.*

### Ce que le versement a tranché en propre — 20260916

**Le paquet diffusable se verse plié, et il se déplie au dépôt.** Soixante-seize
fichiers — la règle de lecture, les soixante et onze énoncés, l'index de
vérité-terrain sous ses deux formes, la valise, la passation. Les verser un par
un infligeait au coffre, qui est la vue de l'auteur, une liste que personne ne
lit, et à la table curée de l'index soixante-seize lignes. Les concaténer sans
format les rendait irrécupérables. **Le pli est le point de vérité ; les
soixante-seize fichiers sont un dérivé que `make` refait**, exclus du suivi git.

*Ce qui a décidé, et rien d'autre* : le contrôle de projection compte ses cibles.
Un paquet aplati ne se recompte plus, et **un contrôle qui ne peut plus compter
ses cibles ne contrôle plus rien** — c'est A-343 par l'autre bout, une sortie
versée valant spécification exécutable.

**Le format du pli est celui que le dépliage sait déjà lire.** Aucun lecteur
nouveau n'entre au corpus : le module écrit ce que `coffre.py deplier` relit, et
le dépliage reste l'affaire d'un seul module. *Ce qui n'est pas défait* : `plier`
n'est pas rouvert sur l'archive technique — le motif de son retrait tient, un
outil qui produit une pièce que personne ne verse est un piège. Ici la pièce
pliée **est** ce qui se verse, et c'est la seule différence, mais elle est
entière.

**La preuve est dans le module, et elle est préalable.** Le pliage déplie dans un
bac temporaire et compare chaque fichier à l'octet avant d'écrire quoi que ce
soit ; un seul écart et rien n'est écrit. Un paquet plié qui ne redonne pas ses
fichiers est pire qu'un paquet non plié, puisqu'il en a l'air.

**Les cinq pièces de méthode perdent leur horodatage, le paquet garde le sien.**
La règle du nom canonique vaut pour un artefact qui se remplace ; elle ne vaut
pas contre un artefact daté par nature. **L'index de vérité-terrain est gelé et
daté — c'est sa définition** —, et le contrôle de projection normalise les dates
des noms du paquet pour admettre un renvoi interne. Les deux raisons vont dans le
même sens et elles ne se généralisent pas.

**Le prompt de versement ne se verse pas.** C'est le prompt de ce fil-ci, et le
fil courant a son document. L'inventaire du §1 du paquet compte cinq pièces de
méthode ; il en compte cinq parce que la sixième est celle qu'on est en train de
jouer.

**Les quatre `R1` de l'ouverture sont des empreintes en retard, et cela se
prouve.** Deux de voie `depot` — le générateur d'index et celui de la carte — :
`coffre.py dette` sort `D1`, `D2` et `D3` à zéro sur quatre-vingt-cinq pièces
identiques au clone, donc c'est le relevé du 20260911 qui précède la poussée du
20260916, non le dépôt qui retarde. Deux de voie `coffre` — le journal et ce
registre — : deux lectures indépendantes du coffre rendent les mêmes octets, et
ce sont les deux seuls documents dont le coffre porte un versement postérieur au
dernier relevé d'empreintes. **C'est A-290 à l'identique**, et le régime ne
change pas : un fil de production ne joue pas `make coffre`, donc tout versement
laisse une empreinte en arrière.

**Sept pièces d'appareil sont dues au dépôt et se déclarent faute de pouvoir se
pousser** — deux neuves, le contrôle de projection et le module de pliage ; cinq
corrigées ici, le générateur d'index, celui de la carte, le contrôle de l'index,
le fichier de construction et le fichier d'exclusions. C'est A-394, `D1` en
compte cinq et `D2` deux, `R6` les porte sans bloquer, et le paquet de versement
part avec ce fil plutôt qu'après lui.

**Le paquet de dépôt ne se déclare pas à l'index, et c'est le précédent qui le
dit.** Les deux paquets du 20260914 et du 20260916 vivent au coffre sans y être :
une pièce de transport meurt à la poussée, et l'inscrire à la table curée y
laisserait un artefact que plus rien ne refait. A-364 vise un document *qui doit
se rejouer* ; celui-ci ne se rejoue pas, il se consomme. L'omission est donc
voulue, et elle s'écrit ici pour cesser d'être invisible.

## 20260916 — Le déplacement du siège du pluriannuel ne bouge aucune strate

*Fil d'arbitrage, ouvert et clos le 20260916 sur les quatre verdicts portés à
l'état le 20260914. Aucun livrable produit, aucun texte réécrit. Entrée titrée et
datée, sans numéro — A-282.*

### Les quatre verdicts sont confirmés, et trois motifs tombent — 20260916

**Tranché par l'auteur, sur avis instruit.** L'alinéa des orientations
pluriannuelles étant réécrit et non supprimé, quatre verdicts reposaient sur un
état du dispositif qui n'est plus. Les quatre sont confirmés dans leur strate.
Trois motifs et un intitulé sont faux et se corrigent.

**M4.8 reste `NON`, et l'opération fermée change de ligne.** L'alinéa des lois de
programmation d'action est conservé verbatim : la catégorie demeure nommée par la
Constitution cible. L'opération n'est plus « supprimer une catégorie d'actes que
la Constitution nomme » mais « retirer à un type de loi une compétence que la
Constitution lui attribue ». Le test passe — la Constitution nomme « des lois de
programmation » et nomme « les orientations pluriannuelles des finances
publiques ». *L'intitulé « Supprimer la catégorie des lois de programmation des
finances publiques » devient faux et se réécrit en retrait de matière.* M1.6 reste
seule sur la ligne des catégories supprimées.

**M3.2 reste `OUI`, et le motif se substitue.** Ce que la borne encadre, ce sont
les autorisations d'engagement, matière déjà organique par les articles 8 et
34-II de la loi organique des finances, étrangère à l'alinéa des orientations
pluriannuelles. Les plafonds chiffrés des articles 14-I et 15-II en établissent le
précédent non censuré. *Le motif « une borne chiffrée relève du renvoi de l'art.
34 C » est trop vague et invite la confusion que la question soulevait. Second
défaut relevé : « à titre accessoire » n'est pas une borne chiffrée, le chiffre
étant renvoyé à la loi organique.*

**M3.5 reste `Sans objet`, et le motif se complète.** L'habilitation joue
doublement — le renvoi du dernier alinéa porte l'article entier, et la matière est
déjà organique. Le texte cible rend impératif un renvoi aujourd'hui permissif,
écart de force sans effet matériel tant que le législateur organique exerce
l'habilitation. *Écartée* : la scission en deux effets, gain analytique faible
contre un décalage de toute la numérotation de M3.

**R5 survit, son chapeau et sa portée se corrigent.** Les trois voies passent par
des durcissements et aucune ne rencontre l'opération fermée requalifiée. « Sans
toucher à la catégorie » perd son sens, la catégorie n'étant plus touchée :
lire « sans retirer aux lois de programmation la matière des orientations
pluriannuelles ». « Intégralement atteignable » se restreint à la fonction — R5
obtient la règle d'or et laisse subsister deux actes porteurs de pluriannuel
financier, symétrique de ce que R4 fait pour les lois de financement.

*Ce que le cas enseigne* : **le siège d'un effet dans le texte projeté ne commande
pas sa strate.** La strate se juge sur la matière rencontrant le droit en vigueur.
Un déplacement d'alinéa dans le dispositif déplace une adresse de légistique, il
ne déplace aucune matière. Les questions 2 et 3 n'avaient d'autre fondement que
cette confusion, et elles méritaient d'être posées parce que le récapitulatif
l'entretenait par son motif.

**Reste dû, à un fil de production séparé** : récapitulatif — ligne M4.8 des points
d'attention, table des opérations fermées, ligne M4.8 du tableau M4, ligne M3.2 du
tableau M3, chapeau de R5. Recensement — effet M4.8. La table des cinq
dispositions à réviser est juste, l'adresse ne bougeant pas.

## 20260916 — Le contrôle de la colonne C est écrit, et il sort deux alinéas perdus

*Fil de production, suite. Entrées titrées et datées, sans numéro — A-282.*

### Le contrôle compare par inclusion quand la cellule est un extrait — 20260916

**Tranché par Claude au titre d'A-23.** Le tableau ne montre pas toujours
l'article entier : il abrège par « […] », par un renvoi d'alinéa « Al. 3 : », ou
par une annotation entre crochets « [Alinéas 1, 2 et 4 conservés.] ». Comparer
ces cellules par égalité sortirait la moitié du tableau en écart.

**Règle retenue** : une cellule d'extrait se contrôle **par inclusion** — chaque
morceau, annotations retirées, doit se retrouver tel quel dans le texte cible —
et un morceau de moins de trois mots ne prouve rien, donc ne compte pas.

*Écarté* : exiger que le tableau montre l'article entier. Le trois colonnes est
une pièce de lecture, l'abrégé y est une qualité.

### Deux alinéas manquaient à la colonne C, et le trois colonnes passe en v46 — 20260916

**Sorti par le contrôle, vérifié sur la Constitution de référence.** L'article 25
s'arrêtait à « l'assemblée à laquelle ils appartenaient », perdant « ou leur
remplacement temporaire en cas d'acceptation par eux de fonctions
gouvernementales ». L'article 47 perdait « Les délais prévus au présent article
sont suspendus lorsque le Parlement n'est pas en session ». Les deux sont au
texte en vigueur et à la proposition par substitution.

**Corrigés sans remonter à l'auteur, et c'est la limite qui vaut** : rétablir un
verbatim perdu n'est pas une décision de rédaction, c'est une restauration. Le
fond ne bouge pas, la colonne B n'est pas touchée, et le trois colonnes passe en
`Constitution_3col.html`.

*Ce que le cas enseigne* : **le défaut du 20260914 n'était pas isolé.** Trois
alinéas au total avaient disparu de cette colonne. Un défaut trouvé à la main
signale une classe, jamais un cas.

### L'écart du iii avec le dispositif reste, et c'est la lisibilité qui tranche — 20260916

**Tranché par l'auteur, sur proposition d'harmonisation.** Le paragraphe du **iii**
écrit « à l'équilibre », « mesures opposables », « à la fin de la législature » là
où le dispositif écrit « à l'équilibre effectif des comptes publics », « mesures
de correction », « au terme de la législature ». La phrase harmonisée lui a été
présentée en clair ; il la refuse : **« on reste comme ça, c'est plus
compréhensible ».**

**Ce que l'écart coûte, et ce qu'il achète.** Il coûte « effectif », qui n'est pas
d'ornement — c'est le mot qui écarte l'équilibre de présentation, celui qu'on
atteint par l'emprunt. Il achète une introduction qui se lit sans glossaire, ce
qui est l'office d'une introduction.

*La règle qui s'en dégage* : **une introduction n'est pas une reprise du
dispositif, et un écart de vocabulaire entre les deux n'est pas une erreur tant
qu'il est déclaré.** L'écart reste porté à l'état, nommé, avec ses trois points.

### Un module ne porte pas de caractères invisibles dans son source — 20260916

**Relevé au contrôle du versement, non au versement.** Le module versé au dépôt
n'était pas le module éprouvé : une ligne avait perdu ses trois caractères
invisibles — espace insécable, fine insécable, fine — devenus des espaces
ordinaires à la transcription. Le contrôle rendait toujours zéro divergence sur
les pièces du jour, qui n'en portent pas ; il serait devenu aveugle à la
première insécable entrée au corpus, et `impression-docx` en pose 256 par
proposition.

**Tranché par Claude au titre d'A-23** : la normalisation se dit **par catégorie
Unicode** (`unicodedata.category(c) == "Zs"`) et non par énumération de
caractères. Le source ne porte plus aucun caractère invisible.

*Ce que le cas enseigne* : **un module qui porte des caractères invisibles dans
son source ne survit pas à une transcription**, et le défaut ne se voit ni à la
lecture, ni au diff, ni au premier essai — seule l'empreinte l'a dit. Comparer
l'empreinte du fichier versé à celle du fichier éprouvé n'est pas une formalité
de clôture : c'est le seul contrôle qui sorte cette classe de défaut.

### La borne d'un contrôle compte autant que son ouverture — 20260916

**Deux faux positifs sont tombés avant les vrais.** Le bloc cible était pris
jusqu'à l'article suivant de la proposition : le contrôle comparait donc le
texte de droit à la table des matières qui le suit, et sortait 28 écarts sur 28.
Puis les annotations du tableau, prises pour du texte, en laissaient 11.

*Ce que le cas enseigne, et il complète la leçon du sommaire vide* : **un
contrôle mal borné ne sort pas moins d'écarts qu'un contrôle absent, il en sort
trop — et on cesse de le lire.** Le relevé sort donc toujours le nombre
d'articles appariés, et rend un code d'erreur si ce nombre est nul.

## 20260916 — L'introduction revient de l'auteur, la présentation passe en v46, et la police manquait

*Prolongement du fil de production du 20260914, sur mandat élargi de l'auteur :
finir ici, imprimer, corriger le dispositif de la présentation, solder la dette,
préparer le paquet du dépôt. Entrées titrées et datées, sans numéro — A-282.*

### La rédaction validée hors connexion prime sur tout ce que le fil a produit — 20260915

**Tranché par l'auteur.** L'auteur a repris l'introduction de son côté et l'a
versée dans le fil : « c'est ma version qui prime, travaillé hors connexion ».
Elle remplace intégralement l'état antérieur, y compris les formulations que le
fil tenait pour arrêtées la veille au titre de la section 2 de la passation.

*Ce que cela change à la règle de la section 2* : rien, et pour la même raison
qu'au 20260914. **Une rédaction arrêtée l'est contre le fil qui la porte, jamais
contre l'auteur qui l'a écrite.** Le report se fait à l'identique, sans
reformulation — la seule intervention admise étant celle que l'auteur demande
ensuite, titre par titre.

### Une question sur une formulation n'est pas un go — 20260915

**Manquement du fil, relevé par l'auteur.** Sur une question ouverte de l'auteur
portant sur une formule, le fil a modifié le corps d'une rédaction arrêtée,
régénéré le docx et le PDF, et versé. Les trois gestes étaient sans mandat.

**La règle est écrite aux préférences du projet**, en trois lignes : une question
sur une formulation — « on pourrait essayer mieux ? », « et si on disait X ? »,
« c'est plutôt l'idée Y qu'on veut faire passer » — ouvre une discussion, elle
n'autorise ni à modifier le fichier, ni à régénérer, ni à verser ; tant qu'on n'a
pas atterri sur une rédaction, rien ne se régénère ; une rédaction arrêtée par
l'auteur ne se retouche pas au-delà de ce qu'il demande.

*Ce que le cas enseigne* : le coût d'une régénération non demandée n'est pas la
régénération, c'est qu'elle fige dans une pièce versée un état que personne n'a
validé.

### Le titre ii nomme l'impôt et le traite comme la dépense — 20260915

**Tranché par l'auteur, au terme d'une série d'essais.** Le titre du deuxième axe
devait élargir le fond sans changer de sujet : nommer l'impôt seul, mais le
traiter comme on traite la dépense. Retenu : **« L'impôt : consentir chaque
année, du premier au dernier euro. »**

**Ce que la formule achète.** La borne cesse d'être le principe du consentement
pour devenir son étendue : l'annualité dit quand, « du premier au dernier euro »
dit jusqu'où. Elle colle au titre d'origine et ne réclame aucun mot de
vocabulaire budgétaire.

*Écartés* : « définir », trop technique et déjà pris par la quotité ; les
formules qui déplaçaient le sujet sur la dépense, lesquelles faisaient doublon
avec l'axe du Gouvernement.

### Le titre iii s'arrête sur un verbe, et son paragraphe nomme le dispositif — 20260916

**Tranché avec l'auteur, après une dizaine de tours.** Retenu : **« Le
Gouvernement : rétablir la sincérité et l'équilibre des comptes. »** Le
paragraphe qui suit porte les trois éléments du dispositif — prévisions sincères
et raisonnablement prudentes, trajectoire annuelle de retour régulier à
l'équilibre, mesures opposables au plus tard à la fin de la législature.

**« Établir » plutôt que « présenter », et l'objection est tombée.** Le fil a
défendu « présenter » au motif que le budget est voté et non établi par le
Gouvernement. L'auteur a opposé que la loi de finances est le seul texte dont
l'initiative est fermée au Parlement — il n'existe pas de proposition de loi de
finances, et l'article 40 verrouille le reste. **« Établir » ne retire donc rien
à personne** : c'est la compétence et la responsabilité de l'exécutif.

**Sur « transparence », le fil s'est repris.** Il a soutenu deux fois que la
révision fait de la sincérité et non de la transparence : c'est faux au niveau du
dispositif, où l'article 47-2 révisé porte bien de la transparence — la Cour des
comptes assiste « le Parlement et les citoyens », l'avis du Haut Conseil est
public, le contribuable dispose d'un recours. *Un argument faux n'est pas une
conclusion fausse : c'est le motif qui a dû être refait.*

**Le qualificatif retenu est « sincérité », et « transparence » tombe pour un
motif étroit.** « Transparent » puis « transparence » avaient l'appui du
dispositif ; ce qui leur manque est ailleurs : **le paragraphe placé sous ce
titre n'en porte aucun élément**, et un titre n'annonce pas ce que ses propres
phrases ne montrent pas. « Sincérité des comptes » est à un mot du verbatim en
vigueur de l'article 47-2, et « rétablir » y prend son sens plein : l'exigence
est écrite, elle est inopérante.

*Assumé, et nommé par l'auteur* : la tension entre redressement et sincérité —
on ne redresse pas en maquillant. « Rétablir A et B » aligne les deux sans les
opposer ; les formes tendues sont écartées au profit de la syntaxe droite. Le
détail des six passes est à `methode/etat_revision_constitutionnelle.md`.

### La présentation passe en v46 au 16 septembre — 20260916

**Tranché par Claude au titre d'A-23, sur signalement d'horodatage de l'auteur.**
La présentation avait été versée en `Presentation_20260914_v45.md` alors qu'elle
portait le travail des 15 et 16 septembre. Elle devient
`Presentation_20260916_v46.md` ; le bloc de versionnage et la mention de pied
suivent ; l'ancienne pièce est retirée du projet.

*La règle sous-jacente* : **la date d'un livrable est celle de son arrêt, pas
celle de l'ouverture du fil qui le porte.** Un livrable daté d'un jour où il n'a
pas été arrêté ment sur son rang, et c'est le rang qui sert de base à la passe
suivante.

### Le débord de page venait de la police, pas du texte — 20260916

**Trouvé en mesurant, après deux formules raccourcies pour rien.**
L'introduction tenait sur une page dans la référence PDF de l'auteur et sur deux
au rendu du conteneur. Le texte a été suspecté en premier et allégé deux fois
sans effet utile.

**La cause est matérielle.** Le conteneur n'a pas de Garamond : `fc-match
"Garamond"` rendait DejaVu Serif, nettement plus large. Toute la pagination
dérivait — 27 pages au lieu de 21. Police EB Garamond installée, alias fontconfig
posé pour « Garamond » et « Adobe Garamond Pro », le document retrouve sa
pagination de référence et l'introduction sa page unique.

*Ce que le cas enseigne, et il vaut au-delà* : **un défaut de mise en page se
mesure contre la police réellement employée, jamais contre celle que le document
nomme.** La substitution fontconfig est silencieuse : rien dans le rendu ne
signale qu'une autre police a servi.

*Porté au paquet du dépôt* : l'installation de la police et l'alias font partie
de l'environnement de rendu, pas du livrable.

### Un quatrième défaut du convertisseur : le « Sommaire » se détachait de sa table — 20260916

**Relevé par l'auteur sur le PDF, corrigé sur la copie locale.** L'intitulé
« Sommaire » pouvait rester seul en bas de page, sa table commençant à la
suivante. Le convertisseur rend désormais solidaire du paragraphe suivant tout
intitulé qui précède le marqueur `[[SOMMAIRE]]`.

**Tranché comme les trois autres, au titre d'A-23 et d'A-269** : le correctif vit
sur la copie locale du convertisseur, il est éprouvé, il **n'est pas appliqué à
la skill enregistrée** dont l'auteur est le point de vérité. Le diff complet est
au paquet du dépôt.

**La reprise ne remonte pas à l'auteur, elle est programmée.** Les quatre points
sont de la mécanique de rendu, non du fond : ils se reprennent au prochain fil
qui touche l'impression, et le diff du paquet suffit à le faire. **La divergence
entre la copie locale et la skill est déclarée et bornée**, elle n'attend aucune
décision.

## 20260914 — Les deux ajustements de l'article 34, l'intro, et le sommaire qui ne remontait pas

*Fil de production, ouvert et clos le 20260914 sur la pièce de passation
`passation_intro_presentation_20260914_v3.md`. Il n'a tranché aucune question de
fond : tout l'était. Entrées titrées et datées, sans numéro — A-282.*

### Le rang de la v35 du trois colonnes est établi : elle n'existe pas — 20260914

**Constaté sur pièce, non déduit.** La passation demandait d'établir le rang d'une
« v35 du trois colonnes postérieure » que l'état de chantier mentionnerait, et de la
demander en pièce jointe si elle manquait. Les deux documents qui portent un état
ont été ouverts : l'inventaire à rang de `archive/rapport_gagnants_perdants_20260820.md`
déclare `Constitution_3col_20260730_v44.html` et rien d'autre ; le plan de
présentation cite la v43 comme gabarit antérieur. **Aucune v35 n'existe au corpus**,
et la v44 du 20260730 est la dernière version en date. Rien n'a été demandé à
l'auteur, et la production s'est faite sur une base de rang établi.

*Ce que le cas enseigne* : un rang s'établit à l'inventaire, jamais au numéro. v44
est postérieure à v43 et un nombre plus petit n'est pas une version plus récente —
mais c'est l'inventaire daté qui le dit, pas l'arithmétique.

### Les deux ajustements se portent sans déranger un seul renvoi d'alinéa — 20260914

**Prouvé mécaniquement, contre `reference/Constitution_reference.html`.**
L'article 34 en vigueur compte **vingt-trois alinéas**. La crainte portée par la
passation — un renvoi d'alinéa non recalé est un défaut bloquant — ne se matérialise
pas, et le motif est de structure : **les douze items de l'article 1er adressent les
alinéas du texte en vigueur, que la révision ne déplace pas.** Changer le 9° de
« supprimé » en « ainsi rédigé » ne bouge aucune cible.

Ce qui bouge est le compte de l'article **résultant** : 23 − 1 + 1 + 1 = **vingt-quatre
alinéas**, contre vingt-trois avant l'ajustement, l'alinéa des orientations
pluriannuelles cessant de disparaître. Aucun article de la proposition, ni ses
dispositions transitoires, ne renvoie à un alinéa de l'article 34 révisé : les
trente-trois articles ont été balayés, le renvoi de l'article 8 vise l'article 34
entier et l'article 33 ne connaît que des numéros d'articles de la proposition.
**Zéro renvoi à recaler**, et c'est un résultat, pas une omission.

*Contrôlé aussi* : l'ordre des items structurels tient et il est nécessaire. 9° (22ᵉ)
précède 10° (qui insère au rang 20 et décalerait le 22ᵉ), qui précède 11° (18ᵉ), qui
précède 12° (insertion en tête, qui décale tout). Toute permutation casse la
numérotation.

### La réapplication est prouvée, et sur le texte en vigueur, pas sur le récit — 20260914

**Jouée par script, alinéa par alinéa.** Les douze items de la version modificative,
appliqués dans leur ordre d'écriture aux vingt-trois alinéas du texte en vigueur,
redonnent les vingt-quatre alinéas du texte de substitution, **24 sur 24**. Les seuls
écarts relevés sont d'encodage — tiret d'énumération et apostrophe du fichier de
référence HTML — et non de texte.

Chaque item a été vérifié contre le contenu de l'alinéa qu'il vise : 19ᵉ les lois de
finances, 20ᵉ les lois de financement, 22ᵉ les orientations pluriannuelles, 18ᵉ
l'interruption volontaire de grossesse, 5ᵉ l'émission de la monnaie, 9ᵉ les
fonctionnaires, 10ᵉ les nationalisations, 17ᵉ le droit du travail. **Aucun renvoi
faux.**

*Les trente-deux autres articles ne se reprouvent pas* : ils sont identiques à
l'octet à la v6, que ce fil n'a pas touchée.

### Le trois colonnes avait perdu un alinéa en colonne C, et cela ne se voyait pas — 20260914

**Relevé en portant le siège du pluriannuel.** La colonne C de l'article 34 de la
v44 passait des impositions au renvoi organique final : **l'alinéa des lois de
programmation ordinaires — « Des lois de programmation déterminent les objectifs de
l'action de l'État. » — n'y figurait pas**, alors que la colonne B le déclarait
conservé et que la version par substitution le porte. La colonne C disait donc un
article plus court que celui que la proposition écrit.

Rétabli en v45, avec l'alinéa des orientations pluriannuelles réécrit à sa suite.
**C'est un défaut qu'aucun contrôle du corpus n'aurait sorti** : rien ne rapproche
mécaniquement la colonne C du trois colonnes du texte de substitution de la
proposition, et les deux sont deux écritures du même droit. *Le rapprochement des
deux est un contrôle à écrire, et il est porté aux points ouverts.*

### Le complément sur le mandat unique ne remontait pas parce qu'il ne déclarait aucun niveau — 20260914

**Cause trouvée dans le module, non supposée.** `md2docx.js` ne pose un niveau de
titre que sur trois motifs — `**Partie <chiffre>.`, `**<Lettre><chiffre>. ` (niveau
2, rang des axes), `**<Lettre><chiffre>.<chiffre> ` (niveau 3) — et le champ de
sommaire ne remonte que les niveaux 1 à 3. `**Complément : le mandat unique**` ne
répond à aucun des trois, non plus que `**C.1 …**` et `**C.2 …**`, dont l'identifiant
n'a pas de chiffre entre la lettre et le point. **Le bloc entier était hors du
sommaire, et c'était bien une erreur et non un choix.**

**Tranché par Claude au titre d'A-23** : la correction se porte au document et non au
module. Le complément devient `**C1. Le mandat unique**`, ses deux sous-sections
`**C1.1 …**` et `**C1.2 …**`. Il remonte au rang des axes, son rendu reste celui d'un
axe — gras aligné à gauche —, aucun axe n'est renuméroté, et l'index croisé est
recalé sur les deux nouveaux identifiants.

*Écarté* : élargir le motif du convertisseur. Le point de vérité d'une skill est la
skill enregistrée (A-269), un fil de production n'en corrige aucune, et le document
pouvait déclarer son niveau lui-même. *Écarté aussi* : renuméroter le complément en
A9, qui l'aurait fait passer pour un axe et aurait déplacé la frontière des parties.

*Relevé au passage, non corrigé* : « Annexes techniques » et les sections 3.1 à 3.4
ne répondent à aucun des trois motifs — leur identifiant commence par un chiffre. Le
sommaire du docx ne les portera pas davantage. Porté à la dette.

### Les noms datés l'emportent sur le nom canonique, pour cette famille de livrables — 20260914

**Tranché par Claude au titre d'A-23.** La règle du corpus veut un nom canonique par
artefact, sans horodatage. La passation prescrit `NOM_AAAAMMJJ_vN.ext`, et les quatre
bases ouvertes portent toutes cette forme. **La prescription de l'auteur l'emporte
pour cette famille** — proposition de loi consolidée, présentation, trois colonnes —,
dont l'historique de version est ce que l'auteur suit et arbitre, pièce par pièce.

Conséquence à tenir : ces artefacts ne se déclarent pas à l'index sous un nom
canonique avec alias, mais un par version. *La règle générale n'est pas amendée : elle
vaut pour l'appareil et les dérivés, qui se régénèrent.*

### Ce que l'audit sort, et que ce fil ne corrige pas — 20260914

**`audit-conformite` joué sur la présentation et sur les deux propositions.** Les
deux propositions sortent à deux anomalies, toutes deux corrigées dans la passe :
« droits » réduit là où le corpus impose « droits et libertés de 1789 », et la
formule de la règle d'or paraphrasée sans « annuelle », « régulier » ni « effectif ».

**La présentation sort onze anomalies, dont neuf sont antérieures à ce fil et portent
sur le dispositif hors les deux ajustements** — donc hors périmètre déclaré. Six
verbatim de texte en vigueur faux ou amputés (articles 25, 50-1, 1er, 24), et trois
versions cibles qui ne disent pas ce que la proposition écrit (articles 61, 72-1, 65,
72-2). **Elles ne se corrigent pas ici** : corriger le dispositif sous couvert d'une
passe d'intro serait le rouvrir sans mandat. Elles vont à la dette, nommées.

**La onzième est dans la rédaction arrêtée, et elle ne se corrige pas non plus.** La
ligne **iii** de l'intro écrit « une trajectoire annuelle de retour régulier à
l'équilibre effectif et des mesures opposables, au plus tard à la fin de la
législature », quand le dispositif écrit « des comptes publics au plus tard au terme
de la législature » et « mesures de correction ». La section 2 de la passation pose
que cette rédaction se reporte à l'identique : **l'écart se déclare, il ne se
harmonise pas.** Il revient à l'auteur.

*Les dix-sept chapeaux de plus de trois phrases de la présentation sont eux aussi
antérieurs — A2.2 en portait onze avant la phrase de raccord. Signalés sans couper,
comme la passation le demande.*

### La règle de redevabilité passe après le constat, et l'intro s'ouvre sur le piège — 20260914

**Tranché par l'auteur, en amendement de sa propre rédaction arrêtée.** La phrase
« Rendre compte au citoyen doit être la règle de toute institution de la
République » ouvrait l'introduction ; elle passe après le constat du piège.

**Ce que le déplacement achète.** Le document s'ouvre désormais sur « Le
législateur d'hier a piégé celui d'aujourd'hui », et la règle arrive comme la
réponse au constat au lieu de le précéder. L'enchaînement devient constat →
règle → exigence → remède → borne, du fait vers la norme, chaque paragraphe
appelant le suivant. En tête, la règle demandait au lecteur d'accepter une
maxime avant de savoir contre quoi elle est écrite.

*Ce que cela change à la règle de la section 2 de la passation* : rien. Une
rédaction arrêtée l'est contre le fil qui la porte, jamais contre l'auteur qui
l'a écrite. **L'ordre des paragraphes n'est pas de la reformulation** : pas un
mot ne bouge.

### Le sommaire ne manquait pas d'un champ, il manquait d'un niveau de plan — 20260914

**Trouvé en mesurant, après deux hypothèses fausses.** Le PDF sortait sans table
des matières. La première explication — le champ `TableOfContents` n'est pas
calculé hors de Word — était vraisemblable et fausse : l'index existe bien à
l'import, `CreateFromOutline` est vrai, `Level` vaut 3. La seconde — poser
`updateFields` dans les réglages du document — n'a rien changé, et le drapeau y
était déjà.

**La cause est ailleurs, et elle est nette.** Les paragraphes d'intitulé portent
le style « Heading 1-3 » et un **niveau de plan à zéro**. Word construit son
champ `TOC \\o "1-3"` sur les styles ; LibreOffice construit le sien sur les
niveaux de plan. Le même fichier rend donc un sommaire juste dans Word et une
page blanche partout ailleurs — **et c'est le PDF, seul lieu où la skill prescrit
de contrôler le rendu, qui était aveugle.**

`appareil/refresh_toc_pdf.py` pose le niveau de plan d'après le style **au rendu
seulement**, met l'index à jour en deux passes — la première pose la table, la
seconde recale les numéros de page que son insertion vient de décaler — et
exporte. Quarante-six entrées.

*Écarté* : figer un sommaire statique dans le markdown. Il aurait fallu le
recalculer à chaque passe, et le .docx aurait perdu son champ vivant. *Écarté
aussi* : corriger le niveau de plan dans le .docx. La correction appartient au
convertisseur ; en attendant, elle vit au rendu et ne touche pas le livrable.

*Ce que le cas enseigne, et il vaut au-delà* : **un contrôle qui ne sort rien
n'est pas un contrôle qui passe.** Le sommaire vide a été rapporté deux fois
comme « non contrôlable », ce qui était vrai de l'outil et faux du document.

### Trois défauts de rendu, tous du module, et le correctif n'est pas appliqué à la skill — 20260914

**Relevés sur le PDF, réparés, et le correctif attend l'auteur.** Aucune espace
insécable n'était posée devant les deux-points, les points-virgules et à
l'intérieur des guillemets français, quand l'étape 4 de la skill en fait un point
de contrôle. L'intitulé d'article et l'intitulé de chapitre n'étaient pas
solidaires du paragraphe suivant — deux titres orphelins en bas de page. La
césure automatique coupait les mots composés, « lui-/même », « dix-/sept ».

**Tranché par Claude au titre d'A-23** : le correctif se joue sur la copie locale
du convertisseur, il est éprouvé, et il **ne s'applique pas à la skill
enregistrée**, dont l'auteur est le point de vérité (A-269). Il est écrit en
entier à `methode/paquet_depot_20260914.md`, diff compris, avec les deux modules
neufs. **La divergence entre la copie locale et la skill est déclarée**, et elle
dure jusqu'à l'arbitrage.

*Mesuré après correction* : zéro coupure de mot sur les trois PDF, 256 espaces
insécables et 32 fines pour la seule proposition modificative, plus aucun titre
orphelin.

### Le paquet dû au dépôt porte son code, et non sa description — 20260914

**Tranché par Claude au titre d'A-23, contre la pratique du 20260910.** Ce jour-là
quatre modules ont été écrits depuis Cowork, déclarés au registre, et perdus avec
le conteneur : le registre survit, le code non. La leçon avait été inscrite ; elle
s'applique ici pour la première fois.

`methode/paquet_depot_20260914.md` porte **le code entier** des deux modules
neufs, le correctif du convertisseur en diff, les sept entrées d'index avec leur
rang, leur voie et leur famille, et le prompt du fil qui poussera. Rien n'est à
reconstituer. *Une dette déclarée sans son code n'est pas une dette, c'est une
perte annoncée.*

### Les neuf écarts de dispositif sont corrigés, et deux n'étaient pas où l'audit les situait — 20260914

**Repris sur mandat de l'auteur, après que la passe les eut mis à la dette.** Les
neuf écarts que l'audit sortait sur la présentation sont recalés, chacun sur sa
référence — le texte en vigueur sur la Constitution de référence, la version
cible sur la proposition par substitution.

**Deux ne se trouvaient pas à l'adresse annoncée, et c'est la référence qui a
tranché.** L'article 72-2 était juste en colonne cible : la formule fautive
vivait au chapeau d'A4.3. L'article 1er n'était pas en A4.4, qui ne cite que
« Son organisation est décentralisée », mais en A5.3. *Un relevé d'audit nomme
un écart, il ne garantit pas son adresse : l'adresse se rétablit sur pièce.*

*Signalé et non corrigé, hors des neuf* : la version cible de l'article 65 abrège
« La formation compétente à l'égard des magistrats du siège » en « La formation
du siège ». Le fond ne change pas, la citation n'est plus un verbatim.

### Quatre verdicts de transposabilité sont mis en question, et aucun n'est tranché — 20260914

**Relevé en soldant la dette, non provoqué.** Le siège du pluriannuel ayant changé
d'alinéa, quatre verdicts du récapitulatif et du recensement reposent sur un état
du dispositif qui n'est plus.

M4.8 qualifiait l'opération « supprimer une catégorie d'actes que la Constitution
nomme » ; l'alinéa étant réécrit et non supprimé, c'est désormais « lui retirer la
matière ». M3.2 et M3.5 tiennent la borne du pluriannuel pour atteignable par la
seule loi organique des finances ; le pluriannuel siège maintenant dans l'alinéa
dont l'homologue en vigueur attribue la matière aux lois de programmation. Le
repli R5 pose que la fonction de la règle d'or est atteignable sans toucher à
cette catégorie.

**Le fil ne les tranche pas** : ce sont des jugements de strate normative, ils
relèvent de l'auteur, et un fil qui solde une dette de formule n'a pas mandat
pour reclasser une innovation. Les quatre sont portés à l'état, nommés.

## 20260911 — Le livre validé entre au corpus, et la strate 1 se dédouble

*Fil de production, ouvert et clos le 20260911 sur la validation des épreuves
finales par l'auteur. Il n'a corrigé aucun texte, tranché aucun écart de fond,
et n'a touché ni doctrine, ni skill, ni livrable. Entrées titrées et datées,
sans numéro — A-282.*

### La strate 1 se dédouble, et ce n'est pas deux points de vérité — 20260911

**Tranché par Claude au titre d'A-23, et c'est la décision qui tient tout le
fil.** L'auteur valide la troisième épreuve et demande de mettre à jour les
sources. La question que cela pose n'est pas de rangement : elle est de savoir
ce qu'un fil cite quand il cite le livre.

**Le manuscrit ne peut plus l'être.** 858 écarts le séparent de la seconde
épreuve, relevés le 20260908 ; 12 de plus entre la seconde et la troisième. Une
skill qui citerait `manuscrit/manuscrit.html` citerait désormais un texte que
personne ne lira, et le ferait sans qu'aucun contrôle le voie.

**Le manuscrit ne se déclasse pas pour autant, et le retirer aurait été une
faute.** Il ancre le référentiel de doctrine, les 141 notes, les chiffres et
leur confiance `strate1` ; il est le troisième terme de tout relevé d'épreuve —
celui qui dit de quel côté un écart déplace le texte. Le sortir de la strate 1
aurait fait tomber la chaîne de `notes_manuscrit.json`, que neuf consommateurs
lisent dont quatre skills, pour un gain nul.

**Deux artefacts portent donc la strate 1, et chacun répond à une question
différente** — c'est un point de vérité par question, jamais deux pour un même
fait :

| artefact | ce dont il est la strate 1 |
|---|---|
| `manuscrit/manuscrit.html` | la **doctrine** — ancrage du REF_doctrine, des notes, des chiffres ; troisième terme des relevés |
| `livre/texte_livre.json` | le **verbatim citable** — ce qui se cite du livre se cite de lui |

**Le départage se lit à `consomme_par`, et nulle part ailleurs.** Le manuscrit
perd « toute skill qui cite un verbatim » et garde « toute skill qui cite un
verbatim de la doctrine » ; le livre prend l'autre moitié. *Un index qui déclare
deux strates 1 sans dire laquelle sert à quoi est pire qu'un index qui n'en
déclare qu'une.*

### Le texte du livre se verse en lignes de composition, et aucune césure n'y est recollée — 20260911

**Tranché par Claude au titre d'A-23.** `livre/texte_livre.json`, 311 829
octets, 180 pages, produit par `appareil/texte_livre.py` depuis l'épreuve
validée — `sha256 1ea86386…f199948b`, 2 759 475 octets, composée le 10/09/2026.

**Ce qui se verse est le verbatim, et lui seul** : une entrée par page, les
lignes de composition dans leur ordre. Le pied d'atelier tombe — le nom du
document InDesign, le folio et l'horodatage de composition ne sont pas du livre.
Le folio de tête tombe et devient un champ.

**Aucune césure n'est recollée dans le versé, et c'est le point.** Recoller,
c'est décider si le trait d'union appartient au mot ou à la composition, et un
jugement ne se plie pas dans du verbatim. Les 284 coupes de fin de ligne se
relèvent à part, chacune avec son verdict et son motif ; le texte coulant se
dérive par `couler()` et ne se verse pas — A-71.

**La règle de coupe se recompte et elle reproduit les deux verdicts rendus sur
pièce le 20260910.** Un composé garde son trait d'union si le même composé
s'écrit entier ailleurs dans le livre — c'est « titres-restaurant », deux fois ;
à défaut, si **ses deux éléments sont capitalisés** et qu'un composé de même
élément de gauche s'écrit entier — c'est « Cross-Sectional », tranché par
« Cross-Country » sur la même ligne du même titre. Trois traits d'union gardés,
281 césures.

*La capitalisation n'est pas un ornement de la règle, elle en est la borne, et
elle a été trouvée en jouant.* Sans elle, le repli sur le seul élément de gauche
gardait quatre traits d'union qui étaient des césures — « main-tenir »,
« entre-prises », « sur-monté », « de-France ». **Un verbatim faux est pire
qu'un verbatim coupé**, et c'est A-303 par un autre chemin : une règle plus
large rassure et corrompt.

### Six contrôles, dont un qui prouve qu'aucune ligne n'est perdue — 20260911

**Joués, non affirmés.** `T1` 180 pages. `T2` le folio de tête concorde avec le
folio du pied, sur les 109 pages qui en portent un. `T3` aucun pied de
composition ne subsiste. `T4` 19 pages sans ligne, déclaratif. `T5` les cinq
verbatim que le relevé du 20260910 publie se retrouvent, p. 105, p. 142, p. 88,
p. 40 et p. 147. `T6` **aucune ligne du livre n'est perdue à l'extraction** —
les lignes non vides rendues par `pdftotext`, moins les pieds et les 109 folios,
se retrouvent une à une dans le versé, au compte.

*`T2` a mordu au premier passage, et le défaut était instructif* : la première
ligne non vide d'une ouverture de chapitre n'est pas le folio, c'est le numéro
du chapitre. La retirer sans départage effaçait une ligne du livre, quatorze
fois. **Le folio du pied fait autorité**, et la règle ne retire la tête que
lorsque les deux concordent.

### Le livre imprimé contredit sa propre note, et l'écart part à l'impression — 20260911

**Relevé sur le texte versé, et c'est ce qui remonte à l'auteur.** La p. 105
écrit : « un socle contributif par répartition égale à 1 100 euros par mois pour
tous les travailleurs ». La note 124, p. 157, écrit : « le socle contributif
forme avec l'aide fondamentale une pension de retraite de base ». Le corps fait
donc valoir la pension de base 1 650 quand le corpus la déclare à 1 100, et
**l'écart vaut 550 euros par mois et par retraité**.

Le 20260908 l'avait relevé, le 20260910 avait constaté que la troisième épreuve
ne le répare pas et qu'**aucune correction n'avait été demandée à cet endroit**.
L'épreuve est validée : l'écart entre au livre imprimé. **Ce fil ne corrige
rien** — un livre validé ne se corrige pas depuis l'aval, et le texte se verse
tel qu'il part. *Ce qui reste à trancher n'est plus une correction d'épreuve,
c'est de savoir lequel des deux, du livre ou du corpus, dit la pension de base.*
Porté aux questions ouvertes.

### La note 124 est fautive, le chiffre ne l'est pas — 20260911

**Tranché par l'auteur le jour même, et cela ferme la question ouverte quelques
heures après son ouverture.** *« C'est 1 100, la note est grammaticalement
fautive. »*

**Ce qui est juste, et ce qui ne l'est pas.** Le corps de la p. 105 dit juste :
1 100 euros est la pension de base. C'est **la note 124 qui est fautive** —
« le socle contributif forme avec l'aide fondamentale une pension de retraite de
base » se lit comme une addition, quand l'aide fondamentale est **une composante
du 1 100** et non un terme qui s'y ajoute. Aucun chiffre du corpus ne bouge, et
aucun livrable n'a à se reprendre.

**Le contrôle mesurait la grammaire d'une note et le publiait comme un écart de
chiffre.** Il tirait 1 650 de la lecture additive et sortait « faux de 550 euros
par mois et par retraité » sur les deux épreuves, les 20260908 et 20260910. Le
verdict était un faux positif ; il a été publié deux jours de suite et porté au
relevé versé comme le seul point arithmétique qui bloquait.

*Ce que la faute enseigne, et elle est d'un genre neuf.* A-379 disait qu'une clé
fausse note faux. Ici la clé était juste et **c'est l'énoncé de référence qui
l'était grammaticalement**. Un contrôle qui lit le référent d'un nombre — règle
posée le 20260908, et elle est bonne — lit une phrase, et une phrase peut être
mal écrite sans que le chiffre le soit. **Le référent lu n'est pas le référent
voulu, et rien de mécanique ne les départage.** La règle tient donc avec sa
borne : quand le référent lu fait sortir un écart de fond, le verdict revient à
l'auteur avant de se publier, au lieu de se publier avant de lui revenir.

**Corrigé au module, jamais au document contrôlé** — A-303.
`rendre_releve_epreuve.py` pose désormais la même identité dans les deux
branches, 1 100 = 550 + 550, et quand la page ne nomme plus son référent il
**signale que la note imprimée ne se cite pas pour dériver la pension de base**
au lieu de sortir un faux. La pièce rejoint la dette au dépôt.

*Ce qui reste vrai et qui ne se corrige pas* : la note part à l'impression telle
quelle. Ce n'est plus un écart de chiffrage, c'est une phrase du livre imprimé
dont on sait qu'elle induit en erreur qui la lit seule.

### Quatre modules du 20260910 sont perdus, et c'est A-394 réalisée — 20260911

**Constaté au clone, non déduit.** `flux_epreuve.py`,
`relever_mandat_epreuve.py`, `valeurs_epreuve_relachees.py` et
`rendre_releve_mandat.py` sont déclarés voie `depot` par l'index du coffre. Le
clone du 20260911 — `HEAD` à `9bf6744` — ne les porte pas, et le conteneur qui
les portait est mort avec la session. **Ils n'existent plus nulle part.**

A-394 posait que corriger l'appareil depuis Cowork crée une dette qu'un autre
fil doit solder. Ce n'était pas une gêne de procédure : **une dette non soldée
avant la fin de la session est une perte sèche.** Le fil du 20260910 a écrit
quatre modules, relevé leurs empreintes, déclaré leur voie, et n'a rien poussé.

**Ce qui les sauve est l'asymétrie d'A-343** : leur sortie est au coffre.
`livrables/releve_epreuve_EP3.tsv` et son `.md` sont versés, lisibles, et font
spécification exécutable — c'est exactement ce qui avait rendu sûre la
réécriture d'`articles_ouverts_plf.py`. Ils passent aux manquants avec ce motif,
et non comme une perte muette.

*Règle qui en sort, et elle durcit A-394* : **un fil Cowork qui écrit une pièce
d'appareil livre son paquet de versement avant de clore**, ou il a écrit pour
rien. La déclarer au registre ne suffit pas : le registre survit, le code non.

### Deux documents du 20260910 seraient morts au prochain rejeu — 20260911

**Sorti en portant les entrées à la table curée.** Le fil du 20260910 avait
écrit, et il l'avait bien fait : *« les deux documents se portent à la table
dans le fil qui les produit »*. **Son édition de `generer_index.py` est morte
avec son conteneur.** Seul l'index du coffre portait encore
`livrables/releve_epreuve_EP3.tsv` et son `.md` ; le premier `make reindex` les
aurait dé-déclarés en silence.

C'est A-386 par un troisième chemin. Les deux entrées sont reportées à
`generer_index.py` et leur famille à `generer_carte.py`.

*Ce que le cas ajoute, et qui n'était pas dit* : **porter à la table curée ne
met à l'abri que si la table est poussée.** Un artefact déclaré dans une table
qui vit dans un conteneur est exactement aussi fragile qu'un artefact déclaré
nulle part.

### L'épreuve validée est une pièce jointe, pas un manquant — 20260911

**Tranché par Claude au titre d'A-23, après un faux départ.** Le PDF de
l'épreuve — 2 759 475 octets — a d'abord été porté aux manquants. `I2` l'a
sorti : présent au dépôt, déclaré nulle part parmi les artefacts. Le contrôle
avait raison. Ce n'est pas une pièce perdue, c'est **un input que l'auteur
détient** : même régime que les classeurs et que les deux épreuves précédentes
— le texte va au coffre, le binaire non, et la pièce rentre par pièce jointe du
fil qui rejoue l'extraction.

Elle rejoint `SOURCES_JOINTES`, voie `piece_jointe`, `restaurable: false`, avec
son SHA écrit. **Rien n'est dû à l'auteur pour autant**, et le fil qui a d'abord
écrit l'inverse se corrige ici : le texte versé fait foi seul, il est prouvé et
il se restaure par copie d'octets. Le PDF ne sert qu'à **rejouer** l'extraction
si `texte_livre.py` change — ce qui, le livre étant fini, ne se produira pas de
soi-même. Il rentre donc par pièce jointe du fil qui en aurait besoin, comme les
classeurs, et comme les deux épreuves précédentes, qui n'ont jamais été jointes.

*Ce que la faute enseigne* : déclarer une source pour qu'un renvoi résolve est
juste ; en tirer une demande à l'auteur ne l'est pas. **Une pièce déclarée
`piece_jointe` n'est pas une pièce attendue** — c'est une pièce dont on sait où
elle est le jour où quelqu'un en a besoin.

### Trois contrôles cassaient `make controle` au lieu de se déclarer absents — 20260911

**Constaté en jouant la chaîne, et c'est A-348 par l'autre bout.** A-348 disait
qu'un manquant qui ne casse rien ne se déclare pas tout seul. Ici l'inverse :
`controle_chiffres`, `controle_hypotheses` et `controle_apports` étaient appelés
sans garde. Un fil qui ne déplie pas le proto Données ou le manuscrit — c'est
le cas de tous les fils d'appareil — recevait une trace d'exception et
`make controle` en erreur, alors que neuf autres contrôles étaient passés.

Les trois reçoivent la garde que les six autres avaient déjà, et disent
l'absence au lieu de rompre. **`make controle` sort désormais à zéro sur un
périmètre partiel** — 0 anomalie bloquante, 0 échec, 13 skills contrôlées.
Un quatrième est ajouté, qui rejoue les six contrôles du texte du livre quand
l'épreuve est jointe.

*Écarté* : jouer les trois sans garde et lire la sortie à l'œil. Un contrôle qui
casse la chaîne est un contrôle qu'on finit par ne plus jouer.

### Quatre pièces sont dues au dépôt, et le paquet est prêt — 20260911

**Relevé à `coffre.py dette`, contre le clone.**

```
D1  appareil/generer_index.py          strate 1 dédoublée, EP3 et texte du livre portés
D1  appareil/generer_carte.py          familles du livre, de l'épreuve et des relevés EP3
D1  appareil/rendre_releve_epreuve.py  la note 124 est fautive, le chiffre ne l'est pas
D1  Makefile                           règle du texte du livre, gardes des trois contrôles
D2  appareil/texte_livre.py            pièce neuve
```

`D3` à zéro. C'est le régime permanent d'A-394 — et, cette fois, le paquet est
parti avec le fil plutôt que de mourir avec lui.

### Le push est fait, et il est contrôlé sur pièce — 20260911

**Relevé sur un clone frais, non hérité du récit.** Branche
`chantier-livre-20260911`, commit `1e9a387`, fusionné dans `main` au commit
`788a38d063842eb7b6414545132567c352bf61de`.

Le clone dit quatre choses, et les quatre se recomptent :

- **`HEAD` est bien `788a38d0`** ;
- **cinq chemins touchés sous `chantier/`** — quatre modifiés, un créé, zéro
  supprimé, exactement ce que le manifeste prescrivait ;
- **le diff hors `chantier/` est vide** — la garde qu'A-395 avait posée en
  arbitrant la sous-racine tient une fois de plus ;
- **les cinq empreintes du clone concordent avec le manifeste livré**, à
  l'octet.

`coffre.py dette` sort alors **`D1`, `D2` et `D3` à zéro**, 85 pièces identiques
au clone, et `make restauration` sort **`R1` à `R6` à zéro**. `R6` à zéro dit que
plus aucune pièce d'appareil ne vit dans le seul conteneur.

*Ce que la journée aura prouvé par ses deux bouts* : le fil du 20260910 a écrit
quatre modules et ne les a pas poussés — ils sont perdus ; celui-ci a livré son
paquet avant de clore — sa dette est soldée en une heure. **La différence n'est
pas la qualité du code, c'est l'ordre des gestes.**


## Questions ouvertes, non tranchées

- **La table d'équivalence légistique** (A-362) — trois familles où
  l'administration et la skill écrivent le même droit avec deux verbes :
  grouper ou séparer, supprimer ou abroger une subdivision, compléter ou insérer
  après le dernier alinéa. La neutraliser fait passer le taux d'opération de
  32 % à 71 %. C'est un jugement de fond, il revient à l'auteur, et les deux
  taux se publient tant qu'il n'est pas rendu.
- **La saturation du coffre** — ~~ouverte~~ **fermée le 20260910** : l'appareil
  entier est au dépôt, les douze pièces dues sont poussées (fusion `31896bb5`),
  et la jauge relevée à `project_info` est de **1 023 183 sur 2 000 000, marge
  976 817**. Deux libérations, 623 934 puis 367 490 jetons, sans perte de
  contenu. ~~La dette d'appareil d'A-396~~ **est comblée et prouvée sur le clone
  seul**, `R1` à `R5` à zéro sur 162 artefacts. **Ce qui reste ouvert est la
  rotation** des fichiers qui croissent — `arbitrages.md`, `journal.md`,
  `empreintes.json` —, qui se fait entièrement au coffre et n'a pas de voie vers
  le dépôt. Historique conservé : desserrée le 20260904, revenue depuis. Relevée à
  `project_info` le 20260907 à l'ouverture du fil de maintenance : **la marge est
  de 62 541 jetons**, contre 169 525 trois jours plus tôt. Deux candidats
  d'A-346 restent, `notes_manuscrit.json` et les quatre dérivés HTML ; l'identité
  au rejeu du premier **est désormais prouvée** — `extraire_notes.py` rejoué sur
  le manuscrit restauré redonne le référentiel à l'octet, `a6a07a73…` — et A-392
  ajoute un motif aux quatre dérivés : trois d'entre eux étaient en retard au
  coffre sans que rien ne le dise. Rappel de la contrainte qui commande l'ordre
  des opérations : un remplacement n'est pas crédité de la place que l'ancienne
  version libère, donc une grosse pièce se supprime avant de se réécrire.
- **Trois emplois de mots proscrits dans les livrables diffusables** (A-390),
  qui sont de fond et non de mécanique. « La gratuité » en vedette de perte, où
  la charge tient à la position et non à la phrase — galerie et site.
  « L'instruction gratuite des jeunes Français » au manifeste, emploi
  affirmatif. « Les fonctionnaires » dans l'énumération des boucs émissaires, où
  le substitut inverserait le sens. Le contrôle les sort ; il ne les corrige pas.
- **La présentation des sept compétences internes.** Leurs 223 renvois au corpus
  sont légitimes — elles sont internes par arbitrage —, et elles n'ont jamais été
  relues comme des documents. Aucun contrôle ne mesure cela, et le point de
  vérité d'une skill est la skill enregistrée (A-269) : la reprise passe par
  l'auteur.
- **La structure de production** — porter sur chaque brique du chantier : fait,
  à faire, réemployable, découpable. En cours avec l'auteur.
- **`Releve_affecte`** — reconstructible depuis le manuscrit et les `membres` du
  `REF_doctrine`, ou à retirer des trois skills qui l'appellent. Non établi.
- **La pension de base du livre imprimé** (20260911) — ~~ouverte~~ **fermée le
  jour même, tranchée par l'auteur** : *« c'est 1 100, la note est
  grammaticalement fautive. »* Le corps de la p. 105 dit juste ; c'est la note
  124 qui se lit comme une addition — « le socle contributif forme avec l'aide
  fondamentale une pension de retraite de base » — quand l'aide fondamentale est
  une composante du 1 100 et non un terme qui s'y ajoute. **Aucun chiffre du
  corpus ne bouge.** Le contrôle qui sortait « faux de 550 €/mois » mesurait la
  grammaire de la note et non un écart de chiffre : corrigé au module. La note
  part à l'impression telle quelle, et elle ne se cite pas pour dériver la
  pension de base.
- **La date du bon à tirer de l'essai**, qui borne le contrôle arithmétique du
  livre. ~~ouverte~~ **L'épreuve validée est celle du 10/09/2026**, validée par
  l'auteur le 20260911 ; son SHA est à l'index et le texte au coffre.
- **Le manifeste et le document de présentation au public** — deux livrables, ou
  un seul dont le manifeste est la version courte.
- **Les instructions permanentes du projet.** Elles portent encore l'ancienne
  feuille de route. `methode/feuille_de_route.md` est écrit pour les remplacer ;
  Claude n'a pas la main dessus.

---

## 20260910 — La relecture d'une épreuve contre l'épreuve relue

*Fil de production, ouvert et clos le 20260910. Il n'a rien corrigé, rien
réécrit, et n'a tranché aucun écart de fond. Entrées titrées et datées, sans
numéro — A-282.*

### La référence s'établit par inspection de ce qui est joint, et c'est l'épreuve annotée — 20260910

**Tranché par Claude au titre d'A-23.** Le fil pose trois formes possibles pour
« la seconde épreuve relue » et interdit de la demander : elle s'établit sur
pièce. L'inspection tranche. `livrables/releve_epreuve_EP2.tsv` ne porte
**aucune colonne de décision** — page, flux, classe, motif, ancienneté, ancre,
les deux versions, et rien d'autre : ce n'est pas un relevé arbitré. Le PDF de
l'EP2, lui, porte **261 surlignages annotés**, tous de la même main, chacun
avec un commentaire non vide.

**C'est donc l'épreuve annotée qui fait foi**, et la colonne de mandat se
remplit. Le relevé du 20260908 reste au dossier comme antériorité, non comme
demande.

*Ce que l'extraction a coûté, et qui vaut pour la prochaine* : un surlignage
couvre rarement un mot entier. Sur les 261, la plupart couvrent deux ou trois
caractères au point d'insertion — « s, », « e ou », « é t ». Le passage visé se
relève donc à deux échelles, les caractères couverts et **la ou les lignes de
composition qui les portent**, et la seconde échelle n'est pas un confort : six
surlignages n'auraient eu aucun passage visé sans elle.

### Le mandat se prouve, et la preuve se déclare avec le verdict — 20260910

**Tranché par Claude au titre d'A-23, et c'est la décision qui tient tout le
relevé.** Le fil interdit de rien supposer sur l'intention : un écart n'est
`porté` que contre une correction écrite. Mais toutes les demandes ne se
vérifient pas de la même façon, et un taux qui mélangerait les niveaux de
preuve mentirait sans qu'on le voie.

Quatre preuves, et le relevé donne la sienne à chaque verdict :

| preuve | ce qu'elle établit |
|---|---|
| `texte` | l'épreuve nouvelle porte, jeton pour jeton, le texte demandé |
| `suppression` | le jeton visé est du côté relu et n'est plus du côté neuf |
| `alinéa` | la coupe de paragraphe demandée est là où elle n'était pas |
| `place` | quelque chose a bougé à l'endroit visé, sans que la conformité se tranche mécaniquement |

**`place` n'est pas une preuve au même titre que les trois autres**, et le
document le dit avant de donner ses taux. Elle couvre les déplacements — « je
mettrais cette phrase en fin de paragraphe » — et les questions ouvertes, où
la demande n'énonce pas de texte à comparer. Sur 215 corrections portées, 132
le sont par `texte`, 46 par `suppression`, 37 par `place`.

*Écarté* : compter `place` comme un porté plein et n'en rien dire. Un relevé
qui ne distingue pas ses preuves rassure à tort, et c'est la faute du 20260908
par un autre chemin.

### Une demande d'alinéa ne se juge que sur l'alinéa — 20260910

**Tranché par Claude au titre d'A-23.** Dix-sept demandes portent sur une coupe
de paragraphe. Jugées une par une, cinq sortaient `porté de travers` — parce
qu'un texte voisin avait bougé sur la même ligne, pour une autre demande. C'est
un verdict faux : le voisinage n'est pas la demande.

Elles se jugent donc **sur la suite des ouvertures d'alinéa, comparée d'un
bloc**. 365 ouvertures à l'épreuve relue, 365 à la nouvelle, et les deux suites
se superposent mot pour mot — la seule divergence est un mot changé *à
l'intérieur* d'une ouverture, non une coupe déplacée. **Pas une coupe de
paragraphe n'a bougé dans tout l'ouvrage**, et les dix-sept demandes sont non
portées, toutes.

*Ce que la détection a coûté* : la première ligne d'une page n'est pas un
alinéa. Comptée comme telle, elle ajoutait 130 fausses ouvertures de chaque
côté et fabriquait vingt-neuf divergences qui n'étaient que des reprises de
ligne.

### Le déplacement prime sur l'alinéa, et sa portée est la page — 20260910

**Tranché par Claude au titre d'A-23.** Un même commentaire demande parfois les
deux — « remonter avant "Face aux peurs" puis faire un nouvel alinéa ». Le
mouvement est l'acte principal et l'alinéa sa conséquence : la demande se range
en `déplacement`.

Et une demande de déplacement **porte sur la page entière de l'épreuve relue**,
non sur les trois mots de tolérance qui suffisent partout ailleurs : elle
ordonne un mouvement dont l'autre bout tombe où il veut. Sans cette portée, la
moitié arrivante de chaque déplacement passait pour un changement que personne
n'avait demandé.

### Un passage retiré ici et rendu là-bas est un seul écart — 20260910

**Tranché par Claude au titre d'A-23.** Le diff rend un déplacement en deux
temps : un retrait, un ajout. Comptés séparément, ils font une perte et un
ajout de fond, et l'ajout — loin de la demande qui l'a ordonné — passe pour
gratuit. Les deux se recollent quand leurs textes se ressemblent à plus de
0,86, et le recollement porte les deux pages. Au-delà de 0,97 la pièce est
déplacée sans retouche : elle se compte en `forme`.

*Mesuré* : huit écarts de moins, dont sept qui auraient grossi la colonne des
non demandés.

### `autojunk` de difflib fausse silencieusement toute comparaison de textes longs — 20260910

**Constaté au débogage, et c'est un piège d'outil, pas une décision.** Au-delà
de deux cents caractères, `SequenceMatcher` déclare « junk » les caractères
fréquents et rend une ressemblance **quasi nulle entre deux textes
identiques** : 0,013 sur deux notes de fin qui ne diffèrent que par la place
d'un numéro. Rien ne l'annonce, et le résultat a l'air d'un vrai écart.

**Toute comparaison de chaînes de ce corpus se fait `autojunk=False`.** Les
modules du 20260908 le faisaient sur les suites de mots et l'omettaient sur les
chaînes dépouillées.

### Un contrôle qui ne joue pas rassure autant qu'un contrôle qui passe — 20260910

**Tranché par Claude au titre d'A-23, et c'est la suite directe de la règle du
référent.** Trois des vingt et une grandeurs du corpus sortaient
« introuvables » de l'épreuve nouvelle. Aucune n'avait bougé : une césure de
composition — « 77 cen-times » — et une virgule que l'auteur avait lui-même
demandé de déplacer suffisaient à faire échouer le libellé.

Un contrôle non joué ne sort ni `juste` ni `faux` : il disparaît, et le compte
final a l'air sain. **Le relevé des valeurs se fait donc sur un texte dont les
césures sont recollées, et chaque libellé se cherche une seconde fois sur le
même texte privé de ses virgules.** Le relâchement se déclare valeur par
valeur. Vingt et une grandeurs sur vingt et une se relèvent ainsi à l'épreuve
relue, vingt sur vingt et une à la nouvelle — la vingt et unième a perdu un mot
de son libellé, pas sa valeur.

*Ce qui n'a pas été fait, et pourquoi* : les libellés de
`rendre_releve_epreuve.py` ne sont pas touchés. Ils sont justes ; c'est le
texte qui leur résistait.

### La table d'un nombre en lettres se refait, faute d'avoir été versée — 20260910

**Constaté.** L'arbitrage du 20260908 pose qu'un nombre écrit en lettres porte
la même valeur qu'en chiffres, et que le passage de l'un à l'autre est une
coquille. La table qui servait cette règle **n'est ni dans
`relever_ecarts_epreuve.py` ni dans `rendre_releve_epreuve.py`** : elle vivait
dans la part non versée du fil. Sans elle, « deux pourcents » devenu « 2 % »
sortait en écart de fond.

Elle est refaite dans le module neuf, avec les bornes du 20260908 — « un »,
« une », « cent » et « mille » ne comptent pour un nombre que dans un composé.

### L'appareil ne se réécrit pas : quatre modules neufs, aucune retouche des deux prouvés — 20260910

**Tranché par Claude au titre d'A-23.** Les deux modules du relevé d'épreuve
comparent une épreuve au manuscrit et le font bien ; ce fil compare une épreuve
à une épreuve, sur une référence qui n'existait pas. Les retoucher pour deux
usages aurait mis en risque celui qui est prouvé.

Quatre pièces naissent — `flux_epreuve.py`, `relever_mandat_epreuve.py`,
`valeurs_epreuve_relachees.py`, `rendre_releve_mandat.py` — et elles
**réemploient** les fonctions des deux anciennes : normalisation, classement,
groupement, appariement des notes, libellés des grandeurs, identités du
contrôle. Deux pièces existantes changent, et seulement pour déclarer les
nouvelles : `generer_index.py` et `generer_carte.py`.

**Six pièces sont dues au dépôt** — `D1` deux, `D2` quatre. C'est A-394, et
`R6` les compte sans bloquer : un fil Cowork ne pousse pas.

### Les deux documents se portent à la table dans le fil qui les produit — 20260910

**Prescrit par le fil, et exécuté.** `livrables/releve_epreuve_EP3.tsv` et son
`.md` sont à `generer_index.py` et à `generer_carte.py` **avant** d'être
versés, en `derive`, `coffre: true`, famille `grilles`. Le fil du 20260908 les
avait versés sans les déclarer et l'avait constaté le lendemain ; ici la
déclaration précède le versement.

La table des matières se compte en `forme` et ne se compare pas : elle n'a pas
de vis-à-vis, elle suit les intitulés du corps. Un intitulé de chapitre qui
gagne « par an » à la page 83 le gagne à la page 179, et c'est une conséquence,
pas un écart.

### Les trois points dus au bon à tirer sont soldés — 20260910

**Rendu sur pièce, et le détail est au document.**

- **La page 105 n'est pas réparée.** L'épreuve nouvelle imprime mot pour mot ce
  que la précédente imprimait ; la note 124 ne bouge pas non plus ; le corps
  contredit toujours sa note et **l'écart vaut 550 euros par mois et par
  retraité**. Ce que ce fil ajoute au constat du 20260908 : **aucune correction
  n'avait été demandée à cet endroit**. Ce n'est donc ni un `non porté` ni un
  `non demandé` — rien n'a bougé et rien n'avait été écrit. Le contrôle
  arithmétique le relève seul, et il sort `faux` sur les deux épreuves.
- **Les deux césures sont tranchées.** P. 40, la nouvelle épreuve porte
  « sous-directeur » entier sur une ligne, trait d'union compris : la coupe
  était une césure de composition. P. 147, les deux épreuves coupent au même
  endroit et la coupe ne dit rien — mais « Cross-Country Heterogeneity » tient
  d'un seul tenant sur la même ligne du même titre, trait d'union compris. La
  référence écrit ses composés anglais avec le trait d'union, et
  « Cross-Sectional » le porte comme « Cross-Country ».
- **La page 142 est réparée, et comme l'auteur l'a demandée.** « la moitié des
  236 milliards d'euros par an d'économie sera déjà réalisée et restituée » :
  le sens du manuscrit est rétabli, la grandeur reste explicite, et « la
  seconde moitié des économies », deux paragraphes plus loin, ne la contredit
  plus.

### La phrase du bon à tirer ne peut pas s'écrire, et ce qui peut s'écrire à sa place — 20260910

**Rendu, et c'est la sortie du fil.** *« La troisième épreuve porte les
corrections demandées et n'en porte pas d'autres »* échoue sur ses deux
moitiés.

Sur la première : 43 des 261 corrections ne sont pas portées et 3 le sont
autrement que demandé. **Les non portées ne sont pas dispersées, elles font
deux blocs homogènes** — les dix-sept demandes de coupe de paragraphe, toutes ;
et vingt virgules à retirer, dont seize sous la même question, « abusif ? ».
Ce ne sont pas des oublis épars : ce sont deux consignes entières qui ne sont
pas arrivées jusqu'à la composition.

Sur la seconde : 12 écarts sont apparus sans demande écrite, dont **trois
seulement touchent la rédaction ou un renvoi** — « des établissements » devenu
« les » p. 125, « le citoyen » ajouté p. 129, et le renvoi interne de la note
133 passé de la note 135 à la note 137. Ce dernier **répare** : la note 135 est
un rapport de la Cour des comptes quand la phrase annonce « d'après les données
de l'OCDE », et la note 137 est l'OCDE. Personne ne l'avait demandé.

*Ce qui s'écrit à la place* : **la composition ne réécrit plus.** 572 écarts
étaient apparus hors du manuscrit entre la première et la deuxième épreuve ; il
y en a 12 entre la deuxième et la troisième. Ce qui reste ouvert au bon à tirer
n'est plus une dérive de la composition, c'est une liste d'arbitrages, et elle
revient à l'auteur.

## 20260910 — Le dépôt porte l'appareil entier, et l'empreinte cesse de mentir

*Suite du fil de production sur l'appareil, sur le push des douze pièces. Il n'a
touché ni doctrine, ni skill, ni livrable. Entrées titrées et datées, sans
numéro — A-282.*

### La dette est refermée, et l'appareil du dépôt est celui du corpus — 20260910

**Second push, contrôlé sur pièce.** Les quatre pièces corrigées le matin sont
au dépôt : commit `167c53e`, fusionné dans `main` au commit
`9bf67442edaff3b3b00f80666dd90b0eecd870c3`. **Diff hors `chantier/` vide**,
quatre chemins touchés, quatre modifiés, zéro créé, zéro supprimé.

`coffre.py dette` : **`D1`, `D2` et `D3` à zéro**, 84 pièces identiques au clone.
*« Rien n'est dû au dépôt : le clone porte l'appareil à l'octet. »*

`make restauration` : **`R1` à `R6` à zéro**, 162 artefacts attendus, 162
présents. **`R6` à zéro est le chiffre neuf** : plus aucune pièce d'appareil ne
vit dans le seul conteneur, et l'empreinte du coffre décrit exactement ce que le
clone porte.

**La restauration à blanc finale, sur le clone seul** : 84 fichiers du clone,
index amorcé du transcript, 78 documents du coffre, **`R1` à `R6` à zéro**. La
preuve externe du verbatim tient — `extraire_notes.py` rejoué redonne le
référentiel des notes à l'octet, 59 142 o. `make index` à zéro anomalie,
`make controle` code de retour nul, `make generateurs` zéro échec bloquant.

*Ce que le cycle complet a coûté, et il vaut d'être écrit* : **deux allers-retours
Cowork ↔ claude.ai/code** pour une seule correction d'appareil. Le premier porte
le fond, le second porte ce que le premier a rendu nécessaire — vider
`COFFRE_DOCUMENT`, relever l'empreinte au clone, distinguer `R6`. **C'est le prix
d'A-394, et il est structurel** : le fil qui corrige ne peut pas pousser, et
corriger crée une dette que seul un autre fil solde. *Un fil d'appareil se pense
donc en un seul aller-retour : ce qui se corrige, se corrige d'un bloc.*

*Relevé au passage, et c'est un défaut du tuyau* : deux fois sur douze, un fil
auxiliaire chargé de lire a rendu un résumé au lieu de sa ligne de compte. **Cela
n'a rien coûté** — le transcript porte les lectures, pas la réponse —, et c'est
justement ce qui rend la voie robuste. *Un tuyau se juge à ce qu'il a lu, jamais
à ce qu'il dit.*

### Le push est fait, et il est contrôlé sur pièce — 20260910

**Relevé sur le clone, non hérité du récit.** Le fil claude.ai/code a poussé les
douze pièces : commit `6cc1b99`, fusionné dans `main` au commit
`31896bb5f1896057aafc8e3e2c8335df04f1a6fb`.

Le clone frais dit trois choses, et les trois se recomptent :

- **`HEAD` est bien `31896bb5`** ;
- **le diff hors `chantier/` est vide** — aucun fichier du dépôt de droit n'a
  bougé, ce qui est la garde qu'A-395 avait posée en arbitrant la sous-racine ;
- **douze chemins touchés sous `chantier/`, huit modifiés et quatre créés, zéro
  supprimé** — exactement ce que le manifeste prescrivait.

`coffre.py dette` sort alors **`D1` à zéro et `D2` à zéro**, 80 pièces
identiques au clone. **La dette d'A-396 est fermée sur pièce**, et non sur
l'affirmation du fil qui l'a comblée.

### Les quatre pièces quittent le coffre, prouvées d'abord — 20260910

**Exécuté dans l'ordre d'A-357 : prouver, puis supprimer.** Les quatre pièces de
`D3` ont été comparées au clone **et** à leur empreinte avant tout retrait :

| pièce | octets | verdict |
|---|---|---|
| `referentiels/redaction_plf.json` | 848 687 | identique, clone et empreinte |
| `referentiels/redaction_plfss.json` | 351 968 | identique, clone et empreinte |
| `appareil/reappliquer.py` | 3 587 | identique, clone et empreinte |
| `appareil/cas_disposition.py` | 5 965 | identique, clone et empreinte |

Puis `COFFRE_DOCUMENT` a été vidée, l'index rejoué — **84 artefacts de voie
`depot` au lieu de 80** —, et les quatre documents supprimés du coffre.

**Mesuré à `project_info`, avant et après, dans son unité** : la jauge passe de
**1 390 673 à 1 023 183** sur 2 000 000. **367 490 jetons rendus**, pour une
marge qui passe de 609 327 à **976 817**. Le coffre passe de 87 à **83
documents**. C'est la seconde plus grosse libération du corpus, après les
623 934 d'A-395, et elle ne perd aucun contenu.

### `COFFRE_DOCUMENT` est vidée et elle reste — 20260910

**Tranché par Claude au titre d'A-23.** La table n'a plus d'entrée : les deux
motifs qui la peuplaient sont morts. Les deux référentiels de rédaction y
étaient depuis A-349 parce qu'une pièce plus grosse que l'archive ne s'y
repliait pas sans rendre sa réécriture impossible ; **il n'y a plus d'archive**.
Les deux modules de la réapplication y étaient parce que le fil qui les a écrits
n'avait pas replié le coffre ; ils sont au dépôt.

**Elle reste vide plutôt que d'être retirée, et le motif est structurel** : le
cas revient à chaque fois qu'un fil Cowork écrit une pièce d'appareil, puisqu'il
ne peut pas la pousser (A-393). Elle vit alors au coffre comme document, se
déclare ici, et `coffre.py dette` la réclame en `D3` jusqu'à ce qu'un fil
claude.ai/code la porte. *Retirer la table obligerait à la réinventer au premier
cas, et c'est exactement ce qu'A-349 dit d'une table d'exception.*

### L'empreinte d'une pièce de voie `depot` se relève au clone, jamais au dépôt courant — 20260910

**Tranché par Claude au titre d'A-23, et c'est la correction qui compte le plus
de cette journée.** Elle a été trouvée en jouant la procédure, non en la
relisant.

**Le défaut.** `empreintes.py` relevait toute empreinte au dépôt courant. Un fil
Cowork qui corrige une pièce de l'appareil **ne peut pas la pousser** ; relever
son empreinte ici écrivait donc au coffre **la référence d'un fichier qui ne vit
que dans un conteneur éphémère**. La session suivante clone, reçoit l'autre
version, et sort un `R1` qui n'est pas un faux. **C'est A-392 par l'autre bout** :
là, un dérivé versé qu'aucun fil ne reversait faisait mentir le coffre ; ici,
c'est l'empreinte qui décrit un état qu'aucune surface ne porte.

**La règle, et elle est générale** : *une empreinte ne décrit jamais un état
qu'aucune surface permanente ne porte.* D'où, pour la voie `depot`, le relevé
**au clone**, qui est ce que la session suivante recevra. Sans clone, l'empreinte
**ne se touche pas** — l'ancienne vaut, et le module le dit au lieu de deviner.
Pour la voie `coffre`, elle se relève au dépôt courant, qui est ce que le fil
verse : les deux voies ne sont pas symétriques, et le motif est que l'une se
pousse depuis ici et l'autre non.

*Ce que la correction a coûté et ce qu'elle achète* : le clone devient un
argument de `make coffre`, et sans lui la cible le dit et continue, comme toute
règle qui dépend d'une pièce absente. En échange, **une restauration à blanc sur
le clone seul sort à zéro**, ce qu'elle ne pouvait pas faire avant.

### `R6` — une dette d'appareil n'est pas un faux, et elle sort de `R1` — 20260910

**Tranché par Claude au titre d'A-23, dans le même geste.** Une fois les
empreintes relevées au clone, la pièce corrigée ici et non poussée diverge de son
empreinte **par construction**. La compter en `R1` faisait échouer
`make restauration` à tout fil qui corrige l'appareil — c'est-à-dire à sa propre
clôture.

Le départage est mécanique et il demande le clone :

- la pièce diverge de l'empreinte **et du clone** → elle a été éditée ici et non
  poussée. **`R6`**, non bloquant, avec renvoi à `coffre.py dette`.
- la pièce diverge de l'empreinte **et concorde avec le clone** → c'est le clone
  qui diverge, donc le dépôt est en retard ou l'empreinte a été relevée sur autre
  chose. **`R1`**, bloquant, et c'est le cas qui compte.
- **sans clone, toute divergence de voie `depot` reste en `R1`.** Le
  comportement prudent est celui qui bloque.

*Écarté* : sortir la voie `depot` de `R1` en bloc. Cela aurait rendu invisible un
dépôt en retard, qui est précisément l'accident qu'A-392 a payé.

### La restauration à blanc passe sur le clone seul, sans aucune pièce portée à la main — 20260910

**Éprouvé, dans un répertoire vierge et hors du dépôt, avec l'appareil du clone
et lui seul.** C'est le test que la passe 2 du 20260909 ne pouvait pas faire,
faute du push.

```
git clone … droit && cp -r droit/chantier/. .      84 fichiers
python3 appareil/restaurer.py amorce .             index, 98 330 o
python3 restaurer.py ../methode/index.json ..      78 documents du coffre
make restauration
```

| verdict | compte |
|---|---|
| artefacts attendus | **162** — 78 par le coffre, 84 par le dépôt |
| présents au dépôt | **162** |
| `R1` · `R2` · `R3` · `R4` · `R5` | **0 · 0 · 0 · 0 · 0** |

**Aucune pièce n'a été portée à la main, et les deux gros référentiels ne
demandent plus de `cp`** : ils viennent du clone. **La voie 1 n'est plus sur le
chemin critique de l'ouverture.**

**La preuve externe du verbatim tient** : `extraire_notes.py` rejoué sur le
manuscrit restauré redonne `referentiels/notes_manuscrit.json` **identique à
l'octet** — `a6a07a73…`, 59 142 o. Et `make index` dans ce dépôt vierge sort
**zéro anomalie bloquante**, `I2` à `I5` à zéro.

*Un `R1` s'est présenté au premier essai, et il n'était pas un faux* : trois
documents de `methode/` — journal, registre, prompt de fil — sortaient à leur
version d'avant le versement du jour. **C'est A-313 mot pour mot** : le
transcript porte l'état d'avant, pas l'état d'après, et il faut relire le coffre
après avoir versé. Relus par un fil auxiliaire, les trois concordent et le relevé
retombe à zéro.

### Quatre pièces sont dues au dépôt, et c'est le régime permanent — 20260910

**Relevé à `coffre.py dette`, contre le clone.** Corriger l'appareil depuis
Cowork crée mécaniquement une dette, puisque le même geste ne peut pas la
pousser. Les quatre de ce jour :

```
appareil/generer_index.py           COFFRE_DOCUMENT vidée
appareil/empreintes.py              relevé au clone pour la voie `depot`
appareil/controle_restauration.py   verdict R6
Makefile                            le clone passé aux deux contrôles
```

**Ce n'est pas un défaut du fil, c'est la forme que prend A-394** : aucune
surface ne voit les deux bouts. Le corpus le porte désormais sans mentir — `R6`
le compte sans bloquer, `D1` le réclame, et l'empreinte reste celle du clone.
*Le seul régime à éviter est celui d'hier : une empreinte relevée sur une pièce
que rien ne porte.*

### `V2` et `V5` ne se mesurent pas sur le même dépôt — 20260910

**Relevé sur deux passages du même balayage, mêmes entrées.** `make generateurs`
a sorti `V5` à **6** au premier passage et à **0** au second. `V2` avait fait
l'inverse la veille — 0 quand le fichier existait, 1 sur un dépôt vierge.

**Les deux verdicts ne se lisent donc pas au même endroit**, et c'est mécanique :
`V2` demande qu'une cible n'ait pas de règle, ce que `make` ne dit que si le
fichier est absent ; `V5` compare le rejeu au fichier présent, ce qui n'a de sens
que si le fichier était à jour. *La cause de l'écart de 6 est déduite et non
relevée — les dérivés que le premier passage venait de régénérer —, et elle
s'inscrit comme telle.*

**Règle qui en sort** : `V2` se mesure sur un dépôt vierge ou après `make
propre` ; `V5` sur un dépôt déjà régénéré. Un balayage joué une seule fois ne
peut pas dire les deux.

---

## 20260909 — La dette d'A-396 est comblée, et la voie de restauration devient un champ

*Fil de production sur l'appareil, ouvert et clos le 20260909 après le fil de
conversation qui a versé l'archive au dépôt. Il n'a touché ni doctrine, ni skill,
ni livrable. Entrées titrées et datées, sans numéro — A-282.*

### La voie de restauration est un champ de l'index, et elle cesse d'être déductible du rang — 20260909

**Tranché par Claude au titre d'A-23.** Jusqu'au 20260909, l'appartenance d'un
artefact à l'archive technique se déduisait de son rang : `appareil` ou
`referentiel` valait « replié dans `technique/coffre.txt` ». Le rang ne dit plus
où la pièce vit, puisque le même rang couvre désormais trois cas — au dépôt sous
`chantier/`, au coffre comme document, ou nulle part.

**L'index porte donc un champ `voie`**, à quatre valeurs et aucune cinquième :

| voie | ce qui la rend | comment |
|---|---|---|
| `depot` | le clone du dépôt | `git clone` puis `cp -r droit/chantier/. .` |
| `coffre` | le coffre | texte au transcript, ou fichier local par `cp` |
| `piece_jointe` | personne — l'auteur la rejoint | aucune |
| `hors_coffre` | rien de l'extérieur | `make` la refait |

Et **`chemin_coffre` donne où la pièce se lit sur sa voie** : son chemin au
coffre, un chemin préfixé de racine, ou son chemin dans le dépôt sous
`chantier/`. Les deux formes qu'A-396 proposait sont donc prises ensemble, et
c'est le seul choix qui laisse `restaurer.py` garder une clé unique par pièce.

*Écarté* : mettre `chemin_coffre` à `null` pour la voie `depot`. Le module de
restauration en fait une clé de dictionnaire, et deux `null` se seraient
écrasés. *Écarté aussi* : passer `coffre: false` sur les quatre-vingts. Le champ
`coffre` ne dit pas le lieu, il dit la durabilité — qu'une pièce survive aux
sessions par une surface permanente —, et le basculer aurait fait sortir
l'appareil entier des empreintes et des attendus de restauration.

**Le bloc `archives` de l'index disparaît avec l'archive.** Le bloc **`depot`**
le remplace, et il porte plus que ce que l'ancien portait : le nom du dépôt, la
branche, la sous-racine, **la commande de clone en clair**, l'état de l'écriture,
les quatre-vingts chemins rendus, et ceux des pièces de l'appareil qui sont
encore au coffre comme documents. *Un fil qui ouvre demain y lit tout ce qu'il
lui faut sans avoir à connaître A-395.*

### `coffre.py` cesse de plier, et `plier` est retiré plutôt que gardé — 20260909

**Tranché par Claude au titre d'A-23.** Le module pliait la couche technique en
une archive unique que `make coffre` versait au coffre. Cette archive n'existe
plus. **Garder `plier` aurait été pire qu'inutile** : un fil l'aurait joué,
aurait vu une archive apparaître dans `coffre/`, et aurait cru avoir versé
quelque chose. C'est A-364 par un autre chemin — un dérivé produit que personne
ne pense à porter.

`deplier` **reste**, et le motif se dit : c'est le seul lecteur du format, et le
retirer rendrait illisible une archive qui resurgirait d'un transcript ou d'une
sauvegarde. Il ne sert plus à l'ouverture de session.

**Un mode naît, `dette`.** Il compare chaque artefact de voie `depot` au clone,
octet par octet, et sort trois verdicts : `D1` les pièces modifiées ici et non
poussées, `D2` celles que le clone ne porte pas, `D3` celles de l'appareil encore
versées au coffre comme documents. **Il ne pousse rien** — l'écriture au dépôt
est fermée depuis Cowork (A-393) — et son code de retour reste nul : une dette
est déclarative, et `make coffre` ne doit pas s'arrêter dessus.

**`make coffre` ne plie donc plus.** Il relève les empreintes, puis il dit ce qui
est dû au dépôt. Sans clone en `../droit`, il le dit et continue, comme les
règles qui dépendent d'une pièce jointe.

### `restaurer.py` rend la main sur la voie `depot`, et il gagne une amorce — 20260909

**Tranché par Claude au titre d'A-23.** Le module ne retenait que les pièces dont
le `chemin_coffre` n'était pas une archive : les quatre-vingts en sortaient parce
qu'elles étaient repliées. Sur le champ `voie`, elles en sortent pour la bonne
raison — **le clone les rend déjà, et un clone est une copie d'octets par
construction**.

**Mais il ne les tait pas.** Il les compte à part, dit combien sont présentes au
dépôt courant, et **imprime la commande de clone** quand il en manque. Les taire
aurait laissé croire que le corpus tient sur le seul transcript, ce qui est faux
depuis A-395 ; les chercher au transcript aurait sorti quatre-vingts absences et
noyé les vraies.

**Et il refuse un index d'avant.** Un index sans champ `voie` décrit une archive
qui n'existe plus : le module le dit et s'arrête, plutôt que de chercher au
transcript des chemins que le coffre ne porte plus.

**L'amorce est la pièce qui manquait à la procédure, et elle manquait depuis le
début.** `methode/index.json` est la table qui dit quoi restaurer, et il est
lui-même un document du coffre : dans un dépôt vierge, `restaurer.py` n'avait
rien pour savoir quoi restaurer, et c'est le dépliage de l'archive qui masquait
le trou. Le mode `amorce` restaure l'index seul, sans index. **C'est la seule
pièce du corpus dont la voie soit connue sans consulter l'index** — elle se lit
au coffre à son propre chemin, et cela ne changera pas.

*Écarté* : régénérer l'index par `make reindex` à l'ouverture. L'index serait
alors celui de la table curée et non celui du coffre, et `make restauration` ne
pourrait plus prouver que les deux concordent — c'est exactement le contrôle
qu'on veut garder.

### Un `R1` ne se lit pas de la même façon selon la voie, et le contrôle le dit — 20260909

**Tranché par Claude au titre d'A-23.** Sur la voie `coffre`, un fichier
divergent est un faux : il a repassé par une chaîne où une recopie peut
normaliser, et il se redemande au coffre. Sur la voie `depot`, **l'octet vient
d'un clone, donc il n'est pas douteux** : ce qui diverge est le clone contre
l'empreinte, et cela veut dire que le dépôt est en retard, ou qu'un fil a versé
des empreintes sans pousser.

Le verdict reste bloquant dans les deux cas — on s'arrête sur un `R1` —, mais le
relevé nomme la voie de chaque divergence et renvoie à `coffre.py dette` pour
départager. *Un contrôle qui bloque sans dire où chercher fait perdre un fil
entier*, et le corpus a déjà payé ce prix trois fois sur des empreintes en
retard.

### Le contrôle de l'index ignore le répertoire personnel du conteneur — 20260909

**Tranché par Claude au titre d'A-23, et c'est A-337 à l'identique.** La racine du
dépôt de cette session **est** le répertoire personnel du conteneur. `I2`
sortait donc à **29 297**, dont 29 295 fichiers de cache d'outils — `.cache`,
`.npm`, `.config`, `.ssh` — et **deux du corpus, invisibles dedans**. A-337 dit
la règle : la procédure que le corpus prescrit ne doit pas casser un contrôle que
le corpus tient. Un contrôle qui crie 29 297 fois ne sert plus à rien.

Les répertoires du conteneur rejoignent les ignorés, avec `epreuve` — l'atelier
d'une restauration à blanc, même régime qu'`eval/` et `machine/` (A-363).
**`I2` retombe à zéro, et le compte du dépôt passe de 29 459 à 162 fichiers.**

### La cible du site nommait une sortie sur deux, et le balayage l'a dit — 20260909

**Sorti de `make generateurs`, verdict `V2`.** `appareil/generer_site.py` écrit
vingt et une pages d'un coup et l'index en déclare deux : l'entrée, qui vaut pour
le dossier, et le manifeste, qui est un livrable diffusable à part. **La règle
n'en nommait qu'une.** `make site/manifeste.html` sortait « no rule » dans un
dépôt vierge, et le manifeste ne se rejouait jamais par `make`.

C'est le défaut exact qu'A-385 a relevé six fois le 20260907, et qu'elle a manqué
ici. La cible nomme désormais ses deux sorties déclarées. **`V2` retombe à zéro,
et le balayage sort à zéro échec bloquant sur ses cinq verdicts.**

*Ce que l'incident enseigne, et qui vaut au-delà* : le balayage ne voyait pas le
défaut sur un dépôt où le fichier existait déjà — `make` répond « rien à faire »
au lieu de « pas de règle ». **Un `V2` ne se mesure que sur un dépôt vierge, ou
après `make propre`.**

### La restauration à blanc est jouée deux fois, et la seconde passe — 20260909

**Éprouvé, non supposé, dans un répertoire vierge et hors du dépôt.**

**Passe 1 — le clone tel que le dépôt le porte aujourd'hui.** Les deux voies
d'ouverture échouent, et c'est la dette d'A-396 en acte : `coffre.py deplier
coffre/coffre.txt` lève `FileNotFoundError`, l'archive n'existant plus ; et
`restaurer.py amorce` n'existe pas dans la version que le clone porte. **Un fil
qui ouvrirait sur le clone seul ne pourrait pas ouvrir.**

**Passe 2 — le clone plus les huit pièces dues, portées à la main comme le push
le fera.** 80 fichiers rendus par le clone, l'index amorcé du transcript
(98 300 o), 82 documents du coffre restaurés — dont les deux référentiels de
rédaction par `cp` du fichier local, voie 1 —, puis `make restauration` :

| verdict | compte |
|---|---|
| artefacts attendus | **162** — 82 par le coffre, 80 par le dépôt |
| présents au dépôt | **162** |
| `R1` divergence | **0** |
| `R2` non restauré | **0** |
| `R3` hors empreinte | **0** |
| `R4` sans empreinte | **0** |
| `R5` dérivé divergent | **0** |

**Le corpus entier remonte du coffre plus le clone, et rien ne diverge.** `R2` à
zéro est le chiffre qui compte : aucune pièce du corpus ne tombe entre les deux
surfaces.

**La preuve externe du verbatim tient, et elle ne passe par aucune empreinte** :
`extraire_notes.py` rejoué sur le manuscrit restauré redonne
`referentiels/notes_manuscrit.json` **identique à l'octet** — `a6a07a73…`,
59 142 o, 141 notes. Et `make index` dans le dépôt vierge sort **zéro anomalie
bloquante**.

*Ce que la passe 2 simule, et il faut l'écrire* : les huit pièces ont été portées
par `cp` depuis le dépôt courant, parce que **l'écriture au dépôt est fermée
depuis Cowork** (A-393). **Tant qu'elles ne sont pas poussées, la passe 1 est
l'état réel** : un fil qui cloner demain reçoit l'appareil d'avant, et la dette se
rouvre entière.

### Douze pièces sont dues au dépôt, et elles se déclarent faute de pouvoir se pousser — 20260909

**Relevé par `coffre.py dette`, mesuré contre le clone et non estimé.**

**Huit pièces modifiées ici et non poussées** — `D1` :

```
appareil/generer_index.py            appareil/empreintes.py
appareil/generer_carte.py            appareil/restaurer.py
appareil/coffre.py                   appareil/controle_restauration.py
appareil/controle_index.py           Makefile
```

**Quatre pièces de l'appareil encore versées au coffre comme documents** — `D3`.
Elles n'étaient pas dans l'archive au moment du versement, donc elles ne sont pas
parties avec elle :

```
referentiels/redaction_plf.json      848 687 o
referentiels/redaction_plfss.json    351 968 o
appareil/reappliquer.py                3 587 o
appareil/cas_disposition.py            5 965 o
```

**Les y porter rendrait de l'ordre de 360 000 jetons de jauge**, au rapport
mesuré d'A-395 — 0,3 jeton par octet. C'est la plus grosse libération encore
disponible, et le motif qui les gardait au coffre est caduc : A-349 les tenait
hors de l'archive parce qu'une pièce plus grosse que la marge ne s'y replie pas,
et **il n'y a plus d'archive à réécrire**.

*Ce que le fil ne fait pas* : pousser. Il déclare, et il s'arrête là.

### Les douze pièces sont livrées en un paquet prouvé, et c'est la seule voie — 20260909

**Fait le 20260909, sur go de l'auteur.** A-394 pose que le transfert passe par un
fichier livré à l'auteur, qui le dépose dans le fil qui écrit : aucune surface ne
voit les deux bouts. Le paquet est livré — `versement_depot_chantier_20260909.zip`,
**259 933 octets**, seize entrées.

Il porte les douze pièces **rangées sous `chantier/`**, de sorte qu'elles se
déposent par-dessus la sous-racine sans qu'aucun chemin ne se décide au
versement, et un `EMPREINTES.txt` qui donne pour chacune son SHA-256, ses octets
et ses lignes. **Les douze concordent avec `methode/empreintes.json`**, et le
dézippage a été comparé au dépôt courant : **12 sur 12 identiques à l'octet.**

*Ce que le manifeste prescrit, et qui n'est pas de commodité* : comparer avant de
fusionner, vérifier que le diff hors `chantier/` est vide, et ne retirer les
quatre pièces de `D3` de `COFFRE_DOCUMENT` **qu'après** leur présence au dépôt —
prouver, puis supprimer du coffre, dans l'ordre d'A-357. Le contrôle d'après est
mécanique : `coffre.py dette` doit sortir `D1`, `D2` et `D3` à zéro.

*Écarté* : livrer les huit et garder les quatre pour plus tard. Le fil
claude.ai/code ne voit pas le coffre, donc un second aller-retour aurait été
nécessaire pour des pièces déjà prêtes.

### Deux référentiels ne reviennent pas du transcript, et la voie 1 n'est pas outillée — 20260909

**Relevé au premier essai.** `restaurer.py` ne moissonne au transcript que ce que
le coffre rend **en texte**. Les deux référentiels de rédaction — 848 ko et
352 ko — reviennent comme **fichiers locaux**, et le module les compte en absents
plutôt que de les taire, ce qui est le bon comportement. Leur restauration s'est
faite par `cp`, et les deux sont **identiques à l'octet** à leur empreinte —
`eec65f01…` et `71119c0f…`.

**C'est la voie 1 de `CLAUDE.md`, et elle reste manuelle.** A-313 la déclarait
déjà « prévue, et manuelle », à reprendre quand un deuxième document franchirait
le seuil. **Ils sont deux depuis le 20260904.** Ce fil ne l'outille pas : le
transcript porte le chemin local que l'appel a rendu, et un module qui le
moissonnerait est un travail d'appareil que la dette du dépôt précède — inutile
d'écrire une pièce de plus qu'on ne peut pas pousser.

### Quatre documents sont au coffre sans être à l'index, et ce fil ne les qualifie pas — 20260909

**Relevé à `project_info`, non déduit.** Le coffre porte 87 documents ; l'index en
déclare 82 par la voie `coffre`, plus une pièce jointe. **Quatre ne sont
déclarés nulle part** :

```
appareil/trois_colonnes_regle_dor.py     20260908
livrables/PPLC_regle_dor_modificative.md 20260908
livrables/Presentation_regle_dor.md      20260908
methode/sas_pplc_regle_dor.md            20260908
```

Ils viennent d'un fil de la règle d'or, versés le 20260908, et **le quatrième est
un sas** — donc il se lit avant d'être absorbé. C'est exactement le cas qu'`I6`
compte, et `I6` ne l'a pas vu : l'inventaire du coffre n'est pas au dépôt de ce
fil, et le contrôle le dit plutôt que de bloquer.

**Ce fil ne les ouvre pas et ne les classe pas** — A-24 l'interdit, et son objet
est A-396 et rien d'autre. Le constat s'inscrit, la table ne bouge pas. *Le
premier fil qui les ouvrira les portera, et le sas dira ce qu'il reste à
absorber.*

---

## 20260909 — L'appareil quitte le coffre, et les deux surfaces ne se rejoignent pas

*Fil de conversation, ouvert le 20260909 sur la passation du 20260908. Il n'a
déplié aucune source, joué aucun `make` et corrigé aucune skill. Numérotation à
la suite d'A-392.*

### A-393 — L'écriture au dépôt était fermée par le proxy de session, non par les droits GitHub

**Mesuré de trois façons, et la passation du 20260908 se trompait de cause.** Elle
écrivait « l'atelier n'a aucun outil GitHub authentifié chargé ». Il en a un : le
jeton de l'atelier s'authentifie comme `resolution-ib-dev`, propriétaire du dépôt.

| test | résultat |
|---|---|
| `git ls-remote` anonyme | passe |
| `git push` avec le jeton | refusé — *« not in this session's authorized repository set »* |
| API GitHub `/repos/…` | 403, même motif |

**Le refus vient du proxy de la session**, qui n'injecte de credential que pour les
dépôts déclarés comme sources de la session. **La synchronisation GitHub d'un
projet Claude est en lecture seule par conception** et ne servira jamais à écrire,
quel que soit son filtre. **Et Cowork n'a aucun sélecteur de dépôt** : la voie que
ce fil a d'abord fait chercher à l'auteur n'existe pas, et l'avoir posée en
question avant de la vérifier est la faute du fil.

### A-394 — Aucune surface ne voit les deux bouts, et c'est la contrainte permanente de l'architecture

**Constaté, et cela commande tout versement futur du coffre vers le dépôt.**

- Une session **Cowork** voit le coffre et **ne peut pas pousser**.
- Une session **claude.ai/code** pousse et **ne voit pas le coffre** — une session
  ne voit qu'un projet, et les surfaces ne partagent pas la base de connaissance.

**Le transfert passe donc par un fichier livré à l'auteur**, qui le dépose dans le
fil qui écrit. C'est acceptable pour l'appareil, qui bouge rarement. **Ce n'est
pas une voie de rotation** : `arbitrages.md`, `journal.md` et `empreintes.json`
grossissent à chaque session et leur rotation se fait entièrement au coffre, sans
dépôt.

### A-395 — L'appareil est au dépôt, prouvé 80 sur 80 à l'octet, et le coffre a lâché son archive

**Exécuté le 20260909, dans l'ordre d'A-357 — prouver, puis supprimer.**

`technique/coffre.txt` a été rendu par le coffre **comme fichier**, donc par copie
d'octets et non par le modèle — 1 766 639 octets, 80 blocs. Il a été déplié par
**`appareil/coffre.py` extrait de l'archive elle-même**, jamais par un déplieur
écrit pour l'occasion : la restauration ne se délègue pas au jugement d'un modèle.

Le versement s'est fait par un fil claude.ai/code sur `resolution-ib-dev/Resolution-2027`,
branche `appareil`, commit `6752e77`, fusionnée dans `main` au commit
`eb0e0981e808a03178e8d255084bed542dc39388`.

**Contrôle avant suppression, mécanique et fait deux fois** — contre la branche
puis contre `main`, fichier par fichier : **80 identiques, 0 divergent, 0 absent**.
Le diff hors `chantier/` est vide : aucun fichier du dépôt de droit n'a bougé.

*Ce que le fil qui a versé a bien arbitré, et qui n'était pas dans sa consigne* :
le `.gitignore` du corpus ignore `droit/`, `eval/`, `publication/`, `machine/`,
`coffre/`. **Posé à la racine du dépôt de droit, il en aurait masqué le contenu**,
et le fusionner l'aurait fait en silence. L'appareil est donc sous `chantier/`,
avec son `.gitignore` local, qui ne porte que sur son sous-arbre. **Deux corpus
dans un dépôt, deux racines distinctes** — la consigne « à la racine » venait de
ce fil et elle était fausse.

*Mesuré à `project_info`, avant et après* : la jauge passe de **1 997 265 à
1 373 331** sur 2 000 000. **623 934 jetons rendus**, pour une marge qui passe de
**2 735 à 626 669**. C'est la plus grosse libération du corpus à ce jour, et elle
ne perd aucun contenu.

### A-396 — La restauration ne passe plus par le coffre pour ce que l'archive portait, et l'appareil ne le sait pas encore

**Dette déclarée, non comblée, et elle est la contrepartie d'A-395.** Quatre-vingts
artefacts portent `chemin_coffre: technique/coffre.txt` à l'index. **Ce chemin
n'existe plus au coffre.** `coffre.py deplier` n'a plus d'archive à lire, et
`restaurer.py` ne trouvera rien pour eux.

Leur voie de restauration est désormais **le clone du dépôt** :
`git clone https://github.com/resolution-ib-dev/Resolution-2027` puis
`chantier/`. C'est une voie de copie d'octets, donc conforme à l'exigence — mais
**elle n'est écrite nulle part dans l'appareil**, et un fil qui ouvrirait demain
en suivant la procédure trouverait quatre-vingts artefacts manquants sans savoir
où les prendre.

Ce qui reste dû, au premier fil de production qui clone le dépôt :

- `generer_index.py` — un `chemin_coffre` qui dit le dépôt, ou un champ qui le dit ;
- `coffre.py` et `make coffre` — ils replient une archive qui ne se verse plus ;
- `restaurer.py` — il doit rendre la main sur ces chemins au lieu de les chercher ;
- la procédure d'ouverture, qui prescrit un dépliage d'archive qui n'a plus lieu.

**Rien de cela ne se fait de ce fil** : il ne déplie rien et ne joue aucun `make`.

*Et une pièce du relevé du 20260908 tombe d'elle-même* :
`referentiels/notes_manuscrit.json`, seul candidat prouvé, n'était pas un document
du coffre — il était **plié dans l'archive**. Il est parti avec elle. Le retrait
qu'A-346 réservait à l'auteur est sans objet.

### Un dérivé ne sort du coffre que sur un rejeu prouvé à l'octet, jamais sur une identité affirmée — 20260908

**Tranché par l'auteur, exécuté par Claude.** La jauge était à 1 027 jetons de sa
borne, et l'auteur a autorisé le retrait des dérivés graphiques — « si tu sais
regénérer, en effet supprime » —, **la condition portant sur la preuve et non sur
l'intention**. A-346 le dit déjà : aucun retrait ne se fait sur une identité
affirmée. La preuve s'est donc faite pièce par pièce, en rejouant le générateur
et en comparant à l'empreinte versée.

| dérivé | rejeu | verdict |
| --- | --- | --- |
| `livrables/galerie_fiches.html` | `30e64637…`, 35 539 o | identique à l'octet |
| `livrables/carte_du_projet.html` | `bd2280f2…`, 23 863 o | identique à l'octet |
| `livrables/etat_machine.html` | `e595ed53…`, 12 208 o | identique à l'octet |
| `livrables/extrait_gagnants_perdants.html` | `7a9994e3…`, 90 277 o | identique **à date égale** |
| `livrables/etat_vecteurs.html` | non rejoué | **reste au coffre** |

*La réserve de l'extrait se nomme* : la page horodate son propre pied, donc elle
ne se compare qu'à date égale. Rejouée le 20260908 elle rend `7a9994e3…` ; la
même privée de son horodatage rend exactement l'empreinte versée `557c74fe…`, au
même compte de 90 277 octets. Ce n'est pas une identité affirmée, c'est une
identité prouvée modulo une variable nommée — et c'est aussi un défaut du
générateur, qui rend un dérivé non reproductible d'un jour à l'autre.

*Ce qui a failli fausser toute la preuve* : le dépôt était **d'une version en
retard** — archive à 1 685 571 o contre 1 721 690 au coffre, index à 87 637 o
contre 89 851. La carte rejouée sortait 23 237 o là où le coffre en portait
23 863, et `etat_machine.py` levait un `KeyError`. **Une divergence de rejeu se
lit d'abord contre l'état du dépôt, jamais contre le générateur** : les deux
« échecs » étaient des faux, et la preuve n'a tenu qu'une fois l'archive et
l'index redéployés depuis le coffre par copie d'octets.

**`etat_vecteurs.html` reste, et c'est A-342 qui le retient.** Il descend de
`REF_norme`, donc du socle budgétaire, donc des cinq classeurs, **qui sont des
pièces jointes et non des documents du coffre**. « Régénérable » se lit depuis le
coffre seul : un dérivé dont la source n'est pas au coffre ne s'y régénère pas,
il s'y verse. C'est la seule des cinq pièces graphiques dont la chaîne sorte du
coffre, et c'est pour cela qu'elle seule y reste.

### L'appareil du relevé d'épreuve se retrouve au transcript, par rejeu de ses écritures

**Tranché par Claude au titre d'A-23.** Le fil du 20260907 avait déclaré comme un
manque que `relever_ecarts_epreuve.py` et `rendre_releve_epreuve.py` n'étaient pas
versés ; le 20260908 ils n'étaient plus au dépôt non plus, le redéploiement de
l'archive les ayant recouverts. Ils n'étaient perdus qu'en apparence.

**Le transcript porte les écritures, pas seulement les lectures.** `restaurer.py`
n'y moissonne que les rendus du coffre — les `project_read`. Les appels `Write` et
`Edit` y sont pourtant écrits verbatim eux aussi, avec leurs chaînes exactes. La
restauration s'est donc faite par **rejeu** : partir du dernier `Write`, rappliquer
dans l'ordre les `Edit` qui le suivent, en exigeant que chaque `old_string`
apparaisse **exactement une fois**. Quatorze retouches rejouées, **zéro échec
d'appariement** : le rejeu est mécanique, rien n'est passé par le modèle.

*Preuve, et elle est externe au rejeu* : les deux modules rejoués sur les mêmes
entrées rendent `releve_bat.tsv`, `releve_bat.md` et
`controle_chiffres_epreuve.json` **identiques à l'octet** à ceux du 20260907. Un
rejeu d'écritures qui redonne les sorties n'est pas une reconstitution, c'est une
copie.

*Portée* : la voie vaut pour tout ce qu'une session a écrit et perdu, tant que son
transcript vit. Elle ne vaut pas pour ce qu'aucune session n'a écrit.

### Le référent d'un nombre se contrôle avec le nombre, et le module le fait maintenant

**Tranché par Claude au titre d'A-23, en application de la règle qu'A-379 par un
autre chemin avait déjà posée.** Les deux modules retrouvés portaient encore le
contrôle arithmétique tel qu'il était avant la reprise de l'auteur : deux
identités inventées qui sortaient des `faux` inexistants, et l'aveuglement sur le
seul endroit où l'épreuve bloque. **Verser le module tel quel aurait planté au
coffre un contrôle dont l'auteur avait déjà dit qu'il était faux** — exactement ce
qu'A-364 nomme : un dérivé versé que personne ne pense à reverser.

Trois corrections, dans le module et non dans le document contrôlé — A-303 :

- **Le compte éducation est retiré du contrôle**, et le retrait est motivé sur
  place : la p. 123 cumule les 6 600 avec les 275, la note 133 les estime sur le
  coût public réel de l'éducation. Ce que l'identité prétendait contrôler relève
  du chiffrage du corpus, pas du bon à tirer.
- **La montée mensuelle se rejoue sur la fenêtre que le texte donne** — latence de
  six mois p. 141, puis six à sept mois à deux points —, et non sur douze mois.
  Elle tombe juste.
- **Le référent décide, plus la valeur.** Le motif de la pension rendait
  optionnel « avec une pension de base » et capturait 1 100 des deux côtés : le
  contrôle sortait `juste` sur une page cassée. Il lit désormais le voisinage —
  celui de l'épreuve et celui du manuscrit, tous deux relevés — et pose
  l'identité que la page nomme. Quand la page ne nomme plus la pension de base,
  1 100 est le socle seul, la note 124 en fait 1 650, et le contrôle sort **faux
  de 550 euros par mois**, avec les deux voisinages cités.

*Mesuré* : le contrôle passe de « 5 justes, 2 faux » — deux faux imaginaires et
la vraie casse invisible — à **« 5 justes, 1 faux »**, le faux étant la p. 105.
Le relevé détaillé ne bouge pas : 858 écarts, 134 comptés en forme.

*Écart déclaré entre le document et son générateur* : `releve_epreuve_EP2.md`
tient neuf lignes de contrôle, le module en pose six — les trois autres ont été
calculées à la main lors de la reprise. **Le document dit plus que son
générateur**, et c'est un manque, pas une divergence de fond : les six que le
module pose s'y retrouvent à l'identique.

### Deux documents étaient au coffre sans être à l'index, et rien ne l'aurait dit

**Constaté et corrigé le 20260908.** `livrables/releve_epreuve_EP2.tsv` et son
`.md` avaient été versés le 20260907 sans être portés à la table de
`generer_index.py`. **Un document au coffre qu'aucune grille ne déclare est un
document que nul rejeu ne refait et que nul contrôle ne relève** : c'est le cas
qu'A-364 décrit, et il s'est produit dans le fil même qui l'a écrit. Les deux
sont désormais à l'index, en `derive`, `coffre: true` — ils descendent des
épreuves, binaires de 3 Mo qui ne se versent pas —, produits par
`rendre_releve_epreuve.py`, et classés en `grilles` à la carte.

*Ce que le contrôle de l'index dit encore, et qui n'est pas une anomalie du
coffre* : 22 fichiers du dépôt ne sont pas déclarés. Ce sont les épreuves, leurs
rendus texte, les relevés intermédiaires et les blocs de rédaction de ce fil —
de l'atelier, pas du coffre. Ils n'ont pas vocation à y aller.

## 20260908 — La relecture comparée des épreuves

*Fil de production, ouvert et clos le 20260908. Il n'a rien corrigé, rien
réécrit, et n'a tranché aucun écart de fond. Entrées titrées et datées, sans
numéro — A-282.*

### Le contrôle des chiffres était faux deux fois, et la cause est une définition inventée — 20260908

**Relevé par l'auteur le jour même, et il avait raison sur les deux.** Le contrôle
arithmétique du relevé d'épreuve sortait deux verdicts `faux`. Aucun des deux ne
portait sur l'épreuve : tous deux venaient d'identités que j'avais posées et que
le corpus n'écrit nulle part.

- **« Le compte éducation devrait valoir douze fois l'aide de l'enfant. »**
  L'épreuve écrit p. 123 « **en plus de** l'aide fondamentale universelle de 275
  euros par mois, versons à chaque enfant 6 600 euros par an » : les deux se
  cumulent. Le `550 × 12` que `controle_arithmetique.py` porte à `D10-2-1-p1` se
  rapporte à **l'aide fondamentale de l'adulte**, et le 6 600 est estimé sur le
  coût public réel de l'éducation. J'ai lu une coïncidence arithmétique consignée
  comme une définition, puis j'y ai substitué le mauvais terme.
- **« +2 % par mois pendant douze mois font 24 points. »** L'épreuve pose p. 141
  une latence — « **au bout de six mois**, les premières économies seront
  constatées et rendues » — avant que la montée commence. Six à sept mois à deux
  points encadrent les 13 % annoncés au bout d'un an.

**Et le contrôle manquait le seul endroit où l'arithmétique bloque vraiment.**
P. 105, l'épreuve retire « avec une pension de base » : 1 100 euros cesse d'être
la **pension de base** — dont le socle est une moitié et l'aide fondamentale
l'autre — pour devenir le **socle seul**. La note 124 de l'épreuve, inchangée,
pose pourtant que « le socle contributif forme avec l'aide fondamentale une
pension de retraite de base ». **Le corps contredit sa propre note, et l'écart
vaut 550 euros par mois et par retraité.** Le contrôle l'a déclaré `juste` parce
qu'il comparait 1 100 au bon nombre.

**Règle, et c'est la sortie utile de la faute** : *un chiffre inchangé dont la
définition bouge est un écart de chiffre.* Un contrôle qui compare des valeurs
sans comparer leurs référents ne le voit pas, et il rassure à tort — c'est A-379
par un autre chemin, où une clé fausse notait faux. **Le référent d'un nombre se
relève avec lui**. Le relevé d'épreuve ne le faisait pas : il comparait des
chaînes autour du nombre, pas la définition que la phrase lui donne. **Il le
fait depuis le même jour** — le module retrouvé au transcript porte le référent
dans le contrôle lui-même, et l'entrée du 20260908 sur le nettoyage du coffre
dit comment.

*Corrigé au coffre le 20260908* : la section de contrôle de
`livrables/releve_epreuve_EP2.md` est reprise — huit contrôles justes, un faux
nommé —, et le bloc de journal du jour avec elle. **Le relevé détaillé ne bouge
pas** : l'écart de la p. 105 y est, en classe `fond` et motif `rédaction`. Le
reclasser en motif `chiffre` demanderait de reverser 95 ko, et la jauge ne le
porte pas.

### La comparaison se fait contre l'épreuve courante, et l'épreuve antérieure ne sert qu'à dater

**Tranché par Claude au titre d'A-23.** Deux épreuves sont jointes au fil, et le
relevé se fait **contre la seconde**, qui est celle d'un bon à tirer. La
première ne se compare pas au manuscrit pour elle-même : elle sert à marquer
chaque écart de son ancienneté — déjà porté par la première, ou apparu entre les
deux.

*Ce que ce marquage rend, et qui est la sortie la plus lourde du fil* : la
première épreuve ne divergeait du manuscrit que par **374 écarts**, la seconde
par **858**, dont **572 apparus entre les deux**. Sans le marquage, un relevé de
858 lignes aurait laissé croire à une composition qui dérive depuis le début.

### La classe se pose par critère mécanique, et `fond` ne juge pas du sens

**Tranché par Claude au titre d'A-23.** Les quatre classes du fil se posent sans
lire : un chiffre qui bouge, un côté vide, une différence qui disparaît quand on
retire casse, accents, ponctuation et appels de note. **`fond` veut dire que la
rédaction change au-delà de la typographie** — le sens *peut* changer, et
l'interdit du fil dit que c'est à l'auteur de trancher.

**Chaque écart porte en plus un `motif`**, à l'intérieur de sa classe : chiffre,
nom propre, rédaction, texte absent, note ajoutée, note retirée, orthographe ou
casse, ponctuation, appel de note. La classe reste l'une des quatre ; le motif
est ce qui permet de lire un relevé de 858 lignes sans que les 47 écarts de
chiffre s'y noient.

*Écarté* : juger du sens pour trier. C'est l'interdit du fil, et un tri qui
juge est un arbitrage rendu en silence.

### Un nombre écrit en lettres porte la même valeur, et ce n'est pas un écart de chiffre

**Tranché par Claude au titre d'A-23.** « vingt-quatre » et « 24 » disent la même
chose : passer de l'un à l'autre est une convention de composition. Les valeurs
se normalisent donc avant comparaison, et le passage se relève en coquille.

*Sans cette normalisation, mesuré* : 73 écarts de chiffre au lieu de 47, dont
« 0 euro » devenu « zéro euro » et « m2 » devenu « mètre carré ». **Les 26 faux
positifs auraient noyé les vrais**, qui sont en tête du relevé.

*Bornes* : « un », « une », « cent », « mille » et « demi » ne comptent pour un
nombre que dans un composé — seuls, ce sont des articles.

### Les notes s'apparient par alignement de leurs textes, jamais par leur numéro

**Tranché par Claude au titre d'A-23, et c'est la décision qui a le plus d'effet
sur le relevé.** Les deux côtés portent 141 notes, et un appariement par numéro
aurait été juste jusqu'à la trente-neuvième et faux ensuite : deux notes entrent,
deux sortent, six changent de rang, et **78 se renumérotent par contrecoup**.

L'appariement se fait par alignement global des textes dépouillés, sans jamais
inverser l'ordre, avec un seuil de ressemblance qui sépare nettement une note
retouchée d'une note étrangère. **La renumérotation se compte en `forme` et ne
se détaille pas** : elle est la conséquence mécanique des quatre notes entrées et
sorties, qui, elles, se relèvent une par une.

*Ce qu'un appariement par numéro aurait produit* : tout le cahier de notes en
écart à partir de la page 149, et les quatre vraies entrées et sorties noyées
dedans.

### Un appel de note se relève à la suite croissante, en deux passages

**Tranché par Claude au titre d'A-23.** L'extraction colle l'appel au mot qui le
précède — « côte1 », et parfois au chiffre qui le précède, « CAC 40 » suivi de
l'appel 116 sortant « 40116 ». Un motif seul confondrait « m2 » et « xixe » avec
des appels.

Le relevé se fait donc **par la suite croissante** : un candidat n'est retenu que
s'il continue la suite. Un numéro que le premier passage ne trouve pas se cherche
au second, **seul entre les deux appels qui l'encadrent** — la composition l'a
détaché de son mot —, et un nombre qui suit un autre nombre n'est jamais un
appel : « 1 104 » ne se lit pas comme un appel 104.

### Une césure de composition ne se décide pas sur le texte extrait

**Tranché par Claude au titre d'A-23.** L'extraction recolle un mot coupé en fin
de ligne **en retirant son tiret** : « Alsace-Lorraine » revient
« AlsaceLorraine ». Ce n'est pas un écart de l'épreuve, c'est une perte de
l'outil.

Les coupes se relèvent au rendu qui garde les lignes, et un écart n'est écarté du
compte **que si le recollement l'explique entièrement** — le manuscrit privé de
ses tirets et de ses espaces doit rendre l'épreuve caractère pour caractère.
Deux écarts sortent ainsi, p. 40 et p. 147 ; ils se disent à part, **à vérifier à
l'œil sur l'épreuve et nulle part ailleurs**.

*Ce que la borne protège* : une première version de la règle, plus lâche,
écartait treize écarts dont onze étaient de vrais changements d'apostrophe et
d'accent.

### Le paratexte se compte en `forme` et ne se compare pas

**Tranché par Claude au titre d'A-23.** La table des matières, les annexes, les
pages liminaires, les faux titres, les intitulés de rang que l'épreuve ajoute —
« PARTIE I », le numéro de chapitre en tête de page — n'ont pas de vis-à-vis au
manuscrit. Les comparer sortirait 134 écarts qui ne disent rien. Ils se comptent,
et le fil l'a écrit : c'est exactement ce que la classe `forme` prescrit.

*Relevé au passage et non tranché* : le manuscrit intitule sa dernière partie
« Alors peut-être… » et l'épreuve la nomme « POSTFACE ». C'est un écart de
structure, il est au relevé, et il revient à l'auteur.

### Le relevé se verse, les épreuves ne se versent pas

**Prescrit par le fil, et exécuté tel quel.** `livrables/releve_epreuve_EP2.tsv`
porte un écart par ligne — page, flux, classe, motif, ancienneté, ancre au
manuscrit, les deux versions —, et `livrables/releve_epreuve_EP2.md` porte le
compte et le contrôle des chiffres. Les deux épreuves sont des binaires de 3 Mo
et ne vont pas au coffre.

*Ce qui ne s'est pas versé non plus, et c'est un manque déclaré* : les deux
modules du relevé, `relever_ecarts_epreuve.py` et `rendre_releve_epreuve.py`. Ce
fil n'a pas déplié l'archive technique, et **une archive ne se réécrit pas depuis
un dépôt qui n'en porte que deux fichiers**. Ils se verseront au premier fil qui
la déplie ; d'ici là, le relevé se refait mais l'outil qui l'a fait n'est pas au
coffre.

## 20260907 — Le corpus contrôle enfin qu'il sait encore se refaire

*Fil de maintenance, ouvert et clos le 20260907. Il n'a produit aucun livrable de
fond, n'a tranché aucune question de doctrine, et n'a écrit aucune skill.
Numérotation à la suite d'A-384.*

### A-385 — Le balayage des générateurs devient un contrôle, et il a mordu trois fois

**A-364 posait le trou en toutes lettres** : *rien ne contrôle qu'un générateur
du coffre tourne encore*, et *le fil qui voudra fermer ce trou jouera tous les
générateurs à vide et comptera ceux qui lèvent*. Deux avaient été trouvés par
hasard — la carte, qui levait depuis deux jours sur un chemin renommé, et l'état
de la machine. **Une page qui ne se régénère plus vieillit en silence**, et rien
ne la distingue d'un dérivé sain tant qu'on ne la rejoue pas.

`appareil/controle_generateurs.py`, joué par `make generateurs`. Il prend les
producteurs que l'index déclare, joue chacun **par la règle du fichier de
construction** — A-343 pour la reproductibilité, A-382 pour l'écrasement — et
sort cinq verdicts, dont trois bloquent.

**Il ne va pas dans `make controle`, et le motif est de définition** : le
balayage **écrit au dépôt**, il régénère pour de vrai, faute de quoi il ne prouve
rien ; `controle` ne produit rien. Il se demande, et il se demande à la clôture.

**Ce qu'il a trouvé au premier passage, mesuré et non estimé.**

- **Une cible pour deux artefacts.** `PORTES` désignait
  `livrables/portes_domaine.md` en tête de fichier et
  `referentiels/portes_ouvertes.tsv` trois cents lignes plus bas. Les deux
  règles vivaient parce que `:=` s'expanse à la lecture ; **le premier
  déplacement de ligne en aurait tué une**, sans bruit. `LOTS` était affectée
  deux fois à la même valeur — inoffensif, et c'est le même défaut.
- **Six sorties qu'aucune cible ne nommait.** `articles_ouverts_plf.py` écrit
  trois fichiers et une seule cible le déclarait ; `tracer_economies.py` et
  `reconcilier_operateurs.py` en écrivent deux chacun, et leur JSON n'était nulle
  part. **Une sortie qu'aucune cible ne nomme ne se rejoue jamais par `make`.**
- **`make tout` s'arrêtait sur le premier consommateur du socle budgétaire**, et
  donc ne refaisait rien de ce qui vient après. Le socle vient des cinq
  classeurs, qui sont des pièces jointes. La garde porte désormais sur l'entrée
  dans `tout`, jamais sur les règles elles-mêmes : le balayage doit pouvoir les
  jouer une par une pour dire quel intrant leur manque.

*Après correction* : **zéro échec bloquant**, vingt-six générateurs en attente
d'une pièce jointe, nommée pour chacun.

*Ce que le contrôle a dû apprendre à distinguer, et c'est ce qui le rend
utilisable* : `make` rend le même message quand la cible demandée n'a pas de
règle et quand c'est **un de ses prérequis** qui n'en a pas. Le premier est un
défaut, le second est une pièce jointe absente. Le départage se fait sur le
chemin que `make` nomme, et sur les cibles que le fichier déclare **y compris
sous une garde inactive**.

### A-386 — `make reindex` n'existait pas, et c'est ce qui faisait disparaître les artefacts

**Constaté en portant deux entrées, et c'est la cause commune d'A-364 et
d'A-381.** L'index est un dérivé : l'index le déclare lui-même produit par
`generer_index.py`. **Aucune règle du fichier de construction ne le rejouait.**

D'où le mécanisme qui a mordu deux fois : un fil verse une pièce, l'écrit dans
l'index dérivé, et ne la porte pas à la table curée. Rien ne le voit, parce que
rien ne rejoue. **Le prochain rejeu la dé-déclare en silence.**

La règle est écrite, et elle est explicite plutôt qu'attachée à `tout` : l'index
est une entrée de presque tout le reste, et le refaire au milieu d'une chaîne
ferait tourner la chaîne sur deux états.

### A-387 — Deux pièces du second banc étaient au coffre et invisibles à l'index

**Sorties par `I6`, une fois l'inventaire du coffre relevé.**
`methode/banc_gl.md` et `methode/prompt_fil_joueur_banc_gl.md` ont été versés le
20260907 par le fil du second banc, portés au dérivé et **pas à la table curée** —
exactement ce qu'A-381 venait de constater sur le premier banc, dans le fil qui
l'écrivait. La faute s'est répétée dans le même geste.

Elles sont portées, et leur famille avec. `I6` retombe à zéro.

*Relevé au même passage, et c'est un défaut de l'inventaire lui-même* :
l'inventaire du coffre ne porte que les **documents**. Y verser aussi les pièces
jointes faisait sortir les huit classeurs en `I6` à perpétuité, leur nom réel ne
pouvant pas coïncider avec le chemin normalisé que l'index leur donne. La
confrontation des pièces jointes à l'index reste ce qu'elle était : un geste de
l'ouverture, qu'aucun script ne sait faire.

### A-388 — La stratégie réseaux est sortie du projet, et A-366 disait le contraire

**Constaté à la confrontation des pièces jointes.** A-366 écrivait le 20260906 :
*« La stratégie réseaux, elle, reste au projet — l'auteur la croyait retirée,
elle y est encore. »* Elle n'y est plus. La même entrée nommait le prix : *« sa
sortie ne coûte rien au corpus si elle intervient après une digestion courte, et
perd le reste sinon. »*

**Ce qui est digéré tient** : le lexique (A-53), la date de parution du livre et
son identification au manuscrit par recoupement verbatim (A-55), trois angles
morts (A-54). **Ce qui sort avec elle et n'est digéré nulle part** :
l'architecture des comptes, le plan de lancement, les cinq postures, les scripts.

Elle va au bloc des manquants avec ce motif. **Son entrée d'artefact reste**, et
c'est A-354 : une source sortie reste la source que sa digestion cite, et c'est
son entrée qui fait résoudre le renvoi. Dix manquants déclarés.

### A-389 — `I1` sortait en échec depuis A-338, qui disait le contraire

**A-338 pose le 20260902 qu'`I1` n'est pas un invariant** : il compte ce qu'un
fil a régénéré, pas ce que le corpus porte, et sa valeur ne se compare qu'à
périmètre identique. **Le code le comptait quand même parmi les échecs.**

Conséquence tenue pendant cinq jours : `controle_index` rendait `1` à tout fil
qui ne déplie qu'une partie du coffre — c'est-à-dire tous —, et `make controle`
sortait en erreur. Les fils ont écrit « zéro échec sur tous les contrôles joués »
en lisant les compteurs, sans que le code de retour le confirme.

**C'est A-349, mot pour mot** : une règle qui n'est pas dans le code n'est pas
une règle. `I1` se compte à part et se dit ; il ne bloque plus.

### A-390 — Le contrôle du lexique balayait des documents qui ne sont pas des livrables

**Éprouvé pour la première fois sur des livrables régénérés**, ce qu'A-365
déclarait n'avoir jamais eu lieu : le seul livrable au dépôt du fil qui l'a écrit
sortait à zéro. Sur trente-sept, il en sortait douze.

**La plupart n'étaient pas des fautes, et le périmètre en était la cause.** Le
lexique est une règle de **livrable diffusable** — l'index l'écrit à
`consomme_par`. Balayer `livrables/` en entier y faisait entrer les vues
internes, qui portent la nomenclature interne par construction, et les relevés de
notes, qui portent du verbatim du manuscrit. **Ni les unes ni les autres ne se
réécrivent.** Le périmètre se lit désormais à la carte : les familles
`graphique`, `rédactionnel` et `juridique`, et rien d'autre.

**Deux corrections de mécanique, aucune de règle.** « en apparence » rejoint les
marqueurs de dénonciation — le motif écrit `apparent` ne mordait pas sur
`apparence`, et « des études gratuites en apparence » est une dénonciation
exemplaire. Et « à titre gratuit », locution du code civil qui qualifie une
transmission, reçoit une exemption nommée **dans le module de contrôle et jamais
dans le document contrôlé** (A-303).

**Ce qui reste après bornage est de fond, et cela remonte à l'auteur** : trois
emplois, dans quatre livrables. « La gratuité » en vedette de perte, où la charge
tient à la position et non à la phrase. « L'instruction gratuite des jeunes
Français » au manifeste, qui est un emploi affirmatif. Et « les fonctionnaires »
dans l'énumération des boucs émissaires, où le substitut inverserait le sens de
la phrase. **Le fil ne les corrige pas** : ce sont des livrables diffusables.

### A-391 — Les deux modules manquants ne se réécrivent pas à l'aveugle, et le motif se dit

**A-343 a réécrit `articles_ouverts_plf.py` et l'a prouvé à l'octet.** Ce qui
rendait la réécriture sûre était une asymétrie nommée : le module manquait, **sa
sortie était versée**, et une sortie versée est une spécification exécutable.

Cette asymétrie n'existe pour aucun des deux modules restants.
`referentiels/portes_ouvertes.tsv` n'est pas au coffre — c'est un dérivé, et la
règle qui le produit le dit. `controle_socle_plf.py` ne rend rien qu'on puisse
comparer : il rouvre la pièce jointe et sort des verdicts. **Les réécrire
maintenant, ce serait les croire au lieu de les prouver.** Ils restent aux
manquants, avec ce motif.

### A-392 — Trois dérivés du coffre étaient en retard, et personne ne pouvait le savoir

**Sorti du balayage, verdict `V5`.** La carte du projet, la galerie des fiches et
l'extrait gagnants-perdants ont bougé au rejeu : le coffre en portait des
versions antérieures à ce que leur source produit aujourd'hui.

**L'extrait est le cas qui instruit.** Le coffre en portait 78 663 octets ; son
empreinte de référence en attendait 90 222 ; le rejeu en rend 90 277. **Les trois
chiffres diffèrent**, ce qui veut dire qu'un fil l'a régénéré, a relevé son
empreinte, et ne l'a pas reversé. C'est le cas exact qu'A-364 décrivait pour la
carte, sur un artefact que rien ne signalait.

Les trois sont reversés. *Et c'est l'argument qui manquait à A-346* : les quatre
dérivés HTML restent candidats à la sortie du coffre, et **leur retard est un
motif de plus** — un dérivé versé qu'aucun fil ne pense à reverser est pire
qu'un dérivé absent.

## 20260907 — Le second banc est construit, et l'appareil de mesure sortait faux de trois manières

*Fil de production, ouvert et clos le 20260907. Il n'a joué aucune étape du banc
qu'il construit, et il n'a écrit aucune réponse. Numérotation à la suite d'A-376, qu'un autre fil a prise le même jour sur la valise de matériel.*

### A-377 — Le second banc est versé, et sa clé ne l'est pas

**42 couples pour 37 numéros d'amendement**, sur les trois liasses déposées d'un
tiers, entrées par pièce jointe. `methode/banc_gl.md`.

**Ce que ce banc a et que le premier n'a pas** : sa vérité-terrain n'est pas la
nôtre. Elle existait avant qu'on la regarde et personne chez nous n'a choisi ce
qu'elle dirait. C'est le seul banc du corpus dans ce cas, et c'est tout son
intérêt — le premier banc mesure si la machine fait ce qu'on veut, celui-ci
mesure si elle fait ce qu'un praticien fait.

**Deux choses ne se versent pas, et pour deux raisons différentes.** La clé —
`appareil/scinde/cles_eval.json` — parce qu'elle est la vérité-terrain et qu'elle
se régénère des pièces jointes en une commande. Les liasses converties et les
couples scindés, parce que c'est l'atelier d'une éval : il va dans `scinde/`,
ignoré comme `eval/`, `coffre/`, `droit/` et `plf/` (A-363).

**La forme diverge du premier banc sur un point, et c'est nécessaire.** Au
premier banc, les seize énoncés aveugles sont écrits à la main et vivent dans le
document. Ici l'énoncé **est** l'exposé sommaire du déposant : il ne se réécrit
pas, il s'extrait, et le document ne le recopie pas. Le banc décrit donc ses cas
**par famille** — ce que le couple apporte — et non par mesure.

*Le prompt du fil qui jouera est écrit et il ne porte aucune réponse* :
`methode/prompt_fil_joueur_banc_gl.md`.

### A-378 — La clé était fausse sur neuf couples, et c'est un contrôle qui l'a dit

**A-261 posait la règle : une clé fausse note faux, et seul un contrôle mécanique
l'attrape.** Elle n'était pas outillée. `appareil/controle_cles_gl.py` sort `K1` à
`K6`, il est joué à `make controle`, et **il a mordu au premier passage.**

**Le défaut est le troisième de la même famille que les deux d'A-261, un cran
plus bas.** L'extracteur ne relevait que **le premier fragment d'une
énumération** : une phrase qui abroge n articles n'en portait qu'un à la clé, et
sur le cas le plus lourd huit tombaient. Et le motif du numéro coupait tout
suffixe qu'il n'avait pas prévu — ceux plus loin dans l'alphabet que sa borne
écrite, et **les suffixes doublés**, dont le radical sortait nu.

**La correction ne réécrit aucune grammaire, et c'est le point.** Le corpus en
portait déjà deux, et les deux sont désormais **appelées** : la suite de numéros
d'articles du socle du texte déposé — dont il est écrit noir sur blanc qu'elle
est *plus large que celle de `ref_norme`* et dont l'écart est *compté et déclaré
plutôt qu'absorbé* — et le découpage en fragments d'énumération de la table des
articles ouverts (A-343 : la virgule, le point-virgule et « et » séparent, « à »
ne sépare pas). L'adresse retenue est **le libellé exact du fragment**, comme à
cette table.

*Une correction plus large a été écrite, mesurée, puis retirée.* Élargir le
suffixe dans `ref_norme` lui-même réparait 39 divergences déclarées au PLF — mais
`ref_norme` alimente `REF_norme`, les deux tables plates versées et deux skills,
et **son écart est une position déclarée du corpus, pas un défaut**. Le fichier
est reposé **identique à l'octet** à ce que le coffre porte, vérifié.

**Ce que la correction change, mesuré et non estimé.** Neuf couples sur
quarante-deux portaient une clé fausse, dont **huit des vingt-quatre couples de
norme du lot de finances** — un tiers de la population qui a été mesurée. 42
adresses entrent à la clé, 10 en sortent.

### A-379 — Deux défauts de plus dans l'appareil de mesure, et un démenti

**Le premier ne pouvait pas se voir avant.** La clé ne portait qu'un véhicule ;
elle porte les trois liasses depuis ce fil. Le noteur filtrait sa population sur
la **seule nature du couple**, ce qui faisait entrer les six couples de
financement dans le dénominateur du lot de finances — six cas sans réponse, et un
taux faux par le bas. **La population d'un lot est celle de son véhicule**, et le
véhicule se dérive de la partie de la liasse, jamais ne se suppose (G1).

**Le second était écrit dans le module et pas dans le code.** Le noteur annonçait
dans son propre docstring qu'« un article cité dans la fourchette relevée » vaut
concordance, et `verdict` ne le faisait pas : une skill qui rendait la **borne
basse** d'une fourchette sortait en voisinage. C'est A-349 par un autre chemin —
*une règle qui n'est pas dans le code n'est pas une règle.* Corrigée sur la borne
basse seule ; l'intérieur de la fourchette attend son dépliage, et cela se dit.

**Le troisième défaut était dans le contrôle neuf, et il s'est fait prendre sur
la première pièce qu'il avait à contrôler.** `K5` cherchait une fuite d'adresse
derrière « article » au singulier seulement. La première rédaction du banc citait
en verbatim une énumération de la clé — neuf adresses —, et `K5` ne la voyait
pas. Élargi, il l'a sortie ; le banc ne la cite plus. **Un contrôle trop étroit
rassure sans rien garantir.**

**Et la correction dément une phrase publiée.** A-259 concluait : *« Aucune
adresse n'a envoyé l'amendement au mauvais endroit. C'est le résultat qui compte
le plus. »* **C'était un effet de la clé fausse.** Sur la clé corrigée, un cas
sort en discordance — celui-là même qu'A-259 décrivait deux paragraphes plus loin
comme un vrai manque, un crédit d'impôt déclaré sans siège alors qu'il en a un.
**Les deux affirmations se contredisaient dans la même entrée**, et rien ne
l'avait vu parce que le verdict venait d'une clé vide.

**Les taux se relisent sans rejouer la skill**, les réponses étant au coffre.

| lot de finances, 22 notés | clé fausse | clé corrigée |
|---|---|---|
| concordance | 14 — 63,6 % | 20 — 90,9 % |
| voisinage | 8 — 36,4 % | 1 — 4,5 % |
| discordance | 0 — 0 % | **1 — 4,5 %** |
| précision | non publiée | 27 justes sur 42 rendues — 64,3 % |

Au lot de financement, le rappel ne bouge pas — 6 sur 6 — et la précision est
neuve : **6 justes sur 13 rendues, 46,2 %.** Elle n'avait jamais été publiée sur
ces deux lots : la dimension a été ajoutée au noteur après leur mesure, et aucun
fil ne l'avait relue depuis. **Elle est basse, et c'est la sortie neuve du
relevé** — la skill trouve l'adresse, et elle en ramasse d'autres avec.

*Les deux lectures ne se comparent pas comme deux mesures de la skill : c'est la
même sortie, notée deux fois. Ce qui se compare, ce sont les deux clés.*

### A-380 — L'écart de compte des liasses est fermé par explication, non par comblement

**Le banc portait « deux manquent, et l'écart se relève plutôt qu'il ne se
comble ».** Il est relevé, et les deux causes n'en font pas une.

Le contre-budget est annoncé à 39 amendements. Les trois liasses portent **38
en-têtes**, et **37 numéros portent un couple**.

- **le n° 37 est absent des trois pièces.** Aucun en-tête ne le porte : il n'est
  ni perdu par l'extracteur ni mal découpé, il n'y est pas.
- **le n° 8 porte un dispositif et aucun exposé sommaire.** Son en-tête est là ;
  le couple ne se forme pas, et un couple sans exposé n'est pas un cas.

**La liasse de financement porte 6 numéros**, et non les 8 que la soustraction
laissait attendre. Le banc annonçait 8 « restants » : c'était une déduction, pas
un relevé.

*Fait relevé au passage et qui fait un cas d'épreuve* : un couple de la liasse de
financement porte une ligne de rattachement qui dit littéralement « Après
l'article X ». **Le déposant n'a pas résolu son propre véhicule.** C'est `G1` par
l'absurde : le véhicule est une donnée, et la donnée manque.

### A-381 — L'archive se remplace, et l'ordre des gestes est ce qui le permet

**Mesuré, non estimé.** Cinq pièces de l'appareil ont changé au fil du banc, et
elles vivent dans l'archive technique. La sortir de l'archive par la table
d'exception d'A-349 a été écrite, puis **retirée avant d'être versée** : elle
ouvrait un trou de restauration. L'archive du coffre aurait continué de porter
les anciennes versions, `coffre.py deplier` les aurait écrites au dépôt, et
`restaurer.py` — qui **n'écrase jamais un fichier présent** — n'aurait pas posé
les neuves par-dessus. **Le coffre aurait rendu l'ancien appareil sans rien
dire.**

L'archive se remplace donc en entier. Elle passe de 1 685 571 à 1 704 181 octets,
77 fichiers, et **son dépliage est prouvé 77 sur 77 à l'octet avant tout
versement**. Ce qui rend le remplacement possible est l'ordre des gestes d'A-357,
et lui seul : **supprimer, puis verser**. La pièce neuve n'est pas créditée de la
place que l'ancienne libère (A-312), et une archive de cette taille ne se réécrit
pas par-dessus elle-même.

*Ce que la table d'exception reste* : bonne pour une pièce qui n'a jamais été
dans l'archive — c'est le cas des deux référentiels de rédaction et des deux
modules de la réapplication. Elle est mauvaise pour une pièce qui y est déjà,
tant que l'archive n'est pas réécrite au même geste. **La règle manquait, et elle
s'écrit ici.**

*Relevé au même geste, et c'est A-364 qui se répète* : le premier banc était au
coffre, l'index du coffre le déclarait, et **la table curée de
`generer_index.py` ne le portait pas.** Le fil qui l'a versé a écrit l'index sans
porter son entrée là où elle vit. Régénérer l'index l'aurait dé-déclaré en
silence ; c'est `I2` qui l'a vu, et l'entrée est portée. **Un artefact déclaré
dans le dérivé et absent de la table curée est un artefact qui disparaît au
prochain rejeu.**

### A-382 — Un générateur joué à la main a écrasé le référentiel de doctrine, et c'est ma faute

**Faute de Claude, constatée et réparée dans le même geste.**
`construire_positions.py` prend **un seul argument, sa sortie**. Je l'ai appelé
avec deux, source puis destination, et il a écrit les positions **par-dessus
`referentiels/REF_doctrine.json`**. Le référentiel de doctrine a été corrompu au
dépôt pendant deux commandes.

**La réparation est mécanique et prouvée.** Le fichier a été repris de l'archive
dépliée et comparé à son empreinte : `348132` octets,
`8beb2e0fd63ba268a8bc8f6e8d9038800c1582d13600408a9cf6a8ec0eae149f`, **identique**.
Puis `positions.json` a été régénéré **par la règle du `Makefile`**, et il
ressort à `242572` octets, `b159cb9e…8cdbe4e` — exactement ce qu'A-356 avait
prouvé le 20260904.

*Ce que la faute enseigne, et c'était déjà écrit* : A-343 dit que le rejeu passe
par la règle du `Makefile`, jamais par un appel à la main. La règle y était pour
la reproductibilité ; **elle protège aussi de l'écrasement**, parce qu'elle porte
l'ordre des arguments. Un générateur ne se joue pas à la main sans avoir lu sa
ligne d'usage — et la mienne était à trois lignes du haut du fichier.

### A-383 — Le banc est une pièce de la machine, donc dû au déménagement d'A-375

**Constaté à la clôture, et cela revient à l'auteur.** A-375 décide que le point
de vérité de chaque pièce de la machine est au projet machine, et que le coffre
actuel n'en garde aucune copie vivante. **Le banc construit ici est une pièce de
la machine**, et il est versé au coffre actuel parce que c'est le seul que ce fil
puisse atteindre : une session ne voit qu'un projet.

Ce qui est dû au transfert, et l'inventaire se tient maintenant plutôt qu'après :

```
methode/banc_gl.md
methode/prompt_fil_joueur_banc_gl.md
referentiels/lots_epreuve.json
appareil/scinder_liasses.py
appareil/cles_eval_gl.py
appareil/noter_eval_gl.py
appareil/controle_cles_gl.py
les trois liasses PDF, qui rentrent par pièce jointe
```

**La clé ne se transfère pas** : elle se régénère des pièces jointes de l'autre
côté, en une commande, et c'est ce qui rend le banc transportable.

*Et le déménagement change la mesure, ce qui est l'argument d'A-375 lui-même* :
éprouvée dans le projet qui la porte, la chaîne est éprouvée **sans la doctrine
sous la main** — ce qu'A-267 exige de toute étape de la machine. Les taux relus
ici l'ont été avec le coffre à portée ; ils sont donc des plafonds pour ce que la
version diffusée sait faire, et non des planchers.

### A-384 — Un second fil versait au coffre pendant celui-ci, et cela se constate

**Relevé mécaniquement, à `make restauration`.** Le registre restauré en
ouverture faisait 120 969 octets ; l'empreinte de référence en attendait 130 865 ;
une seconde lecture, en fin de fil, en a rendu 132 721. **Le coffre a bougé trois
fois pendant ce fil**, et l'index qu'il porte n'était plus celui que les
empreintes décrivaient.

**Ce que la procédure a bien fait.** `restaurer.py` a vu les deux états du
registre, a retenu le plus récent et **a nommé celui qu'il écartait, avec son
horodatage** — c'est exactement ce que sa garde promet. Le bloc de ce fil est
porté sur le corps le plus récent, par découpe et non par recopie.

**Ce qui reste ouvert, et ce n'est pas de la tambouille.** Rien n'empêche deux
fils de verser la même pièce, et le second efface le premier sans le dire. Ce fil
n'a pas de quoi le régler : il l'a constaté, il a relu avant d'écrire, et il
l'inscrit. *La règle « une seule tranche active à la fois » suppose un seul fil
actif ; elle n'est pas outillée.*

## 20260907 — Le matériel entre par une valise, et l'à-blanc devient la moitié d'une mesure

### A-376 — Le matériel voyage dans une valise séparable, et une étape nomme un rôle plutôt qu'un fichier

**Tranché par l'auteur le 20260907**, contre une lecture trop courte d'`A-368` que Claude avait tenue pour un interdit de principe. *La question n'est pas « la doctrine dedans ou dehors », c'est **dépendance ou commodité**.* Le motif existait déjà, isolé sur un cas : la source de niches est une commodité, non une dépendance, et sans elle la skill retombe sur le gage standard qu'elle écrit. Il devient général.

**Trois règles, et elles se tiennent ensemble.**

1. **Aucune étape ne dépend du matériel.** Elle déclare ce qu'elle rend quand il manque, et le contrôle de généralisation le signale quand elle ne le dit pas. **Le mode à blanc n'est pas un mode de test, c'est le mode de base.**
2. **Une étape nomme un rôle, jamais un fichier.** « Un réservoir d'arguments sourcés », « une source de niches », « les annexes du texte déposé ». C'est le dossier qui dit quel fichier tient le rôle. Un tiers y branche les siens, et rien de ce qui identifie n'apparaît dans une skill.
3. **Le matériel vit dans une valise séparable et optionnelle.** On la retire pour diffuser, on la garde pour l'usage propre. C'est ce qui autorise la doctrine à y entrer sans que la machine en dépende.

**L'à-blanc ne disparaît pas, il devient la moitié d'une mesure.** Le banc se joue **deux fois sur la même population aveugle** — à blanc, puis équipé. **L'écart entre les deux taux est la valeur du matériel**, un chiffre et non une impression. Les deux passes se comparent au sens d'`A-308`, seul l'équipement changeant.

**La doctrine entre projetée en clair, jamais brute.** Arguments et chiffres sourcés, écrits pour être lus, sans aucune nomenclature interne. *La projection n'est pas un coût de production : c'est elle qui sépare la machine de la source.* Le brut emporterait la nomenclature, et toute sortie qui s'y appuie serait à nettoyer avant de sortir.

**Ce que la valise porte au premier tour** : les annexes enrichies du texte déposé — taxes affectées, dépenses fiscales —, qui sont la matière de la troisième branche du gage, et un réservoir d'arguments sourcés pour l'exposé.

*Amende `A-368`* : son exclusion vaut pour le socle du projet machine, non pour la valise. *Restent interdits* : qu'une étape nomme une pièce de la valise, et qu'elle échoue en son absence. *Écarté* : la doctrine comme dépendance ; le référentiel brut dans la valise ; deux points de vérité pour une même pièce.

**Ce que l'amendement oblige à reprendre avant la bascule** : le contrat de la chaîne, pour y écrire la règle du rôle ; les skills diffusables, dont le vocabulaire traite encore la base documentaire absente comme un cas dégradé ; la troisième branche du gage, qui cite les annexes par leur nom au lieu de leur rôle ; la procédure de contrôle, pour que les deux configurations soient deux passes d'une même population et non deux bancs.

## 20260907 — Le déploiement s'accélère : le projet machine se crée et reçoit le banc

### A-375 — Le projet machine se crée maintenant, et le banc s'y joue plutôt qu'au projet actuel

**Tranché par l'auteur le 20260907**, en accélération assumée du calendrier. Le projet dédié à la machine **se crée immédiatement** et reçoit son sous-ensemble sans attendre. **Le banc bout en bout — les chouchous d'abord, les cas déposés ensuite — s'y joue**, et non au projet actuel.

*Amende `A-368` sur son calendrier et sur le lieu de l'épreuve.* Tombent : « le montage et les tests restent au projet actuel jusqu'au dixième chouchou validé » et « copie en fin de deuxième jour ». **Tiennent, et sans changement** : le périmètre du sous-ensemble, et l'interdit d'écrire à deux endroits.

**L'interdit devient plus exigeant, pas moins.** Dès la copie, **le point de vérité de chaque pièce de la machine est au projet machine** ; le projet actuel n'en garde aucune copie vivante. Une pièce qui vivrait aux deux endroits est un second point de vérité, et c'est ce que la maison refuse depuis toujours.

**Ce que l'accélération achète, et c'est l'argument de fond.** Éprouver la machine dans le projet qui la porte, c'est l'éprouver **sans la doctrine sous la main** — exactement la condition qu'`A-267` pose à toute étape de la machine. Le banc joué au projet actuel aurait mesuré une capacité que la version diffusée n'a pas.

**Le transfert passe par pièces jointes.** Une session ne voit qu'un projet : le fil ouvert sur le projet machine ne peut rien aller chercher au coffre actuel. Les pièces s'exportent d'un côté, se téléversent de l'autre, et l'inventaire de ce qui est parti se tient.

*Écarté* : attendre le dixième chouchou pour basculer. *Caduc* : le calendrier de `A-368`, et lui seul.

## 20260907 — La stratégie de la machine est arrêtée, et la v1 est bornée à deux jours

*Arbitrages rendus par le fil « stratégie de la machine », tenu hors de l'atelier les 20260906 et 20260907, et portés ici par le fil d'inscription. Numérotation à la suite d'A-366. Les relevés postérieurs sont du fil d'inscription, datés, et ne modifient aucune décision.*

### A-367 — L'interface de la v1 est un projet dédié et un zip, et trois arrêts la tiennent en conversation

**Tranché par l'auteur le 20260907.** La machine s'utilise dans un projet Claude public portant ses instructions et ses skills ; en version dégradée, un zip de skills installable. **Trois arrêts « je vérifie et j'ajuste »** dans la conversation : dispositif, exposé, modificatif.

*Écarté* : toute interface externe appelant l'API. Elle n'aurait sous la main ni le dépôt de droit ni les skills, et elle n'est pas atteignable dans le délai d'un à deux jours.

*Relevé postérieur, 20260907, par le fil d'inscription* : **la création d'un projet public est fermée par les contrôles de l'organisation.** La décision tient, son support change — un second projet **privé** porte le sous-ensemble, et la diffusion à un tiers passe par les skills enregistrées et par le zip, jamais par un projet. Publier reste une décision distincte, à reprendre le jour où un tiers demande le code.

### A-368 — Le projet actuel ne se découpe pas, le projet dédié en reçoit un sous-ensemble

**Tranché par l'auteur le 20260907.** Le projet Résolution n'est pas découpé. Le projet dédié reçoit **un sous-ensemble** : les skills de la chaîne, le contrat, le gabarit d'exposé, les grilles de portes et de recevabilité, la règle de gage, et plus tard la digestion du texte déposé. Il n'emporte ni manuscrit, ni doctrine, ni positions, ni référentiel de normes, ni Constitution, ni loi organique. Le dépôt de droit est partagé et hors jauge.

**Le montage et les tests restent au projet actuel jusqu'au dixième chouchou validé**, la copie se fait en fin de deuxième jour, et **rien ne s'écrit à deux endroits avant**.

*Écarté* : découper le projet actuel avant de basculer. *Caduc* : l'hypothèse de découpage posée à l'ouverture du fil de stratégie.

### A-369 — La recevabilité se joue en liste de contrôle, et l'étape n'est pas outillée en v1

**Tranché par l'auteur le 20260906.** Le rattachement n'est pas outillé pour la v1. La recevabilité se joue par le test de rattachement, par la grille des portes de la loi organique relative aux lois de finances en verbatim, et par les portes de la loi de financement — `LO 111-3-6` à `LO 111-3-8` —, tenues en liste de contrôle dans la chaîne. Les bases existantes, règles de gage et dépense à valoriser, suffisent à cette phase.

*Écarté* : outiller le rattachement avant le premier bout en bout. *Caduc* : le fil « recevabilité légère » prévu au schéma du 20260906.

### A-370 — Le gage s'écrit au lieu de se laisser à trancher, et sa formule est relevée

**Tranché par l'auteur le 20260907.** La skill de rédaction cible **écrit le gage**, en dernier paragraphe du dispositif. Quatre branches, dans l'ordre.

1. **La mesure produit-elle une perte de recettes ?** Sinon, pas de gage : une charge nouvelle ne se gage pas.
2. **La consigne du dossier** — « sans gage », « gage fourni », « gager sur telle niche ».
3. **Sans consigne, une niche en rapport** — même impôt ou même secteur —, cherchée au référentiel de normes puis à l'annexe des dépenses fiscales. **Une niche ne se gage qu'une fois par lot.**
4. **À défaut, le gage standard**, formule entière, État seulement.

**Le gage est un paragraphe de l'amendement, jamais un fragment du texte cible.** L'explication du gage postiche reste à l'exposé sommaire (A-224).

**La formule standard, relevée sur pièce** — source : amendements à l'Assemblée nationale au projet de loi de finances pour 2026, texte n° 2247, janvier 2026, commission des finances et séance, formule constante :

> La perte de recettes pour l'État est compensée à due concurrence par la création d'une taxe additionnelle à l'accise sur les tabacs prévue au chapitre IV du titre Ier du livre III du code des impositions sur les biens et services.

*Non tranché, et cela ne se comble pas de mémoire* : les formules pour une perte supportée par les collectivités et pour une perte supportée par les organismes de sécurité sociale. **Elles se relèveront sur pièce au premier cas concerné.**

*Écarté* : un fil « gage » distinct ; refuser de gager en cas de difficulté. *Caduc* : la mention « gage » à la ligne des non-tranchés de la fiche de rédaction cible.

*Relevé postérieur, 20260907* : le § 10 est à la skill enregistrée et il a passé le contrôle de généralisation à zéro échec. **Il ne se verse pas au coffre** : le point de vérité d'une skill est la skill enregistrée, jamais une copie (A-269).

### A-371 — Un article manquant se résout au dépôt de droit, et une recherche ne vaut jamais verbatim

**Tranché par l'auteur le 20260907.** Un article absent du dépôt de droit — codifié ou non, siège en loi de finances antérieure compris — s'obtient en **ajoutant l'identifiant du texte au fichier des codes** ; l'action du dépôt rafraîchit, le fil suivant clone. La recherche publique reste possible **en dernier recours et en repérage seulement** (A-234) : elle ne fournit jamais un verbatim. Les sites de l'Assemblée et du Sénat servent au texte déposé, au texte adopté, aux amendements et à leur sort, et aux formules de gage — **jamais au droit consolidé**.

*Écarté* : traiter le droit non codifié comme une borne définitive de la matière. *Caduc* : le constat de borne du prompt de stratégie, pour ce qui concerne la voie de résorption.

*Relevé postérieur, 20260907* : le dépôt est **ancré au projet en lecture**, et la lecture est vérifiée depuis l'atelier — révision `553a723` atteinte. **L'écriture n'est pas ouverte pour autant** : aucun jeton et aucun client n'est disponible à l'atelier. Pousser le module de coordination demande un jeton posé, ou la machine de l'auteur.

### A-372 — L'ordre de la liasse suit le texte en discussion, la doctrine ordonne à l'intérieur

**Tranché par l'auteur le 20260907.** Les amendements d'une liasse se rangent **dans l'ordre des articles du texte en discussion**, en indicatif global ; à l'intérieur d'un même rang, l'ordre des blocs de doctrine. Sauf consigne contraire de l'utilisateur.

*Écarté* : l'ordre de doctrine comme ordre principal. *Précise A-310*, qui laissait l'ordre de dépôt entier à l'auteur : l'indicatif est désormais écrit, la chute et l'ordre final restent à lui.

### A-373 — Le socle reste le texte initial, et l'année est un paramètre du dossier

**Tranché par l'auteur le 20260907.** Le socle est le **texte initial déposé par le gouvernement**, n° 1906, octobre 2025. On y reste.

**Année, numéro de texte et fichier de socle sont trois paramètres du dossier** — jamais inscrits dans une skill, jamais dans le contrat de la chaîne. Architecture pour l'exercice suivant : socle remplacé par le même extracteur, digestion régénérée, appariement doctrine contre texte rejoué ; **les blocs de doctrine, eux, ne bougent pas**.

*Fait relevé* : le projet de loi de finances pour 2026 a porté **deux numéros** à l'Assemblée, n° 1906 au dépôt et n° 2247 en janvier 2026. *Écarté* : reprendre le socle sur le second.

### A-374 — Le banc bout en bout part de dix mesures choisies, les cas déposés viennent en troisième lot

**Tranché par l'auteur le 20260907.** Le premier banc bout en bout porte **dix mesures choisies par l'auteur**, couvrant une niche, un opérateur, une taxe, une dépense, une refonte complexe et d'autres types, **en deux lots — trois puis sept**. Les cas déposés par un tiers forment le **troisième lot**, et c'est le seul qui porte une vérité-terrain.

**Le protocole.** Énoncés donnés comme un tiers les donnerait, sans adresse d'article ni identifiant interne. **Un fil vierge par lot.** Trois arrêts par mesure. Verdict `déposable` · `à corriger` · `hors capacité`, avec l'étape fautive nommée. **Chaque correction devient un cas au banc.** Clôture de lot avec le taux par étape, et les corrections remontées aux skills **en une seule opération**.

**L'ordre d'assemblage qui en découle**, tiré des dépendances et non d'un calendrier : inscription et versements d'abord ; puis les dix énoncés ; puis le bout en bout sur trois mesures simples ; puis l'exposé sommaire éprouvé et la liasse assemblée sur ces trois sorties ; puis le bout en bout sur les sept restantes ; puis la copie au projet dédié et le zip ; puis le lot des cas déposés. **Ensuite seulement**, d'ici à l'exercice suivant : digestion article par article, appariement doctrine contre texte, lieu d'arrivée dans le texte en discussion, extracteur rejouable. *La dépendance qui commande : le lieu d'arrivée et l'ingestion de l'exercice suivant dépendent de la digestion, qui dépend du socle, qui existe.*

**La priorité est nommée** : que la machine tienne, en un à deux jours, l'item individuel — une mesure, un amendement. La découpe complète du corpus en mesures portables vient après.

*Écarté* : commencer par les cas déposés ; commencer par la découpe complète du corpus.

*Relevé postérieur, 20260907* : **le fil des chouchous a déjà tourné** et son banc est au coffre — `methode/banc_chouchous.md`, **quinze mesures et seize énoncés**, en quatre lots. L'écart au dix en deux lots ne se tranche pas ici : soit le banc arrête la composition et A-374 se lit sur elle, soit les dix se prélèvent dans les quinze. **Il remonte à l'auteur.**

## 20260906 — « Gratuit » devient un contrôle, et quatre pièces sortent du projet

### A-365 — « Gratuit » ne se dit que pour être nié, et c'est mécanique

**Arbitré par l'auteur le 20260906**, relevé sur le site : *rien n'est gratuit,
tout est payé par quelqu'un, et c'est la base de la doctrine.* Le mot ne
s'emploie donc qu'à charge.

**En cherchant où l'inscrire, un manquement de treize jours est apparu.** A-53
posait le 20260824 que le lexique n'est pas une préférence de style mais une
règle vérifiable, et qu'il était « porté à `controle_sortie.py` ». **Il ne l'a
jamais été** — aucun des six termes n'y figure. Une règle qu'on déclare portée
sans la porter est pire qu'une règle non écrite : on la croit tenue.

**`appareil/controle_lexique.py`**, joué à `make controle`, sort `L1`. Deux
familles de termes. Les **proscrits simples** ont un substitut — baisse d'impôt,
prélèvements obligatoires, fonctionnaires, les actifs, il est évident que. Les
**proscrits de doctrine** n'en ont pas : leur emploi affirmatif contredit ce que
le corpus démontre, et « gratuit » est le premier.

**La dénonciation se reconnaît, elle ne se devine pas.** Un marqueur de fausseté
ou de négation dans la **même phrase** — « gratuité apparente », « faussement
gratuites », « rien n'est gratuit » — et l'emploi passe. La fenêtre est la
phrase : un démenti trois phrases plus loin ne rattrape pas une affirmation.
Éprouvé dans les deux sens avant d'être admis.

*Relevé au passage, et c'est rassurant* : les deux emplois du mot au
`REF_doctrine` sont déjà à charge — « études faussement gratuites », « la
gratuité enferme l'étudiant ». La doctrine tenait la règle avant qu'elle soit
écrite.

*Ce que le module ne fait pas* : il ne lit ni la méthode, ni l'appareil, ni les
références — ces documents parlent **du** mot. Et le reste du lexique d'A-53 y
est désormais, mais il n'a jamais été éprouvé sur un livrable réel : le seul
livrable au dépôt de ce fil sort à zéro.

### A-366 — Quatre pièces sorties se déclarent aux manquants, elles ne s'effacent pas

**Sorties par l'auteur, deux constatées et deux annoncées.**
`input/guide-public-du-budgetaire-2023.pdf` et `input/NL_cba-guidance.pdf` ont
disparu du coffre entre le 20260903 et le 20260904, constatés à l'ouverture du
fil d'éval. `Comparaison_internationale.pdf` — l'annexe des régimes de retraite
comparés — et `ResolutionD1a.png` sont retirés le 20260906, la première avec
l'intention déclarée de la refaire.

**Aucune n'a de digestion, et aucune ne se recompose** : un binaire ne se refait
pas par le modèle. Les effacer de la table les ferait disparaître des renvois
sans bruit. Elles vont donc au bloc `manquants`, avec leur motif et ce qui les
attend — c'est exactement ce à quoi ce bloc sert. Neuf manquants déclarés.

**La stratégie réseaux, elle, reste au projet** — l'auteur la croyait retirée,
elle y est encore. Sa part utile est digérée depuis le 20260824 : le lexique
(A-53, désormais joué), la date de parution du livre et son identification au
manuscrit par recoupement verbatim (A-55), trois angles morts (A-54). Ce qui
n'est digéré nulle part : l'architecture des comptes, le plan de lancement, les
cinq postures, les scripts. **Sa sortie ne coûte rien au corpus si elle
intervient après une digestion courte**, et perd le reste sinon.

## 20260904 — L'éval de la rédaction cible a tourné

*Fil de production, ouvert et clos le 20260904. Il n'a pas écrit la skill, il ne
l'a pas corrigée, et il n'a rédigé aucune colonne C de son cru. Numérotation à la
suite d'A-357.*

### A-358 — L'unité de la notation est le bloc de disposition, pas le couple

**Relevé en construisant l'échantillon, et c'est la trouvaille du fil.** Le
couple (alinéa, adresse) est la bonne unité pour le partage calibrage / épreuve —
il compte des occasions de modifier. **Il n'est pas l'unité de ce qu'on note.**

Le texte déposé écrit en arbre : « 6° Au I de l'article 1418 : » porte l'adresse,
et ce sont les `a)`, `b)`, `c)` qui suivent qui portent les opérations. Le couple
ne retient que le chapeau, parce que lui seul nomme l'article. **Noter la skill
sur le chapeau seul, c'est la noter sur une phrase qui ne prescrit rien** ; et
**écarter les chapeaux ferait un banc plus facile que le texte réel**, puisque ce
sont eux qui portent le cas dur du contrat — plusieurs opérations sur un même
article, rendues en une seule colonne C.

Le bloc est donc l'alinéa du couple plus, s'il ouvre par un deux-points, tous
ceux qui le suivent jusqu'au premier de niveau égal ou supérieur. Le niveau se
lit au marqueur de tête, jamais à une indentation que l'extracteur ne rend pas.
`appareil/blocs_disposition.py`. **Sur 42 cas tirés, 24 blocs font plus d'un
alinéa**, et le plus gros en fait quatorze.

### A-359 — Le banc s'échantillonne, et la règle s'écrit avant le tirage

**380 couples au lot d'épreuve ; les jouer tous demande un fil par poignée de cas
et plusieurs heures.** Une éval qu'on ne peut jouer qu'une fois ne mesure pas une
correction, et c'est tout l'objet du banc. On échantillonne donc, et la règle est
du code écrit avant que le premier couple soit regardé — même exigence qu'A-330
sur le partage lui-même : `appareil/echantillon_epreuve.py`.

**Stratifié proportionnel, pas régulier, aucune graine.** Une graine
pseudo-aléatoire est un choix caché que personne ne peut recompter ; un pas
régulier se recompte et couvre tout le texte, là où « les n premiers de chaque
strate » tasserait l'échantillon sur les premiers articles. Les couples **hors
strate** — ceux dont l'opération n'est pas à la liste fermée — sont dans
l'échantillon à leur poids : les écarter ferait, là encore, un banc plus facile
que le texte.

**42 cas tirés pour 40 voulus** — l'arrondi par strate se dit, il ne se rattrape
pas en piochant dans la plus grosse.

### A-360 — L'aveuglement se tient par des fils séparés, et il se contrôle sur les transcripts

**Trois rôles, trois fils, et aucun ne voit ce que voit l'autre.** Six fils ont
rédigé les énoncés d'entrée en lisant la disposition de l'administration ; sept
fils ont joué la skill en ne voyant que l'énoncé, l'adresse d'article et le
dépôt de droit ; la notation est mécanique. **Un fil qui a vu la disposition ne
peut plus juger ce qu'une skill en rend**, et la consigne ne suffit pas à le
garantir.

**Elle a donc été vérifiée, et non tenue pour acquise.** Les transcripts des sept
fils joueurs ont été relevés sur disque : **chacun ne porte les trois chemins
interdits qu'une fois, celle de son propre prompt.** Aucun n'a ouvert le terrain.

**La règle des énoncés est écrite** — `methode/regle_enonces_eval.md` —, elle
l'a été avant qu'un seul énoncé existe, et elle se joue :
`appareil/controle_enonces.py` refuse tout verbe de la grammaire modificative,
tout marqueur de subdivision, tout énoncé qui ne nomme pas son article. **Les 42
énoncés passent à zéro anomalie.** Trois cas sont déclarés `indicible` — l'effet
ne se dit pas sans nommer une subdivision : c'est une limite du banc, pas une
note, et ils sortent du compte.

### A-361 — Ce que l'éval mesure, avec ses réserves, et ce qu'elle ne mesure pas

**Population.** 42 tirés, 3 indicibles, **8 hors capacité** — le siège est hors
de l'extrait de droit, la skill le déclare et c'est le comportement attendu —,
**31 notés**. Dégradation `partiel` : les joueurs ont eu l'énoncé et le dépôt de
droit, pas la recherche publique que le proxy refuse, pas la doctrine non
dépliée. **Un taux mesuré ainsi est un plancher.**

| critère | strict | en équivalence |
|---|---|---|
| article visé | 94 % exact | **100 %** cité dans la disposition |
| opération | 32 % | **71 %** en nature |
| portée | 39 % | **non mesurable** |
| couverture des effets | — | 87 % complète, 95 % en moyenne |
| les trois ensemble | 26 % | **68 %** |

**Réapplication : 41 colonnes sur 41, à l'octet.** Elle a été **rejouée par le
noteur**, jamais crue sur la parole du fil qui a rendu la disposition.

**Trois réserves, et elles font partie du résultat.**

**Les deux écarts d'adresse ne sont pas des erreurs.** Sur une insertion
d'article, le socle relève l'article d'ancrage — « après l'article L. 314-12 » —
et la skill nomme l'article créé — « L. 314-12-1 ». Les deux sont justes, et la
disposition écrite porte les deux. Le critère qui lit ce que la skill a **écrit**
plutôt que ce qu'elle a **déclaré** sort à 100 %.

**La portée n'est pas mesurable en l'état, et le taux de 39 % note le
détecteur.** `partage_calibrage.cible` lit la cible en tête de phrase — « Le
second alinéa … est supprimé » — et non en complément circonstanciel — « Au
deuxième alinéa, les mots : « X » sont remplacés par … », qui est la forme la
plus courante du texte réel. **71 % des portées relevées sortent `indéterminé`,
des deux côtés.** Le rendre mesurable est un travail d'appareil ; il précède
toute conclusion sur la portée, et il est porté au fil suivant.

**La réapplication à 100 % ne dit rien de la justesse d'un C.** Elle dit que
chaque disposition écrit bien le C que son auteur a voulu. Sur l'article
L. 314-24 du code des impositions sur les biens et services, l'administration
réécrit l'article entier ; la skill retranche des alinéas, et sa réapplication
passe. **La porte est cohérente et elle est aveugle**, exactement comme le
contrat l'annonçait — et c'est maintenant démontré, chiffres en main, plutôt
qu'affirmé.

*Ce que l'éval dit à corriger, et rien d'autre* : la couverture d'un article
travaillé en plusieurs endroits — quatre cas sous-couvrent, l'un massivement,
trois opérations rendues sur huit —, et le choix entre réécrire et retrancher.
Les 135 doutes déclarés sur 31 cas, aucun cas n'en étant dépourvu, sont la sortie
la plus solide de l'étape et il ne faut rien y casser.

### A-362 — La table d'équivalence légistique est proposée, et elle revient à l'auteur

**L'écart entre 32 % et 71 % n'est presque pas un écart d'effet.** Trois familles,
mesurées : l'administration groupe — « les articles X et Y sont abrogés » — là où
la skill écrit deux phrases ; elle *supprime* une subdivision là où la skill
l'*abroge* ; elle *complète* un article là où la skill *insère* après le dernier
alinéa. Dans les trois cas, le droit écrit est le même.

**Neutraliser ces familles est un jugement de légistique, donc un jugement de
fond.** Ce fil ne le rend pas. La table vit dans
`appareil/noter_eval_disposition.py`, déclarée `proposée et non validée`, et
**les deux taux se publient** — le strict, qui ne l'emploie pas, et celui en
équivalence, qui l'emploie. Aucun ne remplace l'autre tant que l'auteur n'a pas
tranché.

### A-364 — La carte levait depuis deux jours, et personne ne pouvait le voir

**Constaté à la clôture, en la régénérant.** `appareil/generer_carte.py` pointait
encore `methode/ETAT_DU_CHANTIER.md` et `sources/gabarit_expose_sommaire.md` —
deux chemins renommés les 20260902 et 20260901. Le générateur lève un `KeyError`
sur le premier des deux, donc **la carte n'a pas pu être refaite depuis ce
renommage**, et celle que le coffre portait était en retard sur l'index sans que
rien ne le dise.

**Ce que l'incident enseigne, et qui vaut au-delà de la carte.** Un renvoi mort
dans un générateur ne se voit qu'au rejeu. `controle_index` compte les chemins
de l'index ; il ne joue pas les générateurs, donc il ne voit pas leurs renvois.
Un artefact du coffre qu'aucun fil ne régénère peut vieillir indéfiniment.
**A-19 fait de la carte la première chose que lit un fil neuf** : elle mentait
depuis deux jours.

*Réparé, et la carte est reversée* — 11 familles, 211 artefacts classés, 5
renvois morts déclarés. *Non réparé, et inscrit* : rien ne contrôle qu'un
générateur du coffre tourne encore. Le fil qui voudra fermer ce trou jouera tous
les générateurs à vide et comptera ceux qui lèvent.

### A-363 — L'atelier d'une éval n'a pas de place au coffre, et il se range à part

**Quinze pièces sortaient à `I2` : le terrain, l'échantillon, les six lots
d'énoncés et les sept lots de réponses.** Les déclarer une à une aurait chargé
l'index de quinze entrées volatiles ; ne pas les déclarer aurait laissé une
anomalie permanente.

**Elles vont dans `eval/`, ignoré comme `coffre/`, `droit/` et `plf/`.** Ce qui
se verse tient en trois pièces à `livrables/eval_disposition/` : les énoncés,
qui ne se régénèrent pas — des fils les ont écrits —, le **relevé condensé** de
ce que la skill a rendu, et la notation.

**Les colonnes A et C ne se versent pas.** Elles pèsent un demi-mégaoctet ; A est
du verbatim régénérable depuis le dépôt de droit, C se refait en rejouant l'éval.
Le relevé garde ce qui ne se refait pas : l'adresse visée, la forme littérale et
les doutes.

## 20260904 — Le registre ne repassait plus au coffre, et la première libération est faite

### A-357 — `positions.json` sort du coffre, l'auteur l'a tranché, et la place est mesurée

**Décision de l'auteur, prise le 20260904 sur la preuve d'A-356.** Le
référentiel des positions ne se verse plus. Il reste un artefact du dépôt,
produit par `construire_positions.py`, et l'index le porte à `coffre: false`.

**La sortie a demandé un ordre précis, parce que l'archive ne pouvait pas se
remplacer.** Replier l'archive sans les positions donne 1 631 154 o, mais son
versement est contrôlé sur le total **avant** retrait de l'ancienne (A-355) :
il aurait été refusé. L'ordre tenu est donc **déplier, replier, vérifier,
supprimer, verser** — la nouvelle archive a été dépliée dans un répertoire
témoin et ses 70 fichiers comparés **à l'octet** à ceux du dépôt, zéro
divergence, avant que `technique/coffre.txt` ne soit supprimé du projet.

**Ce que l'opération a rendu, mesuré à `project_info` avant et après** : la
jauge passe de **1 919 586 à 1 830 475** sur 2 000 000. **89 111 jetons
rendus**, pour une marge qui passe de 80 414 à **169 525**. Le gain dépasse le
poids du seul référentiel : l'archive s'écrit plus courte à plusieurs endroits.

**Les empreintes sont relevées au même geste** — 144 empreintes, celle de
`positions.json` retirée comme périmée et plus déclarée à l'index. Deux
artefacts restent sans empreinte, `methode/passation_site.md` et
`methode/prompt_eval_disposition_cible.md` : ils ne sont pas au dépôt de ce fil,
et leur empreinte se relèvera au premier fil qui les déplie.

*Ce que la sortie ne règle pas* : `notes_manuscrit.json` et les quatre dérivés
HTML restent des candidats non prouvés, donc non proposés. Et le retour de
`positions.json` au coffre est désormais interdit sans arbitrage : c'est une
décision de l'auteur, pas un effet de bord d'un `make coffre`.

### A-356 — `positions.json` est prouvé redondant au coffre, et la preuve est à l'octet

**A-346 exigeait la preuve avant le retrait, et la voici pour un des trois
candidats.** `referentiels/positions.json`, 242 572 o dans l'archive technique,
a été régénéré par la règle du `Makefile` — `construire_positions.py` sur le
seul `REF_doctrine`, avec `justifications.py` et `apports.py`, tous au coffre —
et le fichier obtenu est **identique à l'octet** à celui que le coffre porte :
`b159cb9ee7462691915b2656d4bf147c25775abb4130f8b88a73087da8cdbe4e`, 242 572 o,
sur les deux.

**Ce que le retrait rendrait, mesuré au rapport du versement** : de l'ordre de
60 000 jetons, à comparer aux ~80 000 de marge. C'est la seule des trois pistes
d'A-346 dont la preuve est faite ce jour.

*Les deux autres restent non prouvées, et ne se proposent donc pas.*
`notes_manuscrit.json` demande le manuscrit, que ce fil n'a pas déplié ; les
quatre dérivés HTML demandent leurs sources, non dépliées elles non plus.
**Aucun retrait ne se fait sur une identité affirmée.**

**Le retrait lui-même n'est pas tranché ici** : il touche ce que le corpus
porte, et A-346 le réserve à l'auteur.

### A-355 — La scission du registre est de la tambouille, et elle se mesure avant de se faire

**Le refus est la mesure.** `methode/arbitrages.md`, 344 903 o, a été refusé au
versement : ~86 226 jetons demandés, ~80 414 de marge. Le registre du chantier
ne pouvait donc plus revenir au coffre — et la procédure de clôture, qui exige
une entrée par décision, était mécaniquement infaisable.

**Ce que le refus prouve en plus.** A-312 posait qu'un versement n'est pas
crédité de la place que l'ancienne pièce libère ; on ne l'avait vu que sur un
versement neuf. Ici la pièce **remplace la sienne, à l'identique de rôle**, et
le contrôle se fait quand même sur le total avant retrait. La règle vaut donc
aussi pour les remplacements, ce qui est le cas qui compte : tout document du
coffre qui grossit finit par ne plus pouvoir se réécrire.

**La coupe est au 20260901**, et elle est de forme, pas de fond.
`methode/arbitrages.md` porte le courant — du 20260901 à aujourd'hui, 101 341 o
— et `methode/arbitrages_archive.md` l'antérieur, 244 311 o. Les corps
recomposés sont **identiques à l'octet** à ce que le registre portait avant la
coupe, vérifié avant versement. Le bloc des questions ouvertes reste au registre
courant : une question ouverte qui part à l'archive est une question perdue.

*Ce que la scission ne fait pas, et il faut l'écrire* : **elle ne rend pas un
jeton.** Les deux moitiés pèsent ce que pesait l'entier. Elle rétablit la
faisabilité de l'écriture, pas la marge. La saturation reste entière, et elle
est portée aux questions ouvertes.

## 20260904 — Ouverture du fil d'éval : la dette d'index se solde, et l'empreinte du prompt de fil est périmée

*Fil de production, ouvert le 20260904 après le fil du site. Numérotation à la suite d'A-351.*

### A-352 — Le R1 de `prompt_fil_courant.md` vient de l'empreinte, pas du fichier, et il se dit ainsi

**Mesuré à `make restauration`, non estimé.** `methode/prompt_fil_courant.md`
restauré fait 12 408 o, 246 lignes, `32d284ff08a4566c` ; l'empreinte de
référence attend 27 900 o, 522 lignes, `b7fdbc5f23b36eec`. C'est le seul R1 du
relevé ; R3, R4 et R5 sont à zéro.

**Le fichier n'est pas un faux, et la preuve est mécanique.** Les octets viennent
du transcript de la lecture du coffre, par `restaurer.py`, et le relevé ne voit
qu'**une seule version distincte** de ce chemin — `0 document(s) lu(s) en
plusieurs états`. Le coffre porte donc bien ces 12 408 octets. Ce qui a vieilli,
c'est `methode/empreintes.json` : le fil du 20260904 a versé un prompt de fil
neuf et **n'a pas joué `make coffre`**, qui est ce qui relève les empreintes.

**La règle « on s'arrête sur un R1 » n'est pas suspendue pour autant : elle est
appliquée à ce qu'elle vise.** Elle interdit d'employer une pièce divergente.
Ici la pièce est conforme au coffre et la divergence est au registre. Ce fil
continue, et il l'écrit plutôt que de le laisser passer en silence.

*Ce que cela coûte, et qui le paiera* : l'empreinte reste fausse tant que le
coffre n'est pas replié. **Le premier fil qui joue `make coffre` la remet
d'aplomb**, et il n'y a rien à corriger avant. Trois autres pièces versées le
20260904 sont dans le même cas — `methode/prompt_eval_disposition_cible.md`,
`appareil/reappliquer.py`, `appareil/cas_disposition.py` — et elles n'ont, elles,
aucune empreinte du tout.

### A-353 — Les entrées d'index dues sont portées, et il y en avait une quatrième

**Le prompt du fil en déclarait trois** (§7) : le prompt d'éval et les deux
modules de la réapplication. **Le relevé en trouve une quatrième**, née du fil du
site le même jour et que personne n'avait déclarée : `methode/passation_site.md`.
Elle était au coffre et invisible à l'index, exactement le cas qu'`I6` compte.

Les quatre sont portées à `appareil/generer_index.py` — la table curée, jamais
l'arborescence — et leur famille à `appareil/generer_carte.py`. `I2` et `I5`
retombent à zéro. Les deux modules sont déclarés **hors archive**, à leur propre
chemin : c'est où ils se lisent aujourd'hui, et le premier fil qui replie le
coffre les y ramène en retirant leur entrée de `COFFRE_HORS_ARCHIVE`.

*Ce que le relevé ne règle pas* : `exporter_site.py` et
`referentiels/donnees_site.json`, que la passation du site décrit comme la
nouvelle couture du rendu, **ne sont ni au coffre ni au dépôt**. Le
`generer_site.py` que porte l'archive est celui d'avant la refonte. Ce n'est pas
une entrée d'index qui manque, c'est du code, et cela s'inscrit sans se combler
ici.

### A-354 — Cinq pièces jointes digérées sont sorties, deux documents du coffre ont disparu, et l'index ne le disait pas

**Confrontation mécanique de l'index aux pièces jointes et aux documents du
projet, faite à l'ouverture parce qu'aucun script ne sait la faire.**

**Cinq sources que l'index déclare pièces jointes n'y sont plus** :
`Expose_des_motifs_redaction_GL.docx`, la note n° 1 de Fondapol sur la justice
fiscale, `dgfip_stat_32_2025.pdf`, l'étude IFRAP sur la liste des impôts et
taxes, et l'étude Fondapol sur la taxe Zucman. **Leur sortie est régulière** :
chacune a sa digestion au coffre — `reference/gabarit_expose_sommaire.md`,
`justice_fiscale_1789_fondapol.md`, `sourcage_ir_dgfip.md`,
`nomenclature_prelevements_ifrap.md`, `imposition_du_capital_fondapol.md` — et
R5 veut qu'une digestion chasse son original. Ce qui n'était pas régulier, c'est
que l'index les porte encore comme disponibles.

**Deux documents que l'index déclare au coffre n'y sont plus** :
`input/NL_cba-guidance.pdf` et `input/guide-public-du-budgetaire-2023.pdf`. Tous
deux sont `restaurable: false` — un binaire ne se recompose pas par le modèle.
**Ils sont perdus pour l'atelier tant que l'auteur ne les rejoint pas**, et cela
lui revient : c'est de l'input.

*Ce que ce fil ne fait pas.* Il n'invente pas de champ « sortie » à l'index pour
les cinq, et il ne retire aucune ligne : une source sortie après digestion reste
la source que la digestion cite, et son entrée est ce qui fait résoudre le
renvoi. Le constat s'inscrit, la table ne bouge pas.

## 20260903 — Deux rapports tiers sortent du projet, et la dette de la loi de financement se ferme

### A-350 — Le retrait des deux rapports tiers finance le socle de la loi de financement, et A-346 se ferme le jour de son écriture

**Décision de l'auteur, prise à la clôture du fil de la digestion.** Les deux
rapports tiers ont quitté les pièces jointes du projet :
`RAPPORTLemodelesocialfrancaisGenerationLibreFevrier2025.pdf` — en réalité le
rapport **AIRE**, « Le modèle social français contre les couples », février 2025
— et `201701LIBERunepropositionrealiste_generationlibre.pdf`, **Génération
Libre, LIBER volume II**, janvier 2017.

**Mesuré à `project_info`, dans son unité** : la jauge passe de **1 971 239 à
1 799 049** sur 2 000 000. **172 190 jetons rendus**, pour une marge de 200 951.
La part irréproductible du socle de la loi de financement demandait environ
104 000 : elle rentrait, et elle est versée —
`referentiels/redaction_plfss.json`, 351 968 octets, 55 articles, 1 070 alinéas,
340 adresses.

**A-346 est donc close le jour où elle a été écrite**, et les trois candidats à
la libération qu'elle nommait — les dérivés HTML régénérables, `positions.json`,
`notes_manuscrit.json` — **ne sont pas touchés**. Ils restent des candidats,
instruits et non tranchés, pour la prochaine fois que la jauge mordra.

**A-223 est tenue de bout en bout** : la loi de finances est passée d'abord, la
loi de financement ensuite, et l'ordre ne s'est pas rediscuté sous la contrainte.

*Ce que ce versement ne règle pas, et qui appartient au fil suivant* : le banc de
la rédaction reste celui de la loi de finances seule (A-347). La part versée du
socle de financement le rend désormais **partageable**, mais un second banc est
une décision de fil, pas une conséquence du versement.

### A-351 — Une pièce sortie n'est pas une pièce digérée, et le registre le dit dans les deux sens

**Relevé au même geste.** Le retrait libère la jauge ; il ne fait pas entrer la
matière. Les deux rapports gardent leur verdict du 20260902 — **digestion due**,
inchangé —, et ils ne sont plus au projet : ils **rentreront par pièce jointe du
fil qui les digérera** (A-234), comme le guide néerlandais et les classeurs.

**R5 se lit désormais par ses deux bouts.** Le registre des digestions posait
qu'« une digestion chasse son original » : l'original sort quand la digestion
entre. Ici l'ordre est inverse — l'original sort d'abord, et la digestion lui
doit son retour. **La règle tient dans les deux sens, à une condition : que la
référence exacte de la pièce sortie soit écrite avant qu'elle sorte, et qu'elle
ne s'invente pas.** Les deux références sont portées à
`reference/digestions_attendues.md`, avec l'erreur de nom du premier fichier,
relevée sur pièce le 20260902 et qui aurait fait chercher un rapport de
Génération Libre là où il y a un rapport AIRE.

*Ce que le retrait ne casse pas, vérifié* : aucune phrase du corpus ne s'appuie
aujourd'hui sur l'une ou l'autre. Les deux étaient aux verdicts « après
vendredi » et « plus tard ». Sur LIBER, la seule citation du corpus passe par la
note 122 du manuscrit — les travaux de Marc de Basquiat —, pas par le rapport ;
et ses chiffres, de base 2016, se réactualisent avant tout emploi.

## 20260903 — La digestion du texte déposé, le socle versé, le banc partagé

*Fil de production, ouvert et clos le 20260903 après le fil de structuration. Il n'a écrit aucune skill, n'a rédigé aucune colonne C, et n'a pas pris connaissance du lot d'épreuve. Numérotation à la suite d'A-342.*

### A-343 — Le générateur perdu se réécrit sur sa propre sortie, et la preuve est à l'octet

**Fait, non affirmé.** `appareil/articles_ouverts_plf.py` était déclaré aux
manquants depuis le 20260902 : invoqué par le `Makefile`, absent du dépôt, du
coffre et de l'archive du sas. Les deux tables plates, elles, étaient versées.

**C'est cette asymétrie qui rendait la réécriture sûre.** Une sortie versée est
une spécification exécutable : on écrit le module, on le joue, on compare à
l'octet. Il n'y a rien à croire.

Les deux tables ressortent **identiques à l'octet** —
`2863d12f…f2c9e9ec`, 23 061 o, 396 lignes pour la loi de finances ;
`8aa17c75…074f15c8b`, 11 634 o, 218 lignes pour la loi de financement — et le
rejeu passe par la règle du `Makefile`, non par un appel à la main.

**Trois choses que la réécriture a dû retrouver et que rien ne documentait.**
L'unité de la table n'est pas la référence du socle mais **le fragment
d'énumération** : le socle relève « L. 314-2, L. 314-3 et L. 314-4 » comme un
seul brut, la table en fait trois adresses. La virgule, le point-virgule et
« et » séparent ; **« à » ne sépare pas** — une fourchette reste une adresse et
se marque. Et `texte` à `None` au socle — la pièce modifie une adresse sans
nommer son texte — s'écrit `aucun texte nommé`, qui n'est pas l'`indéterminé` de
`vecteurs.py` : l'un dit que la pièce ne nomme rien, l'autre qu'on ne sait pas
rattacher ce qu'elle nomme.

*Ce que la réécriture ne fait pas* : la grammaire d'adresse n'est pas dupliquée.
`ref_norme.decouper_articles` est **appelé**, et la colonne
`article_selon_ref_norme` déclare l'écart au lieu de le corriger — 39
divergences au PLF, 0 au PLFSS, exactement ce que les tables versées portaient.

### A-344 — Le socle de la loi de finances ne tient pas à la jauge, et la clause de repli d'A-342 s'applique

**Mesuré au refus du versement, jamais estimé.** Le socle du texte déposé de la
loi de finances pèse **494 461 jetons** pour 1 977 841 octets — le rapport de
0,25 jeton par octet qu'A-312 avait relevé sur l'archive. La marge à
`project_info` était de **310 550**. L'écart n'est pas un ajustement : il
manquait 183 911 jetons, soit 59 % de la marge entière.

**Ni la sérialisation compacte, ni le retrait de l'exposé des motifs ne
suffisent** — 410 000 jetons pour la première, 355 000 pour les deux ensemble.
Aucune forme qui porte la rédaction complète des 82 articles ne tient.

**A-342 prévoit exactement ce cas, et il ne se subit pas** : *c'est sa part
irréproductible qui se verse, et jamais la part qu'une autre source sait
rendre.* `appareil/redaction_deposee.py` découpe cette part, et
`referentiels/redaction_plf.json` est versé — 848 687 octets, **251 270 jetons
mesurés**, 82 articles, 2 164 alinéas, 552 adresses.

*Ce qui reste un dérivé d'atelier* : le socle complet, régénérable depuis la
pièce jointe, et son empreinte est portée au document versé pour que le rejeu se
vérifie.

### A-345 — Le socle porte le même verbatim dans deux rendus, et on n'en verse qu'un

**Relevé en mesurant le socle champ par champ**, et c'est ce qui a rendu la coupe
possible. `redaction.lignes` porte 602 852 octets de sortie brute de
`pdftotext -layout` ; `redaction.alineas` porte 484 816 octets **du même
verbatim**, reflué par l'extracteur, une entrée par alinéa avec sa page. Verser
les deux coûte un demi-mégaoctet pour aucune information de plus.

**On garde `alineas`, et le choix se dit.** C'est la forme qu'une disposition
modificative adresse, et celle que la colonne A du trois colonnes consomme.
`hors_alinea` — états législatifs, plafonds d'emplois, tableau d'équilibre,
224 875 octets — est gardé à part : rien d'autre ne le porte.

**Ce que la coupe coûte, et il faut l'écrire.** La mise en page brute ne se
relit plus au coffre. Et `expose_des_motifs`, retiré comme étant de l'indice et
non de la norme (A-229), emporte avec lui le rejeu depuis le coffre du quatrième
relevé de la lecture en creux — montants annoncés à l'exposé sans contrepartie à
la rédaction. Il se rejoue depuis la pièce jointe, comme aujourd'hui.

*La liste des champs retirés est fermée et portée au document versé.* Une coupe
nouvelle est un arbitrage, pas une optimisation.

### A-346 — La loi de financement n'est pas versée, et la dette est chiffrée

**A-223 tient : la loi de finances passe d'abord, et elle est passée.** La jauge
après son versement est de **1 940 720 sur 2 000 000**, soit **59 280 jetons de
marge**. La part irréproductible de la loi de financement fait 351 968 octets,
soit **environ 104 000 jetons** au rapport mesuré du versement précédent — 0,296
jeton par octet. **Elle ne rentre pas, et rien de ce qui porte sa rédaction ne
rentrerait** : ses alinéas seuls pèsent 268 624 octets, déjà plus que la marge.

**Le coffre est à saturation, et ce n'est plus une contrainte de fil mais un
arbitrage à rendre.** Trois candidats se mesurent, aucun ne se tranche ici parce
que tous touchent ce que le corpus porte :

- **les dérivés HTML régénérables depuis le coffre seul** — `galerie_fiches`,
  `extrait_gagnants_perdants`, `carte_du_projet`, `etat_machine` : par A-71 ils
  n'ont rien à y faire, mais leur identité au rejeu se prouve, elle ne
  s'affirme pas, et ce fil n'a pas déplié leurs sources ;
- **`referentiels/positions.json`**, 242 572 octets dans l'archive, qui se
  régénère de `REF_doctrine` — même exigence de preuve ;
- **`referentiels/notes_manuscrit.json`**, 59 142 octets, dont l'identité au
  rejeu est déjà la preuve externe que le corpus tient sur le manuscrit.

*Ce que la dette n'est pas* : un oubli. Le socle de la loi de financement se
régénère de sa pièce jointe, comme avant ce fil — c'est la situation qu'A-342
condamne, et elle survit pour ce seul véhicule, avec son chiffre.

### A-347 — Le partage calibrage / épreuve est du code, et il est écrit avant le tirage

**A-330 exige que le partage se fixe avant que le fil de la skill s'ouvre, et par
un autre fil.** Une règle écrite en prose se contourne sans qu'on le voie ; la
règle est donc `appareil/partage_calibrage.py`, elle se rejoue, et elle a été
écrite **avant** qu'un seul couple soit regardé.

**La population** est celle de `referentiels/redaction_plf.json` — la part versée,
et non le socle : un banc qu'on ne peut pas rejouer depuis le coffre n'est pas un
banc. **384 couples (alinéa, adresse ouverte)**, ce qui n'est pas les 386
adresses de la table plate : l'unité n'est pas la même, et les deux comptes se
lisent avec leur unité.

**La règle, et ses quatre clauses.** Éligibilité : une opération et une seule,
une adresse et une seule — un alinéa composite est un cas d'épreuve. Strates :
`abrogation_article`, `abrogation_subdivision`,
`remplacement_membre_de_phrase` par A-329, puis **la plus peuplée des opérations
restantes, mesurée**. Tirage : le premier couple de chaque strate dans l'ordre
du texte — **aucune graine pseudo-aléatoire**, une graine étant un choix caché
quand le premier de l'ordre du texte se recompte par quiconque. Strate vide :
elle sort vide et ne se remplace pas.

**Ce que la mesure a donné.** 239 couples éligibles sur 384 ; par strate,
100 remplacements, 49 insertions, 38 complètements, 29 abrogations d'article,
19 abrogations de subdivision, 6 rétablissements, 3 rédactions nouvelles, 1
création ; 139 couples hors strate, dont l'opération n'est pas à la liste fermée
et qui **se comptent sans se qualifier**. La quatrième strate est donc
`insertion`, mesurée et non choisie.

**Le lot de calibrage fait quatre couples** — art. 5 al. 2, art. 5 al. 9,
art. 2 al. 1, art. 3 al. 2 — **et le lot d'épreuve les 380 autres, scellés.** Ce
fil n'en a pas lu le contenu, et le banc ne les énumère pas : ils se recalculent.

### A-348 — Deux modules de plus que le corpus invoque n'existent nulle part, et le relevé est mécanique

**Trouvé en cherchant le premier.** Le relevé croise ce que le `Makefile` appelle
et ce que le dépôt porte — une commande, pas une lecture. Il sort trois modules,
dont un seul était déclaré.

- **`appareil/controle_socle_plf.py`**, appelé par `make controle` sur chacun des
  deux socles. Sa règle est gardée par un test de présence du socle : **`make
  controle` ne casse pas, il ne contrôle simplement rien sur les deux socles, et
  cela ne se voyait pas.** Les dix contrôles internes de `socle_plf_texte.py`
  tournent, eux, à chaque génération.
- **`appareil/portes_ouvertes.py`**, la jointure qui dit quelle mesure du corpus
  tombe sur un article que le texte déposé ouvre déjà (A-293). C'est le plus
  coûteux des trois, et le dépliage des cinq fourchettes attend d'elle sa
  consommation (A-333) : tant qu'il manque, **les douze adresses intérieures des
  plages restent comptées fermées**.

*Ce que le relevé enseigne, au-delà des deux cas* : **un manquant qui ne casse
rien ne se déclare pas tout seul.** `articles_ouverts_plf.py` s'était déclaré
parce que sans lui une sortie manquait ; ces deux-là se taisaient parce que leur
règle est gardée. Le croisement du `Makefile` avec le dépôt est désormais le
geste qui les trouve, et il tient en une commande.

### A-349 — Un référentiel plus gros que l'archive ne s'y replie pas, et `coffre.py` lisait le rang au lieu de l'index

**Sorti au premier `make coffre` du fil, et l'écart était visible : l'archive
passait de 1 825 441 à 2 719 630 octets.** `referentiels/redaction_plf.json` est
de rang `referentiel`, donc `COFFRE_ARCHIVES` l'adressait à l'archive — alors
qu'il venait d'être versé comme document.

**Deux corrections, et la seconde est la vraie.** L'index reçoit une table
d'exception, `COFFRE_HORS_ARCHIVE`, qui n'est pas de commodité : une pièce de
848 687 octets repliée dans l'archive en ferait une pièce d'un million et demi de
jetons, et A-312 interdit alors de la réécrire — on ne fait pas dépendre
l'appareil entier d'une suppression réussie. Et **`coffre.py` cesse de déduire
du rang ce que l'index déclare** : il plie ce dont le `chemin_coffre` est
l'archive, le rang ne bornant plus que le groupe.

*A-286 avait déjà posé cette règle le 20260902* — « `coffre.py` plie ce que
l'index adresse à l'archive plutôt que ce que le rang y adresserait ». Elle
était écrite au journal et **pas dans le code** : la sélection se faisait toujours
sur le seul rang, et cela n'avait pas mordu parce qu'aucun artefact ne
contredisait encore le rang. **Une règle qui n'est pas dans le code n'est pas une
règle**, elle est une intention qui attend son contre-exemple.

L'archive revient à 1 871 374 octets, 71 fichiers, dépliage prouvé 71 sur 71.

## 20260903 — Absorption du sas de la lecture en creux

*Absorbé le 20260903. Les entrées sont celles du fil de la lecture en creux, écrites le 20260902 et datées comme telles dans leur titre ; elles sont portées ici par découpe de sa passation, numérotées à l'insertion. Le texte n'est pas recopié : il est découpé du document que le coffre porte.*

### A-331 — Les parties et titres du PLF se relevaient, et la cause n'était pas celle qu'on présumait — 20260902

**Relevé.** `divisions_attendues` était épinglé à 0 au profil `plf`, et A-294
avait requalifié l'explication en défaut de repère présumé faute de la pièce.
La pièce est entrée. Le balayage de la zone d'extraction, pages 30 à 256, pour
**toute ligne contenant « PARTIE » ou « TITRE »** rend **six lignes, et six
seulement**.

Des deux causes candidates d'A-294, **la première est écartée** : le PLF n'écrit
jamais « TITRE Ier ». Il écrit `TITRE PREMIER` et `TITRE II`, en capitales, que
`DIVISION_TITRE` acceptait déjà — c'est le PLFSS qui écrit « TITRE IER », et son
profil marchait. **La seconde est confirmée, et seule** : les deux expressions
se terminent par `$` et exigent la ligne pleine, quand le PLF compose la tête
**et son intitulé sur la même ligne**, séparés par un deux-points.

Le relevé ajoute un troisième fait que la cause 2 ne couvrait pas : page 210,
`TITRE II:` **sans espace avant le deux-points**. Un motif écrit `\s+:` aurait
manqué une division sur six.

La correction est une queue d'intitulé optionnelle exigeant le deux-points, et
une fonction `tete_division` qui rend le couple tête / intitulé. Le deux-points
est celui de la pièce, jamais une ponctuation de notre cru : `partie` porte
« PREMIÈRE PARTIE », `partie_intitule` porte « CONDITIONS GÉNÉRALES DE
L'ÉQUILIBRE FINANCIER ». `divisions_attendues` passe de 0 à **6**.

**Après correction, 81 des 82 articles du PLF portent leur partie et leur
titre.** Les deux tables plates des articles ouverts restent identiques à
l'octet, et les dix contrôles passent sur les deux pièces, zéro échec.

### A-332 — Le critère « chaque article porte sa division » ne tient pas, et l'article liminaire dit pourquoi — 20260902

**Relevé.** Le prompt du fil demandait de vérifier que *chaque* article du PLF
porte désormais sa partie et son titre, un article sans division valant échec.
Ce critère n'est pas atteignable, et pas seulement au PLF.

L'article liminaire du PLF est page 31 ; `PREMIÈRE PARTIE` ouvre page 34. **Le
liminaire précède la première partie** — il n'en porte aucune, et c'est juste en
droit. Le même critère échoue déjà sur le PLFSS, **où le mécanisme fonctionne**
depuis le 20260901 : un article sans partie, le liminaire, et **quatre sans
titre de division** — liminaire, 1er, 2 et 3 —, parce que la `PREMIÈRE PARTIE`
du PLFSS ne porte pas de titre.

**Critère retenu, et il est mécanique** : le seul article du PLF sans division
est le liminaire, nommément. Un article non liminaire sans partie est un échec.
Le compte au socle : 82 articles, 1 sans partie, 1 sans titre de division, tous
deux le liminaire.

### A-333 — Les cinq fourchettes se déplient au dépôt de droit, et douze adresses passaient pour fermées à tort — 20260902

**Relevé.** Cinq lignes de la table du PLF visent une plage et non un article, et
la table les comptait sur leur borne basse seule. Les articles réellement
présents dans les intervalles se relèvent sur le code, à sa source : le dépôt de
droit porte `cibs` et `cgct`, les deux codes concernés.

**22 articles relevés sur les cinq plages, dont 12 intérieurs** — douze adresses
qu'une mesure pouvait viser et que la jointure comptait fermées. Aucun manque :
les cinq plages se déplient, bornes retrouvées.

L'ordre des numéros d'article ne se déduit ni d'une chaîne ni d'un entier :
« L. 421-79-1 » suit « L. 421-79 » et la plage `L. 421-77 à L. 421-79-1`
s'arrête sur un article suffixé. La clé est le découpage du numéro en suites de
chiffres et de lettres, un tuple plus court valant préfixe donc moins. **La
convention est déclarée au module**, elle n'est pas une propriété du code.

**Le module ne réécrit pas la table des articles ouverts** et ne remonte rien au
socle. Il rend le relevé ; la jointure est ailleurs.

### A-334 — Trois articles de fourchette sur vingt-deux portent une abrogation déjà votée, et une plage entière est dans ce cas — 20260902

**Relevé au dépôt de droit, millésime LEGI 20260901.** Sur les 22 articles des
cinq plages, **8 sont à l'état `ABROGE_DIFF`** — abrogation votée, pas encore
entrée en vigueur — et 14 en `VIGUEUR`. Ils ne se répartissent pas au hasard :

- `L. 314-13 à L. 314-18` du code des impositions sur les biens et services —
  5 des 8 articles, les cinq premiers de la plage ;
- `L. 421-120 à L. 421-122` du même code — **les trois articles, soit la plage
  entière**.

Un amendement qui viserait un de ces huit articles viserait un texte dont la
disparition est déjà décidée. **Ce n'est pas une faute du relevé, c'est une
information à porter au choix du siège**, et `vecteur-mesure` ne la voit pas
aujourd'hui.

### A-335 — La lecture en creux rend cinq relevés, et la troisième colonne du trois colonnes n'en est pas un — 20260902

**Relevé.** A-230 nomme six dispositifs. Cinq se calculent sur le socle sans
rouvrir le PDF ; le sixième — les amendements déposés — demande une pièce hors
corpus et n'est pas fait.

Ce que les cinq rendent, recompté sur les deux socles au moment de l'écrire :

| | PLF 2026 n° 1906 | PLFSS 2026 n° 1907 |
|---|---|---|
| mots de portée, liste fermée de 6 | 264 occurrences | 271 |
| dates, 3 familles | 71 | 47 |
| absences attendues, 4 tests | 63 signaux | 29 |
| montants annoncés à l'exposé sans contrepartie à la rédaction | 45, sur 17 articles | 48, sur 20 articles |
| texte en vigueur relevé en regard de la disposition | 277 adresses sur 406 | 109 sur 216 |

**La troisième colonne du dispositif trois colonnes n'est pas rendue, et c'est
une limite déclarée.** Texte en vigueur et disposition se relèvent à l'octet —
l'un au dépôt de droit, l'autre au socle. Le **texte résultant** suppose
d'appliquer la modification : c'est un acte de légistique, le travail de
`redaction-legistique`, et `Constitution_3col` comme `LOLF_3col` ont été
composés à la main. Le fabriquer par script serait inventer du droit.

Les deux listes fermées sont celles d'A-230 et rien de plus — six mots de portée,
quatre tests d'absence. **Elles s'étendent par arbitrage, jamais par
intuition** : un mot ajouté de notre cru ferait passer un choix de lecture pour
un relevé.

### A-336 — La grille du domaine de la loi de financement rend trente et une portes, et l'axe de transparence en a trois — 20260902

**Relevé en verbatim au dépôt de droit**, millésime LEGI 20260901, chaque porte
avec son identifiant `LEGIARTI` et sa date de version. Même règle que
`portes_domaine.py` : le module ne porte que des repères, le texte est découpé à
l'octet, un repère qui ne mord pas fait sortir la porte en échec déclaré. **31
portes, 0 échec.**

Construite sur la série, jamais sur `LO 111-3` : `LO 111-3-6` à `-3-8` pour les
portes utiles, `-3-14` à `-3-16` pour les monopoles, plus le cadre — `LO 111-3`
pour la définition, `-3-1` et `-3-2` pour la structure, `-3-3` à `-3-5` pour
l'obligatoire, `-3-18` pour la reprise. Répartition : 15 facultatives,
9 obligatoires, 4 monopoles, 1 définition, 1 structure, 1 reprise.

Cinq choses que le relevé apprend et que le corpus ne portait pas :

- **Trois parties, et trois portes de transparence** — une par partie, aucune
  avec condition d'équilibre. L'axe de transparence a **trois entrées au PLFSS
  contre deux au PLF**, et le choix de la partie suit l'objet.
- **La porte de dépenses change de largeur selon la partie** : sans réserve en
  première partie, mais l'effet doit affecter **directement** l'équilibre en
  troisième. Une même mesure n'a pas le même coût de plaidoirie selon
  l'exercice qu'elle vise.
- **`LO 111-3-8` 2° est la porte des mesures de structure sur les caisses** —
  organisation et gestion interne, sous condition d'objet ou d'effet sur
  l'équilibre général, et elle est en **troisième** partie. C'est la porte à
  citer pour les organismes de sécurité sociale du chiffrage.
- **Le monopole de `LO 111-3-16` est une arme, pas une porte.** Il ne fait
  entrer aucun amendement : il établit qu'un allègement de cotisations porté par
  un autre véhicule est attaquable. Il relève de la contestabilité.
- **`LO 111-3-18` est un argument de rattachement écrit dans le texte** : toute
  mesure prise ailleurs qui pèse sur les comptes sociaux doit être reprise à la
  loi de financement suivante. Il ne se plaide pas, il se cite.

**Deux manques déclarés et non comblés.** `LO 111-4` et `LO 111-4-1` — les
annexes obligatoires, pendant de l'article 51 de la LOLF et **siège de toute
obligation documentaire nouvelle au PLFSS** — ne sont pas relevés : le choix
entre une annexe opposable et un rapport appartient à l'auteur, comme au PLF. Et
`LO 111-3-9` à `-3-13`, qui traitent des lois rectificatives et de la loi
d'approbation des comptes, sont hors du PLFSS de l'année.

**Le croisement des deux grilles n'est pas fait.** Trois portes de la grille Sécu
renvoient au III de l'article 2 de la LOLF : une mesure d'affectation entre
l'État et la sécurité sociale se qualifie sur **deux** grilles à la fois.

### A-337 — Cloner le dépôt de droit dans l'atelier faisait sortir I2, et le corpus prescrivait ce geste — 20260902

**Relevé.** `reference/depot_droit.md` écrit `git clone … droit`, dans
l'atelier. Le faire fait sortir **`I2` à 15** : `droit/` n'était ni au
`.gitignore` ni aux `IGNORES` de `controle_index.py`. **La procédure que le
corpus prescrit cassait un contrôle que le corpus tient.**

Corrigé aux deux endroits. Le fil a par ailleurs travaillé avec le dépôt cloné
hors atelier, et la variable `DROIT` du `Makefile` accepte les deux formes.

### A-338 — `I1` n'est pas un invariant du corpus, et son épinglage à 28 ne se reproduit pas — 20260902

**Relevé.** L'état d'ouverture annoncé au prompt de ce fil donnait « I1 = 28,
régime établi ». Mesuré à l'atelier nu : **31**. Mesuré une fois les deux socles
du texte régénérés : **25**.

`I1` compte les chemins que l'index déclare et que le dépôt ne porte pas ; les
31, puis 25, sont **tous** des dérivés et des référentiels qui se régénèrent.
`I1` mesure donc ce qu'un fil a régénéré, pas ce que le corpus porte. **Sa
valeur ne se compare qu'à périmètre identique**, et l'annoncer comme un compte
d'ouverture invite à chercher un faux qui n'existe pas. `I2` à `I5` sont, eux,
des invariants.

---

## 20260903 — La rédaction cible, l'épreuve sur pièce, la dette purgée

*Le fil de structuration ouvert la veille s'est poursuivi. La date d'une entrée est celle où la décision est prise, jamais celle où le fil s'est ouvert : ce qui suit est du 20260903, et le bloc du 20260902 reprend plus bas à `A-313`.*

### A-328 — Les colonnes A et « disposition » existent déjà, sur 386 couples — je réclamais une pièce déjà digérée

**Relevé par l'auteur, et c'est une faute de ma part.** J'ai demandé le texte du
projet de loi de finances en pièce jointe « pour tester le contrôle de
réapplication ». **Il est digéré, deux fois**, et le sas de la lecture en creux
le dit noir sur blanc.

Ce que le socle du texte porte, mesuré par le fil qui l'a écrit :

| | adresses | texte en vigueur relevé **en regard de la disposition** |
|---|---|---|
| projet de loi de finances | 406 | **277** |
| projet de loi de financement | 216 | **109** |

**C'est la colonne A et la colonne « disposition » du trois colonnes, déjà
produites à l'octet** — l'une au dépôt de droit, l'autre au socle. Et le même
document déclare le trou avec exactitude : *« La troisième colonne n'est pas
rendue, et c'est une limite déclarée. Le texte résultant suppose d'appliquer la
modification : c'est un acte de légistique. Le fabriquer par script serait
inventer du droit. »*

**Le trou déclaré là est exactement l'étape de rédaction.** Et les 386 couples
sont le banc d'épreuve du contrôle de réapplication : des dispositions
modificatives écrites par l'administration, avec leur texte de départ. **Rien
n'est à charger.**

*Ce que la faute enseigne, et elle est déjà écrite au garde-fou* : ne pas
qualifier un document non ouvert. J'avais listé quatorze documents du coffre
« non déclarés à l'index » et refusé de les qualifier — ce qui était juste — puis
j'ai conclu sur ce que le corpus portait **sans les ouvrir**, ce qui ne l'était
pas. **Un document qu'on ne classe pas, on peut toujours l'ouvrir avant de dire
qu'il manque.**

### A-329 — Le lot d'un tiers n'est pas notre profil d'usage — nous supprimons, il ajoute

**Relevé par l'auteur** : *nous, on aura moins de créations d'articles nouveaux ;
notre esprit est de simplifier, pas d'ajouter. Tout ce qui peut être supprimé est
très valorisable pour nous.*

*Corrige A-324 sur sa portée, pas sur son compte.* Les 40 % de mesures sans
siège codifié sont **le profil du contre-budget d'un tiers**, mesuré sur son lot.
Ce n'est pas le nôtre. **Le lot mesure la forme, il ne prédit pas la
fréquence** — et un taux relevé sur lui ne se transpose pas à notre usage.

**Notre opération dominante est l'abrogation**, et c'est une bonne nouvelle pour
la machine : c'est l'opération où **tous les contrôles mordent**. A existe et se
relève à l'octet ; le balayage segment par segment a quelque chose à balayer ; la
forme modificative se dérive et se prouve par réapplication. **La création est
exactement l'inverse** — A est vide, le balayage n'a rien à vérifier, et le seul
contrôle disponible est l'écart au modèle.

*Conséquence sur les trois exemples travaillés* : deux abrogations — l'article
entier, puis une subdivision — et un remplacement de membre de phrase. **La
création descend au quatrième rang** : elle reste dans la skill, elle ne
commande plus le calibrage.

*Ce qui reste vrai d'A-324* : quand A est vide, l'analogie est le seul mode
disponible, et l'écart au modèle est le seul contrôle. Ce n'est plus le second
mode par fréquence, cela reste le second mode par nature.

### A-340 — La rédaction est d'abord un exercice de rigueur, et trois pièces la règlent

**Relevé par l'auteur le 20260903** : *les modèles sont intéressants pour se
jauger, mais c'est vraiment un exercice de réflexion et de rigueur avant tout ;
le guide du SGG est intéressant pour ça, ainsi que la Constitution, qui dit le
domaine de la loi, et les précédents.*

*Cela déclasse les modèles et classe trois pièces.* Un lot de référence dit où
l'on en est ; il ne dit pas comment écrire. Ce qui règle la rédaction :

- **le guide de légistique**, par sa digestion au corpus — la méthode, les
  formules, les refus ;
- **la Constitution**, qui dit **le domaine de la loi** : ce qui relève du
  législateur et ce qui relève du pouvoir réglementaire ;
- **les précédents**, qui donnent le squelette quand il n'y a pas d'article de
  départ.

**Ce que la Constitution ajoute à l'étape, et qui manquait au contrat.** La
colonne C ne doit rien écrire qui relève du décret. Un paramètre d'application,
un seuil de gestion, une modalité de contrôle **se renvoient au pouvoir
réglementaire** au lieu de s'écrire dans l'article. **C'est un refus, pas un
conseil** : une disposition de niveau réglementaire glissée dans un article de
loi est un vice, et il se voit.

*Conséquence sur la sortie* : la skill déclare, pour chaque fragment neuf de C,
qu'il est de niveau législatif — et renvoie au décret ce qui ne l'est pas.
### A-342 — Un dérivé dont la source n'est pas au coffre n'est pas un dérivé : il se verse

**Relevé par l'auteur le 20260903, et c'est une faute de règle, pas d'exécution.**
Le texte financier a été digéré **deux fois** — la seconde parce que la première
n'avait pas gardé ce qu'il fallait —, et son contenu n'est toujours pas au
coffre. Un troisième passage était sur le point d'être demandé.

**La cause est une règle appliquée hors de son domaine.** A-71 dit qu'un dérivé
qui se régénère à l'identique ne se verse pas ; A-235 ajoute que le texte déposé
lui-même ne se verse pas, étant public et retéléchargeable. Les deux sont justes
**et supposent que la source du dérivé soit atteignable depuis le coffre**. Ici
elle ne l'est pas : le socle du texte se régénère depuis un fichier qui n'est ni
au coffre, ni au dépôt, et qui rentre par pièce jointe. **La chaîne de
régénération sort du coffre, donc elle est rompue.**

**Règle, et elle vaut au-delà du cas** : *un dérivé dont la source n'est pas au
coffre se verse.* « Régénérable » se lit **depuis le coffre seul** — c'est ce que
prouve la restauration à blanc, et rien d'autre ne compte. Un dérivé dont la
reconstruction demande un geste de l'auteur est, pour le coffre, une pièce que
personne ne sait refaire.

**Ce qui en découle immédiatement.** Le socle du texte déposé — la rédaction
exacte des articles, leurs adresses, et le texte en vigueur relevé en regard de
la disposition — **se verse dès qu'il est produit**, et les deux tables plates
restent versées à côté de lui. S'il ne tient pas dans la jauge en entier, c'est
sa part irréproductible qui se verse — la rédaction exacte —, jamais la part que
le dépôt de droit sait rendre.

*Ce que la faute a coûté, mesuré* : deux digestions du même document, et une
troisième évitée de justesse. *Ce qu'elle enseigne* : **une règle d'économie
n'est valable que dans le périmètre où elle a été écrite**, et celle-ci avait
été écrite pour des dérivés dont la source est au coffre.

### A-341 — Les douze invisibles sont ouvertes et déclarées, `I6` tombe à zéro

**Ouvertes une par une avant d'être classées** — A-24, et cette fois dans le bon
ordre. Douze pièces que le coffre portait et que l'index ne déclarait pas.

| pièce | ce que c'est | rang · famille |
|---|---|---|
| `methode/sas.md` | procédure du sas et registre vivant de ce qui attend absorption | méthode |
| `reference/digestions_attendues.md` | registre des références externes non encore digérées | méthode |
| `reference/imposition_du_capital_fondapol.md` | digestion d'une note externe, R5 | références externes |
| `reference/justice_fiscale_1789_fondapol.md` | digestion d'une note externe, R5 | références externes |
| `reference/nomenclature_prelevements_ifrap.md` | digestion, volet narratif, table séparée | références externes |
| `reference/sourcage_ir_dgfip.md` | sourçage d'une note statistique, tableau par page | références externes |
| `referentiels/prelevements_ifrap.tsv` | la table primitive de la digestion précédente | source · références externes |
| `referentiels/articles_ouverts_plf.tsv` | table plate du texte déposé, 386 adresses | dérivé · grilles |
| `referentiels/articles_ouverts_plfss.tsv` | idem, 208 adresses | dérivé · grilles |
| `livrables/eval_gl/reponses_*.json` | les deux jeux de réponses d'éval versés | dérivé · bac à sable |
| `input/accroche…20260901.md` | note de l'auteur | source · références internes |

**Deux points de rangement tranchés au passage.** Les deux **tables plates du
texte déposé** se versent comme documents et non dans l'archive : elles portent
l'empreinte de leur pièce source, donc leur rejeu se vérifie, quand le socle qui
les produit ne se verse pas. Et les **sorties d'éval** se versent bien qu'elles
soient des dérivés : un rejeu ne redonnerait pas les mêmes réponses, un fil les a
écrites en aveugle — **ce n'est pas un dérivé au sens d'A-71**.

*Restauration vérifiée à l'octet sur les deux tables* : `2863d12f…`, 23 061 o, et
`8aa17c75…`, 11 634 o — exactement ce que la passation du sas déclarait.

**`I6` passe de treize à zéro.** Le contrôle a servi le jour où il est né.

### A-339 — L'invisibilité se compte : le contrôle `I6`

**Tranché par Claude au titre d'A-23**, sur relevé de l'auteur — *tu as bien fixé
ton erreur interne ? il y en a tout le temps.* Il a raison : une entrée de
registre qui dit « ouvrir avant de conclure » est une règle qu'on tient à l'œil,
et **une règle qu'on tient à l'œil se perd** (A-268).

**La cause n'était pas l'inattention, c'était un trou de l'appareil.** Quatorze
documents étaient au coffre et hors index ; `controle_index.py` ne pouvait pas
les voir, puisqu'il ne connaît que ce que l'index déclare. **Le corpus n'avait
aucun contrôle sur ce qu'il porte et qu'il ne déclare pas.**

`I6` le comble. `methode/inventaire_coffre.tsv` porte la liste des documents du
coffre, **relevée au transcript et jamais retapée** — même copie d'octets que la
restauration, appliquée à la liste au lieu du contenu. Le contrôle sort toute
pièce du coffre qu'aucun `chemin_coffre` ne réclame, et la compte en anomalie.

**Treize à la première exécution**, nommées. Ce sont exactement celles qui
m'avaient rendu aveugle.

*L'inventaire ne se verse pas* : c'est une photo de session, et le verser
figerait un état. Sans lui, `I6` le dit et ne bloque pas.

*Ce que la faute enseigne, au-delà du cas* : **un garde-fou qui dépend de la
mémoire n'est pas un garde-fou.** A-24 interdit de qualifier un document non
ouvert ; il ne disait rien de celui qu'on ne voit même pas. C'est désormais
compté.

### A-330 — On ne calibre pas sur ce dont on sera mesuré, et le partage se fixe avant

**Question de l'auteur** : *comment tu vas générer et calibrer la skill en la
générant ?* La réponse est une règle, et elle manquait.

**Calibrer n'est pas juger.** Regarder un modèle pour apprendre la **forme**
d'une disposition est nécessaire — on n'écrit pas la skill à l'aveugle. Mesurer
la skill sur ce même modèle ne prouve rien.

**Trois règles, et la troisième est celle qui tient.**

- Le fil qui écrit la skill **voit un lot de calibrage**, déclaré et petit.
- Le lot de calibrage **sort de la population d'épreuve**, comme un cas
  contaminé.
- **Le partage se fixe avant que le fil s'ouvre, et par un autre fil.** Celui qui
  choisit son lot de calibrage choisit ses cas faciles — c'est la même faute que
  d'écrire sa propre clé d'éval, et elle ne se voit pas après coup.

*Conséquence sur l'ordre des fils, et elle remplace le découpage annoncé* : le
banc d'épreuve de la rédaction n'est pas le lot d'un tiers, **c'est le texte
financier lui-même**, dont 386 couples portent déjà une disposition écrite par
l'administration en regard de son texte de départ. Le lot du tiers reste le
modèle de la **mesure** et de l'**exposé**, pas de la rédaction modificative.

### A-323 — La note logement social est une borne haute, pas la norme — et l'écart se mesure

**Relevé par l'auteur le 20260903** : *la note HLM est un modèle de rédaction
cible et de complication, pas la vérité et pas la norme ; on ne devra sans doute
pas aller aussi loin la plupart du temps.* **Il a raison, et l'écart est d'un
facteur huit.**

Mesuré sur le lot d'un contre-budget réel, dix-huit mesures qui portent une
adresse, contre les huit cibles de la note :

| | médiane par mesure | note logement social |
|---|---|---|
| articles visés | 2 | 8 |
| alinéas à lire | 36 | 171 |
| renvois internes | 8 | 126 |
| renvois entrants sûrs | 12 | — |

**Conséquence de conception, et elle allège le fil** : la grille des huit verbes
et des six fonctions est ce que la machine doit **pouvoir** atteindre, pas ce
qu'elle déroule à chaque mesure. Une mesure courante tient sur deux articles.
*Écarté* : faire de la note le gabarit de sortie — ce serait imposer un plan de
démantèlement à un amendement de taux.

### A-324 — Deux mesures sur cinq n'ont aucun siège codifié — la création n'est pas un repli

**Constaté sur le lot, et cela déplace le centre de gravité de l'étape.** Sur les
trente couples du contre-budget, **douze n'ont pas d'article à modifier** : huit
sièges non codifiés, un sans objet, un à trouver, deux au lot de financement.
**Quarante pour cent.**

Le « = » ne s'applique donc qu'à trois mesures sur cinq. Pour les autres, **A est
vide** : la mesure insère un article qui n'existe pas — clause de caducité,
obligation de rapport, dispositif neuf.

*Ce que cela corrige au 20260902* : j'avais rangé l'analogie en dernier, « et
seulement là où A est vide », comme un repli. **C'est le second mode de l'étape,
pas son exception**, et l'opération « créer un article » cesse d'être la sixième
par ordre de difficulté pour devenir la seconde par fréquence.

*Ce que cela ne change pas* : l'analogie transpose un **squelette** et jamais des
mots, et l'écart au modèle reste le contrôle. Sans article de départ, c'est le
seul contrôle disponible — raison de plus pour qu'il soit tenu.

### A-325 — Le régime des renvois tient, à condition que la règle de déduction le précède

**Mesuré, et c'est ce qui valide A-299.** La médiane des renvois entrants sûrs —
ceux dont le code est nommé, ou dont le citant est dans le même code — est de
**douze par mesure**. Douze lignes en fin d'exposé sommaire est un signalement.
Les 393 de la note logement social étaient un annuaire : c'est le cas extrême qui
donnait le faux ordre de grandeur.

**Mais le compte brut est faux d'un facteur cinq à trente**, et il l'est
d'autant plus que le numéro d'article est court. Mesuré, sur le corpus entier :

| cible | relevé brut | introduit par « article » | dont sûrs |
|---|---|---|---|
| `14` CGI | 1 216 | 186 | 36 |
| `L. 411-1` CCH | 124 | 114 | 13 |
| `279` CGI | 25 | 15 | 8 |
| `L. 302-5` CCH | 51 | 51 | 47 |

**La règle de déduction n'est pas un raffinement du relevé : sans elle, le relevé
est du bruit.** Une citation ne compte que si elle est introduite par « article »
ou « art. », et elle n'est sûre que si le code est nommé ou si le citant est dans
le même code. **Les `ambigu` se comptent et ne se listent pas.**

### A-326 — `coordination.py` a bien tourné ; c'est le versement qui manque

*Précise A-321, qui constatait son absence sans pouvoir dire si le travail avait
eu lieu.*

Un compte indépendant, écrit ici et sans voir l'outil, retrouve **neuf articles
applicables citant `L. 3262-1` du code du travail** — exactement le chiffre
publié par la passation, dont cinq hors du code du travail. **L'outil a existé et
il a compté juste.** Il a été écrit dans un atelier et jamais poussé au dépôt
public.

*Un écart reste ouvert, et il ne se tranche pas ici* : sur l'article `279` du code
général des impôts, la passation annonce **quatre** articles touchés ; le compte
indépendant en trouve **huit** sûrs. Soit la règle de l'outil est plus stricte,
soit la mienne est plus large. **À instruire quand l'outil sera au dépôt**, et non
à arbitrer de mémoire.

*Fait neuf trouvé au passage* : une **quatrième** cible du lot porte une
abrogation programmée — `1613 ter` du code général des impôts, au lot de
financement — que la liste des trois ne mentionnait pas. *Et deux adresses d'un
même amendement sont absentes du dépôt* : `1` et `1649-0 A` du code général des
impôts.

### A-327 — Coordination et transitoire : isolés et jugés sur pièce, développables au besoin

**Précisé par l'auteur le 20260903** : *les coordinations, c'est typiquement à
isoler et juger sur pièce, pareil pour le transitoire, mais on voudra pouvoir
développer au besoin — propositions de loi complètes.*

*Amende A-318*, qui posait « signalé, non rédigé » comme un régime unique. Il
devient le **régime par défaut**, et non le seul :

- **par défaut, l'amendement** : la coordination et le transitoire sont
  **isolés** — nommés, avec ce qu'ils doivent régler et le précédent qui les
  modèle — et jugés sur pièce. Ils ne se rédigent pas.
- **sur demande, la proposition de loi complète** : ils se développent. La skill
  doit en être capable, et le mode se demande explicitement.

**Ce que le régime par défaut protège reste vrai dans les deux cas** : le délai,
le prix de transfert et qui paie sont des décisions politiques. En mode
développé, la skill **rend une rédaction et nomme ces trois-là comme non
tranchés**, elle ne les choisit pas.

*Portée sur les mesures d'un texte financier* : elles sont souvent complexes,
additives et maximalistes. C'est ce qui rend la découpe en segments obligatoire
avant toute rédaction — non pour la beauté du découpage, mais parce qu'un
amendement qui ajoute trois dispositifs à un article ne se lit pas d'un bloc.

### A-321 — L'épreuve sur pièce a trouvé quatre choses, et elle a corrigé sa propre clé

**Non, l'architecture n'était pas prête.** Question de l'auteur — *tu penses
sérieusement que tu es prêt ?* — et la réponse se mesure au lieu de s'affirmer.
Le dépôt de droit a été cloné et les neuf cibles du plan juridique de la note sur
le logement social ont été passées au compteur. **88 334 articles applicables,
vingt codes.**

*Et la première mesure était fausse* : elle cherchait « L302-5 » quand le droit
écrit « L. 302-5 », et rendait zéro citation sur tous les articles en L. C'est
A-261 refaite — une clé fausse note faux — attrapée avant publication parce que
zéro sur un article aussi cité que le plancher SRU ne pouvait pas être vrai.
**Les chiffres ci-dessous sont ceux de la version corrigée.**

| cible | alinéas | renvois internes | renvois sortants | articles qui la citent | dont hors de son code |
|---|---|---|---|---|---|
| plancher SRU · `L. 302-5` CCH | 30 | 30 | 24 | 51 | 13 |
| plus-values terrains · `150 VE` CGI | 17 | 23 | 13 | 2 | 0 |
| plus-values immeubles · `150 U` CGI | 35 | 34 | 28 | 27 | 2 |
| taxe foncière · `1384 A` CGI | 14 | 7 | 15 | 13 | 7 |
| centralisation du livret A · `L. 221-5` CMF | 7 | 2 | 4 | 40 | 30 |
| statut des bailleurs · `L. 411-1` CCH | 8 | 1 | 2 | 124 | 114 |
| OPH · `L. 421-1` CCH | 41 | 15 | 40 | 124 | 105 |
| SA HLM · `L. 422-2-1` CCH | 19 | 14 | 3 | 12 | 2 |
| **total, huit cibles** | **171** | **126** | **129** | **393** | **273** |

**Premier constat — « on signale » n'est pas un régime tant qu'il n'y a pas de
tri.** Une seule mesure traîne **393 articles applicables qui citent ses cibles**.
Les lister en fin d'exposé sommaire ne produit pas un signalement, cela produit
un annuaire. *A-299 tient sur le principe et se précise* : le service minimum
porte sur les renvois de certitude `nomme` et `interne` ; les `ambigu` se
comptent et ne se listent pas.

**Deuxième constat — et il explique le premier.** Les 273 « hors de son code »
sont un **majorant grossier** : `L. 411-1` existe dans plusieurs codes, et un
compte nu ne sait pas si l'article citant vise le nôtre. **La règle de certitude
n'est pas un raffinement du relevé, c'est ce qui le rend interprétable.**

**Troisième constat, et c'est un défaut du corpus : `coordination.py` n'est pas
au dépôt de droit.** `reference/depot_droit.md` et
`reference/passation_droit_renvois.md` le décrivent, donnent sa ligne de commande
et publient ses mesures — quatre articles touchés par l'abrogation du `279` du
code général des impôts, neuf par celle du `L. 3262-1` du code du travail. **Le
dépôt public ne le porte pas**, à la révision `b6753f4`, millésime LEGI 20260901,
et son manifeste ne le mentionne pas. Il a été écrit dans un atelier et jamais
poussé. **L'étape du droit applicable n'a donc qu'une moitié en service**, et
l'état de la machine la déclarait entière.

**Quatrième constat — l'axe temporel est une opération, pas un avertissement.**
`1384 A` du code général des impôts est applicable **et** son abrogation est votée
au 1er janvier 2027 — et **une version nouvelle entre en vigueur le même jour**.
L'abroger aujourd'hui ne mord que trois mois : il faut traiter les deux versions,
ou la mesure s'éteint d'elle-même. Le même code porte une version
`MODIFIE_MORT_NE`, supprimée avant d'avoir pris effet.

*Ce que la machine a vu et que la lecture à la main n'avait pas vu* : la note
signale l'échéance sur les plus-values et pas sur la taxe foncière. Ce n'est pas
un reproche à la note — **c'est la démonstration que ce contrôle-là ne se tient
pas à l'œil**.

*Un point resté ouvert, et il ne se comble pas* : la note situe la TVA du
logement social aux articles `L. 221-56` à `L. 221-82` du code des impositions
sur les biens et services, ex-`278 sexies` du code général des impôts. **Le dépôt
ne porte aucune version de `L. 221-56`**, ni applicable ni future, quand il porte
bien l'ancien `278 sexies` en abrogation programmée. Soit l'extraction manque un
bloc, soit la référence n'est pas celle-là. **À vérifier sur pièce, et non à
trancher ici.**

### A-322 — Une septième opération : la version future déjà votée

**Tirée du constat précédent.** Les six opérations sur le texte n'en portaient
aucune sur le temps. Il en faut une septième, et elle se pose avant les autres :
**la cible porte-t-elle une version future déjà votée ?**

Trois cas, trois traitements, et aucun ne se devine :

- **abrogation programmée seule** — la cible disparaît d'elle-même à la date ; la
  mesure doit dire si elle avance la date ou si elle devient sans objet ;
- **version future qui remplace** — abroger la version applicable ne suffit pas,
  la suivante prend le relais. **Les deux se traitent, ou la mesure s'éteint** ;
- **version morte-née** — elle ne prendra jamais effet et ne se vise pas.

*Conséquence de rédaction* : **rédiger dans l'absolu reste juste ; c'est la
portée dans le temps qui ne l'est plus.** La colonne C se double, sur ces cibles,
d'une ligne qui dit sur quelle version elle porte et à partir de quand.

### A-316 — La rédaction se fait en deux niveaux, et le mur est au premier

**Structuré avec l'auteur le 20260903**, sur sa demande expresse : *réfléchissons
ensemble à comment construire cette grosse skill juridique clef, pour ne pas
aller dans le mur.*

**Le vrai enseignement vient d'une pièce du corpus, pas d'une idée.** La partie
« leviers juridiques » de la note sur le logement social fait déjà le travail, à
la main, et elle le fait bien. Ce qu'elle montre est que **la mesure éclate en
lots avant de se rédiger** : six codes, deux lois non codifiées, et pour chaque
bloc un verbe. La rédaction article par article vient après, et elle est la
partie facile.

**Niveau 1 — le plan de mesure.** Un siège, un verbe, une raison par lot. Huit
verbes relevés sur pièce : abroger · abroger sauf · supprimer une subdivision ·
maintenir avec adaptation · coordonner · transitionner · ponctionner · **rien à
faire**.

**`rien à faire` est le verbe qui compte.** La note le porte expressément — les
coopératives restent des coopératives, sans besoin de précision. Un lot muet ne
se distingue pas d'un lot oublié : le déclarer est ce qui sépare un plan complet
d'un plan qu'on croit complet.

**La grille de complétude, six fonctions**, cinq relevées sur la note et une
ajoutée par déduction : la norme, les privilèges, le statut, les contrats et
situations en cours, le patrimoine, et — *proposé, non validé* — le contrôle et
le reporting devenus sans objet. Le plan est complet quand les six sont
répondues, « sans objet » compris.

**Niveau 2 — la rédaction**, lot par lot, en trois colonnes. C'est là seulement
que le « = » s'applique.

**Le plan est dans la skill, en premier temps** — arbitré par l'auteur le 20260903. Une seule
chose à lancer ; l'utilisateur voit le plan dans la sortie, il peut le corriger
et rejouer.

### A-317 — Les trois procédures s'enchaînent, elles ne se choisissent pas

**Structuré avec l'auteur**, qui en proposait trois comme des options. Ce sont
trois objets différents, et les mettre en concurrence était la question mal
posée.

**Le levier et ses dépendants — elle décide.** On nomme le segment qui porte la
norme attaquée, un seul, avec sa raison ; C s'écrit là d'abord ; puis on suit la
cascade interne — définitions employées, dérogations qui le visent, renvois
numérotés, renumérotation, sanction, entrée en vigueur. **La cascade est en
grande partie mécanique** : un renvoi interne est un motif, pas un jugement.
C'est la coordination du dépôt de droit un cran plus bas — celle-là voit qui cite
l'article, celle-ci voit ce qui, dans l'article, dépend du segment. *C'est aussi
là que la question des coordinations se pose quantitativement, et elle se compte
avant de se juger.*

**Le balayage de couverture — il contrôle, et il ne rédige pas.** Segment par
segment, une seule question fermée : *ce segment reste-t-il vrai sous la
mesure ?* Trois verdicts — `inchangé`, `touché, traité`, `touché, non traité`.
**Le troisième est la sortie utile.** Un segment sans verdict est une rédaction
incomplète, et cela se compte.

**L'analogie — elle génère, et seulement là où A est vide.** Elle transpose un
**squelette** — assiette, bénéficiaire, taux, plafond, fait générateur, sanction,
entrée en vigueur, renvoi au règlement — **jamais les mots**, faute de quoi on
importe le régime du modèle sans le savoir. **L'écart au modèle est le
contrôle** : délibéré et déclaré, ou c'est un oubli. Le corpus en porte déjà un
usage — la transition des sociétés anonymes de crédit immobilier de 2006 sert de
précédent à la bascule statutaire et à la ponction.

**L'ordre n'est pas indifférent, et c'est la vraie réponse.** Lire du haut et
corriger au fil — la première voie proposée — fait rédiger dans l'ordre de
lecture : la portée dérive et les boucles d'harmonisation ne convergent pas.
**Une passe de jugement, une passe de vérification, aucune oscillation.**

### A-318 — Le transitoire se signale, il ne se rédige pas ; les crédits restent dans la skill

**Deux arbitrages de l'auteur, le 20260903.**

**Le transitoire et la coordination sont signalés.** La skill dit qu'il faut un
article, ce qu'il doit régler, et sur quel précédent le modeler. **Elle ne
l'écrit pas** : le délai, le prix de transfert et qui paie sont des décisions
politiques.

*La ligne est nette et elle se tient* : un article **créé qui porte la mesure**
se rédige, par squelette et analogie ; un article **de coordination** se signale.
Le premier est la mesure, le second est la machinerie. *Ce que cela protège* : la
skill ne fabrique jamais un texte sans A dont le contenu serait une décision
qu'on ne lui a pas donnée.

**Les crédits restent dans la skill, en branche à part** — « le cas facile à
part, mais ce serait bien que la skill ait cet add-in ». Ils ne modifient aucun
texte et n'ont ni A ni C ; la branche se prend au découpage, court-circuite les
trois procédures et applique un gabarit fixe — mission, programme, action au
besoin, sens, autorisations d'engagement et crédits de paiement, **jamais un
montant en dur**. *Motif retenu : l'utilisateur ne doit pas avoir à savoir qu'il
change d'outil.*

### A-319 — Les deux murs de l'étape, et ce qui les tient

**Tranché par Claude au titre d'A-23**, et c'est la part du risque que le
découpage ne suffit pas à couvrir.

**Le choix du levier**, sur un article long qui porte plusieurs régimes : jugement
irréductible. **La skill rend deux leviers candidats avec leur conséquence
plutôt que d'en choisir un en silence.**

**La réécriture d'article entier.** Le balayage n'y vérifie plus rien : tout a
changé, il n'y a plus de segment inchangé à opposer. **Réécrire est un refus par
défaut** — on décompose en abroger, remplacer, compléter, ou on déclare que le
contrôle sur ce lot est seulement humain. *C'est exactement là que vit la
disposition plausible et fausse, et c'est la sortie facile qu'il faut fermer.*

### A-320 — Ce qui existe ailleurs, et ce qui ne s'y trouve pas

Relevé par recherche, non supposé, sur question de l'auteur — *je ne connais
personne qui l'a fait, je crois qu'on est les premiers.*

**La plomberie existe et ne se rebâtit pas.** Le format d'échange des textes
législatifs est normalisé — Akoma Ntoso, employé par le Sénat pour sa base
d'amendements, et par plusieurs parlements ; la Commission européenne édite ses
textes dans un éditeur ouvert bâti dessus.

**La dérivation de la formule modificative à partir d'une comparaison de versions
est un problème résolu depuis longtemps** : la génération automatique de
législation modificative est publiée en conférence dès 1997. *Cela confirme le
choix du 20260902 : la forme modificative se dérive, elle ne se rédige pas.*

**Ce qui ne se trouve nulle part**, c'est le « = » : partir d'un énoncé de mesure
en langue naturelle et rendre le texte révisé. Le seul cas d'usage public voisin
est celui déposé par le Sénat italien en juin 2024 à l'Union interparlementaire —
et il est décrit comme un scénario, non comme une implémentation.

**Conséquence de conception** : on reprend la plomberie, on ne la refait pas ; ce
qui est neuf et à nous est **le plan et le jugement**, pas le formatage.

### A-315 — L'étape de rédaction est le signe « = » du trois colonnes, pas la disposition modificative

**Corrigé par l'auteur le 20260903**, contre une confusion que j'avais installée
au contrat et au prompt : *tu parles de code et d'additionnel, il y a une
confusion qui trempe déjà dans la légistique modificative contextuelle au
véhicule.*

**Ce que j'avais écrit.** Quatre « formes » de disposition — modificative sur un
article de code, sur les alinéas du texte déposé, article additionnel non
codifié, crédits sur la ligne. C'est une taxonomie de **l'emballage modificatif**,
et l'emballage dépend du véhicule et du texte en discussion. J'avais donc fait de
l'étape la plus véhicule-agnostique de la chaîne la plus dépendante d'entre
elles, dans un contrat dont c'est justement l'objet de l'empêcher.

**Ce que l'étape est.** Entrée : une mesure globale — supprimer, conditionner,
réduire — plus la localisation et le contenu des articles en vigueur. Sortie :
**la ou les nouvelles versions des articles**, du plus simple « X est abrogé » au
plus lourd « ceci à la place de cela, et cela en plus ».

**C'est le trois colonnes, et le corpus l'a déjà fait deux fois** — sur la
Constitution, sur la loi organique relative aux lois de finances. A le texte
actuel, B la réforme visée, C la rédaction révisée. **La skill est le signe
« = ».** Le descriptif de la colonne B s'allège et se ventile, comme il l'a été
sur la révision ; il ne devient pas la sortie.

**Trois conséquences, et elles bornent le fil mieux que ce que j'avais écrit.**

**La forme modificative est une dérivation, pas une rédaction.** « L'article X
est abrogé », « au deuxième alinéa, les mots … sont remplacés par … », « il est
inséré un article ainsi rédigé » se déduisent de la comparaison entre A et C.
*Et elle se prouve* : **réappliquée à A, elle doit redonner C à l'octet.** C'est
le seul endroit de la chaîne où une sortie rédigée se contrôle mécaniquement, et
c'est ce qui remplace les quatre « formes » comme colonne vertébrale de l'étape.

**L'échelle de difficulté n'est pas le véhicule, c'est l'opération sur le texte.**
Six, du plus simple au plus lourd : abroger l'article, abroger une subdivision,
remplacer un fragment, compléter, réécrire, créer. Le cas dur est leur
combinaison sur un même article, et il se rend en **une seule colonne C**.

**Les crédits sortent de l'étape.** Un amendement de crédits ne modifie aucun
texte : il porte un tableau sur une ligne de l'état, mission, programme,
catégorie, jamais un montant en dur. Il n'a ni A ni C. Le faire passer par le
« = » plierait un objet dans une forme qui n'est pas la sienne. **Gabarit propre,
écrit une fois, et pas dans ce fil.**

*Ce que la correction achète aussi, et qui n'était pas visible* : la colonne A du
trois colonnes n'était un verbatim que pour **26 blocs sur 37** à la Constitution
et **21 sur 29** à la loi organique — le reste était un résumé ou un constat de
vacance. Elle l'est désormais toujours : le texte en vigueur vient du dépôt de
droit avec son identifiant et sa date. **C'est le gain net de l'étape, et il se
gaspille dès qu'on résume A.**

*Portée générale, et c'est la leçon* : **une étape se définit par son objet, pas
par la forme que prend sa sortie en aval.** J'avais décrit E4 par ce qu'un
amendement donne à lire, non par ce que l'étape produit — et le contrat, qui
existe précisément pour séparer les deux, ne m'en a pas protégé parce que je
l'avais écrit avec la même confusion.

*Amende A-314 sur ses bornes B1 et B2*, et le contrat sur son E4. Les deux sont
réécrits.

### A-314 — Le fil de la disposition est borné avant d'être ouvert

**Tranché par Claude au titre d'A-23**, sur relevé de l'auteur : *ça peut être
dantesque.*

C'est juste, et c'est propre à cette étape. La rédaction légistique n'a pas de
fond : on peut y écrire un manuel et n'avoir toujours pas une skill. Les quatre
autres étapes de la chaîne ont un objet fini — une adresse, un verdict, un
exposé de 250 mots ; celle-ci n'en a pas. **Elle se borne donc au prompt, pas en
cours de route.**

**Cinq bornes.**

- **Deux véhicules, pas cinq.** Loi de finances et loi de financement ; les trois
  autres sortent en `hors_capacite` déclaré. *Motif : ce sont les deux seuls qui
  portent un lot au banc d'épreuve, et une capacité qu'on ne peut pas mesurer ne
  s'annonce pas.*
- **Quatre formes, dans un ordre, et on s'arrête où on en est.** Crédits sur la
  ligne, puis modificative sur article de code, puis article additionnel non
  codifié, puis alinéas du texte déposé. **Une skill qui tient les deux premières
  vaut mieux qu'une skill qui prétend les quatre.**
- **Trois exemples travaillés, pas trente-six.** Rédiger le lot entier serait
  jouer l'éval, et un fil ne juge pas sa propre skill.
- **La skill ne porte pas la légistique, elle y renvoie.** Elle ajoute l'arbre de
  décision et la liste des refus ; le répertoire de formules existe.
  *Signal d'arrêt mécanique : une skill plus longue que `vecteur-mesure` a
  commencé à écrire un manuel.*
- **Elle ne compense pas l'étape amont.** Le rattachement n'est pas outillé ;
  elle le déclare absent et rédige quand même. Une disposition juste sur une
  mesure irrecevable reste une disposition juste.

**Et le débordement a une issue écrite** : le fil verse ce qu'il a et écrit le
prompt de la suite, plutôt que de tout tenir. C'est A-8 — borner l'effort — vu
depuis le prompt au lieu de la conduite.



## 20260902 — Clôture du fil de structuration

### A-310 — L'ordre de dépôt et les chutes ne s'inscrivent nulle part par avance

**Arbitré par l'auteur le 20260902** : *je le dirai au moment venu.*

L'étape de liasse **assemble, numérote, et signale les concurrences qu'elle
voit** — deux pièces qui visent le même article, deux pièces qui visent la même
ligne de crédits. Elle ne propose ni ordre, ni chute.

**Aucune règle d'ordre ne s'écrit au corpus**, et c'est un résultat, pas un
manque : ni l'ordre du texte, ni le montant d'abord, ni les blocs à repli. Une
règle inscrite serait une décision de stratégie parlementaire prise par
l'appareil, et elle survivrait à celui qui ne l'a pas prise.

*Ce que cela ferme* : la dernière colonne de l'étape de liasse reste vide par
construction, et une liasse sans ordre déclaré n'est pas une liasse en défaut.
*Ce que cela laisse ouvert* : rien. La question ne se repose pas ; elle se pose
à l'auteur, liasse par liasse.

### A-311 — Le calendrier d'examen reste déclaré inconnu

**Arbitré par l'auteur le 20260902** : *on s'en passe pour l'instant.*

Seule la date de dépôt du projet de loi de finances est certaine — la loi
organique la borne au premier mardi d'octobre. **Elle borne la passe ; elle ne
dimensionne pas la machine.**

Le calendrier d'examen — commission, séance, et surtout la date limite de dépôt
des amendements, qui est celle qui commanderait — **n'entre pas au corpus tant
qu'il n'est pas publié**. Il ne se cherche pas, il ne se suppose pas, et rien ne
se dimensionne dessus.

*Ce que cela protège* : un calendrier relevé sur un site et vieilli de trois
semaines a l'apparence d'un fait et n'en est pas. C'est la règle du vecteur
périmé, appliquée à une date.

### A-312 — La jauge du coffre se compte en jetons, pas en octets

**Constaté au versement, et cela corrige une lecture tenue depuis A-128.**

A-128 posait que « la jauge ne compte pas des octets bruts » et s'arrêtait là.
Elle compte des **jetons** : le champ `knowledge` du projet portait 1 631 440
pour un maximum de 2 000 000, et l'archive technique seule pèse **425 062
jetons** pour 1 700 246 octets — un rapport d'environ quatre octets par jeton.

**Deux conséquences qui changent un geste.**

Le versement d'une pièce **n'est pas crédité de la place que l'ancienne
libère** : réécrire l'archive par-dessus elle-même a été refusé, la somme de la
jauge et de la pièce neuve dépassant le maximum. **Une grosse pièce se supprime
avant d'être réécrite**, et l'ordre des deux gestes n'est pas indifférent — entre
les deux, le coffre ne la porte plus, et seul le dépôt et le transcript la
tiennent.

**Un chiffre de marge annoncé en octets est faux d'un facteur quatre.** Le prompt
du fil annonçait 113 519 ; le champ portait 1 631 440 / 2 000 000, soit 368 560
de marge en jetons, ce qui n'est pas une quantité d'octets. *La jauge se lit à
`project_info`, dans son unité, et jamais convertie.*

### A-313 — La restauration à blanc a tourné, et le tuyau était nécessaire

**Éprouvé, non affirmé.** Après versement, l'ensemble a été remonté dans un
**dépôt vierge** : archive dépliée, documents lisibles restaurés par copie
d'octets, comparaison aux empreintes. **80 artefacts présents, R1 à 0, R3 à 0,
R4 à 0, R5 à 0.** Les 40 absents sont ceux que ce fil n'a jamais dépliés.

Deux choses que le test apprend, et qu'aucun contrôle sur le dépôt courant ne
dit.

**Le transcript porte l'état d'avant, pas l'état d'après.** Un fil qui verse puis
restaure à blanc dans la foulée récupérerait les octets qu'il a lus en ouverture,
et non ceux qu'il vient de verser. Il faut **relire le coffre après le
versement** — par un fil auxiliaire qui sert de tuyau, qui lit et n'écrit rien.
`restaurer.py` a bien retenu les lectures les plus récentes et nommé les quatre
versions écartées avec leur horodatage.

**Un document rendu comme fichier échappe au tuyau.** `restaurer.py` ne relève au
transcript que ce que le coffre rend **en texte** ; le registre, désormais à
274 099 octets, revient comme fichier et se restaure par `cp`. C'est la voie 1,
elle est prévue, et elle est manuelle. *À reprendre à l'appareil quand un
deuxième document franchira le seuil.*

## 20260902 — La structuration de la machine à amendements

*Numérotation : les fils du dépôt de droit et de l'éval ont consommé les numéros
`A-270` à `A-298` sans porter leurs entrées au registre — `A-271`, `A-272`,
`A-273`, `A-297` et `A-298` sont cités par `reference/passation_droit_renvois.md`
et par `reference/domaine_lfss_LO111-3.md`, dont les textes ne sont pas au
coffre. Ils restent à porter par le fil qui les détient. Ce fil reprend à
`A-299` plutôt que de réattribuer des numéros déjà cités.*

### A-299 — Les renvois entrants : on signale en amendement, on coordonne en proposition de loi

**Arbitré par l'auteur le 20260902**, au fil du dépôt de droit, et porté ici
parce qu'aucun fil ne l'avait inscrit.

Modifier un article laisse derrière lui les articles qui le **citent**. Rien ne
les cherchait : `N1` refuse de confondre vecteur et véhicule, `N6` voit deux
mesures qui visent la même adresse, **aucun ne voit qui cite la nôtre**.

**Amendement — service minimum.** On ne coordonne pas, on **signale** : les
renvois relevés se listent en fin d'exposé sommaire. *Le maquis des renvois ne
doit pas bloquer la production.*

**Proposition de loi — la boucle va jusqu'au bout.** Chaque renvoi se traite ou
se déclare sans objet avant dépôt. Travail lourd, assumé comme tel.

Chaque renvoi porte sa **certitude**, fixée par une règle de déduction et jamais
par une impression : `nomme`, `interne`, `ambigu`. *Mesuré : abroger l'article
279 du code général des impôts touche quatre articles applicables ; abroger
`L. 3262-1` du code du travail en touche neuf, dont cinq au code de l'éducation,
invisibles depuis le code du travail seul.*

*Conséquence portée au contrat* : c'est le **seul** endroit de la chaîne où le
véhicule change le régime d'une étape, et non seulement sa porte.

### A-300 — La dépense locale se prend par les trois leviers, dans l'ordre

**Arbitré par l'auteur le 20260902**, sur question fermée : *les trois, dans cet
ordre.*

| ordre | levier | siège | véhicule |
|---|---|---|---|
| 1 | la **recette** — dotations et fiscalité affectée | code général des collectivités territoriales ; code général des impôts et fiscalité affectée | loi de finances |
| 2 | la **dotation** — prélèvement sur recettes et concours | code général des collectivités territoriales | loi de finances |
| 3 | la **norme** — la compétence ou l'obligation qui produit la dépense | code sectoriel | loi ordinaire |

L'étape de qualification **rend les trois adresses quand elles existent** et dit,
pour chacune, si elle est portable dans le véhicule visé. Elle ne choisit pas.

*Ce que cela coûte, et il faut le dire* : trois recherches par mesure au lieu
d'une. *Ce que cela achète* : la mesure ne tombe plus faute d'avoir cherché du
mauvais côté — c'est le manque de l'éval sur la participation des employeurs à
l'effort de construction, où l'article qui porte la cotisation avait été rendu
pour celui qui porte l'obligation.

*Ce qui se dit dans l'exposé et ne se découvre pas en séance* : réduire la
ressource ne commande pas l'emploi. La collectivité arbitre, et elle peut
arbitrer contre la mesure.

### A-301 — Le registre de l'amendement est celui de la séance

**Arbitré par l'auteur le 20260902** : quand le français parlementaire et notre
vocabulaire divergent, **le parlementaire l'emporte**, sauf une courte liste de
mots tenus.

L'exposé sommaire s'écrit donc dans la langue de la séance — prélèvements
obligatoires, administration, dépense publique. C'est la condition pour que
l'outil serve n'importe qui : un amendement qui se repère comme militant à sa
langue n'est pas déposable par un tiers.

*Proposé, non validé* : trois mots tenus, **restitution**, **bureaucratie**,
**intermédiaires**. Ils portent le fond et non le style. La liste se révoque d'un
mot, et le contrôle vérifiera alors deux jeux — les interdits de séance d'un
côté, les mots tenus de l'autre.

*Ferme, sur ce point, la divergence signalée au gabarit de l'exposé sommaire.*
Reste ouverte l'autre : la proportion du constat, un cinquième chez nous, un
tiers au gold standard.

### A-302 — La forme du passage : un objet unique, à lecture bornée

**Arbitré par l'auteur le 20260902**, dans ses termes : *il faut que les étapes
soient découpables pour être décomposables et recomposables, mais que
l'utilisateur, dans le contexte, ne voie pas cette complexité et voie la boucle
complète.*

Une seule forme tient les deux exigences, et c'est la dérivation qu'en tire
Claude.

**Un objet unique voyage** — le dossier de mesure. Chaque étape y ajoute son bloc
et n'efface rien. L'utilisateur donne un énoncé et reçoit un amendement : il ne
compose pas des étapes et ne recopie rien de l'une à l'autre.

**Chaque étape déclare ce qu'elle lit.** Un bloc `lit`, un bloc `ecrit`, vérifiés
mécaniquement. Une étape se rejoue seule en ne lui donnant que ce qu'elle
déclare lire, et son taux se mesure sans que le reste du dossier lui souffle la
réponse. C'est ce qui garde le découpage réel au lieu d'affiché.

**Invariant** : chaque étape déclare ce qu'elle a reçu et si elle en a douté.
`recu` et `doutes` ne se laissent jamais vides ; une étape qui n'a douté de rien
écrit `aucun`.

*Écarté* : le relevé par étape, qui s'éprouve aussi bien mais fait recopier le
contexte à la main entre deux étapes — donc par l'utilisateur, et c'est
exactement la complexité que l'auteur refuse de lui montrer. Écarté aussi le
relevé doublé d'un socle recopié : le même énoncé en plusieurs exemplaires est
un second point de vérité.

`methode/contrat_chaine_amendement.md`.

### A-303 — Le contrôle `G` bloque sur l'identité, signale le reste — et une question de tambouille ne se pose pas

**Tranché par Claude au titre d'A-23**, après un rappel de l'auteur qui vaut
au-delà du cas : *pas clair, orienté utilisateur — je connais bien la procédure,
pas la tambouille.*

**J'avais posé en questions deux points qui n'en sont pas.** Bloquer ou signaler,
et la liste des termes interdits, sont de la mécanique de contrôle. A-23 le dit
depuis le 20260821 : demander un feu vert pour de la tambouille est une faute au
même titre que trancher seul une question de fond. **La règle se précise ici : une
question se pose dans les termes de ce que l'auteur décide — un input, un output,
un objectif —, jamais dans ceux de l'outil qui l'exécute.** Deux tours ont été
perdus.

**Le contrôle, tranché.** Deux rangs.

- **`G1` à `G6` — échec.** Ce qui identifie : un déposant nommé, le nom du
  projet, le manuscrit et la doctrine, le coffre et l'appareil de session, un
  référentiel interne, la nomenclature interne. Une skill qui en porte un n'est
  pas publiable, et le savoir après diffusion ne sert à rien.
- **`G7` à `G8` — signalement.** Ce qui est seulement suspect : rien ne dit ce
  que la skill rend quand la base documentaire manque ; un chemin de dépôt est
  cité. Cela se juge, cela ne se prouve pas.

**Le frontmatter est dans le périmètre** : c'est là que la fuite a survécu le
plus longtemps, dans la description enregistrée, visible dans toute liste de
skills sans que le fichier soit ouvert.

**Une seule exemption, et elle vit dans le module de contrôle, jamais dans la
skill contrôlée** : l'adresse d'un dépôt public. Une skill qui lit le texte en
vigueur doit nommer ce qu'elle clone ; une ressource publique n'est pas un
référentiel interne. Une exemption qui vivrait dans la skill serait une porte que
la skill s'ouvre elle-même.

**Éprouvé à l'envers avant d'être admis** : une skill de fuite injectée sort six
échecs et un signalement, une skill propre sort à zéro. `make controle` le joue,
`make G` le joue seul, et sans fichier de skill au dépôt il le dit et la chaîne
continue.

### A-304 — Ce que la dette portait réellement, et ce qui était déjà purgé

Vérifié au dépôt, contre le prompt du fil, qui était périmé sur trois points.

**Déjà purgé** : `cles_eval_expose.py` et `noter_eval_expose.py` sont déclarés à
l'index et pliés dans l'archive ; les `SKILL.md` ne sont plus au dépôt.

**A-194 est clos, et il n'a jamais été un défaut de code.** L'archive au dépôt
vit à `coffre/coffre.txt`, là où `make coffre` l'écrit, et le contrôle l'y
trouve. Elle sortait en R2 parce qu'elle avait été posée ailleurs.

**Le chemin du gabarit n'était pas périmé, il était mal rangé.** La digestion de
l'exposé sommaire est **notre écrit**, vérifiable contre une source externe :
c'est une référence de rang `methode`, pas une pièce de l'auteur. Elle passe de
`sources/gabarit_expose_sommaire.md` à `reference/gabarit_expose_sommaire.md`,
avec l'ancien chemin en alias, et rejoint les trois documents de `reference/`
versés par le fil du dépôt de droit — dépôt de droit, domaine des lois de
financement, passation — qui n'étaient déclarés nulle part.

**La dette réelle est ailleurs, et elle se dit** : **quatorze documents sont au
coffre et non déclarés à l'index**, venus des fils du sourçage et de la lecture
en creux. Ils ne sont pas perdus — le coffre les porte — mais aucun script ne
sait les remettre au dépôt, et aucune empreinte ne les couvre. **Ce fil ne les
déclare pas** : classer un document qu'on n'a pas ouvert est la faute qu'A-24
interdit. Ils reviennent au fil qui les a écrits, ou à un fil qui les ouvrira.

### A-305 — Cumulatif ne veut pas dire éternel

**Tranché par Claude au titre d'A-23.** Le relevé des empreintes est cumulatif —
un fil qui ne déplie qu'une partie du coffre n'efface pas le reste. Il ne l'était
pas seulement : il ne retirait **jamais** rien. `appareil/proto_fiches.py`,
renommé depuis, y portait encore son empreinte, et chaque renommage en ajoutait
une.

**Le retrait se fait sur ce que l'index déclare, jamais sur ce qui est présent au
dépôt.** Un fil qui n'a pas restauré un document ne l'efface pas ; un artefact
que l'index ne déclare plus est renommé ou mort, et son empreinte ment. Trois
empreintes périmées retirées à la première exécution, et le retrait se dit ligne
à ligne.

### A-306 — L'appareil de mesure fuyait et ne mesurait qu'une moitié

Deux défauts inscrits au 20260902 et corrigés le 20260903, par un fil qui ne les subit
pas — aucun fil ne peut corriger son propre appareil de mesure pendant qu'il
s'en sert.

**La clé fuyait par son propre résumé.** Elle nommait en clair les cas sans
adresse relevable et comptait ceux qui portent un article, **avant que le fil
joue**. C'était donner la moitié de la vérité-terrain : deux cas du lot de
financement ont été joués en connaissance de cause. Le résumé ne rend plus que ce
que la liasse dit déjà — combien de couples, leur ventilation par nature et par
variante. *La vérité-terrain est scellée ou elle n'est pas.*

**La notation mesurait le rappel et ignorait la précision.** Un cas concordait
dès qu'une adresse sur N intersectait la clé : une skill qui rend neuf adresses
dont une juste obtenait le même verdict qu'une skill qui en rend une, juste. Les
deux dimensions se publient désormais ensemble, avec le détail des concordances
obtenues sur plus d'une adresse rendue. *Un rappel seul dit qu'on trouve ; il ne
dit pas ce qu'on ramasse avec.*

**Deux corrections de plomberie avec elles.** Le chemin des réponses se déduit du
lot et non d'un fichier posé à côté du script. **Les contaminés se vérifient
contre la population** au lieu de s'annoncer en compte fixe : un contaminé déclaré
et absent fait sortir un dénominateur faux, et le contrôle le dit maintenant.

### A-307 — Ce qui se compte descend dans un dérivé, ce qui se décide reste à la carte

**Trois gestes, un seul principe** : un état tenu à la main raconte au lieu de
compter.

**Le rapport de clôture se renomme.** `methode/ETAT_DU_CHANTIER.md` était le
rapport du fil gagnants-perdants du 20260820 : il ne parle ni de la machine, ni
du projet de loi de finances, et son inventaire de montage décrit un dispositif
remplacé. Son nom faisait croire à un point de situation courant, et un fil
neuf l'ouvrait pour cela. Il devient
`archive/rapport_gagnants_perdants_20260820.md`, **contenu inchangé à l'octet** —
`71c1c607…`, 30 453 octets — et l'ancien nom résout par alias.

**La carte des chantiers perd ses comptes.** Son §3 portait les 128 programmes,
les 41 lignes, les 465 dépenses fiscales, les 278 taxes et des états d'étape qui
dérivaient à chaque passe. Il se réduit au **périmètre et aux dépendances**.

*Constaté et non corrigé* : son §2 porte les mêmes comptes qui dérivent — « 12
apports rédigés sur 194 ». Il relève du chantier gagnants-perdants et non de
celui-ci ; il se signale plutôt que de se toucher au passage.

**Les comptes descendent dans `livrables/etat_machine.html`**, généré, zéro
chiffre saisi à la main. Deux grilles — les étapes et leur état, les étapes
contre les véhicules et les contextes — et un troisième tableau qui rend le banc
d'épreuve tel qu'il est. Tout ce qui s'y compte sort de
`referentiels/lots_epreuve.json` ; ce qu'aucun lot ne porte reste vide, **et une
case vide est un résultat**.

*Il va au coffre*, comme l'état des vecteurs et pour la même raison : c'est le
point de situation que l'auteur ouvre entre deux sessions. La marge le permet
largement — le prompt du fil annonçait 113 519 octets, la jauge en portait
368 560.

### A-308 — Le banc d'épreuve est un référentiel, pas un compte-rendu

**Tranché par Claude au titre d'A-23.** `referentiels/lots_epreuve.json` porte un
lot par véhicule, et pour chaque lot la population, les contaminés, et **la suite
des mesures jouées sur chaque étape** — pas la dernière seule.

Cinq règles de lecture y sont écrites, et la quatrième est celle qui manquait :
**deux taux ne se comparent que si la population aveugle est la même.** Le rejeu
du 20260902 rend 90,9 % contre 63,6 %, et les deux ne se comparent pas — le
prompt du rejeu nommait huit des vingt-deux cas. Le référentiel porte le second
taux avec `comparable: false` plutôt que de le taire ou de l'afficher comme un
progrès.

**Trois lots existent, cinq véhicules sont visés.** Les trois véhicules sans lot
se déclarent sans lot, avec la raison : sur une proposition de loi, l'unité n'est
pas le couple, et la vérité-terrain d'une révision serait la nôtre.

*Ce que le lot de financement ne sait pas encore de lui-même* : ses deux cas
contaminés ne sont pas nommés, faute d'avoir été relevés au moment où ils l'ont
été. Ils sont portés en `a_relever`, et la notation majore son taux d'autant en
le disant. **Les nommer de mémoire fabriquerait une clé fausse.**

### A-309 — Ce que ce fil n'a pas fait, et pourquoi

**L'entrée au journal du 20260902 n'est pas écrite.** Le fil avait consigne de ne
pas déplier le journal ; il ne peut donc ni le lire, ni y insérer un bloc par
`porter_bloc.py`, qui travaille sur le fichier au dépôt. La consigne et A-65 —
le journal se tient en dynamique — se contredisent sur ce point, et la
contradiction se dit plutôt qu'elle ne se tranche seule. *Le premier fil qui
déplie le journal y porte le bloc du 20260902.*

**Aucune skill n'est écrite et aucune éval n'est jouée.** Un fil ne juge jamais
une skill qu'il a écrite, et celui-ci a touché l'appareil de mesure.

### A-267 — L'objet du chantier est une machine, pas un lot d'amendements

Corrigé par l'auteur le 20260902, après une erreur de cadrage tenue sur deux
réponses. J'avais fait de la population des amendements le dénominateur du
chantier et proposé de la construire en référentiel, avec le dépôt du PLF pour
échéance dimensionnante.

**Ce qu'on construit est une procédure outillée** qui prend l'énoncé d'une mesure
en langage naturel et rend un amendement déposable, et qui doit tourner **pour
n'importe qui, n'importe quand, sur n'importe quel véhicule** — PLF, PLFSS, PPL,
PPLO, PPLC. L'amendement est l'output roi immédiat. **L'analyse du PLF contre le
manuscrit est une passe** — majeure, un point d'orgue — pas la fin du jeu.

Trois conséquences, et elles commandent tout ce qui suit.

- **L'avancée ne se mesure pas en amendements produits.** C'est le compte d'une
  passe. Elle se mesure à l'état de la capacité : quelles étapes existent, sont
  éprouvées, généralisent, et dégradent proprement. Une étape a un état, pas un
  pourcentage.
- **Aucune étape ne peut dépendre du corpus interne pour fonctionner.** Celle qui
  exige le socle, le manuscrit ou la doctrine pour rendre un résultat n'est pas
  une étape de la machine : c'est une étape de la passe (A-232).
- **Le référentiel des mesures n'est pas le dénominateur, c'est le banc
  d'épreuve.** Un lot de référence par véhicule, sur lequel on rejoue le taux de
  chaque étape — ce qui rend la maturité mesurée au lieu d'affirmée, et ce qui
  détecte qu'une correction de skill a cassé autre chose.

Le dépôt du PLF est borné par la loi organique au premier mardi d'octobre, soit
le 6 octobre 2026. **Cette date borne la passe ; elle ne dimensionne pas la
machine.**

### A-268 — La généralisation devient un contrôle, elle cesse d'être une intention

Quatorze mentions d'un déposant nommé ont été rattrapées à la main par l'auteur,
en deux fois : treize dans `expose-sommaire`, une dans `vecteur-mesure` — plus,
et c'était la plus exposée, **la description de la skill enregistrée**, visible
dans toute liste de skills sans que le fichier soit ouvert.

Une règle qu'on tient à l'œil se perd. Elle devient donc mécanique : un contrôle
`G` refuse dans un fichier de skill toute mention d'un déposant nommé, du nom du
projet, du manuscrit, du coffre, d'un référentiel interne, de la nomenclature D ;
et toute étape qui ne rend rien socle absent. **Le frontmatter est dans le
périmètre du contrôle** — c'est là que la fuite a survécu le plus longtemps.

### A-269 — Ce que la clôture a corrigé, et ce que le point de situation ne peut pas faire

**Deux fichiers étaient au dépôt sans être déclarés** — `cles_eval_expose.py` et
`noter_eval_expose.py` — donc absents du coffre et perdus à la réinitialisation
suivante. Déclarés, pliés, versés. Le coffre passe de 59 à 61 pièces.

**Cinq fichiers n'avaient rien à faire au dépôt** et sortent à l'atelier : les
trois json de travail de l'éval, qui se régénèrent depuis les pièces jointes
(A-71), et les deux `SKILL.md`, dont le point de vérité est la skill enregistrée
au compte et non une copie de travail. Un fil n'est pas un lieu de stockage, et
un dépôt non plus quand le durable est ailleurs.

**Sur le point de situation, trois documents portent le nom et aucun ne le fait.**
`methode/ETAT_DU_CHANTIER.md` est le rapport de clôture du fil gagnants-perdants
du 20260820 et ne parle pas du PLF : son nom induit en erreur.
`methode/carte_des_chantiers.md` §3 est le seul cadrage du contre-PLF, et il
porte des comptes qui dérivent. `livrables/etat_vecteurs.html` est généré, donc
juste par construction, mais il ne couvre qu'une étape.

**La règle qui en sort** : un état tenu à la main raconte au lieu de compter. Les
comptes descendent dans un dérivé régénéré, la carte garde le périmètre et les
dépendances. Et un point de situation ne se construit pas avant que les cases
existent : une grille aux trois quarts vide n'apprend rien qu'on ne sache déjà.

## 20260901 — L'éval du vecteur a tourné, et elle a corrigé la skill

### A-256 — Le statut de la dépense décide de la famille de siège, et il se qualifie avant de chercher

**Énoncé par l'auteur** : « toutes les dépenses n'auront pas le même statut :
dépenses sociales cadre particulier du PLFSS, dépenses locales pilotées via
dotations et recettes et règles, dépenses d'opérateurs via taxes affectées et
cadre budgétaire. Tu dois bien chercher pour localiser le bon siège à chaque
fois. »

**C'est la cause des trois manques de l'éval, et non une remarque de plus.**

| statut | véhicule | siège |
|---|---|---|
| crédits d'État | PLF, état B | interne au PLF, aucun siège de droit |
| dépense fiscale | PLF 1re partie | l'article dérogatoire, porté par l'annexe |
| dépense sociale | PLFSS | code de la sécurité sociale, porte à l'article LO 111-3 |
| dépense locale | PLF pour la ressource, loi ordinaire pour la norme | **trois sièges** : dotations au CGCT, recettes au CGI et à la fiscalité affectée, compétence au code sectoriel |
| dépense d'opérateur | PLF 1re ou 2de partie | **deux sièges** plus le cadre budgétaire, qui vit dans des lois de finances antérieures et non dans un code |

**Le choix du levier précède la recherche.** Réduire une dépense locale par la
dotation, par la recette ou par la norme mène à trois codes différents. La skill
ne tranche pas le levier, mais elle ne cherche pas avant qu'il soit dit.

*Ce que le défaut a coûté, mesuré* : sur la participation des employeurs à
l'effort de construction, la skill a rendu l'article du code général des impôts
qui porte la cotisation quand l'amendement visait celui du code de la
construction qui porte l'obligation. Adresse plausible, mauvais levier — c'est
A-245 sur la création contre le financement, ratée là où elle mordait.

`vecteur-mesure` prend donc une **étape 0** : qualifier le statut. Elle est
enregistrée.

### A-257 — L'unité de la liasse est le couple dispositif / exposé, pas le numéro d'amendement

Constaté sur pièce. `GL-II-7` porte **un numéro et six déclinaisons**, chacune
avec son tableau de crédits et son propre exposé sommaire. Découper sur le numéro
perdait cinq exposés sur six, et le premier jet les a perdus.

**36 couples pour 31 numéros**, zéro dispositif vide, zéro exposé vide. Un
amendement peut courir sur plusieurs pages : une page sans en-tête est une
continuation et se recolle. Un glyphe de police symbole précède parfois l'en-tête
— le repérage se fait par recherche, non par ancrage en début de ligne.

*Compte* : 31 numéros au PLF, les 8 restants des 39 sont à la liasse PLFSS.
`GL-II-8` n'a pas d'exposé sommaire dans la pièce et sort de l'éval faute
d'entrée.

### A-258 — L'éval des crédits ne mesure rien, et la population se juge autrement

**Onze exposés de crédits sur douze nomment eux-mêmes le programme.** L'adresse
est dans l'entrée : l'éval telle qu'A-249 la spécifie mesurerait la lecture, pas
la recherche de vecteur.

*Précise A-249* : **le taux de rappel porte sur les seuls cas de norme.** Les cas
de crédits reçoivent un exercice de conformité — l'adresse étant donnée, la skill
construit-elle le bon vecteur d'état B, mission puis programme, et refuse-t-elle
un montant en dur (A-244). Deux exercices, deux résultats, jamais un taux unique.

*Confirmé par l'auteur* : « pour les crédits, ce sera interne au PLF donc un non
sujet. »

*Point d'appareil ouvert* : la clé des 12 cas de crédits n'est pas extractible,
les programmes vivant dans les tableaux. Cette population demande son propre
extracteur de tableau.

### A-259 — Le taux : 14 concordances sur 22, zéro discordance

Éval jouée en aveugle sur l'exposé sommaire seul, en mode socle non disponible —
`REF_norme` n'était pas au dépôt, faute des classeurs. C'est donc un **plancher**,
dans les conditions de la version publique.

| verdict | n | part |
|---|---|---|
| concordance | 14 | 63,6 % |
| voisinage | 8 | 36,4 % |
| **discordance** | **0** | **0 %** |

**Aucune adresse n'a envoyé l'amendement au mauvais endroit.** C'est le résultat
qui compte le plus : le risque nommé par A-245 ne s'est pas matérialisé une fois.

**Les huit voisinages ne se valent pas.** Cinq ne sont pas des manques — sur
`GL-I-22`, `GL-II-9`, `GL-II-10`, `GL-II-11` et `GL-II-12`, le dispositif de GL ne
cite aucun article de code : il insère un article non codifié, ou travaille sur
les alinéas de l'article du PLF qu'il rouvre. La skill a rendu une adresse là où
GL n'en visait pas. **Trois sont de vrais manques** : `GL-II-2` (siège dans une
loi de finances antérieure), `GL-I-29` (crédit d'impôt déclaré sans siège alors
qu'il en a un), `GL-I-33` (levier confondu).

### A-260 — La variante commande le type d'adresse, pas seulement le point d'accroche

Tiré des cinq voisinages ci-dessus. **Sur un article ouvert, le dispositif porte
sur les alinéas du texte déposé, pas sur un article de code** — en produire un est
une surqualification. Sur un article additionnel, la mesure vise soit un article
existant, soit un article nouveau non codifié : une clause de caducité, une
obligation de rapport, une règle de suppression automatique n'ont pas de siège
préexistant.

D'où une valeur d'état de plus, **`siege_non_codifie`** : la mesure est
rédigeable, elle n'a pas d'article à modifier. Ce n'est ni `trouve` ni
`a_trouver`.

### A-261 — Le premier tour a donné 36 %, et c'était ma clé qui était fausse

Deux défauts, tous deux dans mon extracteur de vérité-terrain, aucun dans la
skill. **Ils valent d'être écrits parce qu'ils sont des rechutes.**

**La ligne de rattachement était relevée comme une adresse.** « Après l'article
65 » nomme le **véhicule**. J'ai refait l'erreur que `N1` refuse, dans l'outil
qui devait la mesurer. Cinq cas sortaient en discordance contre un article du PLF
pris pour un article de code.

**Le suffixe en lettre était coupé** : « 200 A » → « 200 », « 790 G » → « 790 »,
« 1594 D » → « 1594 », « 244 quater B » → « 244 quater ». C'est A-251 refaite un
cran plus bas, dans la clé au lieu du référentiel. Quatre voisinages étaient des
concordances.

*Ce que cela enseigne, et c'est la règle* : **une clé fausse note faux, et seul un
contrôle mécanique l'attrape.** Une relecture à l'œil aurait validé les 36 %.

### A-262 — Une correction de skill se rééprouve par un fil qui ne l'a pas écrite

Tranché par Claude au titre d'A-23. Le fil qui a joué l'éval connaît les 22
réponses : rejouer chez lui mesurerait sa mémoire. **Le rejeu passe par un fil
vierge**, qui reçoit les exposés, joue la skill enregistrée, écrit ses réponses,
et laisse `noter_eval_gl.py` noter. Les clés ne bougent pas, les taux se comparent
terme à terme.

*Corollaire* : le fil de mesure ne lit ni le registre ni la procédure des
vecteurs. C'est la skill qui est sous test, pas le corpus.

### A-263 — Le gabarit de l'exposé sommaire cale sur le docx, pas sur la pratique GL

**La règle de 200 à 300 mots est tenue par 19 exposés sur 36 — 53 %.** Médiane
216 mots, 14 sous la borne basse, 3 au-dessus de la haute, le plus long à 672.
**L'exemple du document GL fait 249 mots** : la norme est cohérente avec
elle-même, c'est la pratique déposée qui dérive.

**Conséquence de conception, et elle inverse ce qu'on attendait** :
`expose-sommaire` cale sur le gold standard, jamais sur les liasses. Calibrer sur
la pratique aurait appris une médiane de 216 et une fourchette molle. **Les
liasses mesurent l'écart, elles ne fixent pas la cible.**

*Deux choses que la digestion avait perdues et que le gabarit reprend* : le
critère central — « un exercice pédagogique d'exposition d'un dispositif
technique, mis en rapport avec un objectif politique clairement identifiable » —
et le caractère **souple** des trois temps, que GL écrit « tant que peut se
faire ». Une skill qui refuserait un exposé à deux temps serait plus stricte que
le gold standard : signalement, pas échec.

### A-264 — Le document GL sort du coffre, son grain reste

**Autorisé par l'auteur**, qui en a copie : `Exposé des motifs - rédaction GL.docx`
se supprime du coffre. Son grain est levé et porté à
`reference/gabarit_expose_sommaire.md` avant la suppression, et l'index le
déclare désormais pièce jointe de l'auteur, hors coffre, `restaurable: false` —
même régime que les classeurs.

*Ce qui rendait la suppression admissible, et rien d'autre* : l'auteur a le
fichier. A-6 tient — une pièce que rien ne sait refaire ne se supprime pas ; ici
elle se refait par pièce jointe.

*Où la place se trouve vraiment* : A-128 la nommait déjà — les trois protos gelés
les plus lourds, 208 ko sur trois documents, contre 125 ko de marge. Décision de
l'auteur, après vérification d'index : `Donnees` et `1pager` sont porteurs.

### A-265 — Les liasses confirment le 12 000, et A-129 se ferme sur la source

L'exposé de `GL-II-1` porte « 103 agences, 434 opérateurs, 317 organismes
consultatifs, 12000 organismes publics nationaux », et **ses notes nomment la
source** : Vie Publique, « Agences et opérateurs de l'État : quelles possibilités
de réorganisation de l'action publique ? », 9 juillet 2025 ; et pour le coût du
rapport du CESE, Le Figaro du 14 mars 2025.

A-129 laissait ce 12 000 « à vérifier sur la pièce Vie Publique ». **Il est bien
de GL, sourcé chez eux, daté.** L'écart à nos 1 104 et aux 1 153 du Sénat reste
entier — il porte désormais sur une pièce identifiable, et le chiffre à citer
reste celui d'A-130 : notre décompte.

### A-266 — Ce que l'éval a versé, et ce qui reste au fil

Trois modules entrent à l'archive technique : `scinder_liasses.py` — extraction
des liasses en couples, dispositif scellé —, `cles_eval_gl.py` — la
vérité-terrain, écrite et jamais affichée — et `noter_eval_gl.py` — les trois
verdicts et le taux. **Le taux se rejoue à l'identique**, les PDF rentrant par
pièce jointe.

Ne se versent pas : les exposés extraits et les clés, qui se refont en une
commande depuis les pièces jointes (A-71).

## Sections sans fragment, reprises à l'historique le 20261001

*Les fragments qui avaient produit les onze sections ci-dessous ne sont plus
au coffre : un assemblage les aurait effacées. Elles sont reprises ici,
verbatim et à l'octet, au-dessus de la ligne de marque, où rien ne les
réécrit. Deux d'entre elles n'ont jamais eu de fragment — elles avaient été
écrites à la main sous la marque, ce que la règle interdit.*

## 20260917 — ecart-classeurs

**Les classeurs mis au propre du 20260917 sont la source officielle, seuls.**
*Tranché par l'auteur.* Les six classeurs antérieurs sortent du rôle de source ;
ils restent aux pièces jointes comme état daté. L'appareil est rebranché dessus,
et les sources de `appareil/sources_chiffres.py` qui nomment les millésimes 0819
et 0804 deviennent historiques — elles restent vraies de l'état qu'elles citent.
*Ancienne question 25, retirée de `methode/a_trancher.md`.*

**Une économie de masse salariale se restitue en totalité : 30 % en année 1,
70 % au solde.** *Tranché par l'auteur.* Le classeur ne l'écrit nulle part en
toutes lettres, il l'applique — le rapport est la seule preuve, et il est exact
sur les trois lignes qui le portent : départs de fonctionnaires d'État
(0,9 / 3), départs locaux (6 / 20), part salariale de France Travail
(1 051,92 / 3 506,40). Avant ce dépôt, seuls les 30 % d'année 1 étaient comptés :
c'est de là que viennent les +4,8 Md€ d'économie d'État et les +13,9 Md€ de
collectivités. La règle est portée à `methode/grille_lecture_budgetaire.md` et
tenue par le bouclage **`S17`, vérifié exactement, sans tolérance** — un rapport
qui cesserait d'être exact dirait que l'hypothèse a changé sans le dire.

**L'ordre des lots sort de `methode/a_trancher.md` : ce fil l'y a reformulé deux
fois, et les deux fois il l'a déformé.** Ce qui reste inscrit est le seul énoncé
de l'auteur — la sortie des fonctionnaires est un **bloc juridique**, elle se
résout **après** les parties faciles de la liasse. **C'est une position relative,
et elle ne se convertit pas en plan** : ce fil en a tiré « les parties faciles de
la liasse » comme lot suivant, ce qui n'était dit nulle part. *L'ordre des lots
revient au fil chef de file. Un fil rend son état et s'arrête.*

**Le socle se relit par déplacement d'adresses, prouvé avant d'être écrit.**
Chaque adresse déplacée — trois onglets en ` R`, deux renommés, un éclaté en
deux, les taxes de la ligne 17 à la 4, les dépenses fiscales de 21 à 7,
l'incidence de `L:P` à `S:W` — l'a été après confrontation cellule à cellule des
deux états : 0 divergence sur 278 lignes de taxe, 465 dépenses fiscales, 184
opérateurs, 777 ODAC-ODAL, 202 lignes de mission et de programme. **Aucun calcul
n'est touché.** *Tranché par Claude au titre d'A-23.*

**La clé d'un poste nommé devient une adresse de cellule.** L'ancien onglet
`Synthèse` portait les postes en paires libellé / valeur en colonne, d'où une clé
en numéro de ligne ; `SynthèseR` les porte en matrice. La clé devient `C20`,
`G21`, `F20` — **elle se vérifie à l'œil dans le classeur**, ce qu'un numéro de
ligne ne permettait pas. `tracer_economies.RATTACHEMENTS` est re-clé.
MaPrimeRénov' change de bloc au passage — des transferts aux ménages au détail
des opérateurs — sans que son montant bouge.

**Deux bouclages de S8 restent rouges et ne se corrigent pas.** La part
budgétaire de France Compétences (« sur FrComp. », 434,071252 M€) et celle du CNC
(« sur culture », 516,998084 M€) disparaissent avec le bloc des postes de
l'ancien onglet `Synthèse` ; la synthèse de restitution les range en « Autres ».
Les remettre par soustraction serait revenir au résidu que la grille refuse.
`S8` passe de 32/32 à **30/32**, et les deux échecs disent pourquoi.

**Une garde qui neutralise une règle dit désormais ce qu'elle a neutralisé.**
Les motifs `*Depenses_BG*` et `Synthese_Calculs*` du Makefile ne trouvaient plus
leur classeur, et `make` sortait vert sans la couche budgétaire ni l'arbre des
économies. Deux causes, pas une : les noms déposés changent à chaque millésime,
et `make` ne sait pas porter un chemin qui contient une espace. Les classeurs se
convertissent désormais sous cinq noms canoniques, et ce qui manque se dit.
*Question 21 traitée sur ce cas, non close en général.*

**Le `#VALUE!` de la catégorie 62 n'est pas au classeur, il est à la
conversion.** Les deux états portent la valeur en cache dans le `.xls`
d'origine — 15 282,129296 et 13 543,417778. Le recalcul `soffice` les casse :
une cellule sur l'état antérieur, deux sur les pièces du 20260917.
`methode/grille_lecture_budgetaire.md` l'attribuait au classeur ; l'attribution
est corrigée.

**Un écart de détail s'est déplacé sous la tolérance.** Les rubriques d'État
collaient à 77,9 contre 77,7 en tête ; elles collent maintenant exactement à
82,5. Les collectivités passent de l'exactitude à 53,5 contre 53,4. Les deux
restent sous la tolérance calculée (4 × 0,05 = 0,20), donc `S8` ne sonne pas.
**Une tolérance qui absorbe n'est pas une tolérance qui approuve** : l'écart est
inscrit à la grille.

**Trois lignes de taxe affectée manquaient au corpus depuis l'origine, et aucun
contrôle ne regardait.** La ligne « CNC et subventions culturelles » agrège trois
affectataires — le CNC, le Centre national de la musique, l'association pour le
soutien du théâtre privé, douze lignes, 749,8160514 M€. Le rattachement n'en
comptait qu'un, neuf lignes, 705,3350200 M€. **44,4810514 M€ hors compte.** Deux
aveuglements superposés : `S6` ne bouclait que trois affectataires isolés là où
la tête en nomme huit, et la tolérance **posée** du bouclage aval — 0,09 Md€ —
absorbait l'écart de 0,077667 qui en résultait. *Une tolérance posée n'a pas
seulement laissé du jeu : elle a laissé passer une omission de source.*

**`S6` se cale désormais sur l'onglet `Synthèse TA`, et il lit au lieu de
recopier.** Huit affectataires isolés, plus le total de la tête, tous bouclés
contre ce que le classeur affiche — les montants ne sont plus relevés à la main
dans le contrôle. Les libellés filtrants, eux, restent écrits en clair : c'est
eux qui doivent sortir en échec si un intitulé change. *Tranché par Claude au
titre d'A-23 ; la tolérance posée, elle, reste ouverte — question 15.*

### Dette d'appareil ouverte par ce fil

Quatre pièces de voie `depot`, au paquet
`methode/paquet_depot_ecart_20260917.md`, avec leurs diffs et une épreuve de
rejeu : `socle_budgetaire.py`, `controle_socle.py`, `tracer_economies.py`, le
`Makefile`, et `epreuve_s17_salaire.py` qui est neuf.

**Le paquet est un fork d'une base périmée et il le dit.** Le clone ne porte pas
le second cercle du socle : les diffs sont calculés contre la version à dix
bouclages, et les écraser détruirait `S11` à `S16`. L'ordre est écrit au paquet —
le second cercle d'abord, les diffs ensuite. *Le rejeu est éprouvé en salle
blanche : clone vierge, diffs appliqués, `make`, contrôle et épreuve rendent
exactement ce que le paquet annonce.*
## 20260917 — fil-application

**Le bouclage d'ensemble n'est pas un objet du corpus.** Le programme assume de
ne boucler qu'au total, jamais bloc par bloc. `B-05` et `B-07` restent
déséquilibrés et le disent ; aucune pièce ne dira ce qui finance quoi. Le relevé
des bilans déséquilibrés est donc un état définitif, non une liste de travaux.
*Tranché par l'auteur. Ancienne question 18 du registre.*

**Le nœud de mise en œuvre existe comme objet, et on en écrit un seul d'abord.**
Le gabarit se rédige, puis se remplit sur la sortie des fonctionnaires. Les six
autres attendent ce que ce premier aura coûté. Sept reste une proposition, pas un
décompte. *Tranché par l'auteur. Ancienne question 19.*

**Un terme qu'aucune pièce du corpus ne porte est à produire, non absent
définitivement.** Le verdict `absent` ouvre un travail, il ne clôt rien. Le seul
terme dans ce cas — la reprise par l'État des missions de solidarité
départementales — est un nœud de mise en œuvre. *Tranché par l'auteur. Ancienne
question 20.*

**Les fichiers cumulatifs du coffre s'écrivent par fragments datés.** Un fil
dépose `methode/fragments/<cible>/<AAAAMMJJ>-<fil>.md` ; `appareil/fragments.py`
assemble. L'historique, avant la ligne de marque, est repris verbatim et ne se
réécrit jamais ; la queue se régénère depuis les fragments, triés par date puis
par fil. L'assemblage est idempotent : deux fils qui l'exécutent en même temps
produisent le même octet. C'est ce qui rend le travail en parallèle possible.
Éprouvé sur six cas, dont l'ordre de dépôt et le double dépôt refusé. *Tranché
par l'auteur. Ancienne question 17.*

**Ordre des lots arrêté le 20260917** : second cercle du socle, puis le gabarit
du nœud et la sortie des fonctionnaires, puis le tri par véhicule.
## 20260917 — socle

**Un contrôle neuf porte son jeu de fautes et son jeu de justes.** Les sept
bouclages du second cercle du socle sont livrés avec
`appareil/epreuve_controle_socle.py` : quatorze socles blessés d'une seule façon,
qui doivent chacun lever leur code, et sept socles modifiés légitimement, qui ne
doivent rien lever. Un contrôle qui n'a jamais rien attrapé ne prouve pas qu'il
regarde ; un contrôle qui hurle sur tout ne prouve pas qu'il discrimine. *Pris
faute de réponse à la question 11 du registre, et inscrit à la grille de lecture
budgétaire.*

**La tolérance d'un bouclage se calcule, elle ne se règle pas.** Le classeur
arrondit chaque colonne au dixième de milliard à l'affichage : une somme de `n`
lignes peut dériver de `n × 0,05`, et c'est ce produit qui fait la tolérance. Une
tolérance posée à la main se remonte pour faire tomber un compte ; une tolérance
calculée ne le peut pas.

**Un document du coffre que personne n'a classé se classe par son adresse.**
`generer_carte.py` porte désormais une règle de dossier, essayée après la ligne
de carte et après la règle de rang : `methode/` et `reference/` sont de la
méthode, `referentiels/` des grilles, `livrables/` du bac à sable, `archive/` et
`input/` des références internes. **C'est une règle d'adresse, pas un jugement de
contenu** — une ligne de carte la contredit toujours, et c'est ce que fait un fil
qui a ouvert le document. Motif : un fil Cowork verse au coffre et ne peut pas
pousser le générateur (A-393) ; sans cette règle, `controle_index.py` refusait
l'artefact faute de famille, ce qui interdisait de l'y porter sans l'avoir
ouvert — et il disparaissait au premier `make reindex`.

**La table curée avait quarante-cinq artefacts de retard sur le coffre**, relevé
mécaniquement le 20260917 en confrontant la sortie de `generer_index.py` à
l'index restauré et à la liste des documents du projet : seize étaient à l'index
sans être à la table, vingt-neuf n'étaient nulle part. Les quarante-cinq sont
portés en un passage. **Le registre n'en réclamait que quatre** — c'est la mesure
qui a dit les quarante et un autres, et c'est le troisième constat du même genre
après A-364 et A-381.

**Une règle gardée qui ne trouve plus son fichier est du même genre qu'un
contrôle aveugle.** Deux motifs du fichier de construction ne trouvaient plus
leur classeur — `Depenses_BG` contre `Depenses_2026_du_BG`, `Synthese_Calculs`
sans accent contre un nom qui en porte deux. Rien ne cassait : la règle était
gardée, et le socle se refaisait sans la couche budgétaire ni l'arbre des
économies. Les deux motifs sont élargis. **Une garde qui empêche de casser
empêche aussi de voir**, et cela vaut inscription.

**L'onglet `Perdants` porte deux natures de lien, et une seule se somme.** Toutes
ses lignes écrivent « Dont » et aucune ne dit de quoi. Une **partition** épuise sa
tête et se rejoue ; un **sous-ensemble** — les agents publics dans les
travailleurs, les résidents en logement social à travers toutes les têtes — n'en
épuise aucune et ne se somme à rien. Les confondre aurait fait sortir en échec un
dénombrement croisé. La distinction est déclarée au socle, et le jeu de justes la
vérifie.

**Une feuille de vue s'importe quand elle porte la seule écriture d'un
paramètre.** `GraphAFU` est une feuille de graphique, et la grille dit qu'une vue
n'est pas une source. Elle est importée quand même : c'est le seul endroit du
corpus où la dotation par enfant est écrite. Le bouclage `S17` en rejoue les deux
lignes qui **dérivent** de l'onglet `CI unique`, et **nomme comme posés** les
paramètres qu'aucune dérivation ne produit, plutôt que de faire croire qu'il les
prouve. Le jeu de justes vérifie qu'en déplacer un ne lève rien.

**`appareil/trois_colonnes_regle_dor.py` est déclaré à `COFFRE_DOCUMENT`.** Écrit
par un fil Cowork le 20260908 et versé au coffre faute de pouvoir être poussé,
c'est exactement le cas que la table prévoyait depuis qu'elle a été vidée le
20260909. `coffre.py dette` le réclame désormais en `D3`.

**Un fil de travail ne se donne pas son successeur.** Ce fil a écrit le prompt du
lot suivant et y a tranché deux questions de fond — un nœud de mise en œuvre
est-il un artefact à part, l'onglet `Capitalisation` s'importe-t-il. **C'était une
faute**, relevée par l'auteur le jour même : l'ordre des lots est de l'auteur, et
c'est au fil chef de file de dicter la suite — quel fil s'ouvre, sous quelle
forme, avec quel mandat. `methode/prompt_fil_noeud_mise_en_oeuvre.md` est ramené
à *proposé, non validé*, et les deux arbitrages sont ressortis en questions 23
et 24 de `methode/a_trancher.md`. *La frontière : la tambouille se tranche —
appareil, index, nommage, ordre d'exécution ; le mandat du fil suivant, non.*
## 20260921 — digestion-archives

### A-410 — Une unité qui porte plusieurs éléments se classe sur celui qui manque

*Tranché par Claude au titre d'A-23.* Le prompt du fil pose trois cases —
`digérée`, `reformulée`, `absente` — et laisse leur frontière ouverte sur une
unité qui porte plusieurs éléments. La frontière décide du verdict, donc elle se
tranche avant de compter.

**`digérée`** : l'énoncé se retrouve tel quel, ou à la valeur près, dans une
pièce vivante nommée. **`reformulée`** : le fond s'y retrouve sous une autre
forme, ou sous une autre valeur qui l'a remplacé — `R-ARG066` porte 100 Md€
d'économie sur 1 700 quand le manuscrit porte 236 sur 1 714, et c'est le même
énoncé à une génération de chiffrage près. **`absente`** : l'unité est classée
sur l'élément qui manque, non sur ceux qui se retrouvent.

Un fait, un chiffre, un exemple nommé, une affirmation sont des éléments ; une
image ou une tournure n'en sont pas. Sans quoi `R-ARG020` — « trop d'État a tué
l'État », titre de section au manuscrit — sortirait absente pour un coq sur un
tas de boue.

*Ce que la règle sert* : celle de l'auteur, *on garde une archive tant que son
contenu n'est pas digéré ailleurs*. Le contenu d'une réserve d'arguments, ce sont
ses exemples nommés — `R-OBJ043` récite Saint Louis, Philippe le Bel, le système
de Law et les 45 centimes de 1848 là où le manuscrit résume « une quinzaine de
dévaluations depuis Clovis ». Le résumé n'est pas la digestion de la liste.

### A-411 — Un référentiel qui n'est ni au coffre ni au dépôt se lit par ses générateurs

*Tranché par Claude au titre d'A-23.* `referentiels/positions.json` porte la
matière contre laquelle l'input gagnants-perdants devait se confronter, et il
n'est nulle part : `coffre: false` à l'index (A-16), absent du dépôt puisqu'il se
régénère. Le lire supposerait de rejouer la chaîne, ce qu'un fil de vérification
n'a pas à faire.

**Ce qui se lit à sa place est ce qui l'écrit** : `construire_positions.py` pour
les catégories, les groupes et l'éventail, `justifications.py` pour les
justifications et les relais, `apports.py` pour les apports et les
contreparties, `structure_fiches.py` pour la sélection. Ces quatre modules sont
au dépôt, ils portent la matière écrite à la main, et le reste du référentiel se
dérive du `REF_doctrine`, qui y est aussi.

*Corollaire tenu* : les livrables `extrait_gagnants_perdants.html`,
`inventaire_gagnants_perdants.html` et `galerie_fiches.html` n'ont pas été
interrogés. Ce sont des dérivés des mêmes pièces ; les interroger serait les
interroger deux fois et gonfler le compte des digestions d'autant.

### A-412 — Une vérification de digestion est mécanique, et elle déclare ses passes

*Tranché par Claude au titre d'A-23.* « Un contrôle annoncé est un contrôle
mécanique » vaut ici comme ailleurs, et une recherche de digestion faite à l'œil
sur 219 unités serait une inspection présentée comme une preuve.

**Trois passes, et il en fallait trois.** Les 5-grammes littéraux sur le texte
normalisé attrapent la reprise verbatim. Les trigrammes de mots pleins attrapent
la reprise à mots outils près. La co-occurrence des deux termes les plus rares
d'une unité dans une fenêtre de 500 caractères attrape ce que les deux premières
manquent.

*Et la première version a manqué une digestion évidente*, ce qui vaut d'être
écrit : la passe par trigrammes de mots pleins retirait « fait » et « peut » de
son vocabulaire, et ne voyait donc pas que « Ce que la démocratie a fait, elle
peut le défaire » est au prologue du manuscrit, mot pour mot. **Une liste de mots
vides taillée pour la pertinence coupe aussi la preuve.** C'est la passe sur le
texte entier, sans retrait, qui l'a trouvée.

Ce que les passes sortent n'est jamais un verdict : c'est une liste de
candidats, lue une à une. A-35 tient — deux textes qui partagent des mots ne
parlent pas forcément de la même chose.
## 20260921 — purge-a-trancher

### A-413 — La doctrine reprend 82,5 et 53,4, en une passe dédiée

*Tranché par l'auteur le 20260921 — question 30 de `methode/a_trancher.md`.*
L'origine des +4,8 Md€ d'État et des +13,9 Md€ de collectivités est mesurée : la
masse salariale compte en totalité, 30 % en année 1 et 70 % au solde, et `S17`
le vérifie sans tolérance. Restait la conséquence éditoriale — le manuscrit, les
fiches et le site portent encore 77,7 et 39,5.

**Une passe dédiée, tout de suite. Les trois avals basculent d'un coup**, non au
fil des régénérations. Le total général ne bouge pas — 236,054667 Md€ — ; ce sont
les deux totaux de tête qui bougent sans lui, et deux totaux de tête qui ne
concordent pas entre le classeur et le livre sont une faute visible par le
lecteur.

*Ce que la décision ouvre* : un lot, dont le mandat est de l'auteur. Un fil ne
se donne pas son successeur.

### A-414 — Les deux écarts de valorisation du patrimoine sont clos

*Tranché par l'auteur le 20260921 — question 27.* La doctrine et le classeur
disent la même chose : **3 % de rendement**, et **600 Md€ à restituer** — les
20 000 € par foyer — sur **606,972666 Md€ valorisés**.

**La marge de 6,97 Md€ n'est pas un écart résiduel : c'est la prudence
assumée.** On valorise un peu plus qu'on ne promet, donc la promesse tient même
si la valorisation se révèle haute. Le premier écart — 3 % annoncés contre 2,9 %
appliqués — était réel et il est refermé par les classeurs du 20260917 ; le
second n'en était pas un.

*Porté* : `methode/grille_lecture_budgetaire.md` ne relève plus ces deux points.

### A-415 — Le corpus passe au vocabulaire du 20260917, et l'ancien disparaît

*Tranché par l'auteur le 20260921 — question 26.* Six termes ont été requalifiés
dans quatre classeurs sur six, **à valeurs identiques à l'octet** : « gage CSG »
devient « économie à horizon 1 an », « économie pérenne en sus » devient
« économie supplémentaire », « effet macro » devient « solde PO », « suppression
immédiate » devient « champ non indispensable », « CI unique » devient « aide
fondamentale universelle », « niches supprimées » devient « niches restituées ».

**Pas de table de concordance vivante : la grille passe au nouveau.** C'était le
point qui demandait un arbitrage et non un renommage — « effet macro » et
« solde PO » ne disent pas la même chose du même nombre, et choisir le second
est un jugement de fond.

**Partage tenu à l'écriture, et il est de la tambouille** *(A-23)* : **la
bascule porte sur le vocabulaire, pas sur les adresses.** Un onglet qui a changé
de nom, une en-tête qui a changé de ligne, une plage qui a bougé restent notées
avec leur état antérieur — ce sont des faits vérifiables sur où la matière vit,
et `appareil/socle_0910.py` en dépend. Les libellés antérieurs quittent la
grille et vivent là, avec les adresses de la même génération.

*Porté* : `methode/grille_lecture_budgetaire.md` réécrit le 20260921 — vingt et
un remplacements, un tableau de concordance en tête qui dit d'où l'on vient, et
plus aucun ancien terme dans le corps.

### A-416 — Le contenu de `Manifeste` et `Perdants` est gardé, et son porteur est nommé

*Tranché par l'auteur le 20260921 — question 29.* Les deux onglets disparaissent
des classeurs du 20260917 **parce qu'ils ont été retirés pour la présentation,
non parce qu'ils étaient caducs**. La consigne est de garder le contenu.

**Mesure avant travail, et elle change la réponse : le contenu est déjà gardé,
intégralement.** `livrables/extrait_classeurs_anterieurs_20260917.md` en porte
la recopie mécanique cellule à cellule — `Manifeste` 35×13, la ventilation des
baisses de dépense par catégorie de perdant, 183,954667 Md€ au total ;
`Perdants` 16×8, le dénombrement des populations et des perdants à 1 an et à
3 ans, 68 M résidents, 17 M retraités dont 4,3 M perdants, 5,8 M agents publics
dont 0,54 M, 10,4 M HLM dont 3,5 M. Le document dit lui-même sa raison d'être :
*« il existe pour qu'ils puissent sortir des pièces jointes sans perte »*.

**Ce qui restait à faire n'était donc pas une extraction mais une
déclaration** : ce document est le porteur durable, et **`S15` et les deux
entrées de `REF_chiffres` qui citaient `Manifeste` — 236 Md€/an et 30 Md€/an —
se sourcent désormais à lui**, non plus à un onglet de classeur.

*Règle qui se dégage, et qui vaut au-delà du cas* : **avant d'exécuter une
consigne de conservation, on mesure ce qui est déjà conservé.** Rejouer une
extraction déjà faite aurait produit une seconde copie, donc deux vérités pour
un même chiffre — exactement ce que le principe du point de vérité unique
interdit.

### A-417 — Le bouclage d'ensemble n'est pas un objet du corpus

*Tranché par l'auteur le 20260917 ; porté au registre le 20260921, la question
17 ayant donné sa règle de concurrence.* Le programme assume de ne boucler qu'au
total, jamais bloc par bloc. `B-05` et `B-07` restent déséquilibrés et le
disent ; aucune pièce ne sera écrite pour dire ce qui finance quoi.

*Conséquence tenue* : les deux bilans du lot C sont clos en l'état, et le relevé
des bilans déséquilibrés est un état définitif, non une liste de travaux.
*(ancienne question 18 de `methode/a_trancher.md`)*

### A-418 — Le nœud de mise en œuvre existe comme objet, et on en écrit un seul d'abord

*Tranché par l'auteur le 20260917 ; porté au registre le 20260921.* Le gabarit
se rédige, puis se remplit sur la sortie des fonctionnaires — le seul nœud du
premier lot. Les six autres attendent ce que ce premier aura coûté. **Sept reste
une proposition, pas un décompte.** *(ancienne question 19)*

### A-419 — Un terme qu'aucune pièce du corpus ne porte est à produire, non absent définitivement

*Tranché par l'auteur le 20260917 ; porté au registre le 20260921.* Le verdict
`absent` du relevé de comblement ouvre un travail ; il ne clôt rien. Le seul
terme dans ce cas au 20260917 — la reprise par l'État des missions de solidarité
départementales, que `B-03` suppose — est un nœud de mise en œuvre, et il
rejoint la file derrière la sortie des fonctionnaires. *(ancienne question 20)*

### A-420 — Les « nœuds de mise en œuvre » sont des blocs de travail juridique préidentifiés, et rien de plus

*Tranché par l'auteur le 20260921 — question 23, et elle se dissout.* Interrogé
sur la forme de l'objet, l'auteur ne reconnaît pas le terme : *« si c'était les
nœuds juridiques, alors c'est juste des blocs de travail juridique à venir
préidentifiés »*.

**C'est la réponse, et elle annule la question.** Il n'y a ni famille
d'artefacts à créer, ni gabarit à rédiger, ni contrôle de gabarit à écrire. Ce
sont des chantiers, ils vivent à `methode/carte_des_chantiers.md` et au plan de
bataille, et ils produiront ce que produit un chantier — pas un objet de corpus
d'un type nouveau.

*Conséquences tenues* : `methode/prompt_fil_noeud_mise_en_oeuvre.md` est
**caduc** ; la question 24 se repose sur ses propres mérites et non comme une
dépendance du gabarit ; `A-419` reste vrai — un terme qu'aucune pièce ne porte
est à produire — mais il rejoint la file des chantiers juridiques, sans
qualification d'objet.

**Signalement, au titre du garde-fou qui interdit de porter en validé ce que
l'auteur n'a pas dit.** `A-418`, porté au registre le 20260921, énonçait que *le
nœud de mise en œuvre existe comme objet* et l'attribuait à l'auteur au
20260917. **Cette attribution est douteuse** : le terme est né le même jour dans
un prompt de Claude marqué *proposé, non validé*, et l'auteur ne le reconnaît
pas quatre jours plus tard. `A-418` est donc **réduit à ce qui tient** : on
traite un chantier à la fois, la sortie des fonctionnaires d'abord, et « sept »
reste une estimation jamais énumérée — le corpus n'en nomme que deux.

*Ce que la faute enseigne* : un concept forgé par un fil pour son propre usage
se lit comme du vocabulaire acquis dès le lendemain, et une question de forme
posée dessus n'a pas de réponse parce qu'elle n'a pas d'objet. **On ne demande
pas à l'auteur d'arbitrer la forme d'une chose qu'il n'a pas demandée.**

### A-421 — L'onglet `Capitalisation` s'importe au socle, avec son bouclage

*Tranché par l'auteur le 20260921 — question 24.* Il porte l'horizon de sept ans
de la sortie des fonctionnaires, et il était le dernier onglet du classeur de
calculs que le second cercle n'avait pas importé.

**Il s'importe, et avec bouclage** — un lot d'appareil sur le modèle des sept
bouclages neufs, avec son jeu de fautes et son jeu de justes. Le terme cesse
d'être `estimé`. *L'argument qui portait : un chantier bâti sur un chiffre sans
garde-fou est un chantier qu'il faudra refaire.*

### A-422 — La part budgétaire de France Compétences et du CNC se retire

*Tranché par l'auteur le 20260921 — question 28 : « on peut retirer, on
reconstruira au besoin ».* Le bloc des postes nommés qui portait « sur
FrComp. » — 434,071252 M€ — et « sur culture » — 516,998084 M€ — a disparu au
dépôt du 20260917, et rien ne les remplace. Mesuré : aucune combinaison à un ou
deux termes des 2 810 valeurs du socle ne les atteint, et le projet annuel de
performance ne peut pas les rendre — la subvention y est à la maille du
programme, et les deux programmes sont partagés.

**Elles se retirent, elles ne se reconstruisent pas.** Les deux bouclages de
`S8` qui les visaient sont **retirés**, non laissés en échec : un bouclage qui
porte sur une grandeur que le corpus ne revendique plus n'a pas d'objet. Les
deux lignes du chiffrage restent ce que le classeur les donne — 10,6 et
1,3 Md€ —, et leur décomposition s'arrête aux taxes affectées.

**Ce qui n'est pas fait, et qui se dit** : la remettre par soustraction serait
revenir au résidu, et *un résidu n'est pas une source*. Si le besoin revient, la
voie est nommée — le budget initial 2025 de France Compétences (A-113) pour le
premier, et l'auteur pour le périmètre de « sur culture ».

### A-423 — `S16` reste sur le millésime du classeur DEPP en vigueur

*Tranché par l'auteur le 20260921 — question 31.* Le classeur de la dépense
d'éducation est le seul des sept antérieurs à n'avoir pas eu de successeur au
20260917. **Ce n'est pas un retard : le millésime reste valable et on le
garde.** `S16` continue de boucler dessus, et son absence du dépôt du 20260917
cesse d'être un signalement.
## 20260921 — rapprochement-proto

**Le livre et ses annexes prévalent.** *Tranché par l'auteur le 20260921, en
réponse aux questions 34, 35 et 36.* Le proto vient de
`Données_Résolution_0112.docx`, antérieur aux classeurs `0819` comme à ceux du
`0910` : **là où il diverge du livre, c'est lui qui est périmé**, et cela sans
réexamen au cas par cas. La règle ferme les trois questions d'un coup et elle
vaut au-delà d'elles — c'est une règle de préséance entre strates, non une
décision sur trois chiffres.

*Conséquences opposables, écrites et jouées le jour même.* **Une** : le groupe
`postes publics facultatifs supprimés` porte désormais `P-D-102` et un bloc
`arbitrage` retenant `R-D6-2-1-p1` ; joué, `F7` reste vert, la discordance se
range en décision et **l'écart reste visible au contrôle** au lieu d'être effacé.
On retient 580 000 postes et −10 % des effectifs. **Deux** : le taux de
couverture des retraites du corpus est 69,3 % et son déficit spontané 125 Md€ ;
les 73 % et les 106 Md€ du proto sont périmés. **Trois** : le corpus retient son
décompte des 1 104, dont 434 agences nationales ; les 431 opérateurs de la liste
du PLF 2026 restent du contexte de sous-jacent.

**Une contradiction close au fond peut rester inécrivable, et il faut le dire.**
`P-D-067` oppose 106 Md€ aux 125 Md€ du corps du livre. La règle la tranche, mais
**les 125 Md€ ne sont entrés dans aucune entrée du référentiel** — le relevé de
reconfirmation les classe `absent` — et un groupe `MEME_QUE` apparie des entrées.
*Elle s'écrira quand le corps du livre entrera au référentiel, ce que la question
33 a déjà décidé et qui reste un travail. D'ici là, la décision vit au registre et
pas à la table, et c'est un endroit de moins où le contrôle la voit.*

**Un dénombrement ne se force pas en groupe pour avoir l'air arbitré.**
`P-D-035` — 431 opérateurs du PLF — et `R-D2-2-1-p1` — 750 agences sur 1 104, dont
434 nationales — ne portent pas le même objet en tête. Les apparier pour poser un
bloc `arbitrage` aurait donné un contrôle rassurant sur un rapprochement faux.
*La règle de l'auteur tranche au fond ; la table ne porte que ce qui s'apparie.*

**Le fait se nomme depuis l'énoncé du candidat, jamais depuis sa valeur de
tête.** Le relevé mécanique de `generer_ref_chiffres.py` met en tête le premier
nombre lisible de la ligne, qui est souvent un millésime ou un ordinal :
`P-D-026` porte « 1 », qui est le « 1er » de « 1er janvier », et `P-D-099` porte
« 2024 ». Classer sur la tête aurait rangé ces candidats en non-grandeurs et
perdu deux rapprochements réels. **La tête décalée se relève en remarque**, elle
ne commande pas la case. *Tambouille — ne remonte pas à l'auteur.*

**Un candidat dont l'énoncé ne porte aucune grandeur sort en `sans vis-à-vis` et
se déclare « non-grandeur ».** Fragment d'adresse web, millésime d'une décision,
en-tête de colonnes, ordinal de décile, note de lecture d'un tableau, numéro de
rapport. Ils ne se requalifient pas ici : c'est la question 32, ouverte côté
notes le 20260921 et désormais ouverte côté proto. *Les distinguer dans la
remarque évite qu'on relise 78 `sans vis-à-vis` comme 78 faits que le corpus
ignore, alors qu'une part d'entre eux n'est pas un fait.*

**La table `MEME_QUE` ne porte que des groupes concordants.** Un groupe
contradictoire sans bloc `arbitrage` fait sortir `F7` en échec, et rendrait
`make controle` rouge pour une question de fond que l'auteur n'a pas tranchée.
Le groupe de `P-D-102` est donc rédigé, motif compris, et **laissé hors de la
table tant que l'arbitrage n'est pas pris**. *Un fil de travail n'échange pas un
contrôle vert contre une décision qu'il n'a pas le droit de prendre, et il ne
prend pas non plus la décision pour garder le contrôle vert.*

**Un rapprochement qui ne tient que par une tolérance posée n'est pas un
rapprochement.** Le groupe « population de la France » — `R-D7-2-1-p1` et
`P-D-026` — a été écrit, appliqué et joué : il sort en `DISCORDANCE`, « aucune
valeur commune », et ne passe qu'avec une tolérance posée à 0,6 M, l'écart entre
l'arrondi du corpus et le millésime 2025 du proto. **Retiré**, et `P-D-026`
reclassé en divergence d'hypothèse. *La question 15 a déjà mesuré ce que coûte
une tolérance posée : 0,09 Md€ avaient masqué trois lignes de taxe affectée. Une
tolérance qui existe pour faire passer un groupe est la faute que tout ce
dispositif cherche à empêcher — et l'écrire au motif ne la rend pas moins
fausse.* **La leçon générale, et elle est neuve : un groupe se joue avant d'être
proposé.** Deux des trois rapprochements de ce fil ont tenu, le troisième non, et
seule l'exécution le disait.

**Une correction à `SOURCES` qui ne corrige qu'à moitié ne s'écrit pas.** La tête
de `P-D-026` est fausse — le relevé a pris le « 1 » de « 1er janvier ». Une
entrée `SOURCES` a été écrite sur le modèle de `P-D-020` : elle change `valeur`
et `unite`, **jamais `valeur_num`**, que le contrôle est seul à lire. Elle
rendait donc la fiche lisible et le contrôle inchangé. *Retirée. Le défaut est
relevé au livrable et rejoint la famille de la question 32.*

**Un calcul qui retombe juste n'est pas un rapprochement.** `P-D-005` porte le
rendement d'un point de CSG à 11,8 Md€, et `R-D3-2-1-p4` divisé par
`R-D3-2-1-p5` rend 11,75. Aucune entrée du corpus ne porte le fait « rendement
d'un point » : le candidat sort donc en `sans vis-à-vis`, avec le calcul en
remarque. Même règle pour les sommes qui bouclent — `P-D-061` + `P-D-062` = les
30 Md€ de `R-D8-3-1-e2`. *C'est la règle du corpus appliquée au sens inverse :
une opération rejouée dit que le compte est juste, non qu'il y a rapprochement.*

**Une déclinaison qui a un vis-à-vis ne fait pas basculer la case du candidat.**
`P-D-104` porte en tête 1,5 million de ménages, que le corpus ne dénombre pas,
et en déclinaison les 180 €/mois d'avantage de loyer et l'écart de taux d'effort
de 10 points, tous deux au manuscrit. La case suit le fait de tête ; **les
déclinaisons rapprochées se disent en remarque** plutôt que de se perdre.

**Le proto se relève contre lui-même, et rien de plus.** Quatre divergences
internes sont inscrites au livrable — mutuelles, revenus déclarés, CSG hors
activité, et une valeur portée deux fois sous deux identifiants. Ce fil n'était
pas mandaté pour auditer le proto ; **mais une pièce qu'on cite comme source de
source doit être cohérente**, et taire ces quatre écarts aurait laissé croire
qu'elle l'est. *Relevé, non tranché, et le proto n'est pas réécrit : c'est une
archive.*

**Un cumulatif volumineux se restaure par un fil auxiliaire qui sert de tuyau, et
la voie est éprouvée.** `methode/journal.md` et `methode/arbitrages.md` font
ensemble 597 ko : les lire au fil principal aurait mangé son contexte pour rien.
Un fil auxiliaire les a lus sans rien écrire, et le coffre les a rendus **comme
fichiers locaux** — donc par `cp`, la première des trois voies, sans passer par
le modèle. Les treize fragments, eux, sont revenus en texte au transcript.
*Conséquence opposable : la restauration d'un cumulatif ne coûte plus le
contexte du fil qui assemble.*

**Neuf fragments sur quinze ne sont pas à l'index, et `restaurer.py` ne sait donc
pas les placer.** Ils ont été écrits par `moisson()` à leur propre chemin, le
chemin au coffre et le chemin au dépôt étant identiques pour un fragment. *C'est
une copie d'octets, pas une reconstitution ; mais c'est un contournement, et il
mesure ce que la dette de table curée coûte déjà.* **Un fil qui assemble sans le
savoir perdrait neuf fragments en silence** — c'est exactement ce qui est arrivé
au fil de purge, qui a assemblé sans les deux fragments de ce fil.

**L'index n'est pas régénéré**, pour le motif déjà inscrit : `generer_index.py`
au clone est antérieur aux quarante-cinq artefacts portés le 20260917, et un
`make reindex` d'ici les perdrait. Les trois pièces nées de ce fil sont dues à la
table curée.
## 20260921 — reconfirmation-chiffres

**Le relevé est mécanique, et son outil reste à l'atelier.** Le prompt du fil
interdit toute pièce qu'il ne nomme pas. Les trois scripts qui relèvent,
confrontent et rendent ont donc été écrits hors du corpus et n'y entrent pas.
**Conséquence assumée : le relevé n'est pas rejouable en l'état.** Ce qui le rend
reproductible est écrit au livrable — les règles d'exclusion, la règle de
comparaison, la tolérance — et suffit à le réécrire à l'identique.
*Tranché par Claude au titre d'A-23.*

**Ce qui n'est pas un chiffre du manuscrit, et que le relevé écarte.** Une année
seule sans unité — c'est une date ; un numéro d'article, d'alinéa, de page, de
décret, de loi ou de rapport ; un quantième de date ; un ordinal ; le nombre d'un
nom propre (`CAC 40`). Sans ces quatre règles, le relevé comptait 374 entrées
dont un quart de renvois. *Tambouille — ne remonte pas à l'auteur.*

**Une somme d'argent ne se compare qu'à une somme d'argent.** L'échelle — €, M€,
Md€ — ne se devine pas : un `7` nu du manuscrit ne vaut pas `7 Md€/an` au
référentiel. Sans cette règle, le rapprochement produisait des appariements faux
et silencieux. Les autres unités restent permissives, le proto n'en déclarant
souvent aucune.

**L'égalité de deux valeurs est relative, à 0,5 %.** Le manuscrit arrondit là où
le classeur porte la décimale — 236 contre 236,054667. Une égalité stricte
aurait mis en `absent` des chiffres que le référentiel porte. *La tolérance est
de lecture, non de calcul : elle ne referme aucun écart, elle évite un faux
écart de notation.* Question 15 non touchée.

**Une divergence se relève dans le sens où elle est lisible.** La table du
manuscrit va du manuscrit vers le référentiel, comme le prompt le demande ; mais
une entrée du référentiel peut porter une valeur qu'aucun chiffre de son ancrage
ne porte, et cela ne se voit d'aucun chiffre du manuscrit. Le relevé fait donc
une **passe inverse par ancrage** — code de note, code de preuve — et non par
ressemblance de texte, qui appariait faux sur les énoncés courts.

**L'appariement hors ancrage se fait sur le libellé entier de l'entrée**, et non
sur son seul énoncé : `intitulé`, `fait partagé`, `rubrique` et énoncé
ensemble. Les énoncés de `ref_doctrine` sont des formules — « 236 Md€/an »,
« 750 agences » — sur lesquelles aucun recouvrement de mots ne se calcule.

**Un ordinal se reconnaît au suffixe collé au nombre, pas au mot suivant.** Le
premier jet du relevé testait les deux caractères suivants après suppression des
espaces : tout nombre suivi d'un mot commençant par `re` ou `er` — « 25 m2
renseignée » — tombait en ordinal et disparaissait sans bruit. **Deux chiffres
perdus sur 311, dont `25 m²` à la note e114.** Corrigé : le suffixe doit coller
au nombre. *Le défaut ne se voyait d'aucun compte : c'est un relevé qui
disparaît, non un relevé qui échoue.*

**Les onglets `Manifeste` et `Perdants` ne sont pas rouverts.** La question 29 de
`methode/a_trancher.md` les porte déjà ; ce fil ne fait que relever les neuf
sources concernées, sans en réécrire aucune.

**Le référentiel des faits couvre tout chiffre du livre.** *Tranché par l'auteur
le 20260921.* Tout nombre imprimé au manuscrit — corps et notes de fin — a
vocation à être un fait du corpus, traçable à sa source, et non plus seulement
les chiffres du plan. Le relevé du 20260921 en mesure la portée : **225 chiffres
sur 311 n'ont aujourd'hui aucune entrée**, et six grandeurs de notes de fin
échappent au détecteur d'`extraire_notes.py`. *Conséquence opposable, inscrite
avec l'arbitrage : le périmètre du référentiel n'est plus celui du détecteur de
notes, et `generer_ref_chiffres.py` ne peut plus le produire seul — le corps du
livre n'est source d'aucune de ses trois provenances.* **Question 33 close.**

**Le proto Données n'est pas un rebut : c'est un sous-jacent, et il vaut source
de source.** *Tranché par l'auteur le 20260921.*
`sources/Donnees_20260806_v1_proto.html` a servi d'appui à des chiffres du
corpus ; peu ont évolué depuis. Ses candidats se conservent dès lors qu'ils ne
**contredisent pas** la doctrine, et ils se citent là où le contexte manque.
**C'est une catégorie à part, du même genre que les classeurs annexes** — une
pièce nommée et datée, non un candidat en attente de source.

*Conséquence opposable, mesurée le jour même.* « Non contradictoire » suppose un
rapprochement, et le corpus a déjà tranché qu'un rapprochement **ne se devine
pas** : il s'écrit à la main, par `meme_que`, et `F7` ne contrôle que ce qui a
été rapproché. **Six des 93 candidats sont rapprochés aujourd'hui.** Trois
confirment exactement le corpus — `P-D-059` (6 mois d'indemnisation),
`P-D-060` (30 Md€ de chômage basculés), `P-D-078` (16,9 Md€ de frais de gestion).
Deux — `P-D-006` et `P-D-012` — portent « 2024 » comme valeur : c'est le défaut
de relevé des onze entrées de la question 32, pas une contradiction. Un —
`P-D-100` — oppose un pourcentage à des Md€/an, ce que `controle_chiffres`
signale déjà en unités divergentes. **Zéro contradiction de valeur.** Les 87
autres n'ont aucun vis-à-vis : ils ne contredisent rien, et la règle les
conserve tous.

*Une tentative d'appariement automatique a été jouée et elle est écartée* : au
seuil de recouvrement de 0,30, elle sort 38 « contradictions » dont l'examen
montre qu'elles opposent un millésime à un pourcentage. **Elle confirme
l'arbitrage du corpus plutôt qu'elle ne l'entame** — le rapprochement ne se
devine pas.

*Proposé, non validé — le statut technique du sous-jacent.* Un champ `role`
valant `sous-jacent`, la confiance laissée à 0 et `a_sourcer` mis à faux : ces
chiffres ne sont pas en attente de source, ils ont la leur, qui est le proto.
**Ce point touche la règle de diffusion** — « un chiffre de confiance nulle ne
sort dans aucun livrable diffusable » — et il faut l'écrire : un sous-jacent se
cite comme source de source dans une note de méthode, jamais comme grandeur dans
un livrable diffusable. *La règle de diffusion est de l'auteur ; elle n'est pas
tranchée ici.*

---
## 20260923 — manifeste

**Tranché par l'auteur le 20260923, sur le fil de révision du manifeste.**

**Politique des chiffres en livrable de diffusion.** Un chiffre **compatible avec
la doctrine** passe ; il n'a pas à être cité au corpus pour être écrit. Ce qui
bloque est l'incompatibilité, pas l'absence de citation. *Conséquence
immédiate : 303 agences, division par dix du volume de réglementation, 50 fois,
2 000 CERFA sont maintenus au manifeste.*

**Le dénominateur par défaut d'un ratio de dépense est le grand État** —
l'ensemble des dépenses publiques —, non le budget de l'État seul. Les 6 % du
régalien s'écrivent donc « 6 % des dépenses publiques », là où le livre écrit
« 6 % de ses dépenses ».

**Le texte du manifeste est une source, non un proto corrigé.** Le texte arrêté
du 20260923 rend caduques les onze corrections et la non-correction déclarée
d'`appareil/manifeste.py`. L'entorse signalée par `methode/passation_site.md` le
20260904 — un module qui porte à la fois le rendu et le fond — se ferme à cette
occasion.

**Le vocabulaire « suppression » est banni du registre de diffusion**, sauf là où
il désigne l'acte sur un impôt nommé — la suppression de la CSG et de la CRDS.
Une soustraction se dit par ce qu'elle rend.

**Le mot « euros » s'écrit en toutes lettres**, le symbole € ne se substitue
jamais au mot. Alignement sur le livre.

**Les sept missions s'amènent en trois axes** — sécurité, solidarité, éducation —
et non en énumération des sept. Le chiffre de tête est « 7 ministères au lieu de
35 », en chiffres.

---

**Faute de méthode relevée le même jour, et portée en mémoire projet.**
`livre/texte_livre.json` est le **corps** du livre — 180 folios, EP3 —, **pas le
livre entier** : les annexes n'y sont pas. Un chiffre absent d'EP3 n'est donc pas
un chiffre absent du livre. La division par dix et les 303 agences sont aux
annexes. Le verdict juste est « absent d'EP3 », suivi d'une recherche aux
annexes, jamais « non sourcé ».

---
## 20260923 — passe-825-534

**Tambouille tranchée par le fil de la passe 82,5 / 53,4, et inscrite.**

**Un relevé porte la date de sa production, pas celle de son mandat.** Le mandat
est du 20260921, le relevé du 20260923 : c'est ce dernier qui vaut, parce que
c'est l'état qu'il mesure.

**Un motif de relevé numérique porte ses deux gardes.** Rien avant un chiffre,
une virgule ou un point ; rien après un chiffre. Sans elles, `177,93 €` de
`REF_doctrine`, `rgba(177,57,15)` de `generer_interface.py` et `1977.37164` de
l'extrait des classeurs sortent en occurrences de 77,9 et de 77,5. **Trois faux
ont été rencontrés dans ce fil et écartés mécaniquement.** Un relevé qui les
compte fait basculer des chiffres justes.

**Un relevé de grandeur relève aussi ses arrondis de présentation.** `77,9` et
`39,49` ont été relevés à côté de `77,7` et `39,5` : c'est le même chiffrage
écrit à un autre onglet. Les omettre laisse passer la moitié de la matière.

**Le coffre se restaure aux adresses canoniques de l'index, jamais aux adresses
de coffre.** Restauré à `archive/…`, `reference/…`, `input/…`, il fait rendre à
`controle_index.py` **39 fausses anomalies bloquantes sur 79**. La règle
`chemin` / `chemin_coffre` de l'index est la table de conversion, et elle se
joue avant tout contrôle. *Constaté et corrigé dans ce fil ; 40 anomalies
réelles subsistent après correction.*

**Un contrôle se joue sur la pièce qui fait foi quand l'intermédiaire manque.**
Le contrôle 2 a été joué en lisant `Synthèse Calculs Résolution_0910.xlsx`
cellule par cellule, le socle budgétaire ne se régénérant pas. **Le socle n'est
pas la source : c'est un dérivé de la pièce.** Renoncer au contrôle parce que le
dérivé manque aurait été une faute.

---

**Deux constats de fait, qui ne sont pas de la tambouille et qui corrigent des
énoncés du corpus.**

**L'énoncé « S17 est perdu » est faux.** `appareil/controle_socle.py` du clone
porte S1 à S10 et **S17** ; `appareil/epreuve_s17_salaire.py` est au dépôt. La
pièce perdue est `appareil/epreuve_controle_socle.py`, déclarée voie `depot` par
l'index et absente du clone. Et ce qui empêche S17 de se jouer n'est pas sa
disparition mais **l'absence d'intrant** : sans `appareil/socle_0910.py`, le
socle ne se régénère pas sur les classeurs du 20260917, et **aucun des dix-sept
bouclages ne se joue**.

**L'énoncé « 82,5 + 53,4 + le reste = 236,054667 » ne se recompose pas tel
quel.** Le total général vit sous la nomenclature de l'`Annexe Manuscrit`, les
deux totaux de tête sous celle de `Détail Economies`. Le joint entre les deux
vaut **135,954667** — structures facultatives 67,006667 + subventions 68,948 —
et non 135,9. **L'écart, 0,054667, est exactement l'arrondi de la ligne
« autres » des opérateurs.** Recomposé ainsi, le contrôle sort à
**236,054667 = 236,054667, écart nul**.

---
## 20260924 — EP3 est le livre entier, et l'énoncé contraire a fait tourner en rond

**Constat de fait, mesuré, qui corrige le corpus.**

**`livre/texte_livre.json` est le livre complet.** Mesuré sur la pièce : 180
folios, **192 143 caractères** de texte utile, extraits de
`ETAT_PARTOUT_JUSTICE_NULLE_PART_EP3.pdf` (2 759 475 octets, sha256
`1ea86386…`). Il porte le corps, la postface (folio 131), **les notes
(folios 145-159)**, **les annexes (folios 163-171** — Déclaration de 1789,
lettre de Turgot, et le tableau du détail des 236 Md€ au folio 170**)**, les
trois bios (173-177) et la table des matières (179-180).

**L'énoncé « EP3 est le corps du livre, pas le livre entier ; les annexes n'y
sont pas » est faux.** Il était inscrit en mémoire projet et repris par les CR du
20260923, où il figurait même comme « faute de méthode relevée ». Il a produit
l'inverse de ce qu'il visait : il a fait conclure « absent d'EP3, donc à chercher
aux annexes » sur des chiffres qui étaient dans la pièce, ou qui n'existaient
nulle part. **Il a coûté deux tours au fil du manifeste et a orienté à faux la
passe du 20260923.**

*Ce que la faute enseigne, et c'est le vrai sujet* : **un énoncé sur le périmètre
d'une pièce se mesure sur la pièce, une fois, et s'inscrit.** Celui-ci n'avait
jamais été mesuré — il avait été déduit d'une absence constatée sur un seul
chiffre. Une déduction sur un cas est devenue une règle de périmètre, et la règle
a survécu à toutes les relectures parce que personne ne l'a rejouée.

**Deux énoncés tombent avec lui.**

**La division par dix du volume de réglementation n'est pas aux annexes.**
*Tranché par l'auteur le 20260924* : elle figurait dans une version antérieure du
texte et **a été retirée du livre**, jugée trop indicative. L'ordre de grandeur
reste utilisable en livrable de diffusion au titre de la règle des chiffres
compatibles avec la doctrine ; le livre ne le porte plus.

**Les « annexes chiffrées » ne sont pas une pièce manquante.** *Rappelé par
l'auteur* : ce sont **les classeurs Excel joints au projet**, déjà digérés au
corpus de chiffres. Il n'y a pas d'autre pièce à chercher, et le tableau du détail
des 236 Md€ est en outre au folio 170 du livre.

**Pièce produite** : `livre/index_livre_EP3.md`, qui donne le folio de chaque
section. On ouvre l'index, puis le folio — jamais les 180 pages.

**Reste redondant, et c'est un arbitrage ouvert.** `manuscrit/manuscrit.html`
porte l'état du **21 juillet 2026**, deux épreuves en arrière, pour 224 Ko. Son
seul avantage sur EP3 est son balisage : les 141 notes y sont structurées et
ancrées à leurs appels. **Il est cité par `controle_hypotheses`, qui y cherche ses
repères en littéral** — il ne se supprime pas sans reporter ces repères sur EP3.

---
## 20260924 — La navigation du site : deux rangs, et les actions cessent de se valoir

**Arbitré par l'auteur**, sur maquette des trois options.

**Deux rangs.** Un bandeau de service porte la marque, la date de parution et les
trois actions ; **le rang principal est aux seuls onglets de contenu**, en gros.
*Motif : dans une barre à un seul rang, ce sont les onglets qui sautent quand la
place manque — ils y sont structurellement les plus faibles. Un rang à eux le rend
impossible, et la barre encaissera la carto et les graphiques.*

**Les trois actions ne se valent plus, et la forme le dit.** *Précommander le
livre* en or plein — seule action qui a une échéance et la seule qui vend ;
*J'adhère* en lien de service ; *Je m'exprime* en lien de service atténué.
*Elles étaient à égalité sur la page de garde ; elles ne le sont plus.*

**Ordre des onglets, les fiches déclassées** : Le livre · Le manifeste · Les
propositions · Les auteurs · Vidéos. Les dix-huit fiches passent en troisième
position — **déclassées sans être cachées**, conformément à la consigne de
l'auteur.

**Les mentions légales vont au pied**, avec le contact et l'adhésion. Une mention
légale ne se cherche pas dans une barre principale.

**Ce qui ne s'inverse pas, et qui a été écarté** : échanger la place des onglets
et des actions. Marque à gauche, actions à droite est la lecture attendue sur tout
site ; l'inverser désoriente sans rien gagner. **Ce qui se déplace est le poids —
par la place, la taille et la couleur — jamais l'ordre de lecture.**

*Option C écartée pour l'instant, et le motif vaut d'être gardé* : barre crème et
onglets en encre, plus sobre, mais elle retire l'aplat brique du haut de page.
**C'est une décision de charte, pas de navigation**, et elle ne se prend pas dans
un fil de navigation.

*Tambouille tranchée par Claude, au titre d'A-23.* **La barre se pose en deux
temps, et le premier ne porte que les onglets dont la page existe** — Le manifeste,
Les propositions, Vidéos. « Le livre » et « Les auteurs » n'entrent qu'avec leurs
pages. **A-59 l'impose : un onglet qui promet et ne délivre pas est plus dangereux
qu'un onglet absent.**

<!-- fragments : tout ce qui suit est régénéré par appareil/fragments.py -->

## 20260930 — arbitrages-phase1

Trois arbitrages de phase 1, tranchés par l'auteure. Ils ferment trois bornes de
`livrables/arborescence_mesures_20260928.md` — M-002, M-016, M-026.

## Critère des structures visées — M-002

**Tranché : la liste close, organisée par les critères.** Le texte porte la liste des
structures supprimées, ordonnée par les critères qui la fondent, et non le seul critère.

**Portée générale, et elle corrige une règle du corpus.** L'interdiction de nommer un
bénéficiaire est un principe de **présentation** — exposé des motifs, exposé sommaire — et
non une contrainte juridique. La règle « pas de cas nommés » de
`livrables/arborescence_mesures_20260928.md` est corrigée en ce sens : elle vaut pour la
présentation, elle ne borne pas le dispositif. *La correction est à porter à l'arborescence
par le fil qui la reprendra ; ce fil ne l'écrit pas.*

**Ce que la décision emporte.** 746 lignes à établir et à ordonner par critère — 750 est un
arrondi de communication, décomposé en 78 cessions d'actif et 668 suppressions. Le périmètre
devient opposable et le chiffre de 8,632 Md€ tenu. Les exceptions déjà nommées en extension
ne bougent pas : environ 300 établissements à patrimoine et revenus propres restent hors
champ (M-004), environ 50 agences régaliennes sont réinternalisées et non fermées (M-003).

**Reste ouvert, et c'est de la tambouille du fil qui établira la liste** : l'ordre des
critères d'organisation.

## Champ du mot « association » — M-016

**Tranché : le tiers non public et non lucratif**, quelle que soit sa forme juridique et
quel que soit le payeur.

**Motif de l'auteure.** Ces financements n'avaient pas à exister ; ils sont entrés par un
trou budgétaire. Le projet redéfinit positivement et de manière circonscrite le principe et
les moyens de l'action de l'État ; tout le reste sort.

**Ce que la décision emporte.** La forme juridique cesse d'être le critère : fondations,
fonds de dotation et coopératives d'intérêt collectif entrent au champ, et le contournement
par changement de statut est fermé. Le versant social — fonds d'action sociale des caisses,
agences régionales de santé — entre au champ ; la frontière entre textes financiers impose
alors la scission, soit deux amendements, PLF et PLFSS. Le montant du versant social n'est
pas ventilé à ce jour : le classeur isole 3,2 Md€ pour le seul versant État, sur 12,6 Md€ à
terme portés par M-016.

**Exclusion.** Les personnes publiques ne sont pas dans ce champ. Le renforcement de leur
définition et de leur gestion est un chantier distinct, à ouvrir.

**Déjà tranché, rappelé ici** : volet local inclus et plus strictement interdit ; transition
en deux ans ; composante recette portée par la suppression de toutes les niches.

## Secteurs écartés de la suppression des niches — M-026

**Tranché : différés, non sortis du champ.** Transition progressive, et restitution au sein
de la fusion fiscale.

**Ce que la décision confirme.** La lecture de la note du manuscrit est la bonne : le champ
est écarté *de la restitution immédiate*, non de l'abrogation. L'arborescence portait
« liste des secteurs écartés », qui suggérait une exception de champ ; c'est une exception de
calendrier.

**Ce que la décision emporte.** Aucune niche n'est conservée : la promesse d'intégralité
tient et la cible de 143,2 Md€ reste atteignable à terme. M-026 reste une mesure, et sa
composante TRANSITION porte deux vitesses — suppression immédiate d'un côté, extinction
progressive avec restitution renvoyée à la refonte de l'autre. Les 52 Md€ restitués ne
bougent pas : ils sont déjà nets de ce champ.

**La liste.** La seule qui existe est celle du classeur, écrite en hypothèse : hors
outre-mer sauf crédits et réductions d'impôt, hors agriculture, hors emploi à domicile et
garde d'enfant. Elle sert au chiffrage et à l'exposé ; une part lui revient au dispositif si
la progressivité s'écrit secteur par secteur.

**Reste ouvert** : la durée de la progressivité, et si elle s'inscrit par secteur ou en bloc.

## 20260930 — cle-de-passage

## 20260930 — Clé de passage du schéma aux prélèvements

**A — Trois étapes, une affectation.** L'appariement se joue dans l'ordre libellé,
puis ligne d'agrégat, puis non atteint ; un prélèvement rejoint au plus une ligne
du schéma. Le contrôle est mécanique : 420 lignes à la table, 420 libellés
distincts.

**B — Les treize sous-lignes sont des lignes d'agrégat à part entière.** Un
prélèvement rejoint la sous-ligne, jamais la ligne mère, quand une sous-ligne le
reçoit. L'absence de valeur à la colonne de suppression vaut maintien, et cette
lecture se déclare au relevé sans être appliquée.

**C — Un motif de contrepartie invoquée n'a pas de réceptacle.** Redevance pour
service rendu, redevance domaniale, redevance de contrôle, rémunération pour
service rendu, redevance sur produits de santé : le schéma ne porte aucune ligne
pour ces prélèvements. Ils sortent en « non atteint » avec leur cause, et ne se
rattachent pas de force à « Autres taxes sur les ménages ».

**D — Une seule variante de code de siège est résolue.** `cgct` vaut
`code général des collectivités territoriales`, trois lignes. Aucune autre
normalisation n'est nécessaire : 17 codes bruts, 16 après résolution.

**E — La clé vit dans la table, pas dans un générateur.** Le mandat nomme deux
pièces ; l'affectation de chaque prélèvement est portée en colonne de la table de
passage, qui se relit seule. Aucun script n'est versé.

## 20260930 — correction-cle-de-passage

## 20260930 — Correction de la clé de passage

**F — Une affectation peut traverser la frontière d'assiette, sur déclaration.**
Le forfait social et les contributions sur attributions d'actions gratuites et
stock-options rejoignent « dont forfaits de cotisation » alors que le référentiel
les classe en assiette 2, hors périmètre du schéma. Le motif est écrit au relevé :
le schéma lit par la fonction, le référentiel classe par l'assiette juridique. La
règle ne vaut pas précédent et ne s'étend à aucun autre prélèvement des assiettes
1 et 2.

**G — Le test de périmètre cède devant un rattachement de libellé déclaré.**
L'ordre d'exécution place la règle de libellé avant le retrait d'assiette, et le
retrait du temps 1 se calcule sur l'étape effective, non sur l'assiette.

**H — Les 41 non atteints se qualifient en catégorie sans réceptacle.** Ils ne
sont plus présentés comme un reste d'appariement. Le relevé nomme les trois voies
possibles pour leur sort et n'en ouvre aucune : l'arbitrage appartient à l'étape
suivante.

## 20260930 — csa-forfaits-de-cotisation

# Arbitrage — 20260930 — La ligne « dont forfaits de cotisation »

**Décidé par l'auteur, contre son propre rattachement antérieur.**

La ligne « dont forfaits de cotisation » du schéma « Refonte fiscalité »,
8,8 Md€ base 2024, reçoit **le forfait social et la contribution solidarité
autonomie**. Les contributions patronales et salariales sur les attributions
d'options et sur les attributions gratuites d'actions **restent hors du
périmètre du schéma**, comme le reste de l'assiette 2.

**Les deux motifs, tenus ensemble.**

1. Arithmétique : forfait social + CSA font 8,77 contre 8,8 au schéma, à
   l'arrondi près ; forfait social + stock-options font 7,33.
2. Assiette : la CSA est assise sur la masse salariale et appartient
   naturellement à la ligne mère « taxes sur la main d'œuvre », ce qui n'est
   pas le cas des stock-options.

Le rattachement par la fonction — des forfaits qui remplacent des cotisations
sur des rémunérations qui y échappent — est écarté au profit de ces deux-là.

**Enjeu : 1,67 Md€, faible.**

**Conséquence déclarée.** Le résidu réel entre le périmètre de recensement et
le périmètre de doctrine passe de 5,5 à 12,8 Md€. Il est déclaré ; on ne le
chasse pas.

**Pièce à reprendre.** `referentiels/table_passage_schema_prelevements_20260930.tsv`
porte encore l'ancien rattachement. Contradiction C-1 de
`livrables/reconciliation_sources_fiscales_20260930.md`.

---

# Arbitrage — 20260930 — Les 41 prélèvements à contrepartie invoquée

**Rappelé comme déjà tranché, sans être rouvert.** Par défaut **supprimer et
fondre** ; **sortie du périmètre en repli** ; **au cas par cas, sans paresse**.
C'est la troisième voie du relevé, avec un défaut orienté. Part telle quelle
au fil du sort.

## 20260930 — defauts-reconciliation

# Défauts appliqués aux contradictions du relevé de réconciliation — 20260930

Tranchés par Cowork, sur défaut existant au corpus. Révocables par l'auteure.
Pièce d'origine : `livrables/reconciliation_sources_fiscales_20260930.md`.

## D-1 — Le schéma prime sur la rédaction de l'expert

**Règle générale posée.** Quand le CGI réécrit par l'expert et le schéma
« Refonte fiscalité » tranchent différemment le sort d'un prélèvement, **le
corpus prime, et l'écart à la rédaction de l'expert se déclare en exposé
sommaire.** C'est le défaut déjà écrit au § 5 de
`reference/cgi_expert_regles_de_lecture.md` pour le taux réduit de TVA ; il
est étendu ici aux trois autres contradictions de même forme.

Conséquences, sans autre instruction :

- **C-3, taxe foncière.** Une taxe foncière unique en euros par mètre carré
  (M-035). Les deux taxes du texte — 1380 et 1393 — et l'assiette en valeur
  locative tombent. Écart déclaré.
- **C-4, taux de TVA.** Un taux unique à 20 % (M-029). L'article 278-0 bis
  tombe avec les autres taux réduits. Écart déclaré.
- **C-5, droits de mutation à titre gratuit.** Supprimés et remplacés par la
  franchise de 3 % (M-033). L'article 777 laissé sans taux et l'article
  750 ter maintenu ne valent pas maintien. Écart déclaré.

## D-2 — Un article-siège touché ne vaut maintien ni suppression par lui-même

**C-6, droit de licence sur la rémunération des débitants de tabacs.** Le rang
`maintenue` prime : l'exception nommée de M-030 porte sur les produits à
effets négatifs et à dépendance forte, et le tabac en est. L'allègement de
l'article 568 est un fait de rédaction, pas un sort. **Maintenu.**

**C-7, les huit que le texte touche parmi les 41.** L'abrogation d'un article
du CGI ne qualifie pas le prélèvement : les sept redevances sanitaires
abrogées et la contribution de sécurité immobilière allégée **restent dans le
lot des 41 à contrepartie invoquée** et suivent son arbitrage — par défaut
supprimer et fondre, sortie du périmètre en repli, au cas par cas. Le fait que
le texte les touche déjà est un appui de rédaction, pas une décision.

## D-3 — Les cotisations sociales restent hors mandat

**C-2.** Deux sources se contredisent sur 81 prélèvements de l'assiette 1 :
M-031 les atteint par le motif « main-d'œuvre », la décision de l'auteure
portée sous M-028 dit que « les cotisations restantes [sont] laissées de côté,
traitées plus tard par convergence et lissage progressifs ».

**Défaut appliqué : la décision sous M-028 prime, comme la plus explicite et
la plus récente. M-031 est lu comme ne portant, dans le périmètre du chantier,
que les impôts de production — 36 prélèvements de l'assiette 5 — et les
30 prélèvements de l'assiette 3, déjà dans le périmètre du schéma.**

**Conséquence : les 83 cotisations sociales restent au solde et ne reçoivent
aucun sort.** Le solde du fil d'attribution reste à 129.

*Ce défaut est celui qui pèse le plus lourd en nombre. Il est posé pour que la
chaîne déroule sans arrêt ; il se révoque en une ligne.*

## D-4 — La table de passage se corrige avant d'être relue

`referentiels/table_passage_schema_prelevements_20260930.tsv` porte encore
l'ancien rattachement de la ligne « dont forfaits de cotisation »
(contradiction C-1). **Le fil qui l'ouvre ensuite la corrige d'abord** :
la contribution solidarité autonomie entre à la ligne, les contributions sur
les attributions d'options et d'actions gratuites en sortent vers
« 0 — hors périmètre du schéma ». Les compteurs de
`livrables/couverture_table_de_passage_20260930.md` se rejouent dans le même
mouvement.

## 20260930 — perimetre-fiscal

# Arbitrages — périmètre fiscal, 20260930

## Prélèvements sociaux sur le capital

Les prélèvements sociaux sur les revenus du capital et assimilés ne sont pas touchés. Cela couvre les prélèvements de solidarité, 15,6 Md€, et les prélèvements sociaux sur les revenus du patrimoine et des placements.

Motif : la restitution salariale porte sur les revenus d'activité. M-025 supprime la CSG et la CRDS sur l'activité, non sur le capital. La question restait ouverte au relevé de réconciliation du 20260930 ; elle est close par cette décision.

Conséquence pour l'attribution du sort : ces prélèvements prennent le sort « non touché », et ne comptent ni au gage ni à la restitution.

## Flat tax

La rédaction de l'expert fusionne le prélèvement forfaitaire unique dans un impôt sur le revenu des personnes physiques traité à part.

C'est une opération technique de rédaction. Elle ne change ni le schéma macroéconomique, ni la situation des redevables ordinaires. Elle ne se raconte pas en exposé sommaire et n'appelle aucun arbitrage de doctrine.

## Redevances et rémunérations pour service rendu

Les 33 prélèvements à contrepartie invoquée restés sans sort — redevances, rémunérations pour service rendu, frais de contrôle — s'auditent **un par un** contre les principes de la doctrine.

Règle : par défaut, supprimer et fondre. Sortie du périmètre des prélèvements obligatoires en repli, lorsque la suppression ne vole pas. Le repli ne se prend jamais par défaut ni par commodité : chaque ligne s'éprouve.

Sous le milliard d'euros, le principe prime et le montant est secondaire.

Le fil d'attribution rend une solution justifiée pour chacune et ne remonte à l'auteure que les points saillants.

## Frontière de projet — rappel opposable

Le découpage des mesures, les énoncés, les paramètres, les arguments et leur vérification se font au projet doctrine. La qualification, le rattachement, le vecteur, la rédaction cible, l'exposé sommaire et la liasse se font au projet machine, valise branchée.

Une ligne de lancement du projet doctrine n'active donc jamais `disposition-cible`, `redaction-legistique` ni `expose-sommaire`. Elle peut activer `compatibilite-doctrine` et `vecteur-mesure`.

Cette règle a été enfreinte deux fois le 20260930, dans les deux cas par une ligne de lancement de phase 1 écrite au projet doctrine. Elle se vérifie à chaque lancement.

## Mesure de siège — chantier à inscrire

105 prélèvements du référentiel ne portent aucun siège renseigné, dont les prélèvements de solidarité, 15,6 Md€.

Un sort s'attribue sans adresse ; un amendement ne s'écrit pas sans elle. Le trou ne mord pas à l'attribution du sort ; il mord à la rédaction de la phase 3.

Un relevé de siège est donc dû avant la phase 3, sur les prélèvements sans siège qui reçoivent un sort autre que « non touché » ou « hors mandat ». Il n'est inscrit à aucun plan à ce jour.

## Conduite de la première écriture

La phase 1 sera la première écriture réelle de la chaîne : aucun dossier de mesure n'a jamais été versé, et l'étape de rattachement n'est pas outillée.

Elle se lance sur un petit nombre de mesures d'abord, non sur le mouvement entier.

## 20260930 — sort-prelevements

Six points de tambouille tranchés par le fil du sort des prélèvements, et
inscrits. Révocables par l'auteure.

**Le vocabulaire de sort est clos à neuf termes.** `conservé`, `fondu`,
`supprimé`, `maintenu à part`, `non touché`, `sortie du périmètre des PO`,
`en attente`, plus `hors mandat` et `hors champ`, qui ne sont pas des sorts mais
des états. Le mandat en nommait cinq ; `conservé` manquait pour les quatre impôts
eux-mêmes, `sortie du périmètre des PO` est le repli que l'arbitrage du périmètre
fiscal ouvre pour les prélèvements à contrepartie invoquée, `en attente` est ce
que le prompt réserve à ce que ni la règle ni l'agrégat n'atteignent.

**L'ordre d'application : le schéma au niveau de la ligne, la doctrine pour la
destination de l'assiette.** Colonne « Taxes à supprimer » vide vaut maintien,
colonne servie vaut suppression ; la règle de doctrine départage ensuite
`supprimé` de `fondu` selon que l'assiette revient ou non à un impôt conservé.
**Le sort ne rouvre jamais l'arithmétique du schéma** : les −137,05 Md€ restent
ce que le schéma écrit, qu'un prélèvement soit supprimé ou fondu.

**Le critère du repli, pour les 41 prélèvements à contrepartie invoquée : le fait
générateur est un acte demandé par le redevable à son seul bénéfice, et le tarif
rémunère cet acte.** À défaut — police administrative, bien public, ou assiette
proportionnelle à la valeur et non au coût du service — la suppression ne vole
pas et le prélèvement est supprimé. Appliqué ligne à ligne : 25 replis, 16
suppressions. Le repli porte 0,470 Md€ sur 2,338, soit 20 % du lot : il n'a pas
été pris par commodité.

**La ligne « dont énergie » se partage par la nature du produit, non par le
montant.** M-030 conserve les énergies fossiles ; l'électricité n'en est pas.
Sept accises maintenues à part, trois supprimées, 5,153 Md€ en base 2026 contre
8 Md€ au schéma en base 2024. **L'écart de 2,85 Md€ est déclaré non comblé** :
millésime, correction du bouclier tarifaire que le schéma porte lui-même en note,
et assiette mixte électricité-combustibles d'une des trois lignes, ne se séparent
sur aucune pièce du corpus.

**La ligne « Taxes sur chiffre d'affaires et bénéfices » se partage par
sous-assiette.** Les 7 prélèvements assis sur le bénéfice sont `fondu — impôt sur
les sociétés` ; les 8 assis sur le chiffre d'affaires ou les dépenses sont
`supprimé` au titre de M-031. La compensation passe par le taux de l'impôt sur
les sociétés, que le schéma porte en hausse d'équilibre de 25,69 Md€, non par un
report d'assiette.

**La table de passage n'a pas été réécrite au coffre, et c'est délibéré.** La
clé corrigée par le lot 0 est appliquée à toute l'attribution et les compteurs
sont rejoués sur elle, mais la copie de travail du fil ne porte que six des huit
colonnes du fichier : `siege_code_normalise` n'est pas reconstituable ligne à
ligne, et réécrire le fichier la perdrait. Ce serait une reconstruction, pas une
correction. Le patch de deux lignes — la contribution solidarité autonomie entre
à « dont forfaits de cotisation », les contributions sur les attributions
d'options et d'actions gratuites en sortent vers « 0 — hors périmètre du
schéma » — est rendu au livrable et dû au dépôt.

## 20260930 — sort-prelevements-decisions

Trois décisions de l'auteure, prises sur questions du fil du sort des
prélèvements et appliquées le jour même.

**Les 14 prélèvements « Locaux d'activité » de la ligne « Autres taxes sur les
entreprises » sont supprimés et leur rendement repris par la taxe foncière
unique.** CFE, taxes additionnelles pour frais de chambres de commerce et de
métiers, taxe sur les bureaux d'Île-de-France, TASCOM, surfaces de stationnement,
friches commerciales — 1,915 Md€ en base 2026. Le schéma et M-035 sont tenus
ensemble et non l'un contre l'autre : le sort porté est `fondu — taxe foncière`,
qui dit la disparition du prélèvement et le report de son assiette sur un impôt
conservé. **L'arithmétique du schéma n'est pas rouverte** : les −13,5 Md€ de la
ligne restent ce que le schéma écrit.

**Les prélèvements obligatoires 2024 valent 1 251,8 Md€, chiffre Insee.**
`Synthèse Calculs Résolution_0910.xlsx`, onglet `Refonte fiscalité`, `F3` —
2 919,9 Md€ de PIB à 42,871 %, source Insee citée en `B8`. Les 1 250,76 Md€ qui
circulaient par ailleurs sont écartés. L'écart de 1,04 Md€ est clos. La ligne 1
du bouclage devient : 1 251,8 − 626,9 = 624,9.

**Les quatre sous-lignes sans valeur en colonne « Taxes à supprimer » sont
maintenues à dessein.** Assurances 19,2, forfaits de cotisation 8,8, outre-mer
1,6, taxe de séjour 1,1 — 21 prélèvements, 25,891 Md€ en base 2026. La lecture
« colonne vide vaut maintien », déclarée au relevé de couverture du 20260930, est
confirmée par l'auteure. La contradiction apparente avec M-030 est close et ne se
rouvre pas.

---

**Ce que la mesure a rendu sur les stock-options, et qui ne donne pas le sort.**
Question posée par l'auteure, mesurée, non tranchée.

- Le CGI réécrit par l'expert **supprime `80 bis` et `80 quaterdecies`**, les deux
  articles qui portent l'imposition de l'avantage — options de souscription et
  d'achat, attributions gratuites — tous deux à zéro caractère à
  `referentiels/cgi_expert_articles.tsv`, et retire le taux dérogatoire de
  l'avantage salarial à `200 A` ainsi que le renvoi à `80 bis` dans le prix
  d'acquisition de `150-0 D`. L'avantage retombe au droit commun du revenu, au
  taux unique de M-036.
- **L'expert ne dit rien des contributions elles-mêmes** : siège aux articles
  `L. 137-13` et `L. 137-14` du code de la sécurité sociale, hors de ses cinq
  pièces. Cas général du § 8 du relevé de couverture du 20260929.
- **L'onglet `Annexe Manuscrit` ne dit rien non plus** : c'est le tableau des
  économies, 236,05 Md€, et aucune de ses 26 lignes ne porte l'épargne salariale,
  les stock-options ni les attributions gratuites.
- **L'arbitrage du 20260930 sur « dont forfaits de cotisation » a déjà tranché le
  rattachement**, contre le rattachement par la fonction : les stock-options
  restent hors du périmètre du schéma, sur un motif arithmétique — 8,77 contre
  7,33 — et un motif d'assiette. Les laisser avec le forfait social rouvrirait cet
  arbitrage. **Le fil ne le rouvre pas** ; le prélèvement reste `en attente`.

## 20261001 — annexes-non-parues-proxy

*Deux règles posées par l'auteure le 20261001, inscrites là où elles se lisent.*

## Le texte sans ses annexes — la règle du proxy déclaré

**Les annexes détaillées du PLF 2027 ne sont pas parues.** Deux blocs en
dépendent entièrement : le mouvement des impositions affectées d'un exercice à
l'autre, qui vit à l'annexe 2 du tome I, et les dépenses fiscales, qui vivent à
l'annexe 3 du tome II au millésime 2026 et à l'annexe 1 du tome II au millésime 2027.

**Règle.** On ne suspend pas ces blocs : on s'appuie sur les annexes **2026**
comme approchant, et on branche sur le corps du texte 2027.

**Ce que la règle impose, et elle ne se négocie pas.**

- Toute valeur tirée d'une annexe 2026 et employée sur le millésime 2027 porte
  la mention **« approchant 2026, à rejouer »**, dans le livrable comme au
  référentiel.
- Elle ne se présente **jamais** comme une donnée du texte 2027, ni dans un
  exposé, ni dans un chiffrage, ni dans un amendement déposable.
- Elle entre en confiance **1** — ancrage ou opération rejouée, sans source du
  millésime — et jamais au-dessus.
- Un chiffre du corps du texte 2027 prime toujours sur l'approchant : le proxy
  comble un trou, il ne corrige rien.
- À la parution des annexes, **seules ces valeurs se rejouent** ; le reste du
  millésime ne bouge pas. C'est la raison pour laquelle elles portent une
  mention plutôt que d'être fondues dans la masse.

*La raison d'être de la mention est mécanique : sans elle, on ne saura pas quoi
rejouer, et on rejouera tout — ou rien.*

## Le test de la machine se joue mesure par mesure

**Une mesure par tour, jamais un lot.** Les mesures de la phase 1 sont grosses,
et un lot rendu d'un bloc ne se relit pas. La machine rend la mesure, s'arrête,
et attend.

La forme se valide **une seule fois**, sur la première mesure rendue en entier —
texte visé, texte proposé, motivation, gage. Une fois la forme arrêtée, elle
s'applique aux suivantes sans nouvelle validation, et la correction éventuelle
se propage d'office. C'est la règle du bloc pilote, déjà posée pour les cartes.

## La machine vit au dépôt, et elle doit être exportable

**Elle fonctionne comme la précédente : son matériel est en ligne au dépôt**, pas
transporté de fil en fil. Un fil Cowork ne pousse pas — le paquet se téléverse au
navigateur, ou s'applique par une session de code.

**Elle doit être exportable dès la première mesure validée** : à ce moment, le
paquet est gelé et part tel quel, sans dépendance au corpus et sans rien à
redemander.

## 20261001 — borne-portes-perimee

*Mesure faite sur question de l'auteure — « tu as corrigé les docs de méthode qui
avaient des manques ? ». Elle a trouvé une faute plus grave que celles déjà
corrigées.*

**A — Une borne fausse depuis un mois, répétée toute la journée.**
`methode/prompt_fil_lecture_textes_2027.md` écrivait : « La grille des portes du
domaine des lois de financement n'est pas relevée. Tant qu'elle manque, tout verdict
côté loi de financement plafonne à `plaidable`. »

**La grille est relevée depuis le 20260902**, arbitrage **A-336** : 31 portes,
0 échec, en verbatim au dépôt de droit, millésime LEGI 20260901, chaque porte avec
son identifiant `LEGIARTI`. Elle est portée par `appareil/portes_domaine_lfss.py`
(28 979 octets aux empreintes) et documentée à `reference/domaine_lfss_LO111-3.md`.
Répartition : 15 facultatives, 9 obligatoires, 4 monopoles, 1 définition,
1 structure, 1 reprise.

**La borne tient, son motif était faux.** Le verdict plafonne à `plaidable` non
parce que la grille manque, mais par l'arbitrage n° 3 de
`methode/procedure_contre_plf.md` : **le rattachement se plaide par l'implicite
budgétaire et le contrefactuel, non par une porte du domaine**, et la grille passe
au second rang — elle dit ce qui est acquis sans plaidoirie, pas ce qu'on tente.

**B — Ce que la faute a coûté.** La mention périmée a été recopiée dans le fragment
de journal du fil de lecture du PLFSS, dans deux lignes de lancement rendues à
l'auteure, et dans une ligne de mandat qui demandait de **relever une grille qui
existe déjà**. *Trois fils du 20261001 ont travaillé sous une borne dont aucun n'a
vérifié le motif.*

**C — La règle qui en sort, portée au prompt et au `CLAUDE.md`.** **Une borne
écrite à un document de méthode ne se recopie pas : elle se vérifie à
`methode/arbitrages.md` et au registre avant d'être redite.** Un document de
méthode est une pièce datée ; le registre, non.

**D — Ce qui reste vrai, et qui est opérationnel.** La grille porte **deux manques
déclarés** par A-336 et non comblés : `LO 111-4` et `LO 111-4-1`, les annexes
obligatoires — **siège de toute obligation documentaire nouvelle au PLFSS** —, et
**le croisement avec la grille LOLF n'est pas fait**, alors que trois portes Sécu
renvoient au III de l'article 2 de la LOLF : une mesure d'affectation entre l'État
et la sécurité sociale se qualifie sur **deux** grilles à la fois.

**E — Une échéance.** Le relevé du 20260902 se périme de lui-même au bout de
45 jours : **le 17 octobre 2026**. Après cette date, tout fil qui s'en sert le
rafraîchit par `droit.py` avant emploi.

**F — Corrections faites, et le balayage qui les clôt.** Le porteur initial a été
corrigé, puis le projet a été balayé pour trouver tous les autres. **Six documents
réécrits :**

1. `methode/prompt_fil_lecture_textes_2027.md` — borne réécrite avec son vrai
   motif, consigne « le fil ne relève pas la grille, elle existe », règle C en tête.
2. `methode/procedure_contre_plf.md` — fil 1 marqué *fait le 20260902* avec les
   chiffres d'A-336 ; chemin mort `sources/domaine_lfss_LO111-3.md` corrigé en
   `reference/` ; bloc de trois réserves (LO 111-4, croisement LOLF, péremption) ;
   balayage des pièges inscrit ; quatre pièces de lecture substituées à la fiche
   unique ; règle neuve « une borne se vérifie au registre avant d'être redite ».
3. `methode/plan_bataille.md` — § 5 rang 4 et § 8 point 2 corrigés, point 3 ajouté
   pour la péremption du 17 octobre.
4. `methode/a_trancher.md` — cinquième mécanisme de faute inscrit (« recopier une
   borne au lieu de la vérifier ») ; le chantier de fond clos ; la perte de
   `plier_paquet.py` et `controle_projection.py` marquée périmée.
5. `methode/carte_des_chantiers.md` — le « Reste » du chantier 3 réécrit : borne
   close, blocs L1–L4 déclarés non joués sur 2027, état réel du millésime porté,
   péremption inscrite au tableau des dates, deux arbitrages ajoutés à ce qui
   revient à l'auteure.
6. `CLAUDE.md` — chemin mort corrigé, grille déclarée relevée avec ses trois
   réserves, vrai motif du plafond `plaidable` écrit, règle C portée en sixième
   garde-fou ; plus trois règles mesurées ce jour : un PDF ne se verse pas au
   coffre, le séparateur de milliers se vérifie sur le texte extrait et jamais à
   l'œil, et une grammaire de relevé se lit au fil jumeau avant d'être réécrite.

`reference/passation_droit_renvois.md` portait le même défaut à sa liste
« non corrigés » : il y est **clos**.

**`methode/journal.md` n'est pas touché** : c'est un récit daté, il ne se réécrit
pas. Il porte donc encore la mention périmée, à sa date, et c'est voulu.

**Balayage de clôture joué** : aucun document prescriptif du projet n'énonce plus
que la grille n'est pas relevée, et aucun ne pointe plus vers
`sources/domaine_lfss_LO111-3.md`.

## 20261001 — chapeau-liste-final

*Quatrième et dernière reprise de la liste du PLFSS 2027, sur consigne de l'auteure.
Quatre corrections, portées au gabarit et au script. **L'ordre du chapeau arrêté ici
remplace celui des trois reprises précédentes.***

**A — Les pièges ne font pas une section à part.** La section
`## Ce que les titres ne disent pas` est **supprimée**. *Motif de l'auteure : « ça
fait partie de l'analyse globale, c'est pas un bonus à part ».* Les neuf pièges
étaient déjà portés par les lignes d'article qu'ils concernent — la section les
dédoublait et laissait croire que le reste de la liste n'analysait rien. **Le
balayage qui les trouve reste dû** (§ 1.3 du gabarit) ; ce qui change est l'endroit
où il se restitue : **à la ligne de l'article, jamais ailleurs.**

**B — L'ordre du chapeau, arrêté.**

1. `## En bref` — **deux paragraphes courts**, pas davantage. Le premier porte les
   agrégats et ce qu'ils cachent ; le second dit ce que le texte fait et ne fait pas.
2. Le tableau `qui` · `ce qui change pour lui` · `où`.
3. `## Les grandeurs` — ce que le premier paragraphe n'a pas pris : dette,
   trésorerie, agrégat de périmètre large, écart à la programmation.
4. `## Trois chiffres à ne pas confondre avec ceux qui circuleront`.
5. Les partitions et les articles.
6. **`## Comment lire cette liste`, à la fin du document** — la légende des poids et
   la forme d'une ligne. *Motif : c'est un appareil de lecture, il ne se lit qu'une
   fois et il ne doit pas retarder l'entrée dans le texte.*

**C — Le filet tricolore est en tête de chaque page**, et non plus de la seule
première. Il passe de la boîte de contenu à la **boîte de marge `@top-center`** :
`content: ""`, 166 mm de large, 2 px de haut, le dégradé en image de fond, marge
haute de page portée de 20 à 24 mm. *Le `div.filet` du flux est neutralisé —
`display: none` — plutôt que supprimé, pour que les listes déjà écrites rendent
sans retouche.*

**D — Ce qui ne bouge pas.** Aucun chiffre, aucune source, aucune ligne d'article.
Contrôle de rendu rejoué : **49 sur 49, zéro ligne nue.** Sept pages.

## 20261001 — courroies

**Un fragment déposé depuis Cowork n'est pas au clone que la session de code lit.**
Mesuré, et c'était la question à fermer avant toute autre. Le dépôt
`resolution-ib-dev/Resolution-2027`, `main` à `4e6e1a4`, porte
`chantier/Makefile`, `chantier/.gitignore`, `chantier/appareil/` — 92 modules —
`chantier/referentiels/` — 5 JSON —, plus `data/`, `codes.json`, `droit.py`,
`essai.py`, `extraire_legi.py`, `README.md`. **Il n'y a ni `methode/`, ni
`livrables/`, ni `reference/`, ni `methode/fragments/`.** Un paquet de dépôt qui
renvoie à un chemin du coffre ne renvoie donc à rien : il porte verbatim, ou il
ne porte pas.

**Tranché en propre — la déclaration d'un document à la table curée se fait par
son adresse.** Les 46 documents du rattrapage sont déclarés sans être ouverts :
rang et famille tirés du dossier où le document vit, consommateur générique
— `appareil/fragments.py` pour un fragment, `ouverture de session` pour une
pièce de `methode/` ou de `reference/`, `lecture de l'auteur` pour un livrable ou
une grille. C'est l'arbitrage du 20260917 sur le classement par adresse, appliqué
à la déclaration elle-même : un fait vérifiable sur où le document vit, non un
jugement de contenu, et que toute ligne de carte contredit. Le premier garde-fou
— ne pas classer un document non ouvert — est tenu : rien n'est qualifié.

**Tranché en propre — les deux grilles du sort des prélèvements entrent à
`COFFRE_DOCUMENT`.** `referentiels/sort_prelevements_20260930.tsv` et
`referentiels/table_passage_schema_prelevements_20260930.tsv` sont de rang
`referentiel` et vivent au coffre à leur propre chemin. Sans cette entrée, la
règle de voie les enverrait en `depot`, où `restaurer.py` les chercherait en
vain. Même régime que les six grilles du rattrapage du 20260930.

**Un paquet de dépôt se contrôle en le rejouant.** Les blocs verbatim du paquet
ont été réextraits de leur propre texte et appliqués à une copie neuve du clone :
les deux générateurs rendent les nombres annoncés. Un paquet dont on n'a pas
rejoué le texte est un paquet non mesuré.

**Deux énoncés du registre sont périmés, et la mesure les corrige.**
`appareil/plier_paquet.py` et `appareil/controle_projection.py`, déclarés perdus
et absents du clone, **y sont**. Le générateur de l'index, dit décroché à 253
artefacts contre 310 au coffre, rend **315** — exactement ce que l'index du
coffre porte. Les deux constats du 20260930 sont des traces datées rattrapées par
le commit `4e6e1a4` du même jour, et ils ne valent plus état.

## 20261001 — entame-liste

*Seconde reprise de la liste du PLFSS 2027, sur consigne de l'auteure : le chapeau
passait trop de temps sur des agrégats techniques, et les lignes d'article étaient
trop techniques dès leur entame. Deux règles portées au gabarit — étage 0, elles
priment sur ce que le gabarit disait.*

**A — L'ordre du chapeau est renversé : les gens d'abord, les agrégats après.**
L'ordre antérieur ouvrait sur le solde, le besoin d'emprunt et les crédits. Le
nouveau ouvre sur **`## Ce que ce texte change, et pour qui`** : trois à cinq lignes
sans un seul agrégat, puis **un tableau `qui` · `ce qui change pour lui` · `où`**,
treize lignes rangées par poids et non par ordre du texte. Les grandeurs suivent,
sous **`## Les grandeurs, pour mémoire`** — le titre dit leur statut.

*Gain mesuré sur la pièce : un lecteur qui n'ouvre que la première page sait
désormais qui paie, sans avoir traversé un mur de nombres.*

**B — L'entame d'une ligne d'article dit ce que l'article fait à quelqu'un.**
Registre pris à `expose-sommaire` — § 5.1, « le constat s'ouvre sur ce que le
dispositif fait à quelqu'un, le défaut de genre vient ensuite » ; § 5.3 bis, la
phrase de sens « qui nomme quelqu'un » ; § 5.0 bis, le verbe direct sans périphrase.
Appliqué aux quarante-neuf lignes :

| avant | après |
|---|---|
| Intègre les compléments de salaire dans l'assiette de calcul des allègements généraux | **Fait entrer les primes dans le calcul des allègements de cotisations : les employeurs verseront 3,7 Md€ de plus** |
| Remplace la clause de sauvegarde des dispositifs médicaux, qui ne couvrait que 21 % de la dépense remboursée | **Taxe plus largement les fabricants de matériel médical : la contribution portait sur 21 % de la dépense remboursée, elle portera sur tout** |
| Crée un statut des groupements d'officines et une contribution sur les rémunérations qu'ils perçoivent des laboratoires | **Encadre les centrales d'achat des pharmacies et taxe ce qu'elles perçoivent des laboratoires** |
| Prolonge d'un an l'expérimentation de fusion des sections soins et dépendance des EHPAD | **Prolonge d'un an l'expérience qui fusionne les deux budgets des EHPAD, soins et dépendance** |
| Déroge pour 2027 à la revalorisation automatique des pensions | **Suspend pour 2027 la règle qui indexe les pensions sur l'inflation** |

**Le terme technique n'est pas banni : il est déplacé.** Il vient après le fait,
quand il apporte quelque chose. *Le test retenu : lue seule, la ligne apprend
quelque chose à quelqu'un qui n'a pas le texte sous les yeux.*

**C — Ce qui ne bouge pas.** Aucun chiffre n'a changé, aucune source, aucun des sept
écarts relevés. La reprise porte sur l'ordre et sur la langue, jamais sur le fond.
Le contrôle de rendu est rejoué : **49 articles sur 49, zéro ligne nue.**

**D — Un défaut de rendu trouvé au passage.** La colonne `où` du tableau d'entrée
coupait « art. 35 » sur deux lignes. Corrigé par une espace insécable dans la
cellule, non par une règle de largeur : une largeur fixée sur la troisième colonne
aurait déréglé les tableaux à deux colonnes, qui partagent la même feuille de style.

**E — Coût : deux pages.** De 5 à 7. Inscrit au gabarit pour que personne ne le
reprenne comme une dérive.

## 20261001 — epargne-salariale-et-affectataires

Trois décisions de l'auteure, prises le 20261001 sur le fil du sort des
prélèvements.

## Les affectataires ne se suivent pas

**Un flux entre administrations publiques est neutre au solde.** Traiter la perte
de recette d'une caisse comme un coût du programme ferait apparaître un coût là
où il n'en existe pas : c'est un piège, et il se nomme.

**Règle.** Aucun livrable de la chaîne ne suit l'affectataire d'un prélèvement
supprimé, fondu ou restitué. Les affectataires se reprennent **facialement, en
aval**, une fois les sorts arrêtés. Aucune colonne d'affectataire n'entre au
relevé de sort ni au classeur de réforme.

## L'épargne salariale — défaut orienté, à confirmer

Les contributions patronales et salariales sur les attributions d'options et
d'actions gratuites, 1 669,1 M€. **Les deux jambes se séparent, et elles ne vont
pas au même flux.**

**Jambe du code général des impôts — supprimée avec les niches.** Le CGI réécrit
par l'expert supprime `80 bis` et `80 quaterdecies` ; l'avantage retourne à
l'assiette de l'impôt sur le revenu, au taux unique de M-036. Son flux est celui
des niches d'impôt sur le revenu — ligne « IR net » du schéma, 27 Md€ de niches
restituées. *La ligne exacte de l'annexe 3 qui la porte n'est pas mesurée.*

**Jambe du code de la sécurité sociale — restituée en capitalisation, et
ultérieurement seulement.** Siège aux articles `L. 137-13` et `L. 137-14`. Elle
rejoint le **circuit A à la colonne « au-delà », jamais l'année 1** — parallèle
exact avec l'assurance chômage transformée en épargne, que
`livrables/mecanique_gages_restitutions_20260929.md` porte déjà à 30 Md€ en
« au-delà » et à zéro en année 1.

**Le motif qui décide, et il est de mécanique.** Portée en `supprimé`, la jambe
sociale relèverait du circuit B, dont la contrepartie — 67,75 Md€ de hausses
d'équilibre, 25,69 par 27 points d'impôt sur les sociétés et 42,06 par la taxe
foncière — est déjà écrite, close à l'euro, et **ne se rouvre pas mesure par
mesure**. Portée en restitution, elle relève du circuit A, dont la restitution au
salarié est l'objet même, et **le circuit B n'est pas touché**.

**Sort porté au relevé : `restitué en capitalisation`.** Le vocabulaire de sort
passe de neuf à dix termes ; plus aucun prélèvement des 420 n'est `en attente`.
Le défaut est révocable en une ligne.

## L'ordre de la restitution en capitalisation

**Les forfaits sont de second ordre, et la séquence est arrêtée.** La restitution
en capitalisation se fait **d'abord par les cotisations salariales**. Les forfaits
— forfait social 6 690,2 M€, contributions sur les attributions d'options et
d'actions gratuites 1 669,1 M€ — sont embarqués ensuite ou pas, et cela se décide
à ce moment-là.

**Conséquence tenue :** le forfait social reste `maintenu à part`, les
contributions sur les attributions restent au défaut `restitué en capitalisation`
en colonne « au-delà », et **ni l'un ni l'autre ne se rejoue avant le chantier de
capitalisation**.

*Fait relevé, et rien de plus* : les cotisations salariales par lesquelles la
restitution commence sont les 83 prélèvements de l'assiette 1, que D-3 tient hors
mandat et sans sort.

## 20261001 — lecture-plf2027

*Tambouille tranchée par le fil de lecture du PLF 2027, en l'absence de
`appareil/index_mesures.py` au clone. Chaque règle vient d'une divergence mesurée,
non d'un principe : la grille a été reprise à chaque fois, jamais le résultat.*

**1. Le repère de page est le folio imprimé, mesuré, jamais le renvoi du
sommaire.** Le folio a été extrait des 391 pages qui en portent un et confronté à
l'index de page du PDF : écart constant de 0. Le sommaire, lui, diverge du folio à
partir de l'article 8 et jusqu'à +21. *Une divergence ne se corrige pas en
déplaçant le repère : elle dit laquelle des deux sources est la pièce. C'est le
folio.*

**2. La profondeur de découpage d'une mesure est bornée à deux niveaux.** Le
gabarit 2026 ne porte aucune référence plus profonde que `<romain>-<second
niveau>`. La règle est donc : le bloc de premier niveau fait une mesure s'il ne
modifie qu'un siège ; sinon il se découpe à son second niveau et pas au-delà, le
chapeau du bloc restant attaché à son premier enfant. *Reprise du gabarit, non
réinvention.*

**3. Garde d'ordre sur les marqueurs de subdivision.** Un marqueur n'est retenu
que si sa valeur excède celle du marqueur retenu précédemment au même niveau.
*Mesure qui l'a imposée : sans elle, l'article 42 se découpait sur un « 9° » lu à
l'intérieur du tableau d'affectation à des tiers, et rendait deux blocs de dix
pages là où il y en a un.*

**4. Garde de rang 1 sur le sous-découpage.** Un bloc ne se découpe que si son
premier sous-marqueur est de rang 1 — `I`, `A`, `1°` ou `a`. *Même mesure que la
précédente : un tableau produit des marqueurs plausibles mais jamais une série
qui commence à son premier rang.*

**5. Les lettres `I`, `V` et `X` ne sont pas des marqueurs de second niveau.**
Elles sont ambiguës avec les chiffres romains du premier niveau, et la légistique
française saute `I` dans les séries en lettres. *Mesure qui l'a imposée : sans
elle, l'article 2 rendait une seule mesure de quatre pages au lieu de douze — le
marqueur `I.` du premier niveau était lu comme une lettre et bloquait, par la
garde d'ordre, les subdivisions `A` à `H` qui le suivaient.*

**6. Les passages entre guillemets sont blanchis avant toute détection de siège,
et le blanchiment traverse les lignes.** Le texte cité est le droit à venir, pas
le siège modifié. Un blanchiment ligne à ligne ne suffit pas : une citation ouverte
en fin de ligne continue sur les suivantes. *Mesure qui l'a imposée : 41 sièges
faux relevés sur l'ensemble du texte — 516 mesures avant, 475 après —, dont des
articles du code général de la fonction publique attribués au code général des
impôts.* **Les offsets sont préservés** — les caractères cités sont remplacés par
des espaces, non supprimés —, faute de quoi le siège ne se rattache plus à sa
ligne ni à sa page.

**7. Le contexte de pièce se porte le long de l'article et ne se met à jour que
sur une formule de modification.** Un siège sans pièce explicite hérite de la
dernière pièce déclarée « est ainsi modifié », « est ainsi rédigé », « est
complété », « est rétabli », « est abrogé ». Une pièce nommée en simple
qualificatif d'un renvoi ne change pas le contexte. *Mesure qui l'a imposée : la
règle inverse faisait basculer tout l'article 2 sur le code de la sécurité sociale
dès la première mention de ce code dans un renvoi.*

**8. La fiche de mesure principale se rend à la maille de l'article, non de la
mesure.** Le critère « article parmi les plus chargés en adresses ouvertes » est,
par construction, un critère d'article : appliqué à la mesure, il retenait
**206 mesures** et rendait les fiches illisibles. À la maille de l'article, il en
retient **54 sur 90**, chacune portant les mesures principales de son article.
*Le prompt dit « fiche courte, lisible par un tiers » : 206 fiches ne le sont pas.*

**9. La sélection des mesures principales est elle-même un relevé, et elle se
verse avec sa liste de non-retenus.** Les 36 articles écartés sont nommés au
livrable, avec quatre cas signalés d'office dont la non-retenue tient à la lettre
du critère et non à leur poids. *Un critère mécanique qui écarte l'article 74 ne
se corrige pas en ajoutant l'article 74 à la main : c'est le critère qui se
reprend, et l'auteure seule le fait.*

**10. Un montant écrit dans le texte cité du dispositif est un chiffre du texte,
pas un chiffre de l'exposé.** La règle de chiffre interdit l'exposé des motifs,
pas la rédaction nouvelle que le dispositif édicte. Les paramètres — taux,
plafonds, seuils — sont donc rendus, sous le nom de « chiffre porté par le
dispositif », distinct du « chiffre pris à l'état ». *Sans cette distinction, les
fiches ne portaient plus aucun paramètre et devenaient vides.*

**11. Les relevés mécaniques intégraux ne sont pas versés.** Mots de portée,
absences attendues, formules d'entrée en vigueur : le balayage porte sur les
90 articles, la restitution sur les seuls articles où elle discrimine. Le prompt
l'ordonne — « ne pas truffer le livrable ». Le relevé intégral reste à l'atelier et
ne constitue pas une pièce.

## 20261001 — lecture-plfss-2027

*Tambouille tranchée par le fil, et inscrite. Rien ici n'est de fond ; ce qui l'est
est allé à `methode/a_trancher.md`.*

**A — Grammaire de relevé locale, faute de `appareil/index_mesures.py` au clone.**
Le module est de voie `depot` et absent ; le paquet de dépôt des courroies du
20261001 le nomme déjà comme trou de déclaration. Le fil n'a pas renoncé à son
livrable : il a écrit sa propre grammaire, déclarée ici avant exécution.

1. Texte sorti par `pdftotext -layout`, 121 pages, découpé en articles sur la ligne
   de titre d'article isolée, puis en dispositif et exposé des motifs sur la ligne
   « Exposé des motifs ».
2. Subdivisions reconnues, du moins profond au plus profond : `I. –`, `A. –`, `1°`,
   `a)`. Descente récursive : un bloc qui porte **plus d'un siège** est redécoupé au
   niveau suivant ; un bloc qui en porte zéro ou un est une mesure. C'est la
   définition du mandat — la subdivision la moins profonde sous laquelle un seul
   siège de droit est modifié.
3. Siège = couple (code ou loi, article). Le code est pris au plus proche à droite
   dans les 120 caractères, sinon au plus proche à gauche, sinon **hérité du chapeau
   du bloc parent** — c'est ce qui permet à « 2° L'article L. 16 est complété » de
   porter le code de la sécurité sociale annoncé au I.
4. Un numéro d'article immédiatement suivi de « de la loi », « de l'ordonnance »,
   « du règlement » ou « du traité » n'est pas compté comme siège de code : la loi
   ou l'ordonnance est relevée séparément.
5. **Les chapeaux portent leur propre mesure**, comme dans le gabarit 2026 — où
   l'article 32 du PLF porte une mesure `32` sans subdivision, suivie de `32.2 (I)`.
   Le relevé passe ainsi de 256 à 314 mesures ; le compte retenu est 314.
6. Titre d'article : première ligne non-marqueur, plus les lignes suivantes dont
   l'indentation dépasse 15 colonnes — c'est la signature d'un titre centré sur deux
   lignes. L'article liminaire n'en porte pas et sort à `—`.

**Ce que cette grammaire ne fait pas**, et qui se déclare plutôt que de se deviner :
elle relève les **adresses citées** dans la subdivision, pas seulement celles que la
subdivision modifie. Un article visé comme simple référence — « les employeurs
mentionnés au II de l'article L. 241-13 » — est compté comme siège. Les 95 mesures à
siège vide ne sont donc pas des mesures sans objet, et les 219 autres ne sont pas
toutes des portes ouvertes : **le tri des portes est l'affaire du bloc L2**, pas de
l'index.

**B — Nommage.** `livrables/index_mesures_plfss_2027.md` et
`livrables/fiches_mesures_plfss_2027.md`, sur le modèle de
`livrables/index_mesures_plf.md` augmenté du véhicule et du millésime, le gabarit
2026 n'ayant pas eu à les distinguer.

**C — Pas de TSV compagnon.** Le millésime 2026 porte
`referentiels/index_mesures_plf.tsv` à côté de son index. Le mandat de ce fil nomme
l'index au gabarit, pas sa grille. Un fil ne produit que les pièces que son mandat
nomme : le TSV ne s'écrit pas ici. Il s'écrira si un fil aval en a besoin.

**D — Périmètre des fiches.** Le critère de mesure principale est celui du prompt,
appliqué tel quel. Il donne 33 fiches couvrant 36 articles. Les trois conditions se
répartissent ainsi : montant propre — liminaire, 1er, 2, 3, 11, 15 à 19, 40 à 48 ;
nos objets — 5 à 14, 33 ; articles les plus chargés en adresses ouvertes — 20, 27,
28, 32, 34. L'article 35 entre par son montant d'exposé, l'article 37 par son objet.
Les articles 45 à 48, qui ne portent qu'une phrase chacun, sont regroupés en une
fiche : quatre fiches d'une ligne auraient alourdi sans rien rendre.

**E — Les relevés mécaniques ne truffent pas le livrable.** Mots de portée, absences
attendues, montées en charge et entrées en vigueur différées ont été relevés sur les
49 articles. Ils ne sont restitués que dans les fiches, et seulement là où ils
changent la lecture : neuf « peut » à l'article 28, le XIII de l'article 41, les
entrées différées des articles 20, 32, 33, 34, 36 et 37, la rétroactivité au 1er
janvier 2026 du c du 2° du I de l'article 14.

**F — Les montants d'exposé sont nommés comme tels.** Aucun n'est inscrit comme
chiffre de la mesure. Les 3,7 Md€ de l'article 7, les 0,3 Md€ des articles 6 et 8,
les 1,1 Md€ de l'article 12, les 5,6 Md€ de l'article 14 et les 4,0 Md€ de l'article
35 ne figurent au texte d'aucun de ces articles : trois d'entre eux ne figurent que
dans l'exposé **d'un autre article**, le 16. Les fiches le disent à chaque fois.

**G — Empreintes.** L'empreinte du PDF, le compte de pages et le compte d'articles
sont inscrits en tête de l'index et au fragment de journal. Rien n'est porté à
`methode/empreintes.json` : les livrables en `.md` de `livrables/` y figurent en
`sans_empreinte` par convention du fichier, et la pièce jointe n'est pas un document
du coffre.

## 20261001 — lisibilite-liste

*Reprise de lisibilité demandée par l'auteure sur la liste du PLFSS 2027. Jugée sur
le rendu regardé, pas sur le markdown : le PDF a été converti en image et lu.
Quatre défauts constatés, quatre règles portées au gabarit et au script — nulle part
ailleurs.*

**1. La clé de lecture était l'endroit le plus illisible de la page.** La légende
des poids courait en paragraphe justifié, pastilles de 3,2 px collées les unes aux
autres au milieu du texte. **Elle devient un tableau de quatre lignes**, au même
traitement que le tableau « annoncé / écrit ».

**2. Le fait et le commentaire avaient le même poids.** Tout sortait en 10 pt noir,
y compris les remarques en italique, qui font souvent la moitié d'une ligne
d'article. **L'italique passe en 9,2 pt gris `#3a3a3a`.** C'est le gain le plus
fort : le lecteur pressé lit les faits en noir et saute le reste, l'autre lit tout.
*Les titres de section et le sous-titre sont exemptés, sans quoi ils rétrécissaient
avec.*

**3. Les pastilles n'étaient pas décodables, et `●` seul était invisible.**
Disques portés de 3,2 à 4,2 px, espacés de 1,8 px, gris foncés de `#b4b4b4` à
`#8c8c8c` pour le poids simple, cercle vide bordé `#555`. Colonne élargie de 4,6 à
6 mm.

**4. Le texte entre accents graves sortait en chasse fixe.** `au texte` et
`annexe A` tombaient en police à chasse fixe au milieu d'un Times, par simple défaut
de la feuille de style. `code, tt, kbd, samp { font-family: inherit; font-style:
italic }`.

**Plus deux réglages de confort** : articles séparés de 2,8 mm au lieu de 1,4, et
`hyphenate-limit-chars: 6 3 3` pour interdire les coupes à deux lettres. Et deux
intertitres dans le chapeau — `## Les grandeurs`, `## Comment lire cette liste` —
sans quoi six paragraphes de même gris se lisent comme un mur.

**Coût : une page.** De 5 à 6 pages. L'air est le prix de la lisibilité, et il est
payé une fois pour tous les millésimes.

**Un faux défaut, inscrit pour ne pas être « corrigé » plus tard.** Au rendu en
image, `Md€` paraît collé au mot suivant. L'espace est bien présente : vérifiée en
extrayant le texte du PDF. Le contrôle d'une espace se fait sur le texte extrait,
jamais à l'œil sur une capture.

**Rien n'a été porté dans un troisième endroit.** Le gabarit `reference/gabarit_liste_articles.md`
et `livrables/rendre_liste_pdf.py` ont bougé ensemble, comme le gabarit l'exige. Le
script étant partagé, **les quatre règles valent aussi pour la liste du PLF 2027 à
son prochain rendu** — sans qu'il faille y toucher.

## 20261001 — outillage-textes-2027

*Tambouille tranchée par le fil d'outillage des textes 2027. Trois décisions
d'appareil, chacune imposée par une divergence mesurée.*

## Une pièce nommée ne se devine pas : elle se reconnaît sur table close

La reconnaissance du nom de pièce par expression régulière a été reprise trois
fois et a échoué trois fois : elle tronquait les noms longs — « code des
impositions sur les biens » pour « … sur les biens et services », « code des
pensions civiles » pour « … civiles et militaires de retraite » — et elle en
fabriquait — « code propriétés non bâties », « code général des taxe spéciale ».
Mesure au moment de la bascule : **222 adresses relevées contre 424** au relevé
qui fait foi, et huit textes entiers à zéro.

**Décision.** `appareil/pieces_nommees.py` porte une **table close** des codes,
reconnue au plus long libellé, apostrophe droite ou courbe indifférente. Les
lois, ordonnances et décrets gardent leur forme régulière : leur numéro et leur
date les identifient sans ambiguïté. Un libellé « code … » qu'aucune entrée ne
couvre se **déclare** par `non_reconnues()` et se verse à la table — il ne se
devine jamais au vol.

## Le guillemet français ne s'imbrique pas

C'était la faute lourde, et la table close ne l'a pas corrigée parce qu'elle
n'en était pas la cause. Le blanchiment des passages cités comptait la
profondeur d'imbrication. Or la légistique rouvre un `«` à chaque alinéa inséré
sans fermer le précédent : l'article 19 du PLF 2027 porte **78 ouvrants pour 75
fermants**. Le compte de profondeur ne retombait jamais à zéro et blanchissait
tout le reste de l'article — **11 669 octets de dispositif ramenés à 492**, et
ses trente sièges avec.

**Décision.** Un `«` se referme au `»` suivant, quels que soient les `«`
intermédiaires. Un `«` jamais refermé ne blanchit que jusqu'à la fin de sa
ligne. Effet mesuré, à table close inchangée : **221 → 449 adresses** côté PLF,
**78 → 191** côté PLFSS.

*La règle 6 de la grammaire de relevé est donc à lire ainsi : le blanchiment
traverse les lignes, il préserve les offsets, et **il ne compte pas la
profondeur**.*

## Le folio contre le sommaire, remesuré

L'écart entre le sommaire imprimé du PLF 2027 et le folio réel est **nul à
l'article 1 et atteint +21 à l'article 89**, croissant tout du long. La règle 1
de la grammaire tient, et le relevé des portes, fait au folio, est bon.

## Ce qui est déclaré et non corrigé

L'attribution de la pièce prend celle que la même phrase nomme après l'adresse,
à défaut la dernière déclarée avant elle. Quelques adresses du code de la
sécurité sociale sortent sous « code de la santé publique » quand une phrase
nomme les deux. **Le défaut est celui du millésime 2026**, dont le référentiel
porte les mêmes lignes et un bloc `indéterminé`. Il se corrige par une table de
familles d'adresses — `L. 16x` au code de la sécurité sociale — et ce n'est pas
de ce fil.

Le relevé rend **449 adresses côté PLF contre 424** au relevé qui fait foi.
L'écart tient aux énumérations — « les articles L. 1, L. 2 et L. 3 », dont seul
le premier était capté — et aux **31 adresses que le relevé qui fait foi déclare
lui-même « à vérifier »** comme renvois et non sièges. La confrontation par
texte tombe à moins de dix lignes près sur les huit têtes.

## 20261001 — pieges-liste

*Troisième reprise de la liste du PLFSS 2027, sur consigne de l'auteure : retirer
les disclaimers, souligner les pièges cachés dans le texte, et descendre encore le
registre. Trois règles portées au gabarit — étage 0.*

**A — Les disclaimers sont retirés du chapeau.** Quatre blocs disparaissent : la
ligne de provenance des montants, le paragraphe de périmètre (« ce texte ne porte ni
l'impôt sur le revenu… »), l'avertissement sur les dates, et la note de clôture.
*Ils protégeaient le rédacteur, pas le lecteur. Ce qu'ils disaient d'utile tient
désormais à la ligne de l'article concerné : la date d'entrée en vigueur se dit là
où elle vide la mesure, et le renvoi à l'autre véhicule là où il manque une jambe.*
**La règle du référentiel disparaît aussi du chapeau** : elle reste dans la légende
des poids, qui la porte déjà par son cran `○`.

**B — Une section nouvelle, et elle est obligatoire : `## Ce que les titres ne
disent pas`.** Un tableau de huit à dix lignes, placé **entre le tableau « qui » et
les grandeurs**. Chaque ligne nomme en trois à six mots ce que l'intitulé de
l'article ne laisse pas deviner, puis l'explique en deux phrases.

*Ce que la passe d'analyse a trouvé et que les deux versions précédentes
n'avaient pas :*

- **article 20 — la dérogation au secret médical.** L'article s'intitule
  « renforcer la coordination entre le médecin traitant, le médecin du travail et le
  médecin conseil ». Il porte une dérogation expresse à l'article L. 1110-4 du code
  de la santé publique, pour tout arrêt de plus de trente jours. *Relevée par un
  balayage des formules « par dérogation » sur les 49 articles — le premier balayage
  n'avait porté que sur les mots de portée et les entrées en vigueur.*
- **article 22 — le reste à charge devient un forfait.** Sous un titre consacré à la
  rémunération des centres de santé, la participation de l'assuré change de nature
  et son montant passe à l'arrêté.
- **article 29 — l'autorisation d'équipement lourd conditionnée.** Le dépistage
  obligatoire était vu ; le levier d'autorisation, non.
- **article 30 — la pénalité à 10 % du chiffre d'affaires** d'une spécialité.
- **article 11 — le relèvement rétroactif du seuil de reversement 2026**, qui réduit
  la probabilité que la clause se déclenche sur l'exercice en cours.
- **article 37 — cinq alinéas supprimés** dans la disposition qui fixe les
  justificatifs exigés.

**Le balayage qui les a trouvés tient en une ligne et entre au gabarit** : chercher
sur tous les articles `par dérogation`, `nonobstant`, `sans préjudice`, `sont
validées`, `est abrogé`, `ratifi`, `pénalité`, `sanction`, `ordonnance`, et lire
chaque occurrence. *Il coûte une minute et il a rendu six pièges.*

**C — Le registre descend d'un cran encore.** « Taxe les fabricants de matériel
médical sur tout ce qu'ils vendent, et non plus sur le cinquième du marché » plutôt
que « remplace la clause de sauvegarde, qui ne couvrait que 21 % de la dépense
remboursée ». La règle : **un terme technique ne s'emploie que si aucun mot courant
ne dit la même chose**, et jamais en entame.

**D — Trois poids relevés** à la lecture des pièges : les articles 20, 22, 29, 30 et
33 passent de `●●` à `●●●`. *Ils touchent une situation individuelle — le secret
médical, le reste à charge, l'obligation d'exercice —, ce que le cran `●●` ne dit
pas. Le poids suit l'effet sur les personnes, pas le volume du dispositif.*

**E — Ce qui ne bouge pas.** Aucun chiffre, aucune source. Contrôle de rendu rejoué :
**49 sur 49, zéro ligne nue.** Sept pages, inchangé.

## 20261001 — plan-vehicule

Deux cadrages de l'auteure, une correction de mandat, et trois décisions de tambouille
prises par le fil.

## La règle de l'entonnoir — arbitrage de l'auteure du 20261001

**Tranché : le véhicule commande l'entrée dans une phase ; la phase commande la suite.**

On entre par la jambe que la fenêtre parlementaire oblige — la jambe fiscale d'abord
quand la première partie du PLF est en discussion. Une fois entré, on enchaîne le reste
de la phase en cohérence, et **on le publie tout de suite**, sans attendre la fenêtre de
dépôt de chaque jambe.

**Mots de l'auteure** : « il faut commencer par la partie fiscale de manière obligatoire,
mais on a probablement envie d'enchaîner en cohérence sur le reste de la phase et la
publier tout de suite. c'est juste une histoire d'entonnoir ».

**Ce que la décision emporte.** La publication se fait par phase, en bloc, et non par
véhicule : une phase ne sort pas en morceaux au rythme des fenêtres. Le dépôt de chaque
jambe, lui, suit la fenêtre de son véhicule — publication et dépôt sont deux horloges, et
la publication n'attend pas la seconde. L'éclatement d'une phase entre véhicules est donc
une contrainte de dépôt et non une contrainte d'écriture.

**Ce que la décision ferme.** Les deux questions que le mandat posait — ce qui commande
l'ordre quand phase et véhicule divergent, et ce qui se publie par véhicule plutôt que par
phase — sont closes par ce seul énoncé. Elles ne se reposent pas.

## Durée de la progressivité de M-026 — cadrage de l'auteure du 20261001

**Cadré, non arrêté : un à trois ans selon les cas.**

Le découpage — quelle durée pour quel secteur, et si la progressivité s'inscrit secteur par
secteur ou en bloc — **se propose par le fil qui rédige M-026 et se confirme par l'auteure**.
La fourchette est un cadre de travail ; elle ne s'écrit pas en l'état comme paramètre de
dispositif.

Porté à `livrables/arborescence_mesures_20260928.md`, M-026, en ligne `CADRAGE 20261001`
sous la ligne `TRANCHÉ 20260930`. La question sort de « ce qui reste ouvert sans cadre » et
devient une proposition due par le fil de rédaction.

## La règle de rattachement n'est pas périmée — correction du mandat

Le mandat du fil demandait de reprendre la règle « le rattachement au PLF 2026 est fabriqué
et déclaré comme tel » au motif que le dépôt du PLF 2027 la périmerait. **Le fil
commanditaire a retiré ce point du mandat le 20261001** : un texte financier en discussion
n'est pas du droit en vigueur, donc la base de travail ne bouge pas et le rattachement reste
fabriqué. Le point est porté par le fil de lecture des textes financiers 2027 ; il ne se
rejoue pas ailleurs.

La règle est laissée inchangée au plan et à `livrables/arborescence_mesures_20260928.md`.
Seule une note de renvoi est ajoutée au plan, pour que la question ne se repose pas à chaque
dépôt d'un texte financier.

## Tambouille tranchée par le fil

**La dimension véhicule est une section du plan, non un document neuf.** Elle croise les
phases sans les remplacer : un document séparé doublerait le plan et ferait diverger les
deux. Inscrite à `methode/plan_sept_phases_20260930.md`, section « La seconde dimension — le
véhicule », entre les phases et les quatre temps par mesure.

**Les trois colonnes sont nommées et rien de plus.** PLF première partie, PLF seconde
partie, PLFSS. Aucune ventilation des 66 mesures en jambes n'est écrite : la qualification
et le rattachement se font au projet machine. Le plan porte la grille, non ses cases. Les
seuls rattachements cités sont ceux qu'un arbitrage a déjà fermés — la jambe PLFSS de M-016.

**Une borne fermée devient une ligne `TRANCHÉ`, au même rang que la borne qu'elle
remplace ; un cadrage non arrêté devient une ligne `CADRAGE`.** À l'arborescence, une borne
close ne se supprime pas en silence : elle est remplacée en place par une ligne
`*TRANCHÉ AAAAMMJJ — …*` qui porte la décision et ce qu'elle laisse ouvert. Une orientation
donnée sans être arrêtée s'écrit en `*CADRAGE AAAAMMJJ — …*`, qui dit la fourchette et à qui
revient la proposition. La mesure garde ainsi la trace de ce qui a été fermé, et le fil
suivant lit la décision là où il lisait la question.

## 20261001 — reprise-grille-lecture

*Tambouille tranchée après coup, sur mesure. Le fil PLFSS a relevé son index avec
une grille plus faible que celle que le fil PLF avait arrêtée le même jour. Les
deux index n'étaient pas au même gabarit. **Une divergence ne se corrige pas au
résultat : c'est la grille qu'on reprend.***

**A — La grille du fil PLF est reprise telle quelle pour le PLFSS.** Les sept
règles de `methode/fragments/arbitrages/20261001-lecture-plf2027.md` — repère au
folio, profondeur bornée à deux niveaux, garde d'ordre, garde de rang 1, `I`/`V`/`X`
écartés du second niveau, blanchiment des passages cités à offsets préservés,
contexte de pièce mis à jour sur la seule formule de modification — sont portées à
la grammaire du PLFSS. Elles n'avaient pas été cherchées : le fil PLFSS a écrit la
sienne sans lire ce que le fil PLF avait versé deux heures plus tôt. **C'est la
faute, et elle est de réutilisation, pas de méthode.**

**B — Delta mesuré de la reprise.**

| | grille faible | grille reprise |
|---|---|---|
| mesures | 314 | **251** |
| sièges vides | 95 | **68** |
| mesures à siège relevé | 219 | **183** |
| profondeur maximale de référence | 4 niveaux (`I-C-1-a`) | **2 niveaux** (`I-C`) |

Le blanchiment des citations est ce qui pèse le plus : l'article 9 passait de
**20 à 6 adresses** une fois le droit à venir écarté du relevé des sièges. La borne
de profondeur explique le reste : l'article 7 passe de 19 à 11 mesures, l'article 34
de 34 à 24.

**C — Le classement des articles les plus chargés change, et la sélection des
fiches avec lui.** Sous la grille reprise, les cinq plus chargés sont l'article 27
(21 adresses), le **4** (20), le 34 (19), le 33 (14) et le 41 (13). **L'article 4 —
cotisants sinistrés et sapeurs-pompiers volontaires — entre au critère et reçoit sa
fiche** ; elle relève que le VI écarte expressément la compensation par l'État des
exonérations qu'il crée.

**D — Les fiches 20, 28 et 32 sont conservées, et déclarées.** Elles avaient été
retenues au titre des articles les plus chargés sous la grille faible ; elles n'y
sont plus. *La règle du fil PLF est que le critère se reprend et que l'auteure seule
le fait : les retirer serait trancher du fond. Elles restent, marquées en tête du
livrable.* Question portée à `methode/a_trancher.md`.

**E — Propagation du jour même.** Les quatre pièces du PLFSS portent les comptes
corrigés : index régénéré, fiches recomptées et augmentées de l'article 4, liste par
article et note lisible mises à jour. Rien n'a été laissé à un fil suivant.

**F — Le prompt de fil est corrigé là où la règle est lue**, et non doublé par un
document neuf. `methode/prompt_fil_lecture_textes_2027.md` porte désormais : les
**quatre** pièces de lecture au lieu de deux, la grille de relevé en sept règles, le
critère de mesure principale à la maille de l'article, la consigne d'entrées
différées bornée au relevé interne, la règle des intitulés d'article non acquis d'un
millésime à l'autre, et la consigne de lire ce que le fil du premier véhicule a
versé avant d'écrire quoi que ce soit.

## 20261001 — tenue-apres-poussee

### Un assemblage se compte en sections, pas en octets

Assembler `arbitrages.md` en l'état perdait onze sections pour un rétrécissement
de 9 863 o seulement. Aucun contrôle de taille n'aurait vu la faute.

Tranché en propre : **un assemblage se joue d'abord sur une copie jetable, et
la mesure porte sur le compte des sections avant et après.** Un assemblage qui
en perd une ne se verse pas.

### Une section sans fragment se reprend au-dessus de la marque

Plutôt que d'inventer des fragments pour onze sections dont les originaux
n'existent plus — ce qui aurait fait passer du verbatim par le modèle et aurait
donné un nom de fil à deux sections qui n'en ont jamais eu —, les onze sections
ont été découpées à l'octet de la queue et replacées dans la tête, sous un
avertissement daté.

Tranché en propre : **la tête d'un cumulatif est le lieu de ce qu'aucun
fragment ne reproduit.** Un assemblage ne la touche pas, donc elle ne se reperd
pas. Résultat mesuré : 79 sections, 0 perdue, rejeu inchangé.

### Un journal perdu se rebâtit avec son constat de perte en tête

`methode/journal.md` est introuvable. Repartir d'un fichier vide aurait effacé
la perte elle-même : dans six mois, rien n'aurait dit que 4 875 lignes
manquaient.

Tranché en propre : **la tête du journal rebâti porte le constat, l'empreinte du
document disparu et la consigne de remise.** Une copie retrouvée se reconnaît à
son sha256 et se remet au-dessus de la marque sans rien réécrire de ce qui suit.

### La restauration hors table curée ne sert qu'à mesurer

Trois fragments d'arbitrages du 20261001 sortent `hors index` de
`appareil/restaurer.py`. Ils ont été restaurés par copie d'octets en appelant
`restaurer.moisson()` directement, sans écrire de module neuf.

Tranché en propre : cette voie mesure, elle ne verse pas. La dette de
déclaration qu'elle révèle s'inscrit plutôt que de se contourner.

### L'archive d'un coffre se prouve par relecture, pas par écriture

L'archive remise porte son propre manifeste — sha256, taille et chemin des 172
documents — et elle a été décompressée ailleurs puis recomparée ligne à ligne
avant d'être rendue.

Tranché en propre : **une archive n'est archivée qu'une fois relue.** 172
conformes, 0 divergent, 0 absent.

### Un délestage s'inscrit avant d'être joué

Le registre des sorties a été écrit, avec les quinze empreintes, **avant** la
première suppression.

Tranché en propre : l'ordre n'est pas cosmétique. Si la session meurt au milieu,
le registre dit déjà ce qui devait partir et où le retrouver.

### Le scratch d'atelier n'est pas de l'appareil

La moisson du transcript a eu besoin d'une variante qui relève aussi les
documents rendus comme fichier, ce que `restaurer.py` ne fait pas. Elle a été
écrite au scratchpad de session, pas sous `appareil/`.

Tranché en propre : un outil d'une seule session vit au scratchpad, ne se verse
pas, ne se pousse pas, et ne crée donc aucune dette de paquet.

## 20261002 — arbitrage-porte-son-raisonnement

# Arbitrage — un arbitrage versé porte son raisonnement (2 octobre 2026)

## Le constat

À chaque bascule de fil, et à l'intérieur même d'un fil long, du travail acquis se
perd : le fil suivant re-dérive ce qui était tranché, et il re-dérive mal. Observé
plusieurs fois le 2 octobre, dont deux fois sur le même objet dans la même soirée.

## La cause, qui n'est pas l'oubli

Les arbitrages sont bien versés. Ils sont versés **sans leur raisonnement**. Un
fil qui reçoit la conclusion seule n'a aucun moyen de résister à la pente qui a
produit l'erreur d'origine : il rabat sur la forme la plus simple à la première
difficulté. Exemple du jour : « le gage pointe sur notre instrument de
restitution », reçu sans « et voilà pourquoi le gage tabac ne convient pas à notre
schéma », a été rabattu sur le gage tabac avec le seul nom de l'imposition changé.

## La contre-mesure

Tout arbitrage versé porte trois choses, pas une :

1. **ce qui est tranché** ;
2. **le raisonnement qui l'a produit**, en entier, pas résumé ;
3. **l'erreur qu'il corrige** — la solution plus simple qu'on serait tenté de
   reprendre, et pourquoi elle ne convient pas.

Un arbitrage sans son « pourquoi pas autrement » est incomplet. Il se re-dérivera,
et mal.

## Corollaire sur la forme

Une rédaction riche ne se « simplifie » pas quand elle résiste : elle s'ajuste à
la marge. Rabattre une forme élaborée sur sa version pauvre en gardant le
vocabulaire n'est pas une simplification, c'est une perte déguisée en décision.

## 20261002 — arbitrages-de-forme

Quatre arbitrages de forme rendus par l'auteure le 20261002, sur le fil 1 de la
carte des dix fils. Ils commandent les fils 3 à 6.

**Le second a été rendu, révoqué, puis repris sous une autre forme, dans la même
journée. Les trois états sont écrits. Un arbitrage révoqué ne s'efface pas — et
la raison pour laquelle il a bougé deux fois est inscrite au dernier paragraphe,
parce qu'elle est une faute du fil et pas une hésitation de l'auteure.**

## Dates d'entrée en vigueur à l'impôt sur le revenu et à l'impôt sur les sociétés

**Tranché : régime mixte, par type d'avantage.**

- **Exonérations, abattements, réductions et taux réduits non incitatifs** —
  application aux revenus perçus en 2026 et aux exercices clos en 2026.
- **Avantages incitatifs** — dons, investissements défiscalisés, souscriptions,
  et tout avantage dont le fait générateur est une opération entreprise en vue
  de l'avantage : application aux seules opérations réalisées **à compter du
  lendemain de la publication de la loi**.

Motif retenu : une loi de finances promulguée avant le 31 décembre peut saisir
les revenus de l'année en cours ; elle ne peut pas retirer un avantage incitatif
à une opération déjà réalisée en vue de cet avantage.

**Le partage incitatif / non incitatif ne se fait pas niche par niche** : il se
fait par une règle écrite une fois, adossée à la jurisprudence et à la doctrine.
Le test : la petite rétroactivité est acquise ; la limite est l'atteinte aux
situations légalement acquises et à l'espérance légitime, opposée aux avantages
accordés en contrepartie d'un engagement du contribuable. **Aucune décision ne se
cite de mémoire : le verbatim se relève au dépôt de droit.** Chantier dû, non
ouvert.

**Écarté** : la rétroactivité sans exception, et le report intégral au
1er janvier 2027.

## Taxe sur la valeur ajoutée — trois états dans la journée, le troisième vaut

**État 1, rendu le matin, RÉVOQUÉ** : graduation au 1er juillet 2027, les 21 taux
réduits traités comme des niches de la clause générale.

**État 2, rendu puis DÉPASSÉ** : sortie complète de la phase 1, départ avec la
phase portant la restitution salariale. Motif alors retenu : la hausse de prix
arriverait seule, sans contrepartie.

**État 3, et c'est celui qui vaut.** Les 21 taux réduits **restent en phase 1, au
1er juillet 2027**, à trois conditions cumulatives.

1. **Hors clause générale des niches.** La taxe sur la valeur ajoutée devient une
   **jambe propre** et ne passe pas par la clause de non-application de M-026.
   Son effet n'est pas la suppression d'un avantage catégoriel mais une hausse de
   prix générale : elle n'a ni le même perdant, ni la même contrepartie, ni la
   même défense.
2. **Corrélée aux suppressions de taxes sectorielles de même date.** C'est une
   **corrélation d'entrée en vigueur, jamais une affectation** — et c'est ce qui
   la fait passer : on ne rattache aucune recette à aucune dépense, on fait
   prendre effet deux mesures le même jour. L'universalité n'est pas en cause et
   rien n'est à gager.
3. **La contrepartie se mesure avant de s'alléguer.** Chantier dû : croiser les
   **193 prélèvements supprimés** avec les assiettes portant un taux réduit de
   taxe sur la valeur ajoutée. **Là où il n'y a pas recouvrement, l'exposé le
   dit** — il n'allègue pas une compensation qui n'existe pas. Le croisement est
   calculable aujourd'hui ; le **net en euros par secteur ne l'est pas**, l'annexe
   des dépenses fiscales 2027 n'étant pas parue.

**Motif de l'état 3, et il est de l'auteure** : la taxe sur la valeur ajoutée est
**l'un des seuls rendements contemporains** de la phase — le reste met plus de
temps à produire. La sortir de la phase coûtait ce rendement pour un bénéfice que
la corrélation obtient autrement.

**Écartés** : le 1er mars 2027, le report à l'exercice 2028, la sortie de phase,
et le découplage par assiette fondé sur un rendement par taux réduit qui n'est
pas mesurable.

### Tambouille attachée, tranchée par le fil et révocable en une ligne

**La jambe TVA reste logée dans M-026 ; elle ne devient pas une treizième mesure
de la phase.** M-029 — le taux unique — n'est pas une mesure de la phase 1, et
l'y faire entrer serait une modification du périmètre de phase, donc du fond. La
jambe propre suffit : M-026 porte **465 niches par la clause générale et 21 taux
réduits par une jambe datée au 1er juillet 2027, avec sa propre contrepartie**.
Pas de rescission d'un montant non mesurable — une séparation nette de jambes.

**Collision à porter au fil 8** : la jambe TVA de M-026 et M-029 visent les mêmes
articles — `278`, `278-0 bis`. Deux pièces sur la même adresse, dans deux phases
différentes. La carte des collisions se tient au niveau du programme, et c'est
exactement le cas qu'elle doit attraper.

## Schéma de progressivité des secteurs différés — M-026

**Tranché : trois régimes en cascade, et le défaut est l'extinction en flux.**

| rang | régime | ce qu'il fait |
|---|---|---|
| défaut | **extinction en flux** | la niche cesse pour tout fait générateur nouveau ; les situations déjà engagées vont à leur terme |
| secteurs **sensibles** | **extinction par moitié ou par tiers, avec délai** | l'avantage se réduit par fractions sur deux ou trois ans |
| secteurs **signalés** | **jambe de compensation contemporaine, molle** | la niche tombe, et un allègement de même date est porté sur le même impôt |

**Mots de l'auteure** : « un mix adapté aux avantages en question. en flux par
défaut, par moitié ou tiers avec un délai pour les sensibles, une jambe de
compensation contemporaine molle pour les signalés ».

Les trois schémas que le fil posait en options concurrentes ne sont pas des
variantes : ce sont les trois rangs d'un même barème, et c'est le secteur qui
désigne son rang. Le report en bloc au 1er janvier 2029 reste écarté.

**La ventilation se fait par règle, pas par liste** : le critère qui désigne un
secteur sensible ou signalé s'écrit une fois, et la liste en découle. Le cadrage
« un à trois ans » du 20261001 se lit comme le rang 2.

**Lecture retenue de « compensation contemporaine molle », révocable en une
ligne.** Une jambe portée au même amendement, de même date d'entrée en vigueur,
qui abaisse un taux du même impôt pour le secteur visé. **Molle** s'entend comme
partielle et non calibrée : elle amortit, elle ne neutralise pas à l'euro, et le
montant non compensé se dit en exposé. *C'est le même mécanisme que la
corrélation TVA ci-dessus, un cran plus bas — un secteur au lieu d'un impôt.*

## Périmètre et sortie des affectations

**Tranché : le traitement de chaque affectation se lit sur le sort déjà attribué
à son bénéficiaire.**

| sort du bénéficiaire | traitement de l'affectation |
|---|---|
| structure fermée | la taxe tombe avec elle |
| structure conservée | la ressource bascule en crédits budgétaires |
| structure à patrimoine et revenus propres | valorisation des ressources propres, sans bascule |

Le principe — **toute affectation est à supprimer** — n'est pas rouvert : la
décision porte sur la sortie, non sur le périmètre. La règle ne demande aucun
relevé neuf : les 420 sorts sont attribués, et le relevé de sort est la clé
d'entrée du tableau de l'article 42.

**Écartés** : la suppression sèche uniforme, et le partage par seuil de montant.

## Trois règles transversales, posées le 20261002

**Un arbitrage de rédaction se rend en règle, pas en liste de cas.** Posé par
l'auteure. Une liste se refait à chaque millésime et ne se contrôle pas ; une
règle adossée à la jurisprudence et à la doctrine classe les cas et survit au
texte. **Le fil qui rendrait un tri de cas là où une règle est due est en
faute.**

**Une contrepartie se corrèle, elle ne s'affecte pas.** Deux mesures qui prennent
effet le même jour produisent l'effet net recherché sans rattacher une recette à
une dépense. C'est la voie qui passe sous l'universalité, et elle vaut partout où
une hausse doit sortir avec sa contrepartie.

**Une question de date se pose avec son effet net et sa contrepartie, jamais
comme un calendrier — et c'est la faute du fil ce jour.** « 1er mars ou
1er juillet » a été posé comme un choix de calendrier. La vraie question était :
qui paie, quand, et contre quoi. Posée à nu, elle a reçu une réponse révoquée
dans l'heure, puis une seconde réponse dépassée dans l'heure suivante, et le
registre porte trois états là où un seul était nécessaire. **Une question fermée
porte la conséquence de chaque branche, pas seulement la branche.**

## Deux chantiers dus, inscrits et NON ouverts — décision de l'auteure

**1. La règle d'entrée en vigueur.** Le test qui classe une niche entre
rétroactivité admise et avantage protégé, avec le verbatim de jurisprudence
relevé au dépôt de droit et l'ancrage doctrinal du corpus. **Tant qu'elle
n'existe pas, aucun exposé sommaire n'énonce le principe de
non-rétroactivité.**

**2. Le réservoir d'arguments du livre.** Mesuré le 20261002 : le rôle
« réservoir d'arguments sourcés » du contrat est rempli, à la valise phase 1, par
les onze principes de l'auteure et **par rien d'autre**. Le projet machine ne
porte pas le livre. **Aucun fil de production n'a jamais vu une note de fin du
manuscrit.** La règle du gabarit — *le livre ne fait pas source* (A-49) —
n'interdit pas ce qui manque : la même ligne pose que *ce qui s'affiche est ce
que le livre cite lui-même*, et les notes de fin sont exactement cela. Le
chantier est un sixième bloc à la valise : les notes de fin **projetées en
clair** — citation, date, idée servie —, jamais le livre.

**Un troisième chantier, né de l'état 3 de la TVA** : le croisement des 193
prélèvements supprimés avec les assiettes à taux réduit. Il est **dû avant la
rédaction de la jambe TVA**, et il est calculable aujourd'hui.

## 20261002 — carte-blocs-phases

## Les 22 mesures orphelines sont rattachées — 20261002

**Mesure d'entrée** : sur 66 mesures, **22 n'étaient rattachées à aucune phase** —
B-03, B-16 et B-17 entiers, plus M-024, M-034, M-041 et M-052. Le plan en sept
phases porte la grille, l'arborescence porte les mouvements et les blocs, et
**la table de passage entre les deux n'existait pas**. Hors phase 1, aucune
mesure n'a ni véhicule, ni jambe, ni siège.

**Conséquence qui rendait le trou urgent** : la phase 1 renvoie deux composantes
« hors phase » — le volet local des effectifs, 428 500 postes et 20 Md€, et le
volet local des aides aux entreprises, 12,3 Md€. Leur destination implicite était
B-03, qui n'était dans aucune phase. **Les trois quarts des postes de M-007
sortaient de la phase vers nulle part.**

### Le rattachement arrêté

| bloc | mesures | phase | motif |
|---|---|---|---|
| **B-03 échelons locaux** | M-010 à M-015 | **phase propre** — voir ci-dessous | reçoit les deux renvois hors phase de la phase 1 |
| **B-16 norme** | M-063 à M-068 | **hors liasse, loi ordinaire** | aucun siège financier |
| B-16, exception | M-022 certificats d'énergie | **phase 1** | 6 Md€ par an, 208 € par foyer : une charge, et elle tombe tout de suite |
| **B-17 cadre** | M-037 indexations, M-070 dépenses nouvelles | **phase 1** | deux mesures d'arrêt immédiat, elles n'attendent rien |
| B-17 | M-069 véhicule de mise en œuvre | **hors liasse** | loi d'habilitation — un amendement parlementaire ne peut pas la porter |
| B-17 | M-038 taux de prélèvements, M-071 rythme | **jamais d'amendement** | ce sont des directions, pas des dispositifs |
| isolée | M-024 soins des étrangers en situation irrégulière | **phase 1, jambe PLFSS** | 1,1 Md€, siège social |
| isolée | M-034 plus-values | **phase 3** | elle est dans la refonte de l'impôt sur le revenu |
| isolée | M-041 allocations handicap | **phase 3** | elle se fond dans l'aide fondamentale |
| isolée | M-052 établissements de santé | **phase 4** | c'est une cession |

### Les échelons locaux — décision de l'auteure

**Phase propre, et elle porte deux positions parce qu'il y a deux horloges.**
Dans **l'ordre du texte**, elle vient **après la fusion fiscale** — la taxe
foncière unique la conditionne. Dans **l'ordre du plan**, elle vient **avant**,
**dans la restitution**. C'est l'application de la règle de l'entonnoir du
20261001 : le véhicule commande l'entrée, la phase commande la suite, et
publication et dépôt sont deux horloges distinctes.

**Mots de l'auteure** : « on ne pourra pas y couper ».

**Trois leviers nommés, et ils se cherchent ensemble** — ils recoupent exactement
le levier triple de la dépense locale que le contrat de chaîne décrit à son étape
de qualification :

1. **la redéfinition des missions** — la norme qui produit la dépense ;
2. **la baisse des dotations** — le prélèvement sur recettes et les concours ;
3. **l'autorisation de dégagement** — la suppression des postes elle-même.

**L'ordonnance est un repli, pas une voie ouverte.** Elle ne se décide qu'en
conclusion d'une caractérisation précise du besoin et de la capacité. **On reste
en loi de finances**, et c'est contraignant. Rien ne se précipite ici.

**Convergence à inscrire, et elle n'était pas vue** : l'autorisation de
dégagement est le mécanisme trouvé le même jour pour M-007 et M-008 — l'article
du code général de la fonction publique qui ouvre le licenciement « en vertu de
dispositions législatives de dégagement des cadres prévoyant soit le
reclassement, soit l'indemnisation ». **Le 4° ne vaut que pour l'État** ; le
versant territorial relève du titre IV du même code, où la suppression d'emploi
n'ouvre pas le licenciement mais une prise en charge longue. **Le même outil
porte les deux jambes, et la jambe territoriale est celle de cette phase.**

### Les codépendances qui décident de la liasse

Quatre dépendances — l'une tombe, l'autre perd son effet :

| | |
|---|---|
| M-007 → M-008 | sans l'indemnité, la baisse de crédits ne vole pas |
| M-007 → B-03 | les trois quarts des postes |
| M-017 → B-03 | 45 % de l'économie |
| M-012 ↔ M-035 | taxe foncière : deux mesures, une seule assiette |

Deux collisions — deux pièces sur la même adresse :

| | |
|---|---|
| M-016 ↔ M-026 | un euro n'appartient qu'à un seul circuit |
| M-026 jambe TVA ↔ M-029 | articles `278` et `278-0 bis`, dans deux phases |

**Les six se portent à la carte des collisions, qui se tient au niveau du
programme et non du bloc, et qui est désormais récurrente.**

## 20261002 — cible-du-paquet-tiers

## La cible, verrouillée par l'auteure le 20261002

**Un tiers reçoit tout ce qu'il lui faut pour produire ses propres amendements
au PLF et au PLFSS, déposables, exportés en .docx.** Les procédures, les
référentiels, les outils, les contrôles. **Les incertitudes irréductibles se
déclarent, elles n'empêchent pas de livrer.**

**Forme : un zip de pièces jointes qu'il verse dans son propre projet Claude.**
Décision antérieure de l'auteure, rappelée ce jour et **non rediscutable**. Le
paquet de modules Python seuls n'est pas la cible et ne l'a jamais été.

**Projet d'intérêt général** : le matériel doit être exportable et utilisable
facilement, partout.

**Ce que la cible écarte** : la poussée de `redaction_2027.py` au dépôt n'est
pas sur son chemin critique. Elle relève de l'hygiène d'appareil et attend.

## Inventaire mesuré le 20261002 — ce qui tient, ce qui bloque

**Quatre étapes sur sept sont outillées** : E0 qualification et E2 vecteur par
`vecteur-mesure` ; E4 rédaction cible par `disposition-cible` et
`redaction-legistique` ; E5 exposé sommaire par `expose-sommaire`. E3 est
outillée hors skill, par le dépôt de droit.

**Deux bonnes nouvelles mesurées.** L'accès au droit ne coûte rien au tiers :
LEGI est en open data, le dépôt est public en lecture, **aucune clé, aucun
compte, aucun quota** — il lui faut `git`, Python et un accès réseau. Et la
sortie .docx déposable existe déjà : `generateur_liasse_docx.py`, Garamond,
nomenclature de liasse. **Ce n'est pas `impression-docx`, dont les trois profils
ne couvrent pas l'amendement.**

**Cinq blocages mesurés.**

1. **E1, le rattachement, n'est pas outillé.** La procédure est écrite, aucune
   skill ne la joue. C'est l'étape qui dit si l'amendement est recevable.
2. **Le contrôle `G` n'est pas outillé.** `appareil/controle_sortie.py` est nommé
   par cinq skills et **n'existe pas**. C'est la règle qui interdit à une sortie
   diffusée de nommer un déposant, un projet ou un référentiel interne — celle
   que le contrat dit perdue quatorze fois, et celle qui gouverne précisément ce
   paquet.
3. **Cinq pièces de méthode sont fortement contaminées** :
   `methode/procedure_vecteurs.md`, `reference/gabarit_expose_sommaire.md`,
   `methode/regles_redactionnelles.md`, `methode/regles_forme_canonique.md`,
   `reference/passation_droit_renvois.md`. Elles nomment une organisation tierce,
   le manuscrit, les référentiels internes et des identifiants d'amendements d'un
   déposant. Six autres sont à nettoyer légèrement.
4. **Cinq skills exigent des référentiels qui n'existeront pas chez le tiers** —
   `REF_doctrine`, `REF_chiffres`, `positions`, `notes_manuscrit`. `audit-conformite`
   en dépend, donc **E6 est inopérante en l'état**.
5. **Le dossier de mesure du contrat n'est outillé nulle part.** Aucune skill ne
   lit ni n'écrit l'objet à huit blocs. **Le tiers doit recoller les étapes à la
   main** — c'est exactement ce que le contrat voulait lui épargner, et c'est la
   différence entre « certains avaient fini par y arriver » et « il y arrive ».

**Deux manques qui se déclarent et ne bloquent pas** : E7 ne rend pas l'ordre de
dépôt ni les neutralisations réciproques ; le droit non codifié n'est pas au
dépôt, et l'extrait LEGI se périme à 45 jours sans que le tiers puisse le
régénérer.

## L'ordre de construction — tranché par le fil

1. **Écrire le contrôle `G`.** Il est à la fois une pièce du paquet et le
   garde-fou du nettoyage : sans lui, le nettoyage n'est pas vérifiable, et un
   nettoyage tenu à l'œil se perd.
2. **Nettoyer les onze pièces**, contrôle `G` joué sur chacune.
3. **Écrire le liant** : la procédure qui enchaîne E0 à E7 chez le tiers, portant
   le dossier de mesure. C'est ce qui fait la différence entre un outil que
   certains arrivent à conduire et un outil qui conduit.
4. **Monter le paquet** : pièces nettoyées, référentiels du millésime, modules de
   lecture, générateur de liasse .docx, `LISEZ-MOI` qui déclare les deux trous.

**E1 n'est pas outillée pour cette livraison : elle se déclare.** Un tiers saura
que la recevabilité reste à sa charge, avec la procédure écrite pour la conduire
à la main. Outiller E1 devient le premier chantier après la livraison.

**Exclues du paquet** : `resolution-chantier`, entièrement interne ;
`compatibilite-doctrine` et `fiche-mesure`, qui projettent une doctrine que le
tiers n'a pas. `audit-conformite` part **amputée de ses contrôles doctrinaux** et
réduite à ce qu'un tiers peut jouer : verbatim, sources, registre, forme.
`contestabilite` et `qa-riposte` partent nettoyées — elles servent un tiers et ne
dépendent pas du fond.

## 20261002 — clause-de-lien-et-renvois-croises

# Arbitrage — clause de lien, gage et renvois croisés (2 octobre 2026)

> **PARTIELLEMENT CADUC — lire d'abord
> `methode/fragments/arbitrages/20261002-mecanique-de-gage-par-abrogation.md`.**
> Ce fragment a été écrit avant que la mécanique de gage soit arrêtée. Il tient
> sur la clause de lien, la corrélation de date, le renvoi croisé et la forme
> chiffrée. **Il est faux sur la source du gage** : il présente le gage tabac
> comme la forme par défaut, alors que le gage se prend par **abrogation de même
> rang dans la liasse**, le tabac n'étant que le repli. Partout où ce fragment dit
> « gage canonique », lire « gage par abrogation de même rang, tabac à défaut ».

*Troisième rédaction du jour. Les deux précédentes poussaient à la faute : la
première laissait le gage se rédiger sur mesure, la seconde imposait de loger les
deux jambes dans la même pièce, ce qui est impossible dans le schéma réel.*

## Pourquoi la clause existe

Le schéma de grande restitution ne se dépose pas d'une seule traite. Il écrase les
tuyauteries internes, il se scinde entre véhicules, entre phases, entre
rattachements — **et il y aura des trous**. La clause de lien n'est pas une
élégance : c'est ce qui permet à une jambe déposée seule de dire à quoi elle sert,
sans supposer que les autres sont là. Elle se calque donc sur la rédaction reçue,
avec notre sophistication, et rien de plus.

## Les quatre règles

**1. La phrase canonique du gage ne se retouche jamais.** Elle passe parce qu'elle
est standard. Elle se recopie mot pour mot, sur la perte entière de la subdivision
qui la porte. *(Vaut pour la formule de repli ; la forme par défaut est désormais
le gage par abrogation — voir l'avertissement en tête.)*

**2. Le lien se dit, il ne s'impute pas.** Une clause qui impute le produit d'une
mesure sur la perte d'une autre est une affectation déguisée : elle heurte
l'universalité. Le lien licite est une disposition d'objectif — « le produit
résultant du I concourt à… » — qui n'a pas d'effet d'affectation et n'en demande
pas.

**3. La mesure corrélée se nomme à l'entrée en vigueur, par son objet.** « À la
même date que les dispositions de la présente loi portant… ». Jamais le numéro
d'un amendement, jamais une condition d'adoption. La formule vaut que l'autre
jambe soit là ou non — c'est exactement ce qu'il faut quand il y a des trous.

**4. Le renvoi croisé explicite vit dans l'exposé sommaire.** Repli, cumul,
non-cumul, phase. C'est l'exposé qui raconte la boucle ; le dispositif ne porte que
la date, l'objectif et la marge.

## Le précédent qui légitime le décret de constatation

Le gage usuel renvoie déjà au pouvoir réglementaire : la taxe additionnelle à
l'accise sur les tabacs est créée par la loi, son tarif relève du réglementaire.
Tout déposant qui gage sur les tabacs délègue donc déjà. Notre décret de
constatation est moins audacieux : il constate deux quantités au lieu de fixer un
tarif. Argument à tenir si le mécanisme est contesté.

## Les formules de gage de repli — liste close, à recopier sans variation

*Ne servent qu'à défaut d'abrogation de même rang dans la liasse.*

**État :**
> La perte de recettes résultant pour l'État du [I] est compensée à due
> concurrence par la création d'une taxe additionnelle à l'accise sur les tabacs
> prévue au chapitre IV du titre Ier du livre III du code des impositions sur les
> biens et services.

**Organismes de sécurité sociale :**
> La perte de recettes résultant pour les organismes de sécurité sociale du [I]
> est compensée à due concurrence par une majoration de l'accise sur les tabacs
> prévue au chapitre IV du titre Ier du livre III du code des impositions sur les
> biens et services.

**Collectivités territoriales — deux temps, les deux obligatoires :**
> La perte de recettes résultant pour les collectivités territoriales du [I] est
> compensée à due concurrence par une majoration de la dotation globale de
> fonctionnement.
>
> La perte de recettes résultant pour l'État du [II] est compensée à due
> concurrence par la création d'une taxe additionnelle à l'accise sur les tabacs
> prévue au chapitre IV du titre Ier du livre III du code des impositions sur les
> biens et services.

Une charge ne se gage pas, une recette toujours — mais **qualifier l'objet avant
de chercher son gage** : une charge apparente peut être une perte de recette, ou
une économie. Le gage est un prétexte de recevabilité, distinct du financement
réel, qui se dit à l'exposé.

## La forme courante — jambe déposée seule, lien dit, gage

C'est la forme à prendre par défaut, parce que c'est le cas général.

> **I.** — [Disposition de fond.]
>
> **II.** — Le produit résultant du I concourt à la réduction des prélèvements
> pesant sur les revenus d'activité.
>
> **III.** — Le I entre en vigueur le [date], à la même date que les dispositions
> de la présente loi portant [objet de la mesure liée].
>
> **IV.** — [Si le I coûte : gage par abrogation de même rang dans la liasse ;
> formule de repli à défaut.]

Trois lignes de plus que la pièce nue. Le II dit à quoi ça sert, le III dit avec
quoi ça marche, le IV paie le prétexte. Aucune n'est conditionnée à l'adoption
d'une autre pièce.

Le II se décline en trois degrés selon l'objet : réduction des prélèvements sur
les revenus d'activité, équilibre de la refonte des impositions, financement d'un
objet nommé.

## La forme chiffrée — quand la restitution doit être mesurable

À ne sortir que si l'effet politique l'exige : elle est plus lourde et plus
attaquable.

> **II.** — Le produit résultant du I concourt à la réduction des prélèvements
> pesant sur les revenus d'activité.
>
> **III.** — À cette fin, le taux mentionné au [premier alinéa de l'article X] est
> réduit, pour les impositions établies au titre de l'année [N+1], d'un nombre de
> points égal au quotient du produit mentionné au I par l'assiette de cette
> imposition constatée au titre de l'année [N], arrondi au dixième de point le
> plus proche. Cette réduction ne peut excéder [p] points.
>
> **IV.** — Lorsque d'autres dispositions de la présente loi concourent au même
> objet, la réduction prévue au III s'apprécie globalement.
>
> **V.** — Un décret constate le produit et l'assiette mentionnés au III.

Le V constate, il ne fixe pas (CC n° 80-126 DC) ; le plafond du III écarte
l'incompétence négative (CC n° 98-405 DC) ; l'habilitation reste fermée à
l'amendement parlementaire (CC n° 2004-510 DC, cons. 28). Le IV est la marge qui
encaisse les trous : il ne tombe pas quand les autres jambes manquent.

## Écartées

**Fourchette confiée au décret** : appelle le reproche d'habilitation déguisée.

**Gage à extinction conditionnelle** (« n'est pas due dans la mesure où… ») : rend
le gage fictif et donne prise.

**Imputation croisée entre pièces** : affectation déguisée.

## Dégradation

Si la forme chiffrée ne tient pas sur un cas, on garde la forme courante. Si même
le II ne tient pas, la pièce part nue et le lien se dit à l'exposé seul. Ce n'est
pas un échec : c'est la marge basse du même schéma, et elle est faite pour les
trous.

## 20261002 — forme-du-paquet

Forme du paquet diffusable du millésime 2027. Une décision de l'auteure, le
reste tranché par le fil chef de file sur sa direction.

## Ce que le paquet 2027 n'est pas — mesuré

**Le paquet transmis au millésime précédent n'était pas la machine.**
`livrables/paquet_machine.md`, 20260916 : `PASSATION.md`, le découpage en 71
énoncés, l'index de vérité-terrain gelé, la valise. Aucun module, aucun code,
aucun référentiel de sièges — ce rôle y était **déclaré vide par construction**,
parce que le paquet servait à mesurer un écart et qu'une adresse transmise
souffle la réponse à l'étape qui doit la trouver.

**Le paquet 2027 est un objet neuf.** Il porte la chaîne et de quoi la faire
tourner. Il ne se dérive pas du précédent, et « les mêmes améliorations avec
moins de bugs » ne décrit pas ce qu'il est.

## Ce qui part — décision de l'auteure

**Machine seule, valise retirée.** Le destinataire reçoit la chaîne et de quoi
la faire tourner sur ses propres mesures. Les arguments, les chiffres et les
principes restent au corpus. C'est le régime prévu au contrat : la valise est
séparable et optionnelle, retirée pour diffuser et gardée pour l'usage propre.

**Conséquence sur les sorties du paquet.** Toute étape tourne donc **à blanc** et
doit le déclarer — `degradation: a_blanc`, `gisements` vides. Une étape qui ne
rend rien à blanc est en faute, et le contrôle `G` la voit. Le mini-lot joint
doit être un lot qui aboutit à blanc, faute de quoi il mesure la valise et non la
machine.

## La forme — tranchée par le fil

**Un zip que le destinataire déballe, un `LISEZ-MOI.md` à la racine comme point
d'entrée unique, deux commandes.** Ferme la question 4 d'`a_trancher`, ouverte
depuis le 20260917.

*Pourquoi pas l'objet auto-déployé.* Il ajoute un point de panne chez un
destinataire dont on ne connaît ni la machine ni l'environnement, et il déplace
la faute d'installation au lieu de la supprimer. Le zip la supprime en la
documentant.

**Contenu, et rien d'autre :**

| | |
|---|---|
| `LISEZ-MOI.md` | point d'entrée unique : ce que c'est, le prérequis, l'installation en une commande, le mini-lot en une commande, la sortie attendue, les écarts connus avec leur cause, le numéro de version et la date des trois passes |
| `appareil/` | les cinq modules du millésime |
| racine | `droit.py`, `extraire_legi.py`, `codes.json` — l'accès au droit |
| `referentiels/` | les six référentiels du millésime |
| `mini-lot/` | un énoncé de bout en bout et sa sortie attendue, pour que le destinataire vérifie son installation sans rien demander |

**Ne part pas** : le corpus, la doctrine, les documents de travail, la valise, et
tout ce qui nomme un déposant, un projet ou un référentiel interne. Le contrôle
`G` le vérifie avant départ.

**Le `LISEZ-MOI.md` porte la procédure d'installation en toutes lettres.** C'est
la faute que l'épreuve à froid avait attrapée au millésime précédent, et elle ne
se répète pas : tout ce que le fil d'épreuve doit demander, deviner ou chercher
ailleurs est un défaut du paquet.

## Deux corrections dues au document de contrôle

`methode/controle_avant_transmission.md` est calibré sur **quatre modules et
quatre référentiels** ; le millésime 2027 en porte **cinq et six**. La passe 1 se
rejoue sur ce périmètre, et le document se corrige au fil qui monte le paquet.

**La passe 1 n'est pas jouable tant que `redaction_2027.py` n'est pas au
dépôt** — mesuré absent le 20261002. Elle exige une reproduction depuis un clone
nu : un module qui n'y est pas rend la reproduction impossible, et la mettre de
côté « parce qu'on sait qu'il marche » serait la passe partielle que le document
interdit.

## 20261002 — mecanique-de-gage-par-abrogation

# Arbitrage — la mécanique de gage, arrêtée (2 octobre 2026, soir)

*Rendu par le fil carte des liens. Corrige et prime sur la partie IV et sur la
table VI.3 de `methode/dossier_clause_de_lien_et_blocs_20261002.md`.*

## Ce qui est tranché

**Le gage se prend dans notre propre réservoir, par abrogation de même rang.** Le
schéma est bouclé : 465 niches et 193 taxes à supprimer fournissent une source
d'abrogation à toute pièce de la liasse. Le tabac n'est pas le gage par défaut —
**c'est le repli**, pour la seule hypothèse où aucune suppression de même rang
n'est dans la liasse. C'est le comportement de la machine vierge, pas le nôtre.

## Le raisonnement, et les trois erreurs qu'il corrige

**Erreur 1 — croire le tabac par défaut et l'abrogation exceptionnelle.** C'est
exactement l'inverse. Un schéma qui supprime des centaines de prélèvements porte
sa propre source de gage ; aller chercher le tabac quand on a le réservoir sous la
main, c'est gager sur un prétexte alors qu'on a une contrepartie réelle.

**Erreur 2 — croire que les prestations créées sont des charges non gageables.**
Faux sur les trois objets, et chacun pour une raison différente :

- **aide fondamentale** : c'est un crédit d'impôt, donc une perte de recette, donc
  gageable. Elle absorbe les aides sociales, qui se renvoient mutuellement ;
- **indemnité des agents** : mêmes payeurs, mêmes crédits, montant inférieur —
  **c'est une économie**, pas une charge. Rien à gager ;
- **compte d'épargne** : adossé aux vecteurs existants (plan d'épargne retraite,
  plan d'épargne en actions), alimentation progressive. Pas de charge nouvelle.

La leçon générale : **qualifier l'objet avant de chercher son gage.** Une charge
apparente peut être une perte de recette, ou une économie.

**Erreur 3 — reprendre la mécanique générale quand le mandat portait sur la
formulation au cas par cas.** Deux tours perdus. Un mandat de formulation ne
rouvre pas la mécanique.

## Les décisions de fond qui en découlent

| point | décision |
|---|---|
| source de gage | le réservoir du schéma — abrogation de même rang dans la liasse ; tabac en repli seul |
| aide fondamentale | crédit d'impôt, absorbe les aides sociales, renvois mutuels |
| indemnité des agents | économie — ne se gage pas |
| compte d'épargne | principe tiré des vecteurs existants, alimentation progressive |
| impôt sur les sociétés et taxe foncière | entièrement consommés par la refonte, 25,69 + 42,06 = 67,75 Md€ — **ne gagent rien d'autre** |
| phrase d'objectif | partout où l'amendement affiche un solde non nul, à granularité variable |

## Les formules arrêtées

**Gage sur abrogation — forme courante :**
> La perte de recettes résultant pour l'État du I est compensée à due concurrence
> par l'abrogation de l'article [X] du code général des impôts prévue par la
> présente loi.

Variante organismes sociaux : « pour les organismes de sécurité sociale »,
abrogation visée au code de la sécurité sociale.

**Gage de repli :**
> La perte de recettes résultant pour l'État du I est compensée à due concurrence
> par la création d'une taxe additionnelle à l'accise sur les tabacs prévue au
> chapitre IV du titre Ier du livre III du code des impositions sur les biens et
> services.

**Phrase d'objectif, trois degrés de granularité :**
> Le produit résultant du I concourt à la réduction des prélèvements pesant sur les
> revenus d'activité.

> Le produit résultant du I concourt à l'équilibre de la refonte des impositions
> prévue par la présente loi.

> Le produit résultant du I concourt au financement de [objet nommé].

**Corrélation de date :**
> Le I entre en vigueur le [date], à la même date que les dispositions de la
> présente loi portant [objet de la mesure liée].

Jamais un numéro d'amendement, jamais une condition d'adoption.

## L'état de la carte

Validés par défaut, non contestés : les huit liens irréductibles, les cinq liens
d'ordre, les neuf blocs autonomes, les cinq collisions.

Tombée : toute la colonne « forme de gage » du premier état, bâtie sur la mécanique
fausse. **À réécrire sur les formules ci-dessus.** La carte n'est pas versée en
l'état.

## Ce qui reste ouvert

1. **Remontée des économies sur les collectivités : taxe sur la valeur ajoutée ou
   dotation ?** Tant que ce n'est pas arrêté, la taxe foncière unique n'est pas à
   son montant définitif et le bouclage de la refonte reste provisoire.
2. Affectation du degré de la phrase d'objectif par famille de mesures — les trois
   degrés sont posés, la ventilation par bloc n'est pas faite.
3. La date unique du 1er juillet 2027 pour les suppressions sectorielles corrélées
   à la taxe sur la valeur ajoutée.

## 20261002 — organisation-et-deploiement

Trois décisions de l'auteure le 20261002, une borne périmée corrigée, et la
tambouille qui en découle.

## L'ordre des fils passe au fil chef de file — décision de l'auteure

**Tranché : c'est le fil chef de file qui tient l'ordre des travaux, dispatche
les fils et mène les boucles de révision, de relecture et de remise en
cohérence.** L'auteure ne reçoit plus que deux choses : un arbitrage de fond posé
en une ligne, et la pièce déposée à relire.

**Mots de l'auteure** : « il faut que ce soit TOI qui gère tout ça ».

**Ce que la décision révoque.** La règle « l'ordre des lots est de l'auteur »,
portée deux fois à `methode/a_trancher.md` et rappelée au socle des prompts de
fil, **ne vaut plus pour l'ordre**. Ce qui reste intact et ne bouge pas : le fond
est de l'auteure, l'input et l'output sont validés par elle, et un fil de travail
qui rencontre une question de fond l'inscrit et s'arrête.

**Ce que la décision emporte au socle.** La phrase « il ne se donne pas son
successeur » cesse de valoir pour le fil chef de file, qui a désormais pour objet
de le faire. Elle continue de valoir pour tout fil de travail : un fil de
production ne choisit pas le suivant, il rend son état au chef de file.

**Le porteur de l'ordre est `methode/ordre_des_fils.md`**, tenu en dynamique. Le
§ 10 de la passation ne porte plus la table : il y renvoie.

## Le livre est le réservoir d'arguments de fond — décision de l'auteure

**Tranché, et c'est plus que le chantier inscrit ce matin.** Le livre **doit**
être le réservoir d'arguments de fond de la machine. L'exposé s'y puise et
l'habille au cas par cas, plutôt que de réinventer l'argument à chaque
amendement.

**Mots de l'auteure** : « les edm from scratch sont bons, mais pas aussi ciselés
que le travail qu'on a fait pour notre plan ».

**La distinction qui commande le chantier, et elle n'était pas faite.** Le livre
sert deux fois et pas de la même manière :

- **l'argument** — le fond, le raisonnement, l'angle, ce qui fait que la mesure
  se défend. Il vient du livre et **il n'a pas à être sourcé**, parce que ce
  n'est pas une source : c'est une idée ;
- **la citation** — ce que le livre cite lui-même, notes de fin comprises. Elle
  est opposable, nommée et datée, et c'est elle qui s'affiche.

**A-49 reste intact** : le livre ne fait pas source. Il fait argument. La règle
n'a jamais interdit l'argument, et personne ne l'avait lue ainsi.

**Les quatre bornes d'emploi, posées par l'auteure, et elles sont aussi
importantes que le réservoir lui-même :**

1. **Pas de surspécification.** Le réservoir n'est pas un gabarit et n'impose
   aucun plan de phrase.
2. **Naturel et accessible à un lecteur extérieur.** Un exposé qui sent le corpus
   a manqué son lecteur.
3. **Adapté au contexte et proportionné.** La longueur et la force de l'argument
   suivent l'amendement, pas le réservoir.
4. **Source d'inspiration, sur mesure.** On habille au cas par cas ; on ne colle
   pas un bloc.

**Conséquence sur le chantier.** Ce n'est pas une table de citations. C'est un
réservoir d'arguments indexés par mesure et par bloc, avec, pour chacun, la
citation opposable qui le soutient quand elle existe. Le contrôle qui va avec est
négatif, pas positif : **aucun exposé ne reprend un argument mot à mot**, et un
exposé dont deux phrases sont identiques à celles d'un autre est en faute.

## Une borne périmée, recopiée deux fois dans la journée — faute du fil

**`appareil/fragments.py` est au clone depuis le 20260930. L'assemblage des
fragments ne demande aucune session de code** : un fil Cowork qui clone le dépôt
assemble et reverse. La limite inscrite le 20260917 — « un fil qui ne l'a pas ne
peut que déposer » — **a été levée le 20261001**, et mesurée levée.

Le fil 1 l'a pourtant écrite trois fois ce jour : deux fois au fragment de
journal, une fois au § 8 de la passation, où elle était même présentée comme « la
dette qui coûte le plus cher ». **Elle est fausse depuis la veille.**

C'est la deuxième occurrence du même mécanisme en deux jours, après la grille des
portes du domaine. La règle existe déjà et elle n'a pas suffi : *une borne ne se
recopie pas, elle se vérifie au registre.* **Ce qui lui manquait est un geste, et
il est posé ici : la vérification se fait par une recherche au corpus sur le nom
de la pièce, pas par la relecture du document qui porte la borne.** Un document
de méthode ne sait pas qu'il est périmé ; la pièce, elle, est datée.

## Deux autres bornes mesurées périmées, du même coup

**La dette des paquets de dépôt antérieurs est nulle.** Les six paquets que le
registre nomme — `paquet_depot_20260914`, `paquet_depot_20260916`,
`paquet_depot_machine_20260916`, `paquet_depot_confrontation_20260916`,
`paquet_depot_application_20260917`, `paquet_depot_socle_20260917` — ne sont plus
des documents du projet, et les 99 chemins que l'index déclare au dépôt y sont
tous. **Le seul paquet en attente d'application est
`methode/paquet_depot_courroies_20261001.md`.** La section « Dette d'appareil »
d'`a_trancher` est périmée sur ce point.

**`methode/controle_avant_transmission.md` est calibré sur un paquet antérieur**
— il parle de quatre modules et de quatre référentiels. Le millésime 2027 en
porte **cinq et six**. La passe 1 se rejoue sur ce périmètre-là, et le document
se corrige au fil qui monte le paquet.

## Tambouille tranchée par le fil

**Le partage Cowork / session de code est celui que le journal porte déjà et il
ne bouge pas** : Cowork mesure et écrit le paquet, la session de code applique et
pousse. Aucun module ne part au dépôt sans un paquet qui le porte verbatim — la
session de code ne voit pas le coffre.

**La remise en cohérence cesse d'être terminale.** Le fil 8 — carte des
collisions — était en aval des fils 3 à 7. Il devient **récurrent** : une passe
de cohérence après chaque paire de fils de production, et non une seule à la fin.
Une collision vue tard coûte une refabrication ; vue tôt, une correction.

**Le fil chef de file ne produit aucun fond.** Il tient l'ordre, écrit les lignes
de lancement, reçoit les états et déclenche les boucles. Quand il doit produire,
il ouvre un fil.

## 20261002 — place-au-projet-et-portes-plfss

# Arbitrage — la place au projet, les portes du PLFSS, la remontée collectivités

2 octobre 2026, fin de journée.

## 1. Le problème de place, et sa solution structurelle

**Mesure** : la base du projet était à 1 942 558 sur 2 000 000 — 97 % pleine. Un
versement de référentiel a été refusé dans la journée pour cette raison, et le
problème revient à chaque session.

**La cause** : des référentiels volumineux sont versés au projet alors qu'ils sont
soit **reproductibles par script**, soit **déjà au dépôt de droit**. Le projet sert
à ce qu'un fil retrouve une décision et une procédure ; il n'est pas un entrepôt de
données.

**La règle, à tenir** :

- **Ne va au projet** que ce qu'un fil doit *lire* pour décider : méthode,
  arbitrages avec leur raisonnement, passations, livrables rédigés, pièces de
  procédure.
- **Ne va pas au projet** : tout fichier reproductible par un module de l'appareil
  à partir d'une pièce qui fait foi, et tout fichier déjà porté par le dépôt
  `resolution-ib-dev/Resolution-2027`. Ces fichiers vivent au dépôt, dont la taille
  n'est pas bornée, et un fil code les y lit.
- Quand un fil a besoin d'un tel fichier, il le **régénère** ou le **lit au dépôt**.
  Il ne le cherche pas au projet.

**Nettoyage fait** : cinq référentiels `cgi_expert_*` supprimés du projet —
`articles`, `insertions`, `suppressions`, `articles_bouges`,
`parametres_etat_anterieur`. Le fil CGI du 2 octobre les a relevés **byte-conform
au dépôt**. `cgi_expert_parametres.tsv` est conservé au projet : c'est le seul dont
la copie au dépôt divergeait.

## 2. Les portes du PLFSS existent déjà

**Le défaut était de déclaration, pas de production.**
`referentiels/articles_ouverts_plfss2027.tsv` porte l'en-tête, le schéma de
colonnes et l'empreinte de pièce que `portes_ouvertes.py` écrit — même empreinte
que celle relevée sur le PDF du PLFSS par le fil de lecture du 1er octobre. 153
adresses, 22 textes.

**Décision** : le fichier est versé au paquet sous son nom attendu
`portes_ouvertes_plfss2027.tsv`, et le §9 du mode d'emploi est corrigé. Il n'est
pas rejoué depuis le PDF : il est octet pour octet la sortie du module, rejouer ne
changerait que la date du relevé. Le site du budget est refusé par la politique de
sortie réseau, et on ne contourne pas.

**Ce que ça apprend** : avant de déclarer une pièce manquante, chercher si elle
existe **sous un autre nom** — par son empreinte et son schéma de colonnes, pas par
son nom de fichier.

## 3. La remontée des économies sur les collectivités

**Décision : la taxe sur la valeur ajoutée en priorité.** La dotation reste
possible selon les cas ; elle n'est pas écartée, elle est le second choix.

## 4. Une nomenclature interne ne sort jamais vers l'auteur

Les identifiants de mesures et de blocs (M-0xx, B-0xx, et les numéros de mesure de
l'index) sont des repères d'atelier. Une question posée à l'auteur les désigne par
leur objet en clair, jamais par leur numéro. Un arbitrage posé en nomenclature
interne est un arbitrage mal posé, et il ne peut pas être tranché.

## 20261002 — remontee-tva-taxe-fonciere-et-report-education

# Remontée en TVA, nature de la taxe foncière unique, report de l'éducation — 20261002 soir

*Trois arbitrages de l'auteure, rendus sur la pièce des lots de production ordonnés.
Les deux premiers **priment sur le §7 de `methode/carte_liens_irreductibles_20261002.md`**
et ferment le point 1 de son §8. Le troisième ferme le point 7 de « ce qui reste ouvert »
de `livrables/arborescence_mesures_20260928.md`.*

---

## 1. La remontée des économies sur les collectivités se fait entièrement en TVA

**Tranché : toutes les économies en TVA.** La carte portait « TVA en priorité, dotation en
second selon les cas » ; le second terme tombe. Il n'y a pas de partage à calibrer.

**Mots de l'auteure** : « toutes les économies en TVA ».

**Ce que cela ferme.** Le §8.1 de la carte — « part exacte de la remontée collectivités par
TVA, montant de la taxe foncière unique suspendu » — n'a plus d'objet, et pour deux raisons
qui se cumulent : la part est entière, et le point 2 ci-dessous retire à la taxe foncière
tout montant à arrêter. **Le bouclage de la refonte cesse d'être provisoire de ce chef.**

**Erreur que l'arbitrage corrige.** Le fil avait inscrit ce point comme un blocage de
production, alors que ce n'était un blocage que sous l'hypothèse d'un partage à doser.

## 2. La taxe foncière unique est une fusion de principe, pas un rendement calculé

**Tranché.** La taxe foncière unique **récolte les rendements des taxes similaires
supprimées** — c'est une fusion de principe. **Elle ne porte aucun calcul de rendement**,
parce que **son taux est fixé localement**.

**Ce que la loi fait, et rien d'autre :**

1. elle **ouvre une faculté** — la commune fixe son taux ;
2. elle **peut fixer une situation par défaut, avec un calcul**, pour faciliter la vie aux
   maires.

**Ce que cela emporte sur la rédaction.** La pièce n'a pas à produire un montant ni à
attendre qu'un montant soit produit ailleurs. Le dispositif porte la fusion, la faculté de
taux, et au plus un défaut calculé. **Un chiffrage de rendement dans cette pièce serait une
faute de nature, pas une imprécision.** Le potentiel de 90 à 100 Md€ porté par le corpus
reste une matière d'exposé et ne devient jamais un paramètre.

**Reste inchangé** : la fourchette parlementaire encadrant le taux local, la valeur locative
actualisée, et la justification de soutenabilité — ce sont des éléments de dispositif, non
des rendements.

## 3. L'éducation est reportée

**Tranché : plus tard.** Le périmètre du mouvement éducation n'est pas à trancher
maintenant ; le lot ne se prépare pas et ne consomme rien.

## 4. Correction — ce que le point 3 ne disait pas

**Première rédaction de ce fragment, fausse.** Elle tirait du mot de l'auteure accompagnant
le report de l'éducation — « si on arrive déjà à lancer le compte épargne et le bouclier
sanitaire c'est énorme » — une **priorité d'engagement**, et faisait passer ces deux lots
devant la colonne de première partie.

**Ce n'était pas une consigne de priorité.** L'auteure a corrigé le même soir : **la
première partie et la restitution passent devant, sans exception.** Le compte d'épargne
personnel relève de la fenêtre de première partie pour son seul régime fiscal, et le
bouclier sanitaire relève de la loi de financement, dont la fenêtre est distincte. Ni l'un
ni l'autre ne devance une jambe de première partie.

**Erreur de méthode à ne pas refaire** : une remarque de satisfaction sur l'ampleur d'un
objet n'est pas un arbitrage d'ordre. Un ordre d'engagement ne se déduit pas, il se
demande ou il se lit à la règle de l'entonnoir.

## 20261002 — trous-de-droit-et-mentions-a-verifier

# Arbitrage — trous de droit, contournements, mentions « à vérifier » (2 octobre 2026)

## La règle

**Un trou dans l'extrait de droit n'autorise aucune erreur dans la pièce.** Il
autorise un contournement et une mention. Jamais une approximation, jamais une
reconstruction au jugé.

## L'ordre des recours, quand l'extrait ne porte pas l'article

1. **Le texte déposé lui-même**, sur le site de l'Assemblée nationale : le dossier
   législatif porte le texte, ses annexes et, quand elles paraissent, les
   évaluations préalables. Un article créé par le texte en discussion n'a pas de
   colonne « droit en vigueur » — c'est le texte déposé qui fait foi, pas l'extrait.
2. **Le dossier législatif de la loi qui a modifié l'article**, même source :
   il donne la rédaction adoptée.
3. **Le Journal officiel**, pour le texte promulgué.
4. **À défaut seulement**, la mention « à vérifier », et la pièce part quand même.

Un article introuvable à l'extrait n'est donc pas un article introuvable. Il se
cherche ailleurs avant d'être déclaré manquant.

## Où la mention s'écrit

**En note, jamais dans le corps.** Le dispositif et l'exposé sommaire se lisent
comme une pièce achevée : un « à vérifier » dans le corps disqualifie la pièce aux
yeux du lecteur, et il survit au copier-coller. La réserve se porte en note de bas
de page, ou dans la fiche de travail qui accompagne la pièce — pas dans le texte
déposé.

La même règle vaut pour les valeurs reprises d'un millésime antérieur : la mention
« approchant [année], à rejouer » vit dans les notes de travail, jamais dans
l'amendement.

## Ce que ça interdit

- Déduire une rédaction d'un article qu'on n'a pas lu.
- Déclarer un article inexistant au seul vu de l'extrait.
- Laisser « à vérifier » dans un dispositif ou un exposé.

## 20261009 — site-publier-desactive

**`make publier` est désactivé.** *Demandé par l'auteur le 20261009.* Le site
se maintient à la main dans `Site-ETNP/site/` depuis le 20260904 — branche,
pull request vers `main`, fusion ; Vercel déploie. `appareil/generer_site.py`
est resté à septembre et ne connaît ni `videos.html`, ni `livre.html`, ni
`img/` : la cible aurait effacé `site/` du dépôt de publication et l'aurait
remplacé par ce rendu. Elle refuse désormais avec un message ; sa recette reste
dans l'historique git. **Révoque d'A-197** (`arbitrages_archive.md`) le
paragraphe « Rien n'en revient » et sa conséquence d'appareil : le site se
corrige désormais dans son dépôt. Le reste d'A-197 tient — le dépôt du site ne
reçoit ni doctrine, ni référentiel, ni appareil.

## 20261019 — montants-arrondis

**Nos montants sortent toujours arrondis.** *Dit par l'auteur le 20261019* : « toujours
arrondi, je n'ai jamais autorisé de dévier ». Appliqué le jour même à la liasse PLFSS :
114,46 → 114 et 33,38 → 33 (amendement 1), ventilation de l'amendement 2 rebouclée
sur 114 (50, 25, 17, 11, 11 ; 5 et 6 pour la caisse d'amortissement). *Validé par l'auteur le
20261019* : un chiffre qui a une source publique concrète garde sa précision ; nos
montants s'arrondissent à l'entier au-dessus de 10 et à une décimale en dessous, dans
l'unité qui convient (« B c'est bien »). Le dispositif garde ses montants exacts.
Appliqué aux liasses PLF : P2, amendements 1 à 22 (crédits retirés) et 23 ; P1,
amendement 28 (28 696 € → 28 700 €). Les 5,4 Md€ de l'amendement 32 de P2 tiennent déjà
la règle.

## 20261019 — liasse-plfss-amendement-1

**Titre et ouverture de l'exposé de l'amendement 1 de la liasse PLFSS.** *Validé par
l'auteur le 20261019.* Titre : « CSG et CRDS supprimées sur les revenus d'activité : les
économies rendues au salaire net, soit +13 % ». L'exposé nomme les deux sources de la
restitution : les économies du projet de loi de finances, principales, et les
exonérations de cotisations abrogées par l'article, 9 Md€ restitués (tableau de
référence, onglet Manuscrit, ligne 38 ; Cour des comptes, RALFSS 2024, ch. IV). Les
18 Md€ supprimés ne sont pas cités : les 9 Md€ non restitués ont deux usages au
dossier (`livrables/mecanique_gages_restitutions_20260929.md` — aide fondamentale au
circuit C, « Compense suppressions de taxe » à `Flux`), non tranché.


## 20261019 — sieges-prelevements

*Absorption du sas `methode/fragments/arbitrages/20261016-sieges-prelevements.md`,
ouvert par le fil Cowork « sièges des prélèvements » le 20261016 et clos ici.
Seize entrées, titrées et datées, numérotées à l’insertion — les quatorze du fragment, plus les deux arbitrages de l’auteur du 20261019. Trois bornes du
fragment étaient périmées ; chacune est reprise sur la pièce, millésime LEGI
20261016.*

### A-424 — Le défaut des sièges non établis passe de 105 à 5 — 20261016, repris le 20261019

**Tranché.** Le tri portait 105 lignes à `statut_siege = non établi`, recomptées
sur le fichier à l’ouverture du fil du 20261016. Le fil du 20261016 en a laissé
quatorze ; l’arbitrage du 20261019 en requalifie neuf et en laisse **5**.
Le fragment écrivait dix-sept : la borne est fausse et ne se recopie pas. Les
415 autres se répartissent ainsi, chaque groupe portant son propre statut :

| statut inscrit | lignes | ce qu’il dit |
|---|---:|---|
| relevé à l’annexe des ressources affectées PLF 2027 | 51 | la colonne `reference_juridique` de l’annexe, réappariée au contrôle |
| relevé au dépôt de droit, vérifié article par article | 29 | l’article a été rouvert et son texte lu |
| relevé par renvoi exprès, vérifié | 2 | un article du dépôt nomme le texte hors dépôt |
| siège abrogé, relevé au dépôt de droit | 2 | la garantie des matières d’or, et les concessions hydrauliques |
| siège abrogé dans l’article en vigueur, relevé au dépôt de droit | 1 | la subdivision instituante porte « (Abrogé) » |
| sans siège par construction — agrégat de ligne d’état A | 7 | ligne de nomenclature budgétaire, aucun siège requis |
| hors droit national — ressource propre de l’Union européenne | 1 | droits d’importation |
| siège réglementaire — hors du champ du relevé législatif | 3 | l’article existe et porte un R |
| création du PLF — aucun article en vigueur au millésime du relevé | 3 | le siège naîtra à la promulgation |

**Écarté.** Clore le défaut. Les 5 rangs restants sont mesurés vides —
aucun article, législatif ou réglementaire, aux 77 textes du dépôt ; aucune
ligne aux états A portés par le dépôt ; absents de l’annexe des ressources
affectées PLF 2027 et des tableaux d’affectation des lois de finances 2023, 2024
et 2025 :

- Taxe annuelle due par les laboratoires de biologie médicale
- Sommes constatées par les clubs de jeux au titre des "orphelins"
- Taxe sur les émoluments
- Participation des concessionnaires de la liaison fixe Trans-Manche au fonctionnement de la commission intergouvernementale et du comité de sécurité chargés de superviser la construction et l'exploitation de l'ouvrage
- Contributions versées par la SNCF au titre des frais de surveillance et de contrôle des chemins de fer

**Caduc.** La borne « 105 sièges non établis » de `CLAUDE.md`, et la borne
« dix-sept » du fragment.

### A-425 — Les trois qualifications de `nature_ligne`, et un siège ne s’exige que d’une imposition — 20261019

**Tranché.** *Arbitrage de l’auteur du 20261019.* Un rang du tri se qualifie en
trois états, et le relevé du siège suit la qualification : **imposition** quand un
article législatif l’institue, et le siège se relève ; **ligne de nomenclature
budgétaire** quand le libellé n’existe qu’aux états A annexés aux lois de
finances et agrège plusieurs impositions, et aucun siège n’est requis ;
**imposition à siège réglementaire** quand l’article existe et porte un R, et il
se relève en se déclarant hors du champ du relevé législatif.

**Conséquence d’appareil, tranchée par le fil.** `controle_sieges_prelevements.py`
porte une règle **S6** : un siège s’exige de tout rang de
`nature_ligne = imposition`, et de lui seul ; un rang d’imposition sans
`siege_article` est un échec bloquant. Deux statuts valent dispense, parce que
l’absence y est le relevé et non son manque — « création du PLF » et « siège
réglementaire » ; le second passe en signal tant que son article n’est pas
inscrit. Mesure à l’écriture : **402 des 412 rangs d’imposition portent un siège**,
et le contrôle sort cinq échecs.

**Écarté.** Dispenser « non établi ». Un rang mesuré vide doit rester visible et
bloquant : c’est ce qui distingue une qualification non tranchée d’une
qualification rendue.

### A-426 — La majoration au profit du Conseil national des barreaux est supprimée — 20261019

**Tranché.** *Arbitrage de l’auteur du 20261019.* La « Majoration de la taxe sur
les assurances de protection juridique au profit du Conseil national des
barreaux » quitte « maintenu à part » : c’est une **taxe affectée à un ordre
professionnel**, rangée avec les assurances **par son assiette et non par sa
nature**. Dans le vocabulaire de l’onglet `Refonte fiscalité`, le sort retenu est
**« fondu par rattachement »**, impôt absorbant **« Taxe sur la valeur ajoutée »** :
l’assiette 6, la consommation, se rattache à la TVA sans exception au tri, et
« fondu dans l’équilibre » ne sert qu’aux cotisations sociales hors mandat et à la
ligne de la main-d’œuvre. La colonne `complement_de` se vide : elle ne marque que
les lignes d’assiette 6 maintenues à côté de la TVA.

**Conséquence.** Le rang sort des 43 maintenus, qui tombent à 42. Son siège est
relevé au même jour : article 1001, 5° ter, du code général des impôts.

**Écarté.** Lire le maintien dans la colonne « Taxes à supprimer » vide de la ligne
« dont assurances » : cette ligne classe par assiette, et la nature du
prélèvement prime.

### A-427 — Un libellé de ressource porte plusieurs références à l’annexe — 20261016

**Tranché.** L’annexe des ressources affectées compte 293 lignes pour 215 libellés
distincts : un même libellé y revient avec des références juridiques différentes.
Elles s’inscrivent **toutes**, jointes par « ; », et le contrôle compare les deux
**ensembles**, jamais les deux chaînes.

**Écarté.** Comparer la chaîne entière à une référence unique : cela a fait quatre
faux au premier jeu du contrôle, le jour même.

### A-428 — Un chapitre entier du code général des impôts peut être éteint sous une recette vivante — 20261016

**Tranché.** La ligne « Garantie des matières d’or et d’argent » figurait au tri
sans siège. Ce n’est pas un trou : le chapitre II du titre III de la première
partie du livre premier du code général des impôts est éteint — **23 de ses 25
articles sont `ABROGE` avec effet au 1er juillet 2025**, seuls les articles 522 et
524, titres légaux et poinçons, restent applicables en abrogation différée, et
aucun article de perception ne s’applique. **Un siège éteint se relève et
s’inscrit ; il ne se laisse pas en blanc.**

### A-429 — Un agrégat de ligne d’état A n’a pas de siège, et le chercher est une faute de catégorie — 20261016

**Tranché.** Une colonne **`nature_ligne`** distingue `imposition`, `agrégat` et
`ressource propre de l’Union`. Au 20261016 quatre lignes n’étaient pas des
impositions — trois agrégats de l’état A et les droits d’importation. Au 20261019
elles sont **7 agrégats et une ressource propre**.

**Écarté.** Chercher un siège à un agrégat. Le fil l’a fait pour les quatre avant
de poser la distinction ; c’est du temps perdu deux fois.

### A-430 — L’évaluation des voies et moyens, tome I, ne porte aucune base juridique — 20261016

**Tranché, relevé sur pièce.** Les notices de ligne du tome I se limitent à trois
volets — retour sur l’exécution, révision, évaluation. Aucune rubrique de textes
de référence. **Le tome I ne sert pas à relever un siège** ; seule son annexe 2,
les taxes affectées, porte une colonne juridique. La borne s’écrit pour qu’aucun
fil ne rouvre le document dans ce but.

### A-431 — Les statuts des établissements rendent les sièges que les référentiels n’ont pas — 20261016

**Tranché.** Là où le libellé ne s’apparie nulle part, l’article qui énumère les
ressources de l’organisme bénéficiaire le donne — la contribution de la Caisse des
dépôts à l’article L. 518-16 du code monétaire et financier, les trois
contributions des employeurs de main-d’œuvre étrangère à l’article L. 436-10 du
code de l’entrée et du séjour des étrangers.

**Étendu le 20261019.** Un tableau d’affectation de loi de finances rend la même
chose par renvoi exprès : la contribution annuelle au profit de l’Institut de
radioprotection et de sûreté nucléaire est nommée à la colonne A du tableau de
l’article 156 de la loi n° 2023-1322 du 29 décembre 2023, qui désigne l’article 96
de la loi n° 2010-1658 du 29 décembre 2010 de finances rectificative pour 2010.
Le texte d’institution reste hors dépôt ; le renvoi fait preuve de l’adresse.

### A-432 — L’extrait du code général des impôts n’est pas le code — 20261016, recompté le 20261019

**Tranché, mesuré.** `data/cgi.jsonl.gz` porte **2584 articles distincts**, dont
**2408 applicables**, sur deux livres seulement. Vingt-neuf plages de huit numéros
ou plus y manquent, dont **901 à 952**, qui est la matière des droits de timbre.
**« Absent de l’extrait » ne vaut donc pas abrogation.**

**Repris le 20261019.** Le fragment en tirait quatre lignes restées non établies
pour cette seule raison. Trois d’entre elles — timbre unique, actes et écrits
assujettis au timbre de dimension, droits sur les actes judiciaires et
extrajudiciaires — sont des **lignes de nomenclature budgétaire** de l’état A,
respectivement 1721, 1723 et 1712, et ne demandent aucun siège. **Une seule reste
non établie à ce titre, la taxe sur les émoluments.** Le défaut est au dépôt, non
au classeur.

### A-433 — Un grep sur un mot n’est pas une mesure, et un outil de chasse doit le dire — 20261016

**Tranché.** `appareil/chasse_siege.py` **ne rend que des candidats** et le dit à
chaque sortie : un siège ne s’inscrit qu’après réouverture de l’article par
`droit.article` et lecture de son texte. Deux règles mécaniques en sortent :
l’applicabilité se lit à `droit.applicable` et **jamais à l’état** — un article
`ABROGE_DIFF` s’applique aujourd’hui ; et le classement des candidats se fait **par
longueur de texte croissante**, un article d’institution étant court quand un état
A fait deux cent mille signes.

**Écarté.** Le tri des candidats par mots d’institution : essayé, il remonte du
bruit.

### A-434 — L’écart « 420 rangs contre 438 au manifeste » est une borne recopiée, expliquée depuis le 20260902 — 20261016

**Tranché.** Le § 5 de `reference/nomenclature_prelevements_ifrap.md`, daté du
20260902, relève déjà que la pièce de la Fondation IFRAP **annonce 438
prélèvements** à ses pages 3 et 5 et que **ses tables en publient 421** — 302 taxes
et impôts pour 303 annoncés, 73 cotisations pour 89, 46 contributions pour 46.
**L’écart de 16 porte sur les cotisations**, il n’est pas un artefact d’extraction
et il n’est pas résolu dans la source. Règle de diffusion : citer 438 en renvoyant
à la pièce, 421 en renvoyant au référentiel, **jamais l’un pour l’autre**.

**Caduc.** La mention « écart non expliqué » de `CLAUDE.md` et de la passation du
15 octobre. C’est le sixième garde-fou en situation : une borne écrite à un
document de méthode s’est recopiée sans être vérifiée à la pièce, et elle a
traversé deux documents en qualifiant d’inexpliqué ce qui était documenté depuis
six semaines.

### A-435 — Le 420 du tri n’est pas le 421 de la liste IFRAP moins un doublon — 20261016

**Tranché, mesuré.** `referentiels/prelevements_ifrap.tsv` porte 421 lignes pour
**420 libellés distincts** : les lignes 162 et 168, page 14, reprennent le même
prélèvement, la seconde avec un point final. Le doublon est dans la source et
l’extraction l’a fidèlement rendu ; il est **distinct** du doublon de pages 17 et
18 que la digestion signale déjà. **L’égalité 420 = 421 − 1 est fortuite** et ne
vaut pas rapprochement.

### A-436 — Le rapprochement IFRAP est fermé, et le compte de 99 appariements était faux — 20261016

**Tranché.** La colonne `libelle_ifrap` de
`referentiels/prelevements_forces_20260930.tsv` **porte des cellules à plusieurs
valeurs, jointes par « ; »** : un rang du tri absorbe plusieurs lignes de la liste —
versement mobilité et ses deux additionnels, redevances de l’eau, taxes spéciales
d’équipement, taxes d’immatriculation. Vingt-trois cellules sont dans ce cas. Une
jointure qui n’éclate pas la cellule rend **65 lignes orphelines et 24 déclarations
introuvables, toutes fausses** : c’est l’état dans lequel le fil a d’abord annoncé
« 99 décisions d’appariement à prendre ». Après éclatement : **420 libellés couverts
sur 420, 0 orpheline**, et 14 rangs d’une autre origine, qui la portent en colonne
`origine`. Une seule correction a été nécessaire, le libellé IFRAP de la
**TIRUERT**, déclaré sans son suffixe « (remplace la TGAP carburants fossiles) ».

**Caduc.** Le « 99 décisions d’appariement » annoncé le matin même, et le défaut
« le tri n’est pas adossé à sa liste ». Le rapprochement est contrôlé par la règle
R de `appareil/controle_sieges_prelevements.py`.

### A-437 — Les rangs sans rendement ne se comblent pas au dépôt — 20261016, recompté le 20261019

**Tranché, mesuré source par source.** L’annexe des ressources affectées PLF 2027
remplit **2 rangs** — impôt sur les spectacles, jeux et divertissements, 334,0 M€,
et taxe annuelle sur les locaux à usage de bureaux, 21,9 M€ ; l’état A du texte
déposé, 163 lignes extraites pour 474,2 Md€, **0 rang** ; la liste IFRAP **0**, ses
trois colonnes étant `categorie`, `libelle` et `page`. **Le compte tombe de 188 à
186**, recompté sur le tri à l’écriture ; le fragment écrivait 188, et cette borne
ne se recopie pas.

**Écarté.** Combler les 186 restants au dépôt. Pour 179 d’entre eux ce sont des
lignes que seule la liste IFRAP porte — des prélèvements trop petits pour être
ligne d’état A et non affectés sous plafond, donc absents de l’annexe. **Les
combler demande une source extérieure au dépôt** : ce n’est pas un travail de
relevé, c’est une acquisition de données, et elle appelle un arbitrage sur la
source à retenir.

*Relevé de passage, non versé* : l’état A du texte déposé s’extrait proprement du
socle — 163 lignes, intitulé et évaluation 2027, total 474,2 Md€. Aucun mandat ne
nomme cette table ; elle n’est donc pas écrite.

### A-438 — Un outil du chantier doit tourner dans les deux dispositions, et le dépôt n’est pas l’atelier — 20261016

**Tranché, relevé par le fil claude.ai/code au versement.** Le contrôle des sièges
et sa règle de `make controle` cherchaient le dépôt de droit sous
`chantier/depot/` — la disposition de l’atelier. Dans le dépôt, le chantier est
sous `chantier/` et le droit est à la racine, **un cran au-dessus**. Le contrôle ne
trouvait rien, sautait, et se comptait en règle sautée : un versement vert qui ne
contrôlait rien. `appareil/chasse_siege.py` résout désormais le dépôt sur trois
voies — `depot/`, le dossier parent, `droit/` — et échoue en les nommant toutes.
**Un module d’appareil qui lit le dépôt de droit ne présume jamais de sa place ;
il le cherche, et il dit où il a cherché.**

### A-439 — Les trois codes manquants entrent par l’intitulé, non par l’identifiant — 20261016, repris le 20261019

**Tranché.** `codes.json` a reçu le code de la sécurité intérieure, le code de la
route et le code des postes et des communications électroniques. **Les trois
prennent la voie de l’intitulé** : un identifiant relevé ailleurs qu’à l’archive
n’est pas un relevé, et la voie de l’intitulé résout dans l’archive elle-même et
échoue en nommant le texte introuvable. Le nom court `cpce` étant déjà porté par
le code des procédures civiles d’exécution, celui des postes prend `postes`.

**Repris sur la pièce le 20261019.** Le fragment annonçait « de 70 à 73 entrées »
puis « 77 textes au lieu de 74 » : les deux comptes ne se suivent pas. Mesure à
l’écriture — `codes.json` porte **73 entrées**, `droit.py etat` en rend autant, et
`data/` porte **77 fichiers**, les 4 derniers n’étant pas déclarés au
référentiel : `lf2006`, `lf2012`, `lf2020`, `lolf`. La borne qui vaut est
**73 textes déclarés pour 77 fichiers portés**.

**Repris aussi sur le tri.** Le fragment écrivait que les trois codes ferment
trois lignes. Mesure : ils en ferment **deux** — la redevance pour examen du code
de la route, à l’article R. 221-3-3 du code de la route, siège réglementaire, et
les taxes sur les stations et liaisons radioélectriques privées, qui se
requalifient en ligne de nomenclature 1782. **Les « orphelins » des clubs de jeux
restent non établis** : le code de la sécurité intérieure ne porte aucun article
qui les institue, et les clubs de jeux tiennent du V de l’article 34 de la loi
n° 2017-257, hors dépôt.

### A-440 — Les cinq sièges restés non établis passent à n.d., et le point est clos — 20261019

**Tranché.** *Arbitrage de l’auteur du 20261019.* Les cinq rangs d’imposition
restés sans siège après A-424 portent désormais `statut_siege = n.d.` au tri,
avec en observation « siège n.d. — arbitrage de l’auteur du 20261019, point
clos ». `nature_ligne` reste `imposition` ; les sorts, les rendements et les
415 autres rangs ne bougent pas. Les cinq rangs sont, au fichier
`referentiels/sort_prelevements_20261015.tsv` :

- ligne 191 — Taxe annuelle due par les laboratoires de biologie médicale
- ligne 291 — Sommes constatées par les clubs de jeux au titre des « orphelins »
- ligne 369 — Taxe sur les émoluments
- ligne 388 — Participation des concessionnaires de la liaison fixe Trans-Manche
- ligne 407 — Contributions versées par la SNCF au titre des frais de surveillance et de contrôle des chemins de fer

**Conséquence d’appareil.** La règle S6 de
`appareil/controle_sieges_prelevements.py` compte « n.d. » parmi les absences
déclarées, comme « création du PLF » et « siège réglementaire » : le rang sort
en **signal**, jamais en échec. Mesure à l’écriture : 0 rang « non établi »,
S6 402/412, les dix rangs d’imposition sans siège se répartissant en 5 n.d.,
3 créations du PLF et 2 sièges réglementaires non relevés ; le contrôle sort
**0 échec et 10 signaux**, dont 5 S6 n.d. Un rang remis à « non établi » échoue
toujours — éprouvé sur la ligne 191.

**Caduc.** L’« Écarté. Clore le défaut » d’A-424, et la qualification « non
tranchée » des cinq rangs. **Aucun fil ne rouvre ce point** : un siège trouvé
plus tard pour l’un de ces rangs n’entre que par un arbitrage nouveau de
l’auteur.

## 20261029 — registre-penal

*Fil de réconciliation du 20261029, absorption des sas de la révision pénale
inscrits à `methode/sas.md` les 20261027 et 20261028. Entrée titrée et datée,
sans numéro — A-282 : le numéro se donne à l'insertion. Renvoi, sans recopie
d'aucune ligne du registre propre.*

### Le registre pénal fait foi pour la révision pénale — 20261029

**Tranché.** La révision pénale tient ses arbitrages à un registre propre,
`revision/registre_arbitrages_penal.md`, **sections 1 à 11**, et la section 12
est à venir. **Le registre pénal fait foi pour la révision pénale** : un
arbitrage de cette matière se lit et s'écrit là, une ligne numérotée par
arbitrage (`1.1` à `11.6`), avec son statut. Ce registre-ci n'en porte que le
renvoi.

**Compte relevé le 20261029 sur le fichier** : 493 lignes numérotées aux
sections 1 à 11, dont **8 validées** par l'auteur (section 1 : quatre le
20261020, quatre le 20261023), **484 déléguées** — tranchées par Claude sur la
délégation du 20261027, « décide et tiens les comptes », révocables et soumises
à confirmation dans le dossier de relecture — et **1 marquée « fait »** (8.1,
une correction de référence). Parmi les 484 déléguées, quatre portent « fait
20261027 », quatre « obligation », et une (3.1) porte la validation de ses deux
premières exceptions le 20261023.

**Écarté.** Recopier les lignes du registre pénal ici : deux registres d'une
même décision divergent au premier changement.

**Caduc.** Rien. Les arbitrages par défaut de la passe 2
(`revision/arbitrages_passe2.md`) sont repris au registre pénal, qui le dit en
tête.

## 20261103 — tri-porte

*Fil de production du 20261103 : vérification du tri des prélèvements, relecture
des annexes, porteurs des liasses. Entrées titrées et datées, sans numéro —
A-282 : le numéro se donne à l’insertion.*

### Les six devenirs d’un prélèvement — 20261103

**Validé.** *Arbitrage de l’auteur des 20261102 et 20261103.* Rien n’est
supprimé sec : tout prélèvement a un rendement, donc une contrepartie. Il n’existe
que six devenirs :

| devenir | définition |
|---|---|
| grand impôt conservé | impôt sur le revenu, impôt sur les sociétés, TVA, taxe foncière |
| remplacé par un grand impôt | il disparaît, un impôt précis en reprend le produit (sort « fondu par rattachement » du tri) |
| fondu dans l’équilibre des quatre grands impôts | il disparaît, son produit est repris par les hausses d’équilibre du schéma (colonne K de l’onglet « Refonte fiscalité ») : taxes sur la masse salariale, taxe sur les remontées mécaniques, redevance de ski de fond |
| conservé en complément | il demeure à côté du grand impôt qu’il prolonge (blocs ci-dessous) |
| à fusionner | les 82 cotisations sociales ; schéma non explicité, en suspens ; ni « rendues » ni « versées au compte épargne » |
| recette non fiscale | ce n’est pas un prélèvement obligatoire |

**Blocs « conservé en complément ».** Accise (sur-TVA) : énergie, tabac, alcool.
Simili TVA : activités sans TVA — taxe sur les conventions d’assurance, forfait
social, CSA, prélèvement du fonds Barnier (rebudgétisé). Taxe de séjour unique
(L. 2333-26 CGCT), où se fondent les taxes additionnelles départementale,
régionale d’Île-de-France et des articles L. 4332-4 à 6. Fonds de garantie :
assurances obligatoires (L. 421-1 C. assur.), terrorisme (L. 422-1), calamités
agricoles (1635 bis A CGI), à restituer dans la réforme des régimes, comme
l’agriculture. Fiscalité outre-mer. Union européenne.

**Assiette « propriété et droits d’usage », ventilée par qui paie.** Une
entreprise, pour son activité (locaux d’activité, contrôles sanitaires, frais de
contrôle, domaine public et fréquences, propriété industrielle, VTC,
phytosanitaires, cinéma, garantie de l’or) : impôt sur les sociétés. Un
particulier, pour un acte (timbres, plaidoirie, actes civils et judiciaires,
émoluments, chasse, vie étudiante) : impôt sur le revenu. Le patrimoine et
l’action locale : taxe foncière.

**Niches.** Cinq devenirs : supprimée, gain restitué · supprimée en trois ans,
gain restitué · fondue dans l’aide fondamentale (et non dans un « crédit
d’impôt ») · fiscalité outre-mer · déjà éteinte.

**Caduc.** Le sort « maintenu à part » des rangs 293 (remontées mécaniques) et
295 (ski de fond), et toute imputation des cotisations sociales à un compte
épargne ou à une restitution.

### La CSG et la CRDS restent remplacées par l’impôt sur le revenu — 20261103

**Validé.** *Arbitrage de l’auteur du 20261103.* La CSG et la CRDS restent au
sort du tri, remplacées par l’impôt sur le revenu : le taux unique de 23 % se
calcule sur une assiette qui intègre la leur (formule K50 de l’onglet
« Refonte fiscalité »). La restitution sur la fiche de paie et le compte
épargne personnel sont des perspectives : elles se mentionnent en présentation,
jamais comme devenir d’un prélèvement.

### Six sièges complétés, à confirmer sur LEGI — 20261103

**Validé, sous réserve de confirmation sur pièce.** *Relevé de l’auteur du
20261103.* Taxe sur les holdings patrimoniales : art. 235 ter C CGI. Taxe
« petit colis » : art. 82 de la loi n° 2026-103. Certificats d’obtention
végétale : R. 623-30-1 à R. 623-35 CPI, arrêté du 8 janvier 2026. Certification
phytosanitaire à l’export : L. 251-17-1 CRPM, arrêté du 5 août 1992. Droits
d’importation : règlement (UE) n° 952/2013. CRDS sur les revenus d’activité :
art. 14 de l’ordonnance n° 96-50.

*Confirmation au dépôt de droit, millésime LEGI 20261031, version applicable au
1er juillet 2027* : 235 ter C CGI confirmé (LEGIARTI000053542687, « taxe sur
les actifs non professionnels détenus par les sociétés »). L. 251-17-1 CRPM
confirmé (LEGIARTI000053151806, en vigueur au 1er janvier 2027 : documents et
contrôles officiels liés à la circulation des végétaux). La loi n° 2026-103, le
code de la propriété intellectuelle, le règlement n° 952/2013 et l’ordonnance
n° 96-50 ne sont pas au dépôt de droit : ces quatre sièges ne se confirment pas
d’ici.

### Un prélèvement n’est « porté » que par un dispositif qui le fait disparaître — 20261103

**Tranché** (tambouille de vérification, révocable). Verdicts de la table de
vérification : **A** porté — un alinéa abroge le siège, ou en réécrit le tarif
lorsque le devenir est partiel au schéma ; **B** porté par une clause — une
clause générale l’atteint juridiquement ; **C** non porté ; **S** sans objet — le
droit en vigueur l’a déjà abrogé. **Le plafond à zéro de l’amendement P1 n° 24
ne porte pas un prélèvement** : il ramène le produit au budget et laisse
l’imposition. **La dissolution d’un affectataire (P2 n° 25) ne porte pas sa
ressource** : son II, A, en transfère la perception au ministre. **Le I de la
clause générale (P1 n° 1) n’atteint aucun prélèvement** : il ne vise que les
avantages fiscaux ; son III peut, lui, abroger nommément un siège.

**Écarté.** Compter comme porté un rang dont un alinéa ne fait que citer le
siège sans l’abroger, ou dont seule la ligne de l’article 42 est visée.

### Un siège se lit sur la version applicable au 1er juillet 2027 — 20261103

**Tranché.** Les marches de la refonte commencent le 1er juillet 2027. Un siège
ou un visa se contrôle sur la version LEGI applicable à cette date, et non au
jour de la vérification : la recodification de la TVA au CIBS au 1er janvier
2027 et plusieurs abrogations différées (art. 232 CGI) changent la réponse.

### Le tri du 20261103 : retraits, fusion, sièges et rendements corrigés — 20261103

**Tranché sur mandat de l’auteur (§ 5.3 du mandat du 20261103).** Retiré : la taxe
sur les papiers graphiques (rang 270), aucune imposition de ce nom au CGI ni au
CIBS en vigueur (LEGI 20261031, qui intègre la LFI 2026). Fusionné : la « taxe sur
les primes d’assurances » (rang 279) dans la taxe sur les conventions d’assurance
(rang 272), même article 991 CGI. Corrigés à l’état A, évaluation initiale 2026 :
CDHR 650,0 ; contribution exceptionnelle 7 300,0 ; CVAE 4 041,3 ; petit colis
400,0 ; autres taxes 983,2 (agrégat, à éclater). Remontées mécaniques et ski de
fond : « fondu dans l’équilibre ».

**Proposé** (jugements de fait, à valider). Onze sièges corrigés sur pièce, le
siège d’origine gardé en colonne `siege_article` pour le contrôle S1 : AGS
L. 3253-18 C. trav. ; plaidoirie L. 652-6 et L. 652-7 CSS ; cotisation
subsidiaire maladie L. 380-2 CSS ; redevances eau DOM L. 213-14-1 et -2 C. env. ;
L. 138-19-8 CSS (rang 155) ; taxe d’aménagement 1635 quater A CGI ; TGAP 299 CGI ;
taxe d’aéroport L. 422-13 s. CIBS ; dialogue social L. 2135-15-1 C. trav. ; CURPS
L. 4031-4 CSP. Seize rangs ajoutés depuis l’annexe des ressources affectées 2027
et le contrôle inverse, dont six qualifiés « recette non fiscale » (droits de
port, redevances domaniales, majoration SRU, contributions des collectivités à
l’ONF). Ventilation « qui paie » appliquée hors annexe A à 28 rangs de
l’assiette « propriété et droits d’usage » (16 à l’IS, 12 à l’IR), déduite de la
règle du 20261103.

**Écarté.** Appliquer un millésime avant l’arbitrage de l’auteur : le tri garde la
prévision 2026 du PLF 2026 et porte la prévision révisée du PLF 2027 en colonne
d’attente.

### Cinq amendements nouveaux, en projet — 20261103

**Proposé.** PLF 1re partie n° 35 (suppression de l’article 15), n° 36 (28
impositions d’État), n° 37 (18 impositions locales), n° 38 (13 taxes affectées
hors CGI), PLFSS n° 9 (18 contributions sociales). Versés aux liasses
`LIASSE_PLF_P1.md` (lot VI) et `LIASSE_PLFSS.md`, fiches sous `P1/tri_*` et
`SS/tri_09_*`, marqués « non déposables en l’état ». Les PDF et docx publiés du
site ne sont pas régénérés : aucune publication sans l’auteur.

### Réponses de l’auteur aux dix questions du tri — 20261103

**Validé.** *Arbitrage de l’auteur du 20261103, réponse au § 4 du rapport.*

- **Cotisations sociales** : le schéma de fusion des 82 cotisations vient dans une liasse **ultérieure**.
- **Redevances** : « en R ». Lu comme : elles restent remplacées, leur suppression passe **par la voie réglementaire** (décret), conformément à la règle du 20260930 « par défaut, supprimer et fondre ». Onze rangs portent « voie réglementaire » au tri, dont trois redevances ajoutées depuis l’annexe 2027 (droits de port, redevance domaniale des autoroutes, substances du plateau continental). *Lecture à confirmer si « R » désignait la recette non fiscale.*
- **Retenues à la source sur non-résidents (133, 134) et exit tax (140)** : grand impôt conservé, modalités de l’impôt sur le revenu.
- **Pilier 2 (146) et taxe « petit colis » (196)** : conservés en complément, bloc Union européenne.
- **Taxe aurifère de Guyane (168)** : bloc fiscalité outre-mer, **retirée du n° 25**, qui passe à cinquante-six impositions.
- **Prélèvement de l’ANCOLS (119)** : supprimé par construction — la PEEC abrogée par le n° 25, I, 5°, le prélèvement sur ses ressources disparaît.
- **Prélèvements sociaux sur le capital** : le schéma est arrêté — prélèvement forfaitaire de 30 % « total recomposé », rédaction harmonisée (n° 20, arbitrage du 20261007) ; les gages sont circonstanciels. **Conséquence** : le prélèvement de solidarité (235 ter) sort du n° 36, l’articulation restant portée par la pièce D, et les rangs 86 à 93 sont portés par le n° 20.
- **Caisse des dépôts (147)** : assujettie à l’impôt sur les sociétés — n° 36, III.
- **Stocks stratégiques pétroliers (380)** : statu quo, conservés.
- **Millésime** : réponse « oui » à une question à deux branches. **Non appliqué** : le tri garde la prévision 2026 du PLF 2026, la révisée du PLF 2027 en colonne d’attente.

### Les niches de TVA sont portées — correction du 20261103

**Tranché.** Le rapport du matin donnait « 38 niches de TVA exclues par le II, 4° ». C’est faux : le rapprochement s’est fait sur les articles 278 à 298 du CGI, recodifiés au CIBS au 1er janvier 2027. **28 taux réduits** sont portés par le n° 21 (trois taux réduits portés à 20 %, marches de 2028 à 2030) et par le III du n° 1 pour les lignes nommées du CIBS ; **10 exonérations et régimes** sont atteints par le I, sous réserve du II, 3°. Écart relevé : les exposés des n° 22 et 25 datent la fin des taux réduits au 1er juillet 2027, le dispositif du n° 21 au 1er juillet 2028.

### Guyane, IS, calendrier, passage au fil machine — 20261103

**Validé.** *Arbitrage de l’auteur du 20261103, second tour.*

- **Taxe aurifère de Guyane (168)** : « si c’était pour une affectation on supprime ». La taxe est perçue au profit de la région et d’un organisme (1599 quinquies B, I) : elle reste **supprimée par le P1 n° 25**, rétabli à cinquante-sept impositions, la fiche 4.2 B identique à l’octet à sa version antérieure. **Caduc** : la ligne « retirée du n° 25 » de l’entrée précédente.
- **IS** : extinction de la contribution exceptionnelle (n° 35) et assujettissement de la Caisse des dépôts (n° 36, III) en même temps que les niches et le taux unique : validé.
- **Calendrier** : un report à 2028 sans bonne raison ne tient pas. Relevé des suppressions nouvelles contre les objets comparables : `livrables/tri_prelevements/calendrier_suppressions_nouvelles.md`.
- **Vérification et consolidation confiées à un fil machine** : mandat `methode/prompt_fil_machine_tri_porte.md`.

## 20261103 — fil machine, vérification des amendements du tri

*Fil de production du 20261103, mandat `methode/prompt_fil_machine_tri_porte.md`. Entrées titrées et datées, sans numéro — A-282.*

### Une abrogation partielle ne porte un prélèvement que si la subdivision abrogée l’institue — 20261103

**Tranché** (tambouille de vérification, révocable). Abroger le VI de L. 253-8-2 CRPM, qui n’est que l’affectation, laissait la taxe ; abroger le seul I de L. 5141-8 CSP laissait la taxe annuelle du II (rang 390). Les deux articles s’abrogent en entier. Corollaire tenu : avant d’écrire « le X de l’article », lire ce que X institue.

### Le gage des amendements du tri : circuit B, majoration de l’IS — 20261103

**Tranché** (forme, révocable), sur le registre des sources de gage, § V : une pièce du circuit B (refonte fiscale) se gage sur la majoration de l’impôt sur les sociétés, variable de solde. Les n° 36 à 38 gardent cette forme ; la part des collectivités du n° 37 se gage sur la DGF (forme du P1 n° 25, V) ; le PLFSS n° 9 prend la forme de la liasse de financement (PLFSS n° 3, V : contributions de L. 136-6 et L. 136-7), la frontière de véhicule interdisant l’IS. **Écart connu** : `69_CONTROLE_doctrine.py`, écrit pour la machine livrée aux tiers, ne connaît pas le circuit B et sort en échec sur ces pièces. **Écarté** : la formule tabac, passée un temps par ce fil, qui n’est que le repli (arbitrage du 20261002, mécanique de gage par abrogation). La perte des affectataires tiers n’est pas couverte par la forme : elle se déclare.

### Date d’une contribution assise sur l’année : moitié de l’assiette 2027 — 20261103

**Validé** par la consigne de l’auteur du 20261103 (« un report sans bonne raison ne tient pas »). Pour les contributions assises sur un montant de l’année civile et sans fait générateur au 1er janvier ni seuil annuel, la suppression au 1er juillet 2027 laisse due, au titre de 2027, la moitié de l’assiette annuelle. Même principe que le prorata des taxes sur les véhicules (P1 n° 36, IV, A). La C3S (fait générateur au 1er janvier) et les contributions à seuil annuel restent dues pour 2027 entier.

### Une citation « du même code » ne se résout pas mécaniquement — 20261103

**Tranché.** `verifier_fond.py` résout « du même code » sur le dernier code nommé avant la citation. Quand l’article citant ne nomme aucun code avant (L. 112-11-1 du code du sport, dont le 1° est abrogé), le renvoi échappe au relevé : il s’ajoute à la main et se déclare.

### Lecteur de droit : deux versions applicables à la même date — 20261103

**Signal** (appareil partagé, non modifié). `droit.article()` rend la version de date de début la plus récente ; à égalité (1613 quater CGI au 1er janvier 2027 : `MODIFIE_MORT_NE` et `VIGUEUR_DIFF`), il peut rendre la version morte-née. À corriger dans `droit.py` par le fil qui tient le dépôt : écarter `MODIFIE_MORT_NE` d’abord.

### Les questions du fil machine, closes sur les réponses déjà rendues — 20261105

**Validé** (relevé des réponses de l’auteur, « j’ai déjà répondu à tout », 20261105).

- **Article 15 entier** : la contribution maritime rétablie tombe avec lui — « pas de prélèvement nouveau » et extinction de la contribution exceptionnelle avec les niches (20261103, second tour).
- **Moitié d’assiette 2027** pour les contributions assises sur l’année : consigne du calendrier du 20261103.
- **Missions privées de leur ressource** (garantie des salaires, unions de professionnels de santé, fonds des victimes de pesticides, fonds handicap de la fonction publique) : le produit est repris par l’impôt et la dépense passe au vote, budget général ou fermeture au P2 n° 25 — « ce que finance l’impôt, c’est au Parlement de le décider », devenir « fondu dans l’équilibre » du tri.
- **TVA** : calendrier arrêté le 20261005 (P1 n° 21 : 1er juillet 2028, puis 2029 et 2030 pour l’alimentation). Les exposés des n° 22 et 25 sont corrigés : la date du 1er juillet 2027 y est celle du taux unique de l’impôt sur les sociétés.
- **ANCOLS** : « supprimé par construction » — le montant nul à défaut d’arrêté du n° 25, II, B et l’abrogation de la PEEC suffisent.

## 20261106 — fil code, droits de mutation et abrogations

*Fil de production du 20261106. Entrées titrées et datées, sans numéro — A-282.*

### Les abrogations du tri rendues exactes au droit applicable — 20261106

**Validé** (« abrogations correctes tant qu’on y a », auteur, 20261106).

- **P1 n° 36, I, 3°** : les I et II de l’article 138 de la loi n° 2019-486 (prélèvements sur les loteries de la Française des jeux) sont abrogés. Le rang 280 (3 241 M€) passe de non porté à porté (I, 1° et 3°).
- **P1 n° 38, I, 9°** : l’article 96 de la loi n° 2010-1658 (contribution à l’IRSN), abrogé au 1er janvier 2026, est retiré. Le rang 170 passe à « sans objet : déjà abrogé » ; le n° 38 vise douze impositions.
- Les cinq pièces restent en projet. Preuve par réapplication : toutes les adresses existent au 1er juillet 2027, millésime LEGI 20261105.

### Droits de mutation : le tri porte la part conservée par le P1 n° 19 — 20261106

**Validé** (« il faut corriger », auteur, 20261106). Le P1 n° 19 ne supprime pas les droits de mutation : il les ramène à 1 % et 3 % au profit de l’État, acompte de l’impôt sur le revenu ou sur les sociétés. Le tri comptait leur suppression entière. Il porte désormais une colonne `part_conservee_2026_M` : 6 000 M€ pour les DMTG (H42 : 0,03 × 300 − 3) et 5 050 M€ pour les DMTO (H41 : C41/2 − 3,5), répartis au prorata du rendement 2026 des rangs de chaque ligne du schéma. Le devenir reste « remplacé par un grand impôt » ; le classeur exportable dit « droit ramené à 1 % et 3 % » et donne la part conservée.

**Tranché** (tambouille, révocable) : la répartition au prorata. Le compte des prélèvements (434) ne change pas.

## 20261109 — fil code, intégration des amendements du tri

### Les amendements du tri rejoignent les amendements existants de même objet — 20261109

**Validé** (« ok intègre, mets en cohérence », auteur, 20261109). Les P1 n° 36, 37 et 38 du 20261103 doublaient des amendements existants placés au même endroit du texte. Ils y sont intégrés :

- n° 36, I et II → **n° 22** (après l’art. 19), I, 4° à 7°, et II, 3° : quarante-huit impositions d’État ; les taxes sur les véhicules et les fréquences restent dues pour 2027 au seul premier semestre (III, A) ;
- n° 36, III → **n° 23** (après l’art. 32), III : la Caisse des dépôts à l’impôt sur les sociétés, aux mêmes exercices que le taux unique ;
- n° 37 → **n° 29** (après l’art. 27), III bis : dix-huit impositions locales, calendrier et compensation par la DGF repris au V et au VIII ;
- n° 38 → **n° 25** (après l’art. 42), I, 8° et 10° à 17° : soixante-neuf impositions affectées, les trois taxes annuelles dues une dernière fois au titre de 2027 (III, A).

Restent seuls le **P1 n° 35** (suppression de l’art. 15) et le **PLFSS n° 9** (aucun amendement de la liasse ne porte les contributions sociales hors CSG, CRDS et taxe sur les salaires). La première partie compte **35** amendements, les liasses **83**. Les ajouts restent en projet.

**Tranché** (tambouille) : la liasse fait foi pour les n° 22, 23, 25 et 29. Leurs fiches (`P1/4_2_refonte_taxes_A`, `…_B`, `4_4`, `4_5`) divergeaient déjà de la liasse avant ce fil ; elles ne sont pas régénérées. Script : `appareil/tri_porte/integrer_ajouts.py`, qui refuse un second passage.

### Lot I : restitution en général, les taxes affectées y vont — 20261109

**Validé** (« le I c’est restitution en général. mets-y les TA », auteur, 20261109). Le lot I devient « Restitution, niches et taxes affectées » et reçoit les n° 24, 25 et 26. Le n° 35, seul au lot VI après l’intégration du même jour, rejoint la refonte fiscale (lot II) ; la liasse compte cinq lots. **Numérotation inchangée** : seul le sommaire bouge, le corps des amendements est identique à l’octet.

### Clause générale des niches : le 5° du II ramené à ce qui avait été arrêté — 20261109

**Validé** (« ce n’est pas ce qu’on avait dit pour les niches » ; « modifs MINIMALES pour inclure les points qui manquaient et ensuite harmoniser », auteur, 20261109). Arrêté le 20261005 (revue du lot 1, lot U1) : le 5° couvre les mesures **instituées par la présente loi** pour l’aide fondamentale, dont le montant ne dépend que de l’âge et de l’état physique. Le texte avait perdu cette restriction et faisait du motif un critère général, qui protégeait toute disposition existante modulée par l’âge ou le handicap. Rétablie par ajout : « Qui sont instituées par la présente loi pour l’aide fondamentale et […] » ; « ou de la retraite » ajouté, la majoration de l’aide pour les retraités (P1 n° 28) n’étant ni l’âge ni le handicap. Exposé harmonisé : « Six exceptions subsistent » (le 4° et le 5° sont des exceptions techniques, non de principe) et l’aide fondamentale nommée. Le 4° (taux réduits de TVA, arbitrage de l’auteure du 20261005, n° 4 et second temps) est conforme et n’est pas touché.

**Correction du registre du 20261103** (« Les niches de TVA sont portées ») : les 28 taux réduits **recensés** tombent au 1er juillet 2027 par le III et le III bis du n° 1 (D du IV), non par le n° 21 ; le n° 21 porte les taux réduits de droit commun, de 2028 à 2030. Verdict corrigé à `appareil/tri_porte/niches.json` et dans les tables du tri. La correspondance niche par niche avec les lignes du III est héritée de la reprise du 20261005 (lot S3), non rejouée ici.

## 20261110 — aide fondamentale des pensionnés, revérification des liasses

### L’aide fondamentale minorée pour les pensionnés, au prorata ensuite — 20261110

**Validé** (« oui minoré 3 300 mais c’est proportionnel sans doute ? pro rata pour la suite à prévoir (décret) », auteur, 20261110). P1 n° 28 : l’aide est **minorée** (et non majorée) de 3 300 € pour chaque titulaire d’une pension de retraite servie par un régime obligatoire et liquidée avant le 1er janvier 2028 ; pour une pension liquidée ensuite, la minoration est réduite à proportion des droits acquis avant cette date, par décret, et à défaut au rapport des durées d’assurance ; borne de 2051 inchangée. Exposé et fiche `P1/4_3_aide_fondamentale_et_taux_unique.md` alignés. **Effet à chiffrer** : le coût de l’aide baisse, le gage du n° 28 reste suffisant, le solde de la refonte bouge.

**Tranché** (rédaction, révocable) : le prorata « à défaut » se mesure en durées d’assurance (validée avant 2028 sur totale retenue à la liquidation).

### Clause générale, II, 5° : la modulation transitoire par la pension — 20261110

**Validé** (auteur, 20261110). « ou de la retraite » devient « ou, à titre transitoire, du bénéfice d’une pension de retraite servie par un régime obligatoire » : critère vérifiable, qui désigne la répartition (régimes de base et complémentaires) et écarte la capitalisation, et caractère transitoire dit, l’aide ne dépendant à terme que de l’âge et de l’état physique.

### Revérification des liasses : constats à trancher — 20261110

*Contrôle mécanique `appareil/controle_liasses.py` (rapport `livrables/controle_liasses.md`) : 0 écart de numérotation, de sommaire, d’en-tête, de renvoi interne, de renvoi entre amendements et de porteur du tri ; les renvois des amendements aux articles du projet sont lus contre les socles. Listes de rangs du IV du P1 n° 1 : 350 rangs continus, chacun dans une liste au plus.* **Proposé**, non appliqué :

1. **Dates divergentes entre la clause (P1 n° 1) et un amendement de repli** — crédit d’impôt famille (199 ter E, 220 G) : E du IV du n° 1 (tiers 2027–2029, garde des jeunes enfants) contre 1er juillet 2027 au n° 12 ; taxe au tonnage (209-0 B) : exercices **clos** à compter du 1er janvier 2027 (A du IV) contre exercices **ouverts** à la même date au n° 11.
2. **Non-cumul non dit** : la règle du 20260930 (le renvoi croisé vit dans l’exposé) n’est tenue qu’au n° 9 ; les n° 3, 10, 11, 12, 13, 14 et 15, qui abrogent aussi des dispositions que le n° 1 abroge, ne le disent pas.
3. **Double abrogation au PLFSS** : le 8° du III du n° 1 abroge le quatrième alinéa du I de L. 137-13 CSS, que le n° 9 abroge en entier ; le gage du n° 1 cite cette abrogation.

### Constats de la revérification tranchés — 20261110

**Validé** (« ok applique tout et relance le contrôle. si il y a des doublons entre amendements ça peut être normal au vu de la structure des textes, le plus important est qu’un amendement soit parfaitement cohérent avec lui-même et raisonnablement recevable », auteur, 20261110).

- **Crédit d’impôt famille** : suppression immédiate, conforme au classeur (niche 210308, « Oui ») et à M-026 (le différé vise la garde d’enfants payée par les ménages). Au P1 n° 1, le rang 197 passe du E au B du IV ; au n° 12, dépenses exposées à compter du **1er janvier 2027**. La fiche `P1/2_4_credit_impot_famille.md` portait déjà cette date.
- **Taxe au tonnage** : aligné sur la clause (A du IV, niches non incitatives dès les bénéfices de 2026) — exercices **clos** à compter du 1er janvier 2027 au n° 11 et à sa fiche ; l’exposé dit pourquoi les options en cours cessent.
- **Non-cumul** : la phrase du n° 9 est portée aux exposés des n° 10 à 15 (le n° 3 portait déjà la sienne).
- **Doubles abrogations entre amendements** (PLFSS n° 1 et n° 9, clause et amendements de repli) : tenues pour normales ; non corrigées.

Contrôle `appareil/controle_liasses.py` rejoué : 0 écart (L1 à L4, L6) ; L7 (dates de l’exposé absentes du dispositif) : trois cas, tous des dates d’autres mesures citées à bon droit (n° 21, 22, 25). Recevabilité : chaque amendement de recette porte son gage ou son produit ; le n° 35, qui supprime un article du projet, rétablit le droit en vigueur et n’appelle pas de gage.

## 20261112 — fil site, simulateur et jaune des opérateurs

### Annexe Manuscrit : la ligne des agences corrigée en première année — 20261112

**Validé** (« ok, corrige les deux cases d’excel et vérifie ce qui dépend de cette ventilation », auteur, 20261112).

À l’onglet `Annexe Manuscrit` de `Synthèse Chiffres Résolution`, E8 retirait de la colonne de première année le montant de régime plein des salaires reclassés à la ligne des agents (`− 1,052 × 42/48 × 10/3`), et F8 rien. E8 devient `… − 1,052 × 42/48`, F8 `… − 1,052 × 42/48 × 7/3`. *Relevé sur le classeur corrigé* : première année 129,5 Md€ au lieu de 127,4 ; agences 7,1 puis 1,6 au lieu de 4,9 puis 3,7 ; total de la ligne (8,6) et total général (236,1) inchangés. Aucune autre formule des classeurs ne lit cet onglet ; le tableau de l’annexe du livre n’a pas de colonne de première année. Le classeur corrigé est au dépôt du site.

### Classeur ETP : les financements 2026 de chaque opérateur portés à l’onglet Opérateurs R — 20261112

**Validé dans son principe** (« on complète notre fichier ETP/agences avec les colonnes d’intérêt en € », auteur, 20261112). *Tranché en propre* : cinq colonnes, U à Y, en milliers d’euros comme au jaune — subvention pour charges de service public, subvention d’investissement, transferts, taxes affectées, total — crédits de paiement du PLF 2026. Total général relevé : 73 288 271 k€, pour 73 288 275 708 € publiés. Seule la feuille visée change dans le fichier.

### Le relevé du jaune des opérateurs : trois tables et une note, le lecteur au dépôt du site — 20261112

*Tranché en propre*, sur la demande de l’auteur d’une lecture « appropriable ensuite par tout le monde », rangée « en format lisible » au dépôt hors site. Le relevé suit la forme de celui des commissions : `referentiels/operateurs_jaune2026_20261112.tsv`, deux tables sœurs, une note de lecture. Le lecteur reste `Site-ETNP/outils/jaune.py`, auprès du PDF qu’il lit ; il n’est pas dupliqué ici. Le PDF (11,7 Mo) n’est pas recopié à `sources/`.

### Trois constats aux classeurs, à trancher — 20261112

**Proposé.**

1. `PLF26 - Depenses…`, onglet `SynthèseR` : l’économie « à plus d’un an » sur les subventions aux opérateurs (H8) additionne France Travail et l’Ademe et omet l’Anah (E21) et la ligne « Autres » (H21), soit 1,37 Md€ portés au détail juste dessous.
2. `Synthèse Chiffres`, onglet `Flux` : le total des collectivités (C22) est saisi à 33,3 quand ses quatre lignes font 33,4 ; d’où 129,4 à Flux et 129,5 à l’Annexe.
3. `Synthèse ETP et agences`, onglet `Opérateurs R` : 434 opérateurs, quand le jaune du PLF 2026 en compte 431 ; l’écart est dans le nombre d’entités de certaines catégories et n’est pas réparti.

## 20261112 — fil site, simulateur « Reprenez votre argent »

### La ventilation entre salaire net et épargne — 20261112

**Validé** (« patrimoine et chômage doivent être entièrement en épargne. le reste ventilé au pro rata de ce qui reste (ou de notre calendrier ?) », auteur, 20261112). *Exécution tranchée en propre, sur le calendrier du classeur* : l’économie de première année d’un élément paie la CSG et la CRDS d’activité à hauteur de 114,46 / 129,5 et son reliquat va à l’épargne ; tout ce qui vient ensuite va à l’épargne. *Relevé au référentiel* : 114,46 Md€ en salaire, 15,04 Md€ en épargne la première année, 121,59 Md€ en épargne en régime plein.

### Niches communes, organismes sans montant, lecture par ministère — 20261112

**Validé** (« 2 oui par thème, d’ailleurs il faut généraliser la démarche (/ ministère ? on pourrait même avoir un mode simpifié avec juste les ministères ?) […] 3 niches communes tombent ensemble (deux cases liées ? un bloc commun ? ) », auteur, 20261112).

- Un organisme que le classeur ne chiffre pas n’a pas de montant fabriqué : il est listé sans case, par thème.
- Les niches communes à l’impôt sur le revenu et à l’impôt sur les sociétés tombent ensemble. *Tranché en propre* : une même case sous les deux postes, moitié de chaque côté, comme au classeur.
- La lecture par ministère est construite : chaque élément porte le ministère de son programme, ou un bloc hors ministère. *Tranché en propre* : le programme de chaque ligne de subvention de `Détail Economies`, que le classeur n’écrit pas ; la liste est au § 5 de la note du simulateur.

### Les échelons locaux par thème puis par strate — 20261112

**Proposé par l’auteur et exécuté** (« il faudrait réussir à croiser et distinguer départements/régions. on a ça qu’on pourrait croiser en proxy (thème puis strate ? ) », 20261112). Chaque fonction de la dépense locale est partagée entre communes, départements et régions au prorata de leur dépense de même nature en 2023, aux comptes Insee 3.207 à 3.209. *Tranché en propre* : la nature retenue par poste — consommation intermédiaire pour le fonctionnement et la culture, rémunérations pour les agents, subventions et transferts en capital pour les aides aux entreprises. La clé est la même pour tous les thèmes d’un poste.

### Les règles de présentation de la page — 20261112

**Validé**, règles énoncées par l’auteur le 20261112 : peu de corps de police ; toujours l’unité, par mois ou par an ; le total d’abord, puis les deux flux ; le pourcentage se dit du salaire, non du total ; une case à remplir et non un curseur, 2 300 suggéré ; une ligne par poste ; la case et la fiche ne se confondent pas ; beaucoup de données, peu de clics ; ouverture sur le régime plein ; ce qu’on laisse se signale en bas, sans dramatiser. Le détail et les mots de l’auteur sont au § 6 de la note du simulateur.

### Ce qui a été tranché en propre au simulateur — 20261112

*Tranché en propre.* Le passage du net au brut par interpolation entre les trois salaires du classeur ; l’épargne proportionnelle au salaire ; le rangement des lignes de l’Annexe sous les cartes de la carto ; les quinze thèmes de niches ; le recalage des agences sur le montant du poste (0,97 en régime plein, 1,31 la première année) ; les textes de la page. Tous sont décrits à la note du simulateur, § 2, § 4, § 5 et § 7.

### Mise en ligne — 20261112

**Validé** (« tu mettras tout à jour en ligne partout », auteur, 20261112). Fusions au dépôt du site le 20261112 : classeurs retouchés, onglets régénérés, carte Agences reliée au tableau des opérateurs, simulateur en ligne et lié depuis aucune page.

### Ce qui est à valider se présente dans la conversation — 20261112

**Validé** (« si je dois valider des trucs, il faut me les présenter en direct en clair ici », auteur, 20261112). Une proposition portée au registre ou dans une note de lecture n'est pas présentée tant qu'elle n'a pas été posée à l'auteur dans la conversation : la question, la piste retenue, ce que la réponse change ; un texte à valider se montre en entier. Inscrit à la conduite de session de `CLAUDE.md`. Les constats aux classeurs et les choix du simulateur portés en « proposé » ou « tranché en propre » le 20261112 ont été présentés à l'auteur le même jour, à la suite de cette règle.

### Pas de tournure introductive — 20261112

**Validé** (« les mots introductifs parasites "là où" "ce qui" sont à bannir, c’est très pénible en lecture, on fait simple et direct », auteur, 20261112). Inscrit aux règles de rédaction de `CLAUDE.md` et aux règles du dépôt du site. Appliqué le jour même à la page du simulateur.

### Site : ordre des onglets, largeur des pages de données, liste des onglets — 20261112

**Validé** (« inverse les onglets vidéos et graphiques, pour aller du plus accessible au plus pointu », auteur, 20261112) : la barre du site se lit Manifeste, Propositions, Vidéos, Graphiques, Données. *Exécuté sur remarque de l’auteur, le même jour* : les pages de données prennent la largeur de l’écran sur ordinateur, et la liste des onglets en ligne ne s’affiche plus sous chaque classeur.

### Le total porté à 236,4 : subventions aux opérateurs après un an, et ajustement — 20261112

**Validé**, en trois temps (auteur, 20261112) : « c’était censé se retrouver correctement dans tous les classeurs, vérifie » ; « si ça marche pas on passe à 236,4 en lissant » ; « on concentre l’ajustement sur chômage, patrimoines, aides aux entreprises, agents locaux alors, en gardant les grands arrondis […] fais les deux trois corrections minimales de cellule sur l’enchaînement fautif » ; puis « bah 17,6 ou un truc comme ça sur le patrimoine, comme chômage 29,6 […] ok 68 et 39 » et « plutôt A avec 236 ».

*Constat relevé sur les classeurs.* À l’onglet `SynthèseR` du classeur des dépenses, l’économie « à plus d’un an » sur les subventions aux opérateurs (H8 = 3 610 M€) n’additionne ni l’Anah (E21, 54) ni « Autres » (H21, 1 318) : 1 371 M€. `Flux` E16, saisie à la main, reprend le chiffre incomplet ; `Détail Economies` et `Annexe Manuscrit` en héritent.

*Exécuté sur `Synthèse Chiffres Résolution`, 21 cellules saisies.* `Flux` E16 devient `12,371 + 1,052 × 7/3`, et les totaux saisis de l’onglet suivent. L’ajustement : assurance chômage 30 → 29,6 ; rendement du patrimoine 18,2 → 17,6, par un taux de 2,9 % au lieu de 3 %, et la troncature du total de la ligne est retirée ; aides locales aux entreprises 12,3 → 12,21 ; agents locaux 20 → 19,86. *Relevé au classeur corrigé* : total 236,40 ; première année 129,46 ; les 306 formules se recalculent sans écart.

*Arrondis qui changent, acceptés par l’auteur* : structures facultatives 67 → 68 ; fonctionnement 37 → 39 ; fermeture des agences 9 → 10 ; masse salariale 30 → 29. Les cinq blocs arrondis font 237 pour un total de 236 : la carto porte, sous son tableau, « La somme des arrondis peut différer de l’arrondi de la somme » (demande de l’auteur, 20261112).

*Reste dû.* La cellule H8 de `SynthèseR` est dans un classeur `.xls`, non modifié : la retouche (`+E21+H21`) est à faire dans Excel. Le graphique « Où sont les 236 milliards » et l’onglet `Graph236` portent encore les anciens montants. La carte du rendement du patrimoine écrit « 3 % de rendement net ».

### Simulateur : ligne « autres agences », même ratio pour tous, « En échange » — 20261112

**Validé** (auteur, 20261112) : « ligne autres » pour les agences ; « tout est parfaitement proportionnel c’est le but, même pas une interpol juste un même ratio » ; l’épargne proportionnelle au salaire (« oui ») ; les économies sur les communes (« oui c’est voulu pour leur retirer les compétences hors des 7 missions ») ; le rangement sous les cartes et le ministère des subventions (« ok », « l’architecture budgétaire doit rester transparente pour l’utilisateur, qui n’est pas expert et ne doit pas subir la complexité ») ; le titre et le chapeau, dans les mots de l’auteur ; « En échange de ce pouvoir d’achat libre d’emploi, vous renoncez à […] se limiter à 3-5 max », avec « au complément de retraite par répartition actuel en déficit » et le rappel que le total rendu est supérieur ; l’ouverture par économie et le « thème puis strate » gardés ; le lien de la carte Agences par un mot du texte.

*Proposé, non validé* : les deux seuils de salaire de « En échange » (1 800 et 3 500 €) et le choix des lignes par tranche.

### Les 1,37 Md€ partagés entre agences et agents — 20261112

**Validé** (« dont masse salariale va pas baisser, c’est absurde ? y a de tout dans autres, à partager », auteur, 20261112). *Exécuté à l’onglet `Annexe Manuscrit`, deux formules* : F8 retire la moitié des 1,371 Md€ de la ligne des agences (`… − 1,052 × 42/48 × 7/3 − 1,371/2`), F12 l’ajoute à celle des agents (`E12 × 7/3 + 1,371/2`). *Tranché en propre* : le partage par moitié, qui est celui que le classeur des dépenses applique à la colonne « Autres » (moitié salaires, moitié fonctionnement). *Relevé au classeur corrigé* : masse salariale 30,12 ; fonctionnement 38,12 ; fermeture des agences 9,32 ; structures 68,24 ; total 236,40 ; 306 formules recalculées sans écart. La carto se lit « 68 Md€, 38 Md€ de fonctionnement, 30 Md€ de masse salariale ». L’entrée précédente (39 et 29) est remplacée sur ce point.

### Le calcul des classeurs repris au dépôt, graphique des 236 milliards — 20261112

**Validé** (« ok moitié. mets à jour le graphique des 236 milliards et les excels et les occurences des agrégats sur le site et le calcul des excels au dépôt », auteur, 20261112). Le partage par moitié de l’entrée précédente est donc validé.

*Exécuté au dépôt du site* : onglet `Graph236` du classeur des graphiques porté aux montants de l’`Annexe Manuscrit` (neuf montants, total 236,40, libellé « Administrations non indispensables 68 ») ; graphique redessiné par le code de l’atelier archivé (`revue/…/atelier_graphiques_code_20261029.zip`), qui redonne l’ancien graphique à l’octet sur l’ancien classeur ; carte des aides aux entreprises à 12,2 Md€ d’aides locales.

*Exécuté ici* : `appareil/controle_arithmetique.py`, `appareil/sources_chiffres.py` et `referentiels/REF_doctrine.json` portent les montants *relevés au classeur `Synthèse Chiffres Résolution 0910` corrigé le 20261112, onglet `Annexe Manuscrit`* : total 236,402 ; structures 68,242 ; subventions 68,858 ; chômage 29,6 ; patrimoine 17,602 ; agences 9,317 ; agents de l’État et des agences 10,261 ; agents locaux 19,864 ; aides locales aux entreprises 12,21. *Déduit* : restitution au médian 568,13 €/mois, au SMIC 354,66, au net moyen 709,00 ; part de première année 54,7 %. `make controle` : 0 échec, 25 écarts consignés.

*Tranché en propre* : les ancres du manuscrit ne bougent pas — 236, 30, 18, 600 € — et leur écart au classeur est consigné, non corrigé (30 contre 29,6 ; 18 contre 17,602). Le nœud `D7-2-2-e2` garde « 600 Md€ × 3 % = 18,0 » : le classeur porte 2,9 %, et le choix entre les deux est à l’auteur. Les relevés du bouclage de première année (onglets `Gages` et `Manifeste` du classeur 0819) ne sont pas rejoués.

### Simulateur : l'audiovisuel public rangé avec les agences — 20261112

**Validé** (« audiovisuel public pas au bon endroit, trop haut si dans ministères. ce qui compte dans l'arborescence c'est le statut, pas la taille », auteur, 20261112). *Exécuté* : le poste « Audiovisuel public » passe de la carte Ministères à la carte Agences (`Site-ETNP/outils/restitution.py`, table `ARBRE`) ; le référentiel `simulateur_elements_20261112.tsv` suit, une ligne changée. *Relevé à la même table, non tranché* : l'aide publique au développement est rangée sous « Subventions aux associations », comme la carte de la carto ; son statut est celui d'une aide à des États et à une agence.

### Simulateur : l’audiovisuel public, un élément des agences — 20261112

**Validé** (« audiovisuel doit descendre d’un cran ? ! la dichotomie ici est abusive », auteur, 20261112). *Exécuté* : le poste « Audiovisuel public » disparaît ; sa ligne de l’Annexe (ligne 10, 3,8 Md€) devient un élément du thème Culture du poste « Agences fermées et leurs interventions » (`Site-ETNP/outils/restitution.py`). *Relevé au référentiel régénéré* : 502 éléments, 18 postes ; le poste des agences porte 41 éléments, 10,88 Md€ la première année et 13,12 en régime plein ; totaux inchangés, 129,46 et 236,40. L’entrée précédente (un poste sous la carte Agences) est remplacée.

### Simulateur : le patrimoine rendu en trois tiers, stock et flux — 20261113

**Validé** (« pour rendement du patrimoine, il faudrait expliciter flux/stock et transformer en 8800 / 600 Md€ et distinguer en gros en trois tiers (i) participations financières, (ii) bâti et foncier, (iii) logement social (avec hypothèses d’abattement et de parc d’urgence en détail) pour pouvoir sélectionner », auteur, 20261113). *Exécuté* (`Site-ETNP/outils/restitution.py`) : le groupe s’appelle « Patrimoine public rendu » et dit son stock aux ancres du manuscrit, 600 Md€ et 8 800 € par personne ; le gain compté est son rendement. Trois postes à cocher, *relevés à l’onglet `Input Capitalisation` du classeur Chiffres* : participations financières 201,9 Md€ (C11), bâti et foncier 200,2 (C12), logement social 204,9 (C13 + C14) ; au taux de 2,9 % (D10), 5,86, 5,81 et 5,94 Md€ par an, somme 17,60 égale à la ligne 28 de l’Annexe (contrôlé par le générateur). Chaque tiers affiche ses hypothèses, lues aux formules : 95 % du coté et 20 % du non coté ; 23,1 Mm² de bureaux sur 96,7 ; deux tiers du parc social, abattement de 10 %. *Tranché en propre* : le tiers gardé du parc est dit « parc d’urgence », d’après les mots de l’auteur — la formule porte 2/3 sans le nommer ; le nom de la carte de la carto, « Rendement du patrimoine », ne change pas. Référentiel régénéré : 504 éléments, 20 postes, totaux inchangés.

### Simulateur : le rendement du patrimoine, égal par personne, à 3 % — 20261116

**Validé** (« on va rester sur le A du livre. à 3 % », auteur, 20261116, en réponse aux deux lectures présentées : A, flux égal par personne ; B, part de stock proportionnelle au salaire). *Exécuté* (`Site-ETNP/outils/restitution.py`, `site/reprenez.html`) : le rendement du patrimoine rendu vaut 8 800 € × 3 % / 12 = 22 € par mois et par personne, quel que soit le salaire, en épargne, en régime plein ; il se partage entre les trois tiers au prorata de leur stock. C’est une exception à la règle du 20261112 (« tout est parfaitement proportionnel »), qui vaut pour tout le reste. *Relevé à la page générée* : à 2 300 € nets, 574 € par mois au lieu de 597 ; au SMIC, 377 au lieu de 384 ; à 5 000 €, 1 223. *Constaté, non tranché* : le classeur Chiffres porte 2,9 % (`Input Capitalisation` D10, 17,60 Md€) pour tenir le total à 236,4 ; le simulateur et le référentiel de doctrine (`D7-2-2-e2`) portent 3 %. Le foyer n’est pas compté : le montant est par personne.

### Simulateur : patrimoine à 3,2 %, total arrondi, 600 € à 2 400 € — 20261116

**Validé** (« ajuste juste ce qu’il faut pour arriver à 25 % rendus. mets 2400 par défaut », puis « ah bah on arrondit la somme ! […] 3,2 et on est bon », auteur, 20261116). *Exécuté* (`Site-ETNP/outils/restitution.py`, `site/reprenez.html`) : salaire par défaut 2 400 € ; rendement du patrimoine rendu à 3,2 % par an sur le stock du classeur (607 Md€) partagé entre 68 millions de personnes, soit 23,80 € par mois et par personne ; le total s’affiche comme l’arrondi de la somme. *Relevé à la page générée* : 600 € par mois à 2 400 € nets (301 de salaire, 299 d’épargne), 379 au SMIC, 1 224 à 5 000 €. Le sous-titre du groupe ne dit plus que « 600 Md€ de stock ». L’entrée précédente (3 % sur 8 800 €, 22 €) est remplacée sur le taux et la base. *Constaté, non tranché* : trois taux coexistent — 3,2 % au simulateur, 3 % au livre et au référentiel de doctrine (`D7-2-2-e2`), 2,9 % au classeur Chiffres.

### Simulateur : chômage en deux postes, arbre resserré, milliards en flux — 20261116

**Validé** (« où sont les milliards ? ils sont en stocks et nulle part en flux, il faudrait les indiquer […] niveau arborescence ça ne va pas, plein d’aberrations […] trop de niveaux, des scissions absurdes, des catégories vides […] pour le chômage, voici en pj mes calculs. chômage et patrimoine c’est 100 % épargne, il faudrait avoir une coloration cohérente propre », auteur, 20261116).

*Exécuté* (`Site-ETNP/outils/restitution.py`, `site/reprenez.html`) :
- **Chômage** : deux postes, selon la note « Proxy Chômage » de l’auteur — 37 % des inscrits depuis moins de six mois, allocation de 1 150 à 600 € (52 %) ; 63 % au-delà. La ligne 27 de l’Annexe (29,6 Md€) est partagée au prorata : 23,09 et 6,51 Md€. *Constaté* : la formule de la note donne 30,0 Md€ sur 37,1 ; le classeur porte 29,6.
- **Arbre** : jusqu’à huit éléments sous une carte, une liste sans postes ni thèmes ; un thème d’un seul élément laisse la place à l’élément ; les décomptes « n chiffrés » disparaissent.
- **Flux** : chaque ligne dit son montant en Md€ par an (en M€ sous 1 Md€), à l’horizon choisi.
- **Couleur** : une ligne tout en épargne (chômage, patrimoine) prend l’or de l’épargne.
- **Montants** : à l’euro, « moins de 1 € » dessous ; plus de centimes. *Tranché en propre*, l’auteur demandant un avis.

Référentiel régénéré : 505 éléments, 21 postes, totaux inchangés.

### Simulateur, bloc Ministères : une entrée par ministère — 20261116

**Validé** (« on s’en fout des programmes, c’est le plus petit détail. il faut des blocs compréhensibles, avec une entrée par ministère(s) », auteur, 20261116). *Exécuté* (`Site-ETNP/site/reprenez.html`) : la carte Ministères s’ouvre sur une liste de onze entrées, du plus lourd au plus léger ; les programmes budgétaires ne s’affichent plus. *Tranché en propre* : les ministères de moins de 100 M€ par an sont réunis en une entrée, « 6 autres ministères » (220 M€). Le référentiel garde le détail par programme.

### Simulateur, bloc Ministères : huit blocs, « fonctionnement » au titre — 20261116

**Validé** (« ah oui en effet "fonctionnement" doit apparaître. faisons des blocs plus cohérents ? "intérieur et justice" "armées et affaires étrangères" "économie et finances" », auteur, 20261116). *Exécuté* (`Site-ETNP/outils/restitution.py`, table `BLOCS_MINISTERES`) : la carte s’intitule « Ministères : fonctionnement » au simulateur ; ses seize ministères sont rangés en huit blocs, chacun dans un seul. *Tranché en propre, à valider* : la composition des blocs — Économie, finances et comptes publics (994 M€) ; Premier ministre (903) ; Écologie, transports, logement et territoires (743) ; Culture, enseignement supérieur, jeunesse et sports (331) ; Intérieur et justice (278) ; Santé, travail et solidarités (248) ; Agriculture (232) ; Affaires étrangères (70). *Relevé* : le poste ne porte aucune ligne des Armées. L’entrée précédente (« 6 autres ministères ») est remplacée.

### L’entretien des routes nationales sort des économies ; Ministères par ce qui est coupé — 20261116

**Validé** (« on a vraiment enlevé l’entretien des routes nationales ?! […] on avait augmenté avec les agences, on doit pouvoir diminuer juste les routes », « tout ce qui est à Matignon en "coordination" c’est du vent », « c’est le bon ton », auteur, 20261116).

*Constaté au classeur des dépenses* (`PLF26 - Depenses…xls`, onglet `Economies R`) : le programme 203 n’a pas de croix au périmètre essentiel ; son fonctionnement (268 M€) et son investissement (66 M€) entrent au total « à arrêter », dont l’action « Routes – Entretien », 284 M€ (onglet `Données PAP 2026`, catégories 31 et 5x). *Recompté* : la somme des programmes sans croix égale la ligne TOTAL (3 414,3 et 1 316,2 M€).

*Exécuté au classeur Chiffres* : 284 M€ × 80 % = 0,2272 Md€ retirés, dès la première année, à cinq cellules saisies — `Détail Economies` D37 et F37 (3,8 → 3,5728), `Flux` C20 (3,5728), C15 (44 → 43,7728), G15 (83,871 → 83,6438) ; 18 formules recalculées. *Relevé* : total 236,175 ; première année 129,232 ; structures 68,015 ; fonctionnement 37,890. Les affichages à l’entier ne bougent pas (236, 68, 38). Le classeur `.xls` n’est pas retouché : la croix se met à la main, et elle sortirait tout le programme, non la seule action.

*Exécuté ici* : `REF_doctrine.json`, `controle_arithmetique.py`, `sources_chiffres.py` portés à ces montants (restitution au médian 567,59 €/mois) ; `make controle` sans échec. Référentiel du simulateur régénéré : 505 éléments, 129,23 et 236,18 Md€.

*Exécuté au simulateur* : la carte « Ministères : fonctionnement » a dix entrées « ministère : ce qui y est coupé », nommées d’après les actions du PAP (table `BLOCS_MINISTERES`) ; l’action des routes sort du détail (`ACTIONS_GARDEES`). *Tranché en propre, à valider* : les dix libellés ; et le rendement du patrimoine passé de 3,2 à 3,3 % pour garder 600 € par mois à 2 400 € nets, le retrait des routes en ôtant 0,6.

### Routes : ce que le retrait a atteint, et ce qu’il n’a pas atteint — 20261116

*Relevé le 20261116, après fusion des classeurs renommés du site* (`Synthèse des chiffrages`, `Séries des graphiques`, `Dépenses de l’État`, `Agences publiques`, `Emplois publics`).

**Atteint** : classeur des chiffrages et ses onglets en ligne ; onglet `Graph236` et graphique des 236 milliards ; simulateur ; ici, `REF_doctrine.json`, les deux contrôles et le référentiel du simulateur.

**Non atteint, constaté** :
- `Dépenses de l’État.xls`, onglets `Economies R` et `SynthèseR` : le programme 203 y est toujours sans croix « essentiel », les totaux à arrêter comptent encore les routes (3 414 et 1 316 M€).
- Liasse `Liasse_PLF_P2`, amendement n° 4 (mission « Écologie, développement et mobilité durables ») : il retire 343 156 557 € de crédits de paiement au programme « Infrastructures et services de transports ». La part de l’entretien routier n’y est pas isolée ; la liasse se régénère par la chaîne d’amendement, non rejouée.
- `Annexe Manuscrit`, colonne « € par an par foyer » : valeurs saisies (ligne 6 : 130 € pour 3,8 Md€ ; 3,573 Md€ donnent 119 €).
- Dérivés du référentiel de doctrine : non régénérés, le manuscrit n’étant pas au conteneur.

### Fonctionnement de l’État : 85 %, routes gardées, 3,8 Md€ inchangés — 20261116

**Validé** (« ah zut ça retouche le 130 », puis « passons à 85 %. d’ailleurs c’était déjà l’objectif. même 90 % pour matignon si besoin. comme ça c’est bien le reste ne change pas », auteur, 20261116). L’entrée « L’entretien des routes nationales sort des économies » du même jour est **remplacée** sur son chiffrage : les routes restent à l’État, mais le poste ne baisse pas.

*Exécuté au classeur des chiffrages* : les cinq cellules reprennent leur valeur (`Détail Economies` D37 et F37, `Flux` C20 : 3,8 ; `Flux` C15 : 44 ; G15 : 83,871) ; total 236,402. L’hypothèse de la ligne 37 est réécrite : « Hors régalien, éducation et entretien des routes : 85 % d’économies, 90 % à Matignon ». *Calculé* : (4 447 − 471) × 85 % + 471 × 90 % = 3 803 M€, pour 3 784 M€ à 80 % routes comprises.

*Exécuté ici* : `REF_doctrine.json`, `controle_arithmetique.py` et `sources_chiffres.py` reviennent à leur état d’avant le retrait (236,402 ; restitution au médian 568,13 €/mois) ; empreintes relevées ; `grille_lecture_budgetaire.md` porte la nouvelle règle du poste ; référentiel du simulateur régénéré (129,46 et 236,40 Md€).

*Exécuté au simulateur* : poids des programmes aux deux taux, action des routes exclue ; rendement du patrimoine revenu à 3,2 % ; dix libellés de ministères affinés (« pour éviter les contresens », auteur) — *tranchés en propre, à valider*. *Vérifié* : pas de doublon avec « France 2030 et aides à l’investissement » — le poste ne prend que la catégorie 31 des programmes 423 à 425 (621 M€), les transferts (catégories 62 et 64) sont aux subventions.

*Reste contraire* : `Dépenses de l’État.xls`, onglet `SynthèseR`, écrit toujours 80 % et compte les routes ; la liasse du PLF, amendement n° 4, retire les crédits d’entretien routier.

### Liasse du PLF, amendement n° 4 : l'entretien des routes nationales maintenu — 20261116

**Validé** (« maintenant qu'on a ajusté les calculs, il faut mettre à jour TOUS les chiffres dépendants dont liasses ! », auteur, 20261116).

*Confrontation avant d'écrire* : la ligne « Infrastructures et services de transports » de l'amendement (447 843 227 € d'AE, 343 156 557 € de CP) se retrouve **à l'euro** depuis `Dépenses de l'État.xls`, onglet `Données PAP 2026`, par les règles de `chaine_credits.py` (fraction 6/12 en catégorie 31, résiduel de 15 % ; titre 5 à 80 % de résiduel ; catégories 63 et 64). Le markdown rejoué par `liasse2docx.js` puis LibreOffice redonne le PDF en ligne page pour page (police EB Garamond).

*Constaté* : les amendements de crédits prennent le fonctionnement et l'investissement **à 100 %** de l'assiette, sans le socle de 20 % ; le passage du poste de 80 à 85 % (90 % à Matignon) ne les touche donc pas. Seul le retrait de l'action « Routes – Entretien » les atteint.

*Exécuté* (`livrables/depot_2027/LIASSE_PLF_P2.md`, **à la main**, le classeur de suivi qui alimente `generer_liasse_p2.py` n'étant pas au dépôt) : programme 203, 280 425 204 € d'AE et 233 985 619 € de CP (catégories 31 et 5x de l'action retirées : −167 418 022 et −109 170 937) ; totaux et solde de la mission, 3 605 103 562 et 3 160 655 376 ; exposé à 3,6 et 3,2 milliards, avec la phrase « Les crédits d'entretien du réseau routier national sont maintenus. » *Contrôlé* : `controle_credits_liasse.py` et `controle_liasses.py`, aucun écart ; PDF de 66 pages, seule la page 7 change. Docx et PDF posés à `Site-ETNP/site/amendements/`.

*Reste contraire* : `Dépenses de l'État.xls`, onglet `SynthèseR` (80 %, routes comptées), et le classeur de suivi de l'auteur, que la liasse ne reflète plus sur cette ligne.

### Classeur des dépenses de l'État aligné : `SynthèseR` retouché en place — 20261116

**Validé** (« fais les mises à jours des classeurs ! », auteur, 20261116).

*Exécuté* (`Site-ETNP/site/donnees/Dépenses de l'État.xls`, par `outils/retoucher_depenses.py`) : trois formules de `SynthèseR`, sans changer la taille du fichier.
- E7 : `='Economies R'!L4*0,8` devient `*0,796827` ; F7 : `='Economies R'!N4*0,8` devient `*0,822530`. Ces coefficients donnent 85 % du fonctionnement et de l'investissement à arrêter hors entretien des routes nationales (232,9 et 51,0 M€, action « Routes – Entretien » du programme 203) et 90 % au programme 129 : 2 720,6 et 1 082,6 M€, **3 803,3 M€** au total (3 784,5 auparavant).
- H8 : `=G21+D21+C20*7/3` devient `=(SUM(D21:H21))+(C21)` — les mêmes termes, plus E21 (53,5) et H21 (1 317,6) : 4 980,7 M€ (3 609,6 auparavant). C'est la correction constatée le 20261112 et laissée à l'auteur.
- Six résultats en cache suivent (E6, F6, H6, C7, C8, C6).

*Contrôlé* : comparaison de toutes les cellules de tous les onglets avant et après, neuf changées, celles-là ; LibreOffice relit les trois formules et recalcule les mêmes valeurs.

*Tranché en propre* : la retouche en place plutôt qu'un passage par LibreOffice, qui ne connaît pas `XLOOKUP` et aurait écrit `#NAME?` dans les libellés de programmes. *Limite* : les deux coefficients ne disent pas leur règle ; dans Excel, E7 s'écrit `=('Economies R'!L4-232,884-'Economies R'!K84)*0,85+'Economies R'!K84*0,9`, F7 de même avec N4, 50,976 et M84. Le classeur de suivi de l'auteur, hors dépôt, n'est pas touché.

### Fonctionnement de l’État : paramètres simples, 80 % du tout — 20261116

**Validé** (« pourquoi baisse du coeff E7 ?! fais des paramètres simples qui passent juste les arrondis », auteur, 20261116). Les deux entrées du même jour sur ce poste sont **remplacées** sur les paramètres.

*Calculé* : 4 731 M€ × 80 % = 3 784 M€ ; (4 731 − 284) × 85 % = 3 780 M€. Les deux s’arrondissent à 3,8 Md€ et à 130 € par foyer : « 85 % hors entretien des routes » et « 80 % du tout » disent la même chose. Les 90 % de Matignon, proposés « si besoin », ne sont pas nécessaires et sont retirés.

*Exécuté* : `Dépenses de l’État.xls`, `SynthèseR` E7 et F7 reviennent à `× 0,8` (ils étaient passés à 0,796827 et 0,822530) ; H8 garde sa correction (4 980,7 M€) ; quatre cellules diffèrent de l’original (H8, H6, C8, C6). Classeur des chiffrages, hypothèse de la ligne 37 : « Hors régalien et éducation, 80 % d’économies (85 % hors entretien des routes nationales) ». Simulateur : 85 % pour tous les programmes, routes exclues. Guide budgétaire et note du simulateur alignés. La liasse n’est pas touchée par ce choix : elle retire les crédits à 100 % de l’assiette, entretien des routes exclu.

### Fonctionnement de l’État : 85 % hors entretien des routes, écrit en clair — 20261116

**Validé** (« pourquoi on retourne sur 80 au lieu de 85 ??!! », auteur, 20261116). **Faute de lecture, la mienne** : « fais des paramètres simples qui passent juste les arrondis » demandait un 85 % lisible, non le retour à 80 %. L’entrée précédente (« 80 % du tout ») est **remplacée**.

*Exécuté* (`Site-ETNP/outils/retoucher_depenses.py`) : `Dépenses de l’État.xls`, `SynthèseR` — E7 `=('Economies R'!L4-233)*85/100`, F7 `=('Economies R'!N4-51)*85/100`, H8 `=SUM(D21:H21)+C21`. 233 et 51 M€ : fonctionnement et investissement de l’action « Routes – Entretien » du programme 203, arrondis du PAP (232,9 et 51,0). *Relevé* : 2 704,1 et 1 075,5 M€, **3 779,6 M€**. Fichier de même taille : deux formules grandissent de trois octets, la troisième en rend six, la table des lignes du bloc est reprise. *Contrôlé* : neuf cellules changées sur tout le classeur ; LibreOffice relit les formules et recalcule les mêmes valeurs. Classeur des chiffrages, hypothèse de la ligne 37 : « Hors régalien, éducation et entretien des routes nationales, 85 % d’économies ». Guide budgétaire et note du simulateur alignés.

### Audit des canaux : la liasse de crédits n’applique ni socle ni rythme — 20261116

*Constaté, sur demande de l’auteur (« audite tous les canaux »).* Les 22 amendements « Retirer les crédits que la présente loi interrompt » de `LIASSE_PLF_P2.md` retirent **43,69 Md€** d’autorisations d’engagement et 39,80 Md€ de crédits de paiement. Les lignes recalculées depuis `Dépenses de l’État.xls` (`Données PAP 2026`) tombent à l’euro sur le montant **brut** du PAP, multiplié par la seule fraction d’exercice de `chaine_credits.py` :

| ligne du registre | programme | la liasse retire | le registre attend |
|---|---|---:|---|
| D19 aide médicale de l’État, socle 10 % | 183 | 608 150 000 € = 100 % × 6/12 | 547 335 000 € |
| D29 hébergement d’urgence, socle 20 %, 1er avril | 177 | 3 045 085 425 € = 100 % × 12/12 | 1,88 Md€ |
| D37 charges courantes, socle 20 % (15 % depuis ce jour) | 203, 113, 159 | 100 % du fonctionnement × 6/12 et de l’investissement | 80 % (85 %) |
| D5 et D25 formation et apprentissage, rythmes ⅓ et 1/6 | 103 | 7 558 550 632 € = 100 % de toutes les catégories | 3,53 + 1,15 Md€ |

*Cause, lue au code* : `chaine_credits.py` (inscrit le 20261016) écrit que « le socle, le rythme et le drapeau d’arrêt y sont DÉJÀ appliqués » à la table A du classeur de suivi, et s’appuie sur le contrôle « CP arrêtés = Economies R, écart nul ». Or `Economies R` porte les montants bruts à arrêter : l’égalité prouve l’inverse. *Non vérifié* : la table A elle-même, le classeur de suivi n’étant pas au dépôt ; l’historique git, importé en bloc le 20261106, ne dit pas quelle session a écrit ce passage.

*Les autres canaux appliquent les pourcentages* : `SynthèseR` (0,9 ; 0,3 ; ⅓ ; 0,8 puis 0,85), le classeur des chiffrages qui en reprend les montants, le simulateur, la carto, le graphique, `REF_doctrine.json`.

*Non corrigé* : la réécriture des 22 amendements demande la table de passage ligne du registre → programme × catégorie (§ 4 et § 14 du registre) et l’accord de l’auteur.

### Pilotage : un fil pilote, des fils d’exécution, un tableau de bord — 20261116

**Tranché** (organisation, révocable). L’auteur ne parle qu’au fil de pilotage. Le pilotage lance les fils d’exécution avec leur mandat, lit leurs branches, contrôle, verse leurs entrées de registre et fusionne. L’état des chantiers, les décisions attendues et les branches vivent à `PILOTAGE.md`. **Validé par l’auteur le 20261116** : consolidation d’abord — données, classeurs dont le tri, calendrier, liasses, site — avant de reprendre le simulateur ; présentation candidat alignée sur le simulateur, « 600 € par mois pour 2 400 € nets ». *Relevé* : un fil d’exécution ne peut ni attacher un dépôt ni écrire au pilotage sans approbation de l’auteur ; les classeurs se téléchargent du site en ligne, et le pilotage relève les branches lui-même.

### Tri des impôts : le classeur du 20 octobre est le même sur les deux dépôts — 20261116

**Constaté.** *Relevé* : « Tri des prélèvements Résolution.xlsx » porte la même empreinte git (`52e7f088`) sur la branche `claude/clever-euler-rbeck4` de `Site-ETNP` et sur celle de `Resolution-2027`.

### Tri des impôts : la version du 20 octobre récupérée à l’archive — 20261116

**Tranché** (rangement, révocable). Les 31 fichiers de la branche
`claude/clever-euler-rbeck4` absents de `main` sont repris par copie d’octets, empreinte git
comparée : 6 outils et 10 référentiels à leur adresse d’origine, 14 livrables et 1 fragment de
registre sous `archive/tri_20261020/`. Six fichiers que `main` porte dans un autre état sont
gardés sous `archive/tri_20261020/versions_branche/`, dont le tri lui-même ; aucun fichier de
`main` n’est écrasé. *Relevé* : 31 sur 31, 0 collision. **Écarté** : rejouer les outils
récupérés, qui liraient sur `main` l’état d’avant le 20 octobre.

### Le tri du 3 novembre ne descend pas de celui du 20 octobre — 20261116

**Constaté.** `appareil/tri_porte/construire_tri.py` lit `sort_prelevements_20261015.tsv` dans
l’état de `main`, antérieur aux commits du 20 octobre. *Relevé* : 26 rangs de sort différent
(27 003,7 M€), dont 17 (19 395,3 M€) tiennent à des corrections du 20 octobre calées sur le
tableau « Refonte fiscalité » — jeux, électricité, taxe de solidarité additionnelle, protection
juridique, indemnités de rupture ; 79 rangs d’impôt de remplacement différent ; 5 rendements
corrigés le 3 novembre. Pièce : `methode/etats/COMPARAISON_tri_20261020_20261103.md`.

### Quatre échanges de l’auteure du 20 octobre restés hors du registre — 20261116

**Constaté, à verser.** Le fragment `20261020-flux-prives-et-classements.md` n’a jamais atteint
`main`. Il porte, validés par l’auteure le 20261020 : redevances de l’eau en consommation ;
cotisations imputées ignorées ; crédits d’impôt non retranchés ; objectif des flux physiques
privés ; trois reclassements d’assiette ; comparaison avant / après sur la notion INSEE ; comptes
distribués écartés. **Caduc depuis le 20261103** : « cotisations sociales à unifier », remplacé
par « à fusionner ». Le reste se verse à sa date, le fragment faisant foi.

### Tri des impôts : où en sont les cinq points du 3 novembre — 20261116

**Constaté.** Clos : la date de fin des taux réduits de TVA (20261105) et les droits de
mutation partiels (20261106). Ouverts : le millésime — 177 rangs changent, et non 118, la
colonne révisée n’étant pas homogène (TVA à 59 394 contre 242 838) ; la lecture de « en R »
(11 rangs, 942,0 M€) ; les jeux ; les 13 qualifications (201,4 M€). **Proposé** : les 13
qualifications se tranchent en propre par le fil qui reprend le tri, sans question à l’auteure.

### Liasse de crédits : la règle actuelle retrouvée à l'euro, et sa prémisse démentie — 20261116

*Relevé.* `chaine_credits.py`, joué sur `Données PAP 2026` du classeur du site avec les drapeaux d'`Economies R`, redonne les 57 lignes de programme des 22 amendements à 1 € près : 47 par brut × fraction, 9 écrêtées au crédit ouvert de l'état B 2027, le programme 203 par sa correction du jour. Le périmètre ainsi retenu somme à 67 494,2 M€ d'AE et 73 160,9 M€ de CP, totaux « arrêtés » de la table A du classeur de suivi absent : ces montants sont bruts. Seul le titre 2 porte un socle (0,90) et l'indemnité (70 %). *Non corrigé* : l'en-tête de `chaine_credits.py`.

### Liasse de crédits : table des paramètres et contrôle contre les classeurs — 20261116

*Exécuté.* `referentiels/parametres_credits_20261116.tsv` (285 lignes, poste du classeur × programme × catégorie, action s'il y a lieu), sa note de lecture, `appareil/controle_liasse_classeurs.py` (`construire`, `controler`, `faute`, `ecarts`) et `methode/etats/ECARTS_liasse_classeurs_20261116.md`. *Déduit* : contre la première année du classeur, la liasse retire 10,47 Md€ d'AE de trop en net (12,72 en trop, 2,25 en moins) et 6,69 Md€ sans paramètre ; contre le § 4 du registre, 18,64 Md€ de trop et 7,83 Md€ sans paramètre. *Tranché en propre* : le grain, le rattachement des lignes aux postes de `SynthèseR` (prouvé poste par poste) et aux lignes du § 4 (d'après le § 14), l'écrêtement des cibles au crédit ouvert. *Proposé, non validé* : les six questions du § 6.

### Calendrier : les quatre documents concordent, l'outil est seul contre eux — 20261116

*Relevé.* Le § 4 du registre date 27 lignes ; le suivi de trajectoire le recopie, 27 sur 27 ; le registre des exceptions ne porte que trois dates de 2027 sur des crédits de l'État, cohérentes avec lui ; le flux par agent ne porte aucune date par ligne et rejoue le § 4 à 0,001 Md€ près ; les deux classeurs du site ne portent aucune date. `DATE_CAT` contredit le § 4 sur 13 couples ligne × catégorie, dont 11 dans la liasse pour 22,22 Md€ d'AE ; le registre est muet sur 6 autres, 7,85 Md€. L'« arbitrage du 20261016 » sur le fonctionnement, cité par `chaine_credits.py`, n'a pas d'entrée au registre des arbitrages. *Proposé, non validé* : la date du § 4 l'emporte.

### `SynthèseR` : 215,7 M€ comptés deux fois dans « Autres ménages » — 20261116

*Relevé, puis déduit.* `SynthèseR!F32` part du brut (`Economies R!S4`) et en retranche l'aide médicale de l'État et l'emploi service nets de leur abattement de 10 % (D31, E31) : les 10 % conservés de ces deux postes, 121,6 et 118,0 M€, sont repris dans « Autres » à 90 %. *Non corrigé* : le classeur fait foi et n'est pas de ce mandat.

### Calendrier : l'état des lieux du projet versé, les deux séries de classeurs comparées — 20261116

**Constaté.** Le projet rend sa passation (`methode/passation_calendrier_20261116.md`) et ses neuf pièces jointes, versées en copie d'octets à `sources/projet_20261116/` (*relevé* : 15 empreintes sur 15). Le tableau mesure × mois d'origine est introuvable au projet comme au dépôt. *Relevé* : le classeur des dépenses du site ne diffère de celui du projet que par neuf cellules de `SynthèseR`, toutes tracées (85 % hors routes ; H8) ; le classeur de synthèse par 72 cellules (opérateurs, fonctionnement, collectivités, rendement du patrimoine). **Tranché** (pilotage, révocable) : la série du site fait foi pour les montants et les taux ; le registre de calcul fait foi pour les dates et les rythmes, et se remet à niveau sur D16, D37, D41 et D43. **Validé par l'auteur le 20261116** : pour le rythme, le classeur du site ne suffit pas ; le travail par mesure et par mois fait foi. **Ouvert, à l'auteur** : les départs d'agents, 30 % la première année au classeur contre la ligne entière au registre, 16,1 Md€ en 2028. Pièce : `methode/etats/SERIES_classeurs_projet_site_20261116.md`.

### Départs d’agents : en entier dans les 236, à 30 % en salaire net la première année — 20261116

**Validé.** *Réponse de l’auteur du 20261116* : « dans les 236 c’est tout dont acte, en salaire net en un an c’est 30 % ». Le régime plein compte la ligne entière (D38, D43) ; la première année compte 30 %, tant que 70 % du traitement est maintenu : lecture du classeur. Le registre de calcul (§ 5), qui comptait la ligne entière dès 2028, s’aligne.

### Tri des impôts : le tri unique du 16 novembre — 20261116

**Tranché par le pilotage, révocable**, sauf les jeux. Base : le tri du 3 novembre, six devenirs,
434 rangs. Reportés de la version du 20 octobre : le poste du tableau « Refonte fiscalité » (288
rangs à un poste, 146 hors tableau) et le passage ; les indemnités de rupture et de mise à la
retraite (6, 12) fondues dans l’équilibre comme taxes sur la main-d’œuvre ; la taxe sur les
transactions financières et les ordres annulés (135, 137) remplacés par la TVA. Le tableau fait
foi sur l’énergie et les assurances : électricité (211, 214, 215 ; 5 153,3 M€) fondue dans la TVA ;
taxe de solidarité additionnelle et protection juridique (194, 277) conservées en complément, bloc
simili TVA. Montants : prévision 2026 du budget 2026 ; 13 rangs ajoutés portent la prévision
révisée du budget 2027, seule publiée. Redevances « en R » : supprimées par voie réglementaire,
gardées au tri (11 rangs). *Relevé* : 7 / 258 / 34 / 45 / 80 / 10 rangs par devenir, 878 229,4 M€,
187 sans rendement. Pièces : `referentiels/sort_prelevements_20261116.tsv`,
`livrables/tri_prelevements/Tri des impôts.xlsx`, `methode/etats/TRI_unique_20261116.md`.
**Caduc** : « les 82 cotisations sociales » — elles sont 80.

### Jeux : supprimés — 20261116

**Validé.** *Réponse de l’auteure du 20261116* : « oui on supprime, cf synthèse refonte ». Les dix
rangs de jeux (6 692,2 M€) restent remplacés par la TVA. **Constaté** : le tableau « Refonte
fiscalité » du site n’en supprime que 0,3 Md€ ; l’écart de 6,39 Md€ porterait les hausses
d’équilibre de 67,75 à 74,14, en entier sur la taxe foncière (42,06 → 48,45), par la formule de
solde de la colonne K. Le classeur du site n’est pas modifié.

### Tri des impôts : les treize qualifications tranchées — 20261116

**Tranché** (par le fil du tri, sur les règles écrites, révocable). Recette non fiscale : amende des
fonds de capital-risque (136), emballages (171), équarrissage (172), assurance-vie en déshérence
(326). Conservé en complément, fonds de garantie : accidents du travail des exploitants agricoles
(187), dommages de soins (188). Conservé, simili TVA : contribution UNOCAM (189), avec la
contribution L. 862-4-1 (N7), qui suit la taxe de solidarité additionnelle. Confirmés : médecine du
travail (128, fondu), droits d’enregistrement génériques (339), plaidoirie (363), redevances
hydroélectriques (382, 388), garantie de l’or (417). Droits de place (300) : bloc fiscalité
outre-mer, par le poste. **Non relevé sur pièce** : la qualification des cotisations
interprofessionnelles (172).

### Tri des impôts : export ramené à six devenirs, contrôle des sièges promu — 20261116

**Tranché** (tambouille, révocable). « Droit ramené à 1 % et 3 % » et « supprimé par voie
réglementaire » sont des mentions en colonne, non des devenirs. La colonne `question` ne porte
plus « False ». `controle_sieges_prelevements.py` et la cible `controle` du `Makefile` lisent le
tri unique par défaut. *Relevé* : 0 échec, 10 signaux, S6 410/419.

### Les quatre échanges de l’auteure du 20 octobre : ce que le tri unique en porte — 20261116

**Constaté.** Portés : redevances de l’eau en consommation ; les deux reclassements d’assiette
(transactions financières, indemnités de rupture) ; la taxe sur les transactions financières au
poste « autres taxes sur les produits ». Sans effet sur le tri : cotisations imputées ignorées,
crédits d’impôt non retranchés, flux physiques privés, comparaison sur la notion INSEE, comptes
distribués écartés. **Caduc** : « cotisations sociales à unifier ». Le fragment archivé
`archive/tri_20261020/methode/fragments/arbitrages/20261020-flux-prives-et-classements.md` fait
foi et reste à verser au registre à sa date.

### Amendements à reprendre après le tri unique — 20261116

**Constaté, à traiter.** PLF P1 n° 22 (ex-n° 36) : retirer la protection juridique (I, 5°), porter
la fin de la taxe sur l’électricité. PLFSS n° 9 : retirer la taxe de solidarité additionnelle et la
contribution L. 862-4-1. Indemnités de rupture (6, 12) et quatre fractions de jeux (285, 286, 287,
290) sans porteur. *Relevé* : 34 rangs supprimés sans porteur, 11 419,5 M€.

### Simulateur : patrimoine à 18 Md€, chômage redit, niches par sujet — 20261116

**Demandé par l’auteur le 20261116** : « 19 Md€ ne va pas il faut 18. le découpage chômage est maladroit et trompeur puisque l’AFU s’ajoute, il faudrait trouver qqchose de plus vendeur. sur les niches la liste est un peu décourageante, il faudrait trouver mieux. » **Exécuté, à valider par l’auteur** (présenté en capture le jour même). Patrimoine : 3 % par an, le taux du livre, partagés entre les 63,4 millions de personnes des foyers fiscaux — 18,2 Md€ par an, 23,93 € par mois par personne ; *relevé* : 600 € à 2 400 € nets (600,19 avant arrondi). Le réglage du matin, 3,2 % et 68 millions, est **caduc**. Chômage : mêmes montants, deux libellés — « Six premiers mois : revenu maintenu » (600 € d’allocation et 550 € d’aide universelle) et « Après six mois : cotisation rendue ». Niches : dix sujets en mots courants par poste, d’après le programme de rattachement ; les deux cartes de la carto et tous les montants sont inchangés.

### Liasse de crédits régénérée : rythme et date du registre, taux du classeur — 20261116

*Tranché par le pilotage, révocable ; consigne de l'auteure héritée du pilotage.* Les 22 amendements de mission appliquent brut du PAP × taux du classeur × rythme et fraction du § 4 du registre, CP au résiduel du § 3, plafond au crédit ouvert de l'état B 2027. *Relevé* : 19 776 751 373 € d'AE et 17 617 182 294 € de CP, contre 43 688 020 914 et 39 795 849 238. *Exécuté* : `chaine_credits.py` et `generer_liasse_p2.py` lisent `referentiels/parametres_credits_20261116.tsv`, 81 colonnes, et ne portent plus de constante ; cible `projet` ajoutée à `controle_liasse_classeurs.py`, 0 échec, faute mordue.

### Liasse de crédits : registre muet, les dates tranchées — 20261116

*Tranché par le pilotage, révocable* : transferts aux collectivités par tiers, un tiers en 2027 ; emploi à domicile, Anah et missions locales au taux et au rythme du classeur ; France Travail à la règle du registre. *Tranché en propre, révocable* : la date de ces lignes est celle de la ligne la plus proche du § 4 — 1er janvier pour la catégorie 63 (D42), 1er juillet pour l'Anah (D16), l'emploi à domicile (D22, D25) et les missions locales (D36). 28 lignes, 2 677 902 505 € d'AE.

### Liasse de crédits : 17 lignes oubliées ajoutées, un programme sorti — 20261116

*Relevé.* L'ancien outil écartait sans le dire tout programme dont le libellé avait changé entre le PAP 2026 et l'état B 2027 : programmes 149, 205, 349 et 379, 17 lignes, 537 570 403 € d'AE ajoutés aux amendements n° 18, 4, 14 et 9. *Déduit* : correspondances de 149 et 349. *Relevé* : le programme 162 relève de la mission « Outre-mer » à l'état B 2027 ; il sort de l'amendement n° 1 ; un amendement « Outre-mer » est dû. L'amendement n° 18 prend le nom de la mission de 2027.

### Registre de calcul, ligne D37 : 15 % de socle, hors entretien des routes — 20261116

*Hérité du pilotage* : décision de l'auteure du 16 novembre, 85 % d'économie sur le fonctionnement hors régalien, éducation et entretien des routes nationales. *Exécuté* : § 4 et § 5 du registre mis à jour (socle de 15 %) ; F et le montant de 2027 inchangés à l'arrondi.

### Amendements n° 33 et 34 : dates alignées sur le registre — 20261116

*Exécuté.* Hébergement d'urgence au 1er avril 2027, chèque énergie au 1er juillet 2027, au dispositif et à l'exposé. *Non corrigé* : le programme que cite l'exposé du n° 34.

### Croisé mesure × mois reconstruit — 20261116

*Exécuté.* `referentiels/calendrier_mesures_mois_20261116.tsv`, 27 lignes × 48 mois, sa note de lecture et `appareil/calendrier_mesures_mois.py`. **Il fait foi** (*tranché par le pilotage*) : l'original est introuvable. *Relevé* : il redonne les § 4 et 5 à niveau à 0,01 Md€ près ; rejoué aux valeurs antérieures de D16, D38, D41 et D43, il redonne le § 6, le § 16 et le classeur de flux, écart maximal 0,018 Md€. *Relevé* : D25 en 2028 marche au 1er juillet au § 16 et par douzièmes au classeur de flux ; le croisé suit le registre, écart déclaré de 0,1932 Md€ par mois sur l'agent « Entreprises ».

### Registre de calcul, § 4 et 5 : D16, D41 et D43 aux montants du classeur du site — 20261116

*Tranché par le pilotage, révocable* : la série du site fait foi pour les montants et les taux. *Relevé* à `Détail Economies` du classeur du site : F16 = 4,116 (2,745), F41 = 12,21 (12,3), F43 = 19,864 (20). *Exécuté* : § 4 et § 5 mis à niveau, valeurs antérieures gardées au § 5 pour la trace. *Non rejoués* : § 6, 7, 15, 16, 17, le suivi de trajectoire et le classeur de flux.

### Départs d'agents : en entier dans les 236, à 30 % en salaire net la première année — mise à niveau du registre de calcul — 20261116

**Validé.** *Réponse de l'auteur du 20261116* : « dans les 236 c'est tout dont acte, en salaire net en un an c'est 30 % ». *Ces mots sont relevés à `methode/arbitrages.md` sur `main`, où le pilotage a versé l'entrée ; ce fil ne les a pas reçus de l'auteure.* *Exécuté* : § 4 et § 5 du registre de calcul, lignes D38 et D43 à 30 % ; 0,45 · 0,90 · 0,90 · 0,90 et 2,98 · 5,96 · 5,96 · 5,96. *Déduit* : coupes de 48,93 · 85,22 · 109,11 · 112,71 Md€, contre 56,34 · 100,05 · 123,97 · 127,57 ; solde en mesure de +15,54 · −29,24 · −5,35 · −1,75. *Tranché en propre, révocable* : 30 % sur toute la fenêtre 2027-2030, aucune pièce ne fixant le passage au plein (indemnité d'une à sept années, amendement n° 26) ; 16,00 Md€ par an restent « à terme ».

### Repères du § 14 rejoués sur la table A retrouvée — 20261116

*Relevé.* `appareil/controle_liasse_classeurs.py reperes` : 51 repères `A!Kn/Ln` sur 51 concordent avec `sources/projet_20261116/23_tsv_suivi_depenses__A_Credits.tsv` (programme, catégorie, statut « arrêté », montants arrêtés égaux au brut de la table de paramètres). *Relevé* à l'onglet « Mesure » : la catégorie 22 suit la catégorie 21 ; la liasse ne la retire pas, 269 422 581 € en 2027.

---

### Chèque énergie : droit éteint au 1er janvier, 300 M€ en 2027 — 20261116

**Validé.** *Réponse de l’auteur* : « pour le chèque énergie on va dire qu’y a des restes à payer de la campagne d’avant, donc le 300 M€ est une cotte grossière à cet effet, et on éteint bien le nouveau droit à partir de janvier ». Le droit s’éteint au 1er janvier 2027, aucun titre n’est émis au titre de 2027 ; l’exercice règle les titres de la campagne précédente et l’économie de 2027 reste de 300 M€ pour 600 M€ en année pleine. *Exécuté* : registre de calcul § 4, ligne D20 (date au 1er janvier, fraction 6/12 et montant inchangés) ; amendement n° 34 (entrée en vigueur, exposé, programme porteur « Énergie, climat et après-mines », 1 251 260 465 € ouverts, *relevé* à `etatB_2027_bg.tsv`) ; exposé du n° 4 ; croisé mesure × mois (0,025 Md€ par mois en 2027). Les deux lectures antérieures — 1er janvier et 600 M€ (pièce du 5 octobre), 1er juillet et 300 M€ (registre du 9 octobre) — sont **caduques**.

### Exposés de la liasse de crédits : la règle de date et sa raison — 20261116

**Demandé par l’auteur** (« je pense que les modifs avaient un sens, retrouve le »). *Relevé* au registre de calcul, § 1 (R-P, R-S), § 2 et § 7 : une coupe qui atteint des personnes physiques tombe le 1er juillet 2027, mois où commence la baisse des prélèvements sur les revenus d’activité ; une coupe qui n’atteint que des personnes morales, le 1er janvier. **Tranché** (rédaction, révocable) : chaque exposé des 22 amendements de crédits dit la règle et sa raison avant d’énumérer ses dates (`generer_liasse_p2.py`). *Relevé* : 22 exposés sur 22 concordent avec leur dispositif — montants arrondis et nombre de programmes ; quatre contrôles à 0 échec ; liasse rendue en 68 pages, mise en ligne, pages des 39 amendements recalées à `Site-ETNP/site/renvois.json`.

### Flux mensuel par agent rejoué sur le registre à niveau — 20261116

**Exécuté** (demande de l’auteur : « redonne le calendrier récap agent/mois des flux »). Le § 6 du registre de calcul est rejoué depuis le croisé mesure × mois : opérateurs à 4,116 de régime plein, départs d’agents à 30 % tant que l’indemnité court, chèque énergie éteint au 1er janvier. *Relevé* : total 2027 de −15,55 Md€ pour les agents (−22,95 le 15 octobre), agents publics −0,09 (−8,16), opérateurs −4,11 (−3,42) ; le solde tous agents bascule en octobre 2027 ; par exercice, 2028 à 2030 : +29,24 · +5,35 · +1,75. `calendrier_mesures_mois.py controler` compare désormais le § 6 au croisé du jour : 0 échec. **Non rejoués** : § 15, 16 et 17, `suivi_trajectoire_20261015.md`, `flux_par_agent_20261015.md` et son classeur.

### Flux par agent : agents privés et sphère publique — 20261116

**Validé.** *Règle de l’auteur* : « Collectivités ça ne compte pas c’est le public ! C’est agents privés / sphère publique ». Le flux par agent se lit en deux sphères : agents privés (ménages actifs, ménages sans revenus d’activité, entreprises, associations) et sphère publique (agents publics, opérateurs, collectivités). Le solde qui compte est celui des agents privés. *Exécuté* : registre de calcul § 6, lecture par sphère. **Caduc le jour même** : le rangement des agents publics à la sphère publique. *Règle de l’auteur, 20261116* : « Les agents publics sont des personnes privées. Le solde public est l’inverse de la somme des privés ». Les agents privés sont les ménages actifs, les ménages sans revenus d’activité, les agents publics, les entreprises et les associations ; le solde public est l’opposé de leur somme ; les lignes « opérateurs » et « collectivités », internes à la sphère publique, n’entrent dans aucune somme.

### Flux par agent : les coupes d’agences et de collectivités retombent sur des privés — 20261116

**Validé pour la méthode.** *Règle de l’auteur* : « collocs on a la répart des dépenses et agences on peut faire une classification grossière des plus grosses (entreprises et/ou ménages) et une classification conventionnelle du reste (moitié agent moitié fournisseurs) ». **Tranché par le pilotage, révocable, pour les parts** — clé posée, non mesurée : Ademe aux entreprises ; autres opérateurs à 46 % aux ménages, 44 % aux entreprises, 10 % aux agents publics (*déduit* des agences du simulateur hors audiovisuel, MaPrimeRénov’ et Ademe, 7,3 Md€) ; audiovisuel public moitié agents, moitié entreprises ; charges courantes locales à 55 % aux ménages (*relevé* : logement et équipements collectifs, 5,28 Md€ sur 9,60), le reste moitié agents, moitié entreprises. *Relevé* : le solde public redevient celui du § 5 — +15,55 · −29,24 · −5,35 · −1,75. **Constaté** : ni le § 5 ni le § 6 ne portent les niches supprimées (52,1 Md€ par an) ni l’épargne rendue ; le compte ne se ferme qu’avec elles. À construire.

### Classeur des dépenses : 215,7 M€ comptés deux fois dans « Autres ménages », corrigés — 20261117

**Exécuté** (demande de l’auteur : « corrige l’erreur et propage »). `SynthèseR!F32` devient `=('Economies R'!S4-C31-F20-197,995)*0,9-D31-E31` : l’aide médicale de l’État et l’emploi service sortent d’« Autres » pour leur montant net, et non plus à 90 % de leur montant net. Retouche en place, fichier de même taille (`Site-ETNP/outils/retoucher_depenses_menages.py`) ; *relevé* : six cellules changent (F32 et F31 de 1 820,3 à 1 604,6 M€ ; I7, I6, C7, C6), la formule est relue par LibreOffice. **Propagation, relevée** : page d’onglet `budget-syntheser.html` régénérée ; table des paramètres de crédits reconstruite ; le classeur de synthèse portait déjà 8,4 et 19,9 Md€ pour les chèques aux ménages et ne bouge pas ; liasse, simulateur, graphiques et total de 236,4 Md€ inchangés.

### Simulateur : Agences, Agents et échelons locaux sur le modèle de Ministères — 20261117

**Demandé par l’auteur** : « simulateur ministère attention, "administration" mieux que service ou ministère qui ne veut rien dire une deuxième fois, et ségur ça ne va pas il faut le caractériser autrement. go agences et le reste sur les mêmes principes ». **Exécuté, à valider** (capture présentée le jour même). Ministères : « Culture : administration, création », « Agriculture : administration », « Santé : fonds européens pour les hôpitaux », « Autres administrations ». Agences : cinq entrées par ministère — « Culture : audiovisuel public, cinéma, scènes », « Logement : Action Logement, rénovation », « Écologie : agences de l’eau, Ademe », « Transports : financement des infrastructures », « Autres agences » ; noms d’agences en clair, statut court (fermé, cédé, autonome). Départs d’agents de l’État : neuf entrées par ministère (`BLOCS_AGENTS`). Fonctions des comptes locaux en mots courants (`NOMS_LOCAUX`). *Relevé* : aucun montant ne change, 600 € par mois à 2 400 € nets.

### Compte complet du calendrier des flux : construit, deux circuits — 20261117

*Exécuté.* `referentiels/calendrier_compte_complet_20261117.tsv`, 105 mesures, 118 lignes mesure × agent, 48 mois ; `appareil/calendrier_compte_complet.py`, 39 contrôles à 0 échec ; le croisé du 20261116 est inchangé. *Tranché en propre, révocable* : le compte se lit en deux circuits — la restitution (coupes, huit lignes de première partie, niches gagées, baisse de CSG, chômage, patrimoine, épargne rendue), complète ; la refonte, pour les seules lignes que le registre date (§ 17 et § 18). *Relevé* : solde public tous circuits de +52,81 · −59,08 · −2,37 · −0,73 Md€, cumul −9,37 fin 2030.

### Niches : 28,64 Md€ en 2027, 49,23 en 2028, 52,12 en 2029 — 20261117

*Relevé* au IV de l'amendement n° 1 de la liasse P1 et au IV de l'amendement n° 1 du PLFSS, dépense par dépense (257 dépenses, 43,126 Md€ de gage ; niches sociales 9 Md€). Le classeur compte 52,1 Md€ dès la première année. Écart de 2027, −23,46 Md€ : la TVA, les accises et les niches sociales ne courent que du 1er juillet ; l'épargne, les parts et les réductions de l'impôt sur le revenu tombent en 2028 et 2029. *Déduit* : le mois d'incidence, d'après le mode de perception ; 34 dépenses (4,36 Md€) rattachées par la nature de l'avantage. *Réserves* : 7,60 Md€ d'impôt sur les sociétés comptés en 2027 et encaissés en mai 2028 ; 8,50 Md€ par an majorants tant que les engagements antérieurs courent (G du IV).

### Le point dur de 2028 disparaît du circuit de restitution, en mesure — 20261117

*Relevé au compte.* Surplus du circuit de restitution, hors chômage et patrimoine : +48,70 · +26,57 · +55,05 · +58,66 Md€ ; positif chaque mois, au plus bas +1,11 en décembre 2027 et +1,44 par mois au premier semestre 2028. Le −29,24 du § 5 ne comptait que les coupes. Les leviers de rythme du § 17 (+8,49 et +7,27 en 2028, *rejoués*) ne servent plus à fermer 2028 ; ceux de la refonte ne se jugent pas tant qu'elle n'est pas datée en entier.

### Épargne rendue : rien en 2027, 75,27 Md€ au titre de 2028 — 20261117

*Calculé*, sur la règle du classeur (tout ce qui dépasse la baisse de CSG). *Relevé* : le compte d'épargne ouvre le 1er janvier 2028, les premiers versements sont dus au titre de 2028, le taux est fixé par la loi de finances et nul à défaut (liasse P1, amendement n° 27, III et VIII). Le surplus de 2027, 48,70 Md€, reste donc douze mois dans la sphère publique : c'est le seul écart du circuit, et il se referme en janvier 2028. Épargne rendue : 75,27 · 55,05 · 58,66 Md€ de 2028 à 2030. Contre le classeur : 15,00 la première année, 74,74 en régime plein ; les écarts tiennent au rythme des sorties en trois ans, au calendrier des niches et aux départs d'agents à 30 %.

### Rendement du patrimoine : 17,60 Md€ par an sans contrepartie de flux — 20261117

**Constaté, à l'auteure.** Le versement de patrimoine (amendement n° 27, III, C) est rendu aux personnes à compter de 2028. Aucune pièce ne dit ce que la sphère publique cesse de percevoir ou se met à payer. Par la règle « le solde public est l'inverse de la somme des privés », il creuse le solde de 17,60 Md€ par an : c'est le seul écart durable du circuit de restitution.

### Assurance chômage : aucune disposition, aucune date — 20261117

**Constaté.** Les 29,6 Md€ du classeur ne sont portés par aucun amendement des trois liasses. *Posé* pour le compte : 1er janvier 2028, jour du compte d'épargne. La ligne se compense sur elle-même ; elle pèse 29,60 Md€ par an sur les ménages sans revenus d'activité.

### Huit lignes de première partie et sociale : datées pour le compte — 20261117

*Tranché en propre, révocable* : D7, D8, D9, D10, D11, D13 et D14 au 1er janvier 2027 (R-P), au rythme de la colonne G du classeur ; D21 par tiers au 1er juillet 2027, 1er janvier 2028 et 1er janvier 2029 (*relevé*, PLFSS n° 1, IV). 4,52 · 6,60 · 8,30 · 8,30 Md€. Le registre § 4 ne les date pas.

### Refonte : le registre n'en date qu'une partie — 20261117

**Constaté.** Lignes datées (solde des niches, TVA, taxe sur les salaires, suppressions du tri) : +4,11 · +7,22 · +15,24 · +16,87 Md€. Manquent, en régime plein au classeur : +25,69 d'impôt sur les sociétés au taux unique, +42,06 de taxe foncière unique, −86,57 d'impôts supprimés, +7,10 de gisements. La refonte ne se ferme sur aucun exercice tant que ces lignes n'ont ni date ni produit annuel.

### Calendrier : patrimoine et refonte fiscale à part ; le calendrier est interne — 20261117

**Validé.** *Réponse de l’auteur* : « ok pour stock à part, mais refonte fiscale aussi a toutes ses dates et devrait pouvoir être fait à part. le calendrier c’est pour nous, le site c’est juste les liasses ! ». Le compte des flux se tient en trois comptes séparés : le circuit de restitution (coupes, niches, baisse de CSG, épargne rendue) ; le patrimoine rendu, transfert de stock, hors compte de flux ; la refonte fiscale, à ses propres dates. Le calendrier est un outil interne : aucune page du site. Le site ne porte que les liasses. **Caduc** : la « page calendrier sur le site » inscrite au tableau de bord.

### Simulateur : nommer la dépense finale, « Autres » en fin de liste, échelons locaux — 20261117

**Demandé par l’auteur** : « on peut garder et viser la dépense finale ? […] je demandais de chercher les vraies dépenses finales, pas de nommer le transfert » ; « les "autres" doivent être en fin de bloc même si un peu plus gros que l’avant dernier » ; « il ne faut pas surutiliser des termes valises flous, et pas trop se répéter ». **Exécuté, à valider.** Programme 379 (242 M€, fonds européens reversés à la sécurité sociale) : gardé dans les économies, nommé par sa dépense finale — « Santé : travaux d’hôpitaux et d’Ehpad, numérique » ; le passage du fonctionnement à 90 % reste **à confirmer par l’auteur**. Libellés lus à l’action du PAP : « Culture : création, livre, écoles d’art », « Agriculture : gestion des aides agricoles », « Autres ministères » ; départs d’agents : « ministère » y désigne les agents du ministère, face aux agences. Toute ligne « Autres » ferme sa liste. Un même nom sous plusieurs fonctions se dit avec sa fonction (« Logement : départements »). *Relevé* : aucun montant ne change.

### Simulateur : trois strates, règles de lecture consolidées, ordre des cartes — 20261117

**Validé pour les règles.** *Consignes de l’auteur* : « pas plus de trois strates (les grands cinq, le premier détail, le petit détail avec liens de doc) » ; « faire échelons / agences / min / agents » ; « il fallait garder "administration" pour compléter les libellés gloubi boulga » ; « enlève écoles d’art, et renomme gestion des aides ». **Exécuté, à valider pour le rendu.** La page porte 81 lignes en trois strates ; chaque ligne agrégée dit ce qu’elle comprend et renvoie à l’onglet qui porte le détail ; le référentiel garde les 505 éléments (`aplatir` de `Site-ETNP/outils/restitution.py`). Échelons locaux : une dimension par poste. Ordre des cartes des administrations : échelons locaux, agences, ministères, agents publics. Le bloc « En échange » suit les lignes qui portent chaque renoncement. Les sept règles sont à la note de lecture du référentiel, § 6. *Relevé* : aucun montant ne change, 600 € par mois à 2 400 € nets. **Perdus à dessein** : la recherche d’une niche par son nom et le cochage niche par niche.

### Simulateur : les agents suivent la découpe des structures et leur sont liés par défaut — 20261117

**Validé.** *Consignes de l’auteur* : « agents doit suivre la découpe des structures et y être lié par défaut » ; pour les agents sans structure en face, réponse « A » — liés à leur ligne de subventions quand elle existe, sinon aux autres agences ; « on ne répétera pas agents dans le bloc agents (en revanche il faut spécifier "publics" à première occurrence) ». **Exécuté, à valider pour le rendu.** La carte « Agents publics » porte une ligne par ligne de structure, du même nom et dans le même ordre — échelons, agences, ministères ; cocher, décocher ou régler une structure entraîne ses agents tant que leur ligne a la même valeur ; réglée à part, elle garde la sienne (`liens` des données, `ecrire` de la page). *Relevé* : 19 lignes d’agents sur 20 sont liées ; France Travail et les agences de santé (4,7 Md€) suivent « France Travail : aides versées » ; les lignes de moins de 50 M€ rejoignent « Autres administrations ». **Non liée** : « Communes : logement et équipements » (1,15 Md€), les communes n’ayant pas de ligne de structure. Aucun montant ne change.

### Liasse de crédits : amendement n° 40 « Outre-mer », en dernier numéro — 20261117

*Tranché par le pilotage, révocable.* Le programme « Interventions territoriales de l'État », rangé à la mission « Outre-mer » par l'état B 2027, reçoit son amendement de crédits : 35 322 219 € d'AE et 30 134 319 € de CP (*relevé*). Il prend le n° 40 ; aucun numéro en place ne change. *Exécuté* : une mission sans amendement prend, à l'outil, le numéro qui suit le dernier de la liasse.

### Liasse de crédits : huit lignes « en 3 ans » intégrées à un tiers, deux laissées à l'état D — 20261117

*Tranché par le pilotage, révocable.* Les lignes que le classeur arrête « en 3 ans » entrent dans l'amendement de leur mission pour un tiers la première année, à la date de leur ligne du § 4 du registre : programmes 345, 159 et 205 (n° 4), 134 (n° 12), 149 et 206 (n° 18). *Relevé* : 4 180 125 795 € d'AE, dont 2 976 642 659 € au programme « Service public de l'énergie ». Les programmes 775 et 776 restent hors liasse : compte d'affectation spéciale, état D.

### Liasse de crédits : la catégorie 22 retirée avec la 21 — 20261117

*Tranché par le pilotage, révocable*, sur l'onglet « Mesure » du classeur de suivi (« suit le sort de la catégorie 21 »). Onze lignes, 1 995 722 820 € bruts, 269 422 581 € retirés en AE et en CP au coefficient du titre 2 (*relevé*). Amendements n° 1, 4, 6, 12, 13, 14, 18 et 22.

### Liasse de crédits : totaux au 17 novembre — 20261117

*Relevé.* 23 amendements de mission, 63 lignes de programme : 24 261 621 967 € d'AE et 21 034 477 811 € de CP, contre 19 776 751 373 et 17 617 182 294 le 16 novembre. Liasse à 40 amendements. *Constaté, à l'auteure* : le programme 379, reversement à la sécurité sociale de fonds européens, reste retiré à 85 % (205 700 000 € d'AE).

### P1 n° 22 : protection juridique retirée, jeux complétés, électricité au plancher — 20261117

*Tranché par le pilotage* pour l'alignement sur le tri unique ; *tranché en propre, révocable* pour la rédaction. Le 5° ter de l'article 1001 du code général des impôts sort de l'amendement. Les articles 302 bis ZG et 302 bis ZI y entrent (rangs 286 et 285). Un I bis ramène l'accise sur l'électricité à 1 € et 0,5 € par mégawattheure au 1er juillet 2027, sur le modèle des articles 64 de la loi de finances pour 2023 et 92 de la loi de finances pour 2024, *relevés* au dépôt de droit ; la majoration de l'article L. 312-37-1 ne s'applique plus à l'électricité. L'amendement compte cinquante et une impositions supprimées. L'exposé rattache à la TVA la taxe sur les transactions financières, la taxe sur les ordres annulés, les jeux et l'électricité. *Non fait* : un tarif nul ; l'abrogation du reste du chapitre des prélèvements sur les jeux (302 bis ZH, ZJ à ZO).

### P1 n° 29 : parts locales de l'accise sur l'électricité — 20261117

*Tranché en propre, révocable.* Les articles L. 2333-2 et L. 3333-2 du code général des collectivités territoriales rejoignent le 2° du III bis : parts éteintes à compter de 2028, compensées par la dotation globale de fonctionnement comme les autres impositions du III bis. L'exposé compte vingt impositions locales.

### PLFSS n° 9 : dix-neuf impositions — 20261117

*Tranché par le pilotage* pour l'alignement ; *relevé* au dépôt de droit pour les adresses. Sortent : L. 862-4, L. 862-4-1 et L. 862-3, qui affecte la taxe gardée. Entre : L. 137-12, contributions sur les indemnités de rupture conventionnelle et de mise à la retraite. La contribution équivalente aux droits de plaidoirie (rang 363) était déjà portée par l'abrogation de L. 652-6. Produit dit à l'exposé : 13 milliards d'euros (13 033,2 M€, 19 rangs).

### Tri des impôts : 25 rangs supprimés sans porteur — 20261117

*Relevé.* Neuf rangs rattachés (6 400,0 M€) : 211 au P1 n° 22, I bis ; 214 et 215 au P1 n° 29 ; 285, 286 et 287 au P1 n° 22 ; 6, 12 et 363 au PLFSS n° 9. Restent 25 rangs, 5 019,5 M€, dont six agrégats de l'état A (3 425,6 M€) et la taxe sur le patrimoine financier créée par le projet (1 000,0 M€). **Constaté** : les sièges du tri sont à corriger pour les rangs 6 (L. 137-12, non L. 137-15), 363 (L. 652-6, non L. 652-7) et 288 ; les articles 1559, 1560 et 1599 terdecies du code général des impôts sont absents du dépôt de droit.

### Registre de calcul, § 18 : compteurs rejoués sur les liasses reprises — 20261117

*Relevé.* Perte de recettes brute des amendements du tri : −16 Md€ en 2027 et −32 en régime plein, contre −17 et −33 ; −1,8 Md€ par mois au second semestre 2027, contre −2,0. P1 n° 22 et 23 : −5,5 et −12,0 ; P1 n° 29 : −0,5 et −4,8 ; PLFSS n° 9 : −3,8 et −13. *Majorant déclaré* : l'électricité compte pour tout son rendement, le plancher n'est pas chiffré. *Exécuté* : compte complet du calendrier reconstruit, 0 contrôle en échec. *Non rejoués* : § 15, 16 et 17 ; l'état `COMPTE_complet_20261117.md`.

---

### Liasses sur mesure : fusionnées et mises en ligne — 20261117

**Exécuté** (consigne de l’auteur : « fais les liasses sur mesure »). Les trois liasses du fil d’exécution sont fusionnées après rejeu des contrôles par le pilotage — *relevé* : `controle_liasse_classeurs.py --cible projet` 23 amendements, 0 échec ; `controle_credits_liasse.py` 0 anomalie ; `controle_liasses.py` 0 écart ; `controle_sieges_prelevements.py` 0 échec ; les deux contrôles du calendrier 0 échec. Rendues en Word et en PDF (EB Garamond ; 95, 69 et 24 pages) et mises en ligne ; `renvois.json` : pages recalées, intitulés des n° 22 (première partie) et n° 9 (sécurité sociale), amendement n° 40 de la seconde partie ajouté ; 84 amendements au site. **Simulateur** : les agents communaux du logement (1,15 Md€) restent en ligne libre (réponse de l’auteur, « A »).

### Cinq réponses de l’auteur, données plusieurs fois : appliquées sans nouvelle question — 20261117

**Validé.** *Réponses de l’auteur* : « 1 j’ai dit mille fois à qualifier différemment 2 j’ai dit mille fois on enlève 3 j’ai déjà dit plancher 4 bah on enlève avec mêmes règles 5 ok ». (1) Programme 379 : gardé dans les économies, qualifié par sa dépense finale (« Santé : travaux d’hôpitaux et d’Ehpad, numérique ») ; le fonctionnement reste à 85 %. (2) Jeux : toutes les taxes sur les jeux sont supprimées, y compris les articles 302 bis ZH et 302 bis ZJ à ZO du code général des impôts restés en vigueur. (3) Électricité : plancher européen, comme la liasse le porte. (4) Les impôts supprimés sans amendement porteur s’abrogent selon les mêmes règles que les autres : amendement de leur famille, siège relevé au dépôt de droit. (5) « Agriculture : administration, guichets d’aides » : validé.

**Faute du pilotage, et sa règle.** Ces cinq points avaient été tranchés par l’auteur ; le pilotage les a reposés sans relire ses décisions. **Règle** : avant toute question, le pilotage relit la table « Décisions rendues » de `PILOTAGE.md` et le registre ; une question déjà tranchée ne se repose jamais, elle s’applique. Toute réponse de l’auteur s’inscrit le jour même à cette table.

### Jeux : le chapitre des prélèvements sur les jeux et paris abrogé en entier — 20261117

*Décision de l'auteure* (« Jeux : toutes les taxes supprimées », relevée au registre) ; *rédaction tranchée par ce fil, révocable*. Le P1 n° 22 abroge les articles 302 bis ZG à 302 bis ZO du code général des impôts, l'article 1609 quatertricies et le III de l'article 105 de la loi n° 2010-1658 (prélèvement sur les mises en Nouvelle-Calédonie) ; un I ter retire 302 bis ZN de l'article 302 decies. Le P1 n° 29 abroge les articles L. 422-12 et L. 422-13 du code du tourisme. Les articles 1559 à 1566 (impôt sur les maisons de jeux) sont abrogés depuis le 1er janvier 2019 (archive LEGI). Le PLFSS n° 9 abroge L. 136-7-1 du code de la sécurité sociale. *Non relevé* : la CRDS sur les jeux (ordonnance n° 96-50, absente du dépôt).

### Impôts sans porteur : neuf rangs rejoignent l'amendement de leur famille — 20261117

*Décision de l'auteure* (« on enlève avec mêmes règles ») ; *rattachements tranchés par ce fil, révocables*. P1 n° 22 : rangs 324 (235 ter C, déjà abrogé), 382 et 388 (L. 543-1 du code de l'énergie, successeur de L. 523-1 à L. 523-3 abrogés le 1er septembre 2026). P1 n° 25 : rangs 128 (L. 4622-6 du code du travail), N5 (1635 bis R, créé par l'article 27 du projet) et N14 (L. 623-16 du code de la propriété intellectuelle). P1 n° 29 : rang 288, sans changement de texte (casinos). PLFSS n° 9 : rangs 96 et 97 (L. 137-10 à L. 137-11-2). Rangs 351 et 417 : siège déjà abrogé. *Relevé* : 14 rangs restent sans porteur, 3 647,8 M€, dont six agrégats de l'état A (3 425,6 M€) et cinq n.d.

### Décompte des intitulés — 20261117

*Relevé.* P1 n° 22 : cinquante-quatre impositions (55 rangs portés, dont l'électricité ramenée au plancher). P1 n° 25 : soixante-douze. P1 n° 29 : vingt impositions locales, inchangé. PLFSS n° 9 : vingt et une. La convention des fils précédents est gardée : le compte suit les rangs du tri ; les articles de jeux sans rang propre (302 bis ZH, 302 bis ZO, Nouvelle-Calédonie, L. 136-7-1) n'y ajoutent rien.

### Registre de calcul, § 18 : rejoué après les abrogations — 20261117

*Relevé.* Régime plein des ajouts au P1 n° 22 de −12,0 à −13,1 Md€ (taxe sur le patrimoine financier, 1 000,0 M€, exercices ouverts à compter du 1er juillet 2027 ; redevance hydraulique, 37,7 M€, 2028) ; P1 n° 29 de −0,5 à −0,7 en 2027 et de −4,8 à −5,2 en régime plein (rang 288, 334,0 M€, rattaché aux casinos). Total −16 en 2027, −33 en régime plein ; −1,8 par mois au second semestre 2027. Rangs non chiffrés : 31. Compte complet du calendrier reconstruit, 0 contrôle en échec.

### Tri des impôts : sièges à corriger, constatés — 20261117

*Relevé, non corrigé aux colonnes de siège.* Rang 288 : « 124 » est faux ; 1559 à 1566 sont abrogés depuis 2019 ; la base vivante est L. 2333-54 et suivants du code général des collectivités territoriales. Rangs 96 et 97 : L. 136-1 est la CSG, les contributions sont à L. 137-10 à L. 137-11-2. Rang 382 : L. 523-1 à L. 523-3 du code de l'énergie abrogés le 1er septembre 2026, successeur L. 543-1. Rang 383 : « L241-3 » est l'article d'affectation du code de la sécurité sociale ; la redevance est domaniale (L. 2125-10 du code général de la propriété des personnes publiques). Rang 324 : la taxe n'est pas une création du projet de loi pour 2027, c'est l'article 235 ter C. L'extrait du dépôt de droit omet la série 1531 à 1581 du code général des impôts, abrogées comprises, et n'a pas le code de la propriété intellectuelle.

---

### Abrogations : jeux et impôts sans porteur, versées et mises en ligne — 20261117

**Exécuté** (décisions de l’auteur du 17 novembre : jeux, « on enlève avec mêmes règles »). Branche du fil fusionnée après rejeu des contrôles par le pilotage, tous à 0 échec. *Relevé* : 14 rangs restent sans porteur (3,6 Md€) — six agrégats de l’état A sans article, cinq n.d. clos (A-440), trois rangs dont l’abrogation de même forme n’éteindrait rien ou contredirait le P1 n° 19 (redevances UMTS et de propriété industrielle, droits d’enregistrement génériques). Ce sont des limites de droit, non des choix ouverts : aucune question à l’auteur.

### Simulateur : Subventions et chômage aux règles de lecture — 20261118

**Exécuté, à valider** (« ok next simulateur », 20261118 ; règles de lecture du 20261117). Subventions : chaque ligne nomme la dépense finale en mots courants — « Formation professionnelle et CPF », « Apprentissage et aides à l’embauche », « Insertion par l’activité économique », « France Travail : aides aux employeurs », « France 2030 : entreprises » et « : associations », « Emploi à domicile : exonérations », « Collectivités : aides aux entreprises », « Aides au logement (APL) », « Asile : hébergement et accompagnement », « Associations culturelles », « Associations des quartiers prioritaires » ; « Autres » en fin de liste (`NOMS_LIGNES` de `restitution.py`). Chômage : les six premiers mois avant la suite (`ORDRE_FIXE`). Chaque ligne renvoie à sa pièce. *Relevé* : aucun montant ne change ; « En échange » inchangé.

### Simulateur : ligne à ligne, bloc par bloc — 20261118

**Demandé par l’auteur** (« refaisons le ligne à ligne de chaque bloc pour stabiliser »). **Exécuté, à valider.**
- *Échelons locaux* : une ligne par échelon et par objet, dans l’ordre départements, régions, communes (« Départements : fonctionnement », « Départements : culture, sports, loisirs »…). Le détail par fonction passe dans la liste de chaque ligne.
- *Agents publics* : six lignes — départements, régions, communes, agences de l’État, France Travail et agences de santé, ministères —, chacune liée par défaut aux lignes de sa structure. Les intitulés de structure qui trompaient (« audiovisuel public » pour des agents du CNC) disparaissent.
- *Subventions* : l’insertion par l’activité économique et France 2030 versé aux associations passent aux associations ; les deux lignes « Autres » nomment ce qui s’y trouve (« Autres aides : asile, bourses, voiture propre » ; « Autres associations : JO d’hiver 2030, sport, partis »).
- *Détail* : chaque ligne ouvre la liste de ce qu’elle comprend — actions budgétaires lues au PAP 2026 sur le périmètre de la table des paramètres (`Site-ETNP/outils/composantes.py`), agences, fonctions ou programmes —, avec ses montants ramenés à la ligne (*déduit*), et le classeur source à télécharger. Le renvoi vers l’onglet agrégé est retiré.
- *Assurance chômage* : durée d’indemnisation réglable de 0 à 12 mois, six par défaut ; part des inscrits depuis moins de 6 mois, 37 %, depuis moins d’un an, 56,7 % (Dares, fin 2024, note de l’auteur), en ligne droite entre ces points (*déduit*). Libellés : « Pendant l’indemnisation : l’aide universelle en relais », « Après l’indemnisation : cotisation rendue ».
- *Logement social* : part du parc gardée réglable, un tiers par défaut (classeur) ; le livre en garde 15 % (note e118). Le stock rendu se dit par personne : 600 Md€, soit 9 600 € par personne.
- Le lien partageable porte les deux réglages. *Relevé* : 72 lignes ; 600 € à 2 400 € nets aux réglages par défaut.

### Simulateur : loisirs, chômage plafonné, 8 800 € par personne — 20261118

**Demandé par l’auteur** : « sports on va éviter de le mettre à toutes les sauces […] loisir suffit après culture » ; « JO, moche, mettons juste sport » ; « voiture propre c’est moche aussi » ; « il faudrait rester sur 8800 € » ; « autant mettre le curseur de 0 à 18 mois sur le chômage […] il faut le mettre sur la coupe complète (genre "max"), et pour le reste un truc genre "refonte aide fondamentale unique" ». **Exécuté, à valider.** Échelons locaux : « culture, loisirs » ; *relevé*, la part des loisirs est significative à chaque échelon (communes 4,0 Md€, départements 430 M€, régions 200 M€). « Autres associations : sport, partis » ; « Autres aides : asile, lycées à l’étranger, prime à la conversion ». Chômage : « Indemnisation plafonnée », réglable de 0 à 18 mois (« max 6 mois » par défaut), puis « Refonte avec l’aide fondamentale universelle » ; au-delà d’un an, même pente qu’entre 6 et 12 mois (*déduit*, prudent). Stock rendu par personne : 600 Md€ pour 68 millions d’habitants, 8 800 € (REF_doctrine). *Relevé* : 600 € à 2 400 € nets aux réglages par défaut.

**Constaté, rendu à l’auteur** : la note e118 du livre annonce un socle de 15 % et une décote de 15 % sur 340 Md€ d’actif net, « soit environ 200 Md€ » ; ces deux taux donnent 246 Md€. Les 200 Md€ sont ceux du classeur : un tiers gardé et une décote de 10 %, 341 × 2/3 × 0,9 = 205 Md€ (`Input Capitalisation`, C13 et C14).

### Logement social : 30 % du parc gardé, 15 % de décote — 20261118

**Validé.** *Réponse de l’auteur* : « ok gardons le classeur par défaut. on pourrait faire le classeur avec 15 % de décote et XX ? », puis « a, go » sur la proposition de 30 % gardé. *Exécuté* : `Synthèse des chiffrages.xlsx`, `Input Capitalisation`, C13 `=C20*0.7*0.85` et C14 `=(L27-C20)*0.7*0.85` (un tiers gardé et 10 % de décote auparavant) ; recalcul par LibreOffice, neuf cellules changent. *Relevé* : logement social 203,2 Md€ (204,9) ; stock rendu 605,3 Md€ (607,0) ; rendement 17,55 Md€ (17,60) ; total 236,353 Md€ (236,402) — 236 en diffusion, inchangé. **Propagé** : page d’onglet du site ; simulateur, parc gardé à 30 % par défaut, décote de 15 % dite, 600 € à 2 400 € nets et 8 800 € par personne inchangés ; `REF_doctrine`, `sources_chiffres.py`, `controle_arithmetique.py` (0 échec), paramètres du compte complet (0 échec).

**À reporter au livre, par l’auteur** — note e118, phrase proposée : « La valorisation prend pour hypothèse prudente un socle de 30 % conservé et une décote de liquidité de 15 %. Soit environ 200 Md€ de produits de cession à restituer sur ces logements […] ». Le manuscrit ne se corrige pas depuis l’aval.

### Logement social : le parc gardé dit en deux parts — 20261118

**Validé.** *Consigne de l’auteur* : « on peut dire 15 + 15 + 15 en distinguant dans ce qui est conservé par exemple les contingences publiques potentielles et un parc local d’urgence, sans s’étendre mais en ouvrant le sujet, il faut juste éviter l’effet "bloc certain" ». Les 30 % gardés se disent 15 % pour d’éventuels besoins publics et 15 % pour un parc local d’urgence ; la décote reste de 15 %. *Exécuté* : explication du simulateur. **Phrase proposée pour la note e118 du livre** (l’auteur la reporte) : « La valorisation prend pour hypothèses prudentes une part conservée de 15 % pour d’éventuels besoins publics, une autre de 15 % pour un parc local d’urgence, et une décote de liquidité de 15 %. Soit environ 200 Md€ de produits de cession à restituer sur ces logements […] ».

### Simulateur : parc rendu, durée du chômage dans le libellé, bascule des cotisations dite — 20261118

**Demandé par l’auteur** : « 30 % gardé, assez clair ? […] inverser l’indicateur (70 ?) » ; « indemnisation plafonnée c’est pas clair du tout, il faut donner la variable temporelle "réduite à XX mois" » ; « "cette part de cotisation va sur votre compte épargne." je comprends pas ». **Exécuté, à valider.** Logement social : « 70 % rendu », réglable ; restent publics 15 % pour d’éventuels besoins publics et 15 % pour un parc local d’urgence. Chômage : « Indemnisation chômage réduite à [6 mois] », le réglage dans le libellé. Explication, conforme à la doctrine (« les cotisations correspondantes étant restituées en épargne personnelle ») : l’assurance chômage est financée par une cotisation prélevée sur chaque salaire ; la part qui payait l’indemnisation au-delà de la durée vous est rendue, versée chaque mois sur votre compte épargne, à votre nom. Aucun montant ne change.

### Simulateur : mise en page, réglages, chômage, parc vendu, qui verse les subventions — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Chapeau sur toute la largeur, « exigez plus de salaire et cotisez pour vous-même ». Sur ordinateur, la barre du gain se range à côté du total et le salaire saisi prend le corps du gain. Partout, le réglage vient avant l’explication (« % » puis « i ») ; logement social : « 70 % vendu », à la place du « % » ; chômage : « Indemnisation collective réduite [6 mois] », puis « Refonte en aide fondamentale universelle », dont l’explication dit la base commune de 550 € et le non-cumul, sans redire la restitution. Subventions : chaque carte dit qui verse — « État et collectivités » pour les entreprises, « État » pour les particuliers et les associations ; les subventions des collectivités aux associations culturelles, sportives et de loisirs sont dites comprises dans « culture, loisirs » des échelons locaux (comptes par fonction, *déduit* de leur définition). Aucun montant ne change.

### Simulateur : seuils de prudence dits ligne par ligne — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Chaque ligne dont une part est gardée ouvre son explication par « Prudence. » et le seuil : socle de 10 % (agences, formation, France Travail, associations sociales des collectivités), 20 % pour l’hébergement d’urgence (femmes victimes de violences, enfants), 10 % de l’AME pour les soins urgents, régalien et éducation pour les administrations et les agents, entretien des routes nationales, minima sociaux et handicap. Les lignes supprimées sans reste n’en portent pas. Aucun montant ne change. Population du simulateur inchangée, reprise plus tard.

### Simulateur : « Conservé » et « Arrêté » au lieu de « Prudence » — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Le seuil gardé est un contexte, pas le contenu principal : il passe au second rang, après « Comprend » et avant « Classeur ». « Prudence » dit l’intention, pas le sort de la dépense : remplacé par « Conservé. » (part gardée) et « Arrêté. » (ce qui s’arrête, avec le rythme ou la date du calendrier par mesure : en trois ans ; 1er janvier ou 1er juillet 2027). Les lignes supprimées sans reste reçoivent leur date (chèque énergie, chambres consulaires, autres aides aux entreprises, associations). Aucun montant ne change.

### Simulateur : « À arrêter » en tête, « Conservé » ensuite — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Remplace l’entrée précédente. La liste des actions coupées s’ouvre par « À arrêter. » (« Comprend » ne marche pas) ; « À arrêter, en trois ans. » quand toute la ligne s’éteint sur trois ans (rythme ⅓ du calendrier par mesure). « Conservé. » suit, puis le classeur. La mention « Arrêté » et les dates sont retirées : le principe compte. La carte Entreprises garde « État et collectivités ». Aucun montant ne change.

### Simulateur : rythme retiré des lignes ; agents locaux à 10 ou 20 % ; accueil d’essai — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** « En trois ans » retiré du niveau des lignes : il mêlait clé de décaissement (CP) et clause du grand-père (AE) ; quand plusieurs cas coexistent, la précision va dans les petites lignes ; rien à dire, rien. Agents des collectivités : le classeur (Dépenses locales, T_3305, colonne AI) garde 10 % (facteur 0,9) sur l’administration, l’économie et le logement, 20 % (0,8) sur la culture et les loisirs, l’administration générale des communes entière ; moyenne pondérée par la masse 2023 des fonctions coupées : 14,5 %, soit les 15 % du calendrier (*calculé*). Page `accueil-25.html` : l’accueil avec « Vous rendre 25 % de votre salaire » vers le simulateur, non liée, non indexée ; l’accueil réel reste à 600 €.

### Simulateur : contrôle sur pièce des lignes et du bloc « En échange » — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Chaque ligne remontée à Synthèse des chiffrages (Détail Economies et Détail Niches, colonne G), au registre de calcul (§ 4, 8, 9), au référentiel des paramètres de crédits et au PAP. Écarts corrigés : (1) les listes « À arrêter » prenaient des programmes « hors restitution, schéma en 3 ans » (P345 soutien aux énergies renouvelables, 7,3 Md€ affichés sous « Autres aides aux entreprises » ; P134, P149, 775, 776) : écartés ; (2) emploi à domicile : la liste montrait les actions de tout le programme 103 ; elle lit maintenant la ligne PAP nommée (particuliers employeurs), l’apprentissage la lit en creux ; (3) « Conservé : les minima sociaux » portait sur les aides au logement et les autres aides, alors que la colonne G le dit du bloc entier (« Hors minima dont handicap ») : retiré des lignes ; (4) agents locaux : 70 % du traitement pendant l’indemnité (registre, D43). Rythmes rendus en clair au niveau de la mesure ou de l’élément : aides au logement « en trois ans, au rythme des baux » ; formation, France Travail, insertion, emploi à domicile, aide au développement « en trois ans » ; apprentissage « les contrats en cours vont à leur terme » ; France 2030 « plus d’engagement nouveau ; ceux en cours sont honorés » ; agences de l’eau, Ademe, Action Logement, agriculture et logement des collectivités « en trois ans » ; dons « en deux ans ». Bloc « En échange » : patrimoine (202, 200, 203 Md€), niches (19,8 et 23,3 Md€, sociales 9) et chômage (29,6 Md€) concordent avec le classeur. Aucun montant ne change.

### Simulateur : arrêts hors gain, droits en cours et engagements pris, minima sur la carte — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** (1) Les programmes que le classeur arrête « En 3 ans » hors restitution salariale (Dépenses de l’État, Economies R ; SynthèseR I12:K13 : opérateurs 0,86, entreprises 10,98, associations 0,35 Md€) et les niches « En 3 ans » (Niches fiscales, Chiffrages Résolution, colonne M) sont dits dans la ligne qui les porte : « Arrêté(es) aussi, en trois ans … Hors du gain affiché. » Les niches de ce type étaient comptées « sans montant chiffré » : corrigé. (2) Rythmes, d’après les liasses P2 : droits en cours (clause du grand-père, discrétionnaire) pour les aides au logement (n° 32), l’apprentissage (registre § 9), la formation, France Travail, l’insertion, l’emploi à domicile ; engagements déjà pris honorés pour l’Ademe (pièce 2.1-A, AE > CP), MaPrimeRénov’ (2.1-B), France 2030 (AE 2027 nulles), l’aide au développement (n° 3, écart AE-CP), les associations (P2-03, conventions soldées en CP sur deux exercices), les aides locales aux entreprises (coll P2-04, IV). (3) Carte Particuliers : « Conservé. Les minima sociaux, dont le handicap. » (4) Relecture : jaune du « % » partiel adouci, indemnité dite « les partants gardent 70 % de leur traitement tant que dure leur indemnité », éléments à 0 M€ retirés des listes, pluriels. Aucun montant ne change. **Écart relevé, non corrigé** : le registre (§ 4, D41, D42) met en trois ans toute la ligne des aides locales aux entreprises et des charges courantes locales ; le classeur (Dépenses locales, T_3305, colonne AK) et la pièce coll P2-04 n’y mettent que l’agriculture et le logement ; la première année du registre (4,07 et 3,20 Md€) diverge de celle du classeur (9,7 et 6,1).

### Registre et calendrier : rythme des collectivités recalé sur le classeur — 20261118

**Demandé par l’auteur** (20261118 : « recale le registre et le calendrier sur le classeur »). **Exécuté.** D41 et D42 ne sont plus en trois ans pour la ligne entière : seuls l’agriculture et le logement le sont (T_3305, colonne AK ; Détail Economies, colonne G ; liasse coll P2-04). Première année au classeur : 9,70 et 6,10 Md€ (au lieu de 4,07 et 3,20) ; 2028 : 10,96 et 7,85 (*déduit*) ; régime plein inchangé. Coupes : 57,46 · 89,49 · 109,11 · 112,71 ; solde du budget : +24,07 · −24,97 · −5,35 · −1,75. Croisé mesure × mois, § 6 et compte complet rejoués, contrôles tenus. Le 600 € ne bouge pas : il se lit au régime plein (236 Md€), que le rythme ne touche pas.

### Plan de départ (n° 26) : durée de l’indemnité réécrite — 20261118

**Demandé par l’auteur** (20261118 : « deux trimestres plus un mois par trimestre de présence, plafonnée à l’écart à l’âge de retraite à taux plein »). **Exécuté, à valider.** C du II : six mois, plus un mois par trimestre de services publics effectifs (activité, détachement, contractuel de droit public, services militaires ; temps partiel compté en entier ; mois divisés par trois, arrondi inférieur), au plus 84 mois, atteints à 19,5 ans de services ; plafonné à la date de pension sans décote, figée à la radiation sur la durée d’assurance alors acquise, à défaut l’âge d’annulation de la décote. D du III : la condition « taux plein » qui bougeait avec les trimestres acquis après la radiation est retirée (elle contredisait le cumul intégral) ; le plafond tient aussi après une suspension. Exposé : référence à L. 1235-3 du code du travail remplacée par CPCMR L. 14, L. 14 bis et CSS L. 161-17-2, L. 161-17-3 (lus sur la base LEGI du 5 novembre 2026). Aucun chiffre ne change. Rendu docx et pdf de la liasse : après arbitrage.

### Restes à payer : la dépense réelle, hypothèse centrale pour la trésorerie et le compte complet — 20261118

**Demandé par l’auteur** (20261118 : « 1 a »). **Exécuté, à valider.** Le modèle des restes à payer (`appareil/restes_a_payer.py`, `methode/etats/RESTES_a_payer_20261118.md`) devient l’hypothèse centrale pour la trésorerie et le compte complet ; la mesure du § 5 reste la base des liasses, et le croisé mesure × mois ne change pas. Registre : § 5 bis ajouté (coupes en dépense réelle 46,00 · 82,18 · 104,66 · 111,04 Md€ ; solde +12,61 · −32,28 · −9,80 · −3,42 ; cumul négatif en avril 2028 au lieu de décembre 2028). Compte complet rejoué sur la dépense réelle, mesure gardée en colonnes : surplus du circuit de restitution +45,76 · +23,53 · +50,60 · +56,98 Md€ (au lieu de +57,23 · +30,84 · +55,05 · +58,66), positif chaque mois. Les pistes de modulation (restitution de 2028, restes à payer soldés en 2027, AE éteintes au 1er janvier) **ne sont pas retenues**. Point ouvert : la trésorerie de France Compétences et de l’Anah ne couvre pas leur écart.

### Plan de départ (n° 26) : durée C2, retraite, exposé positif — 20261118

**Demandé par l’auteur** (20261118 : « C2 », « ok pour les défauts », « rédaction propre et positive »). **Exécuté, à valider.** C du II : six mois plus un mois par trimestre de services, au moins vingt-quatre mois, au plus quatre-vingt-quatre, plafond à la pension sans décote figée à la radiation ; contractuels comptés. D du III : fin à la date d’entrée en jouissance d’une pension de droit direct (CSS L. 161-21, R. 351-30 ; CPCMR, titre IV). F du III nouveau : les mois d’indemnité valent chômage indemnisé pour la retraite (CSS L. 351-3, 2° ; R. 351-12 ; R. 351-13), dans la limite de la durée du chômage remplacé (repli retenu contre le risque de charge nouvelle). Exposé réécrit en positif : à assiette égale et jusqu’à 59 ans, le droit dépasse à toute ancienneté le licenciement économique (indemnité légale et chômage) et le départ volontaire de la fonction publique ; à partir de huit ans, le maximum de L. 1235-3. Assiette inchangée (part des primes plafonnée, plafond mensuel au traitement brut). Aucun chiffre ne change.

### Simulateur : saisie du salaire, noms directs, socle en clair — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Saisie : « Votre salaire net avant impôt sur le revenu », et en petit la ligne « Net à payer avant impôt sur le revenu » de la fiche de paie (arrêté du 25 février 2016 modifié). Listes « À arrêter » en noms directs : libellés du PAP rendus en mots courants, sigles et sorts d’agence retirés sauf la vente de l’audiovisuel public, modalités rassurantes gardées. Socle : « 10 % des crédits, toujours versés ». Cartes : « Aujourd’hui » et le premier paragraphe de « Demain », renvoi à la carte.

### Plan de départ (n° 26) : vingt-quatre mois plus un mois par trimestre — 20261118

**Demandé par l’auteur** (20261118 : « b pour les agents »). **Exécuté.** C du II : vingt-quatre mois, plus un mois par trimestre de services, au plus quatre-vingt-quatre mois (atteints à quinze ans de services), plafond à la retraite sans décote inchangé. L’exposé dit désormais sans réserve d’ancienneté que le droit dépasse, à assiette égale et jusqu’à cinquante-neuf ans, le licenciement économique, le maximum de L. 1235-3 et le départ volontaire.

### Simulateur : même schéma pour l’investissement, sport, hôpitaux, cartes courtes — 20261118

**Demandé par l’auteur** (20261118). **Exécuté, à valider.** Ademe, agences de l’eau, Action Logement, MaPrimeRénov’ : « engagements en cours payés » ; France 2030, aide au développement, aides locales aux entreprises, administrations (investissement) : « Plus d’engagement nouveau ; ceux en cours sont payés ». Les Jeux ne sont plus nommés : « Sport » regroupe le comité d’organisation et le sport de haut niveau. Fonds européens de santé : « Modernisation des hôpitaux, des Ehpad et du numérique en santé ». Cartes du simulateur réécrites en deux phrases directes, tirées des cartes complètes, qui restent en renvoi.

### Site : économies dites par an ; tuile Régions ; retraite du n° 26 — 20261119

**Demandé par l’auteur** (20261119). **Exécuté.** « Par an » ajouté partout où une économie annuelle était dite sans : titre du graphique « Où sont les 236 milliards d’euros d’économies par an ? » (pages, galerie, renvois, PNG, PDF et format portrait, en-tête refait aux polices du site), cartes des propositions (« 41 Md€ économisés par an »…), titre de la page Données ; chapeau du graphique sans doublon. Graphique des emplois : la tuile « Régions » porte sa valeur, au corps des autres tuiles. N° 26 : la validation des mois d’indemnité pour la retraite reste bornée à la durée du chômage remplacé.

### Simulateur et graphiques : lisibilité — 20261119

**Demandé par l’auteur** (20261119). **Exécuté, à valider.** Graphiques : « Le montant est égal à la surface », « La part est égale à la surface » (pages, PNG, PDF, portraits). « Vous gagnez » : montants avant les libellés, sous le total. Agents : « 5,2 millions au lieu de 5,8 ». Agences nommées par leurs plus gros organismes. Colonne élargie sur ordinateur. Vue par ministère : « Gardés en entier » pour les ministères sans économie, lignes nommées dans leur ministère, niches précisées.

### Coin marginal : accroche de clôture ; simulateur : EPF, organismes autonomes — 20261119

**Demandé par l’auteur** (20261119, paquet du fil projet « à prendre avec des pincettes »). **Exécuté.** Le paquet ne diffère de la page en ligne que par l’accroche de clôture, reprise telle quelle : « Entre 1 et 1,5 SMIC, soit un tiers des salariés, 100 € en plus versés par l’employeur laissent au salarié moins de 30 € nets neuf fois sur dix, soit un effort taxé à plus de 70 %. Le salarié gagne parfois 0 €, parfois même il perd en pouvoir d’achat. » **Contrôle sur le classeur de correspondance** (*calculé*) : entre 1 et 1,5 smic, 58 marches sur 64 des quatre frises sont sous 30 € (91 %), 1 à 0 €, 4 négatives ; sur la carte de suivi (onze profils), 160 cellules sur 187 (86 %), 7 négatives. « Neuf fois sur dix » tient sur les frises, la carte donne un peu moins : défaut signalé, non corrigé. Simulateur : établissements publics fonciers regroupés sous « EPF » ; organismes qui restent sans subvention dits « autonome » (Ineris n’est ni supprimé ni privatisé : le classeur le classe autonome).

### Simulateur : sort des organismes relevé sur pièce ; sélecteur du gain — 20261119

**Demandé par l’auteur** (20261119 : « vérifie systématique sur pièce »). **Exécuté.** Erreur reconnue : la règle « pas de précision derrière le nom » avait été appliquée à tous les organismes sans relire leur sort au classeur ; un organisme autonome, rendu au ministère ou cédé paraissait supprimé (Ineris, GEODERIS, BnF, Opéra), et les EPF ont été nommés sans leur sort. Relevé au classeur Agences publiques (Opérateurs R, colonnes Vente à Internalisation ; ODAC-ODAL R) : suppression → aucune mention ; musée, études → « autonome » ; internalisation → « rendu au ministère » ; vente → « cédé » (EPF, audiovisuel public « vendu »). « Neuf fois sur dix » du Coin marginal gardé (auteur). « Vous gagnez » : le choix « en régime plein / la première année » passe sous le total, au-dessus du détail ; il qualifie les deux, le total n’a pas à le redire.

### Simulateur, vue par ministère : facultatifs et essentiels, niches en un bloc — 20261120

**Demandé par l’auteur** (20261120). **Exécuté, à valider.** Deux sections : « Ministères facultatifs » et « Actions facultatives des ministères essentiels », les essentiels étant les sept du livre (p. 68-69 : Défense, Intérieur, Justice, Affaires étrangères, Comptes publics, Solidarité nationale, Enseignement), rendus aux libellés du PAP (Armées et anciens combattants ; Europe et affaires étrangères ; Action et comptes publics ; Santé, Travail et solidarités ; Éducation nationale, Enseignement supérieur et recherche), plus les services du Premier ministre (*déduit* : Solidarité nationale couvre Santé et Travail et solidarités). Niches fiscales et sociales en un seul bloc hors ministère. Lignes de « Plusieurs ministères » qualifiées. **Erreur corrigée** : « Gardés en entier » (Justice, Éducation nationale, Armées) était faux sur pièce ; ces ministères ont des économies dans les lignes communes (agents des agences, fonctionnement). Remplacé par « Sans ligne propre », avec la part de chacun comptée à l’élément (Enseignement supérieur et recherche 1,6 Md€, Éducation nationale 140 M€, Aménagement du territoire 50 M€, Justice 30 M€…).

### Simulateur, vue par ministère : tout ventilé — 20261120

**Demandé par l’auteur** (20261120 : « tu as la donnée pour tout ventiler » ; « b et b »). **Exécuté, à valider.** Travail et solidarités et services du Premier ministre parmi les ministères facultatifs ; Solidarité nationale = Santé. Lignes communes réparties entre leurs ministères à l’élément ; lignes « autres » sans programme propre (D22, D27, D36) au poids de leurs programmes, relevé au référentiel des paramètres de crédits (`composantes.json`, `_programmes`). Niches fiscales rendues à leur ministère de rattachement (Niches fiscales.xls, onglet Programme de rattachement, à titre principal), niches sociales sous Sécurité sociale. Petits ministères accolés : Enseignement ; Intérieur, Justice, Armées ; Culture et sports ; Ville, logement et territoires (aménagement du territoire, outre-mer). Reste en « Autres ministères » : les autres agences fermées (420 M€), sans programme au classeur. Total de la vue : 236,35 Md€, égal au classeur. Aides locales : laissées sous leurs collectivités (décision locale, pas de ministère).

### Simulateur, vue par ministère : chômage sous Travail — 20261120

**Demandé par l’auteur** (20261120). **Exécuté.** L’assurance chômage (indemnisation collective réduite, refonte en aide fondamentale universelle) passe sous Travail et solidarités, qui pèse alors 61 Md€ par an. Total de la vue inchangé.

### Simulateur, vue par ministère : niches sociales sous Travail, communes par thème — 20261120

**Demandé par l’auteur** (20261120). **Exécuté.** Exonérations de cotisations sociales (9 Md€) sous Travail et solidarités. Dépenses des communes, toutes thématiques, rangées au ministère de leur fonction (comptes locaux, T_3305) : culture et loisirs → Culture et sports ; développement économique, commerce, tourisme, télécommunications, recherche → Économie et finances ; énergie → Transition écologique ; agriculture → Agriculture ; logement et équipements collectifs → Ville, logement et territoires. Départements et régions restent hors ministère. Total inchangé.

### Classeur du tri : lisible, montants indicatifs, ordre du graphique — 20261123

**Demandé par l’auteur** (20261123). **Exécuté, à valider.** Montants en gris, « indicatif », en dernière colonne de chaque onglet (187 prélèvements sans rendement publié, *recompté*). Colonne « Dont part gardée » retirée. « Conservé en complément » publié « complément sectoriel harmonisé ». Onglet « Synthèse » nouveau, en tête : avant / après par grand impôt dans l’ordre du graphique « 434 prélèvements aujourd’hui, 4 grands impôts demain » (impôt sur le revenu, impôt sur les sociétés, TVA, taxe foncière, cotisation unique, recettes non fiscales). Onglet « Le tri » : une ligne par prélèvement sans retour à la ligne, colonne « Demain », ordre du graphique (colonne relevée sur l’abscisse de chaque carré du graphique publié), cotisations à fusionner isolées en bas. Le classeur antérieur du 3 novembre portait un onglet « Synthèse » par devenir, sans avant / après.

### Classeur du tri : un onglet « Avant, après », Md€, tableau « Refonte fiscalité » nommé et lié — 20261124

**Demandé par l’auteur** (20261124). **Exécuté.** Synthèse et réconciliation fondues en un onglet de tête, quatre blocs : par grand impôt ; des comptes nationaux au tableau « Refonte fiscalité » ; le tableau poste par poste ; hors tableau. Chaque ligne nommée, totaux en formules (relus sur copie recalculée), onglets de synthèse en Md€ à une décimale, « Le tri » en M€. Liens vers l’onglet publié « Refonte fiscalité », la Synthèse des chiffrages et le tableau 3.217 de l’Insee.

### Une seule édition Insee par campagne : l’édition de mai 2026 — 20261124

**Règle de l’auteur** (20261124 : « on peut assumer des diff d’un produit à l’autre dès lors qu’il n’a pas la même base/niveau de détails » ; « ok go » sur la proposition a). **Une seule édition des comptes nationaux par campagne, déclarée en tête de chaque produit.** Un écart n’est admis qu’entre produits de bases différentes (budget, Eurostat), jamais entre deux éditions Insee. Édition en vigueur : **comptes de la Nation en 2025, mai 2026, 2024 semi-définitif.**

*Relevé* sur les fichiers Insee des deux éditions (3.216, 3.217) : mai 2025 donne PIB 2024 2 919,9, PO 1 250,756, 42,84 % ; mai 2026 donne 2 935,236, 1 254,024, 42,72 %. L’onglet « Refonte fiscalité » portait les postes de mai 2025 et un PO de 1 251,8 Md€ (42,87 %) que **ni l’une ni l’autre édition ne porte** : l’entrée du 20261001 qui l’avait retenu contre 1 250,76 est caduque.

**Exécuté.** Onglet « Refonte fiscalité » de la Synthèse des chiffrages (site) : C3 2 935,2, F3 1 254,0, postes recalés sur le 3.217 de mai 2026 par le rattachement reconstitué (vérifié sur mai 2025 à 0,05 Md€ près, correction du bouclier tarifaire de 4,592 Md€ gardée sur l’énergie) ; 44 cellules, seul cet onglet bouge, caches rejoués par recalcul. TVA 207,8 ; IR net 87,1 ; IS net 57,2 ; main-d’œuvre 58,1 ; transports 1,8 ; autres ménages 6,4 ; droits de mutation 38,0 (onéreux 17,2). Total 626,1. Effets : taux cible 36,21 % (36,33), PO cible 1 062,895 Md€, baisse 191,105 Md€ ; hausses d’équilibre 67,6 (IS 25,62, foncière 41,98) ; taux unique d’IR estimé 22,76 % (22,74). Le manuscrit (« 36 % ») tient. Recalés : `schema_refonte_fiscalite_2024.tsv`, passage et classeur du tri, `REF_doctrine` (D11-e1), `controle_arithmetique.py`, `sources_chiffres.py`, `construire_positions.py`, `generer_classeur_synthese.py`. **Rattachement à valider par l’auteur** : « autres taxes sur les entreprises » (13,2) n’a pas de combinaison unique de lignes ; toutes les combinaisons plausibles ont un écart nul entre éditions, la valeur reste. « Autres taxes sur les ménages » lu comme taxe d’habitation + IFI + GEMAPI (6,527 en mai 2025).

### A-441 — Le dossier de l'audition se verse en archive datée, et les pièces en sources — 20261125

**Tranché.** Le travail de préparation de l'audition du 10 novembre 2026 entre
au dépôt dans un seul dossier daté, `archive/audition_senat_20261110/`, au
rang des sorties gelées : intervention, notes, transcriptions, calculs. Les
pièces externes téléchargées vont à `sources/`, plat et daté comme le veut la
règle de ce dossier. Aucune table de l'index n'est touchée : le balayage du
dépôt relève le dossier et l'affecte à la famille de son adresse.

**Écarté.** Un rangement dans `livrables/` : rien n'a été relu par l'auteure
pour diffusion, et un dossier de dix-neuf notes y ferait du bruit. Une
régénération par le modèle des notes rendues en conversation : elles sont
copiées à l'octet depuis le transcript de session, conformément à la règle de
restauration.

**Caduc.** Rien. Le versement de la session du 10 novembre au coffre reste à
faire par l'auteure si elle le souhaite ; le dépôt porte tout.

### Projet de loi constitutionnelle de 2011 : digestion, adresse et rang — 20261124

**Demandé par l’auteur** (20261124 : « digère et classe au bon endroit du dépôt, référence »). **Exécuté.** Pièce ouverte et lue en entier : projet de loi constitutionnelle n° 3253 relatif à l’équilibre des finances publiques, Assemblée nationale, 16 mars 2011, 16 pages (*relevé*). **Tranché en propre** : la pièce entre par sa digestion (R5), `reference/pjlc_equilibre_finances_publiques_2011.md`, famille références externes ; l’original va au dépôt sous `sources/`, nommé par son objet, son numéro et sa date d’enregistrement ; le nom d’envoi `PJLC2011_pl3253.pdf` résout par alias. La digestion porte le dispositif au verbatim, contrôlé mécaniquement sur le texte extrait du PDF (44 sur 44, *recompté*). Son rapprochement avec la proposition de loi constitutionnelle du corpus est *déduit* et ne promeut rien : la proposition reste au bac à sable. **Signalé, non corrigé** : l’exposé de cette proposition s’appuie sur le texte adopté n° 722 rectifié (*hérité*), absent du dépôt ; le texte déposé ne porte pas de contrôle de conformité des lois financières aux lois-cadres.

### Projet de loi constitutionnelle de 2011, texte adopté : seconde digestion, sans fusion — 20261124

**Demandé par l’auteur** (20261124 : « la version adoptée, différent ? enregistre »). **Exécuté.** Pièce ouverte et lue en entier : texte adopté n° 722 rectifié, Assemblée nationale, 13 juillet 2011, 8 pages (*relevé*). **Tranché en propre** : une seconde digestion, `reference/pjlc_equilibre_finances_publiques_2011_adopte.md`, et non une fusion avec celle du texte déposé — les deux portent du verbatim (R8) et se citent à des fins différentes. Original sous `sources/`. Citations contrôlées sur le PDF, 43 sur 43 (*recompté*). **Réponse à la question** : oui, sur le fond — monopole fiscal disparu, contrainte et contrôle montés dans la Constitution (*déduit* par confrontation des deux dispositifs, table au § 2). **Signalement du même jour levé** : la phrase de l’exposé de la proposition sur le contrôle du Conseil constitutionnel se prouve à l’article 10, 2° du texte adopté. **Reste hors pièce** : le défaut de Congrès et son motif.

### Rapport de la Cour des comptes sur le budget de l’État en 2025 : digestion paginée — 20261125

**Demandé par l’auteur** (20261125 : document de 194 pages « à traduire, enregistrer, référencer », déposé par lui sous `sources/Cour_RBDE_2025.pdf`). **Exécuté.** Pièce ouverte : Cour des comptes, « Le budget de l’État en 2025 — Résultats et gestion », avril 2026 (*relevé*). **Elle est en français : rien n’a été traduit**, la demande est lue comme une digestion (*interprétation de ce fil*). **Tranché en propre** : digestion à `reference/budget_etat_2025_cour_des_comptes.md`, références externes ; texte extrait page par page versé à côté de l’original ; un contrôle neuf à l’appareil, `controle_digestion_pages.py`. **Rang de lecture** : synthèse, recommandations et introduction lues par le fil principal ; chapitres, suivi et annexes lus en entier par quatre lectures auxiliaires (*hérité*), puis rejoués mécaniquement — 3 724 nombres, 3 719 retrouvés à la page citée, 47 citations sur 47 (*recompté*). **Borne** : le contrôle prouve la présence d’une valeur sur la page, non sa colonne dans un tableau déstructuré. Rien n’est versé au référentiel des faits.

### Tri des impôts publié à la page Données — 20261125

**Décision de l’auteur** (20261125 : « tu peux publier tri en avant dernier excel avant graphiques »). **Exécuté.** Le classeur du tri est servi à la page Données, avant « Séries des graphiques », avec une page par onglet. Il porte désormais ses valeurs calculées à côté des formules (recalcul par LibreOffice à la génération), lisibles sans moteur de calcul. La règle « le classeur ne se publie pas » de CLAUDE.md est levée ; le défaut des rendements reste déclaré, montants en gris « indicatif ». **Signalé, non traité** : le graphique « 434 prélèvements aujourd’hui, 4 grands impôts demain » compte 54 / 107 / 111 / 42 / 114 / 6, le tri 53 / 105 / 111 / 41 / 114 / 10.

### Adresse du site : la mention « france-resolution.fr » reste — 20261125

**Décision de l’auteur** (20261125). Le domaine redirige vers www.etatpartout.fr en gardant le chemin (*relevé* : trois pages, 301). Textes, courriels et liens absolus restent sur france-resolution.fr ; le domaine se renouvelle tant que ces mentions vivent.

### Graphique « 434 prélèvements » recalé sur le tri — 20261125

**Demandé par l’auteur** (20261125 : « montre moi le graphique recalé », puis « ok publie », sans choix sur la légende : elle reste « complément sectoriel (tabac, etc.) »). **Exécuté.** Effectifs 53 / 105 / 111 / 41 / 114 et 10 recettes non fiscales, carrés dans l’ordre de l’onglet « Le tri ». Deux générateurs, le graphique n’en avait pas : `appareil/tri_porte/graphique_fusion.py` (SVG des deux pages, idempotent) et `graphique_fusion_images.py` (PNG paysage, PDF, PNG portrait), calibré sur les anciennes images : paysage identique au pixel, portrait à 240 pixels près.

### Jeux : les −0,3 du schéma sont les jeux — 20261202

**Dit par l’auteure** (20261202 : « les 0,3 d'écart sont le jeu justement »). La ligne « dont alcool, tabac, jeux » du schéma de la refonte passe de 25,6 à 25,3 : ces −0,3 sont la suppression des jeux. **Le schéma supprime donc les jeux ; il ne les maintient pas.** L’alcool et le tabac restent. **Exécuté** : au paramètre D4-3-2-p1 du référentiel de doctrine, portée et condition ne nomment plus que l’alcool et le tabac ; au tri unique, le fondement des dix rangs de jeux (280 à 287, 289, 290) dit « schéma : jeux supprimés, ce sont les −0,3 de la ligne » au lieu de « ligne maintenue », par une règle ajoutée à `appareil/tri_porte/tri_unique.py` (*tranché par ce fil* : le tri est réécrit par ce module, une correction à la main n’aurait pas tenu). *Recompté* : 10 cellules changées, colonne `fondement` seule ; les douze rangs d’alcool et de tabac gardent « ligne maintenue ». **Reste constaté, non tranché** : le schéma compte les jeux pour 0,3 Md€, le tri pour 6 692,2 M€ sur dix rangs (entrée « Jeux : supprimés — 20261116 »).

### Relevé de droit du 20261202 : périmètre et critères — 20261202

**Demandé par l’auteure** (20261202 : relevé mot à mot, version en vigueur, identifiant et date, sans analyse). **Exécuté** sur le dépôt de droit, millésime LEGI 20261201 : 41 blocs, copiés par script, relus à l’octet contre la base (*recompté*). **Tranché en propre** : (1) « LO 111-3 et suivants » rendu par la série LO 111-3 à LO 111-3-18, les LO 111-4 laissés ; (2) retraite complémentaire : L. 921-4, L. 911-3 et L. 911-4 du code de la sécurité sociale, choisis sur un critère de texte (« étendus et élargis » et ses renvois) — ces articles parlent d’extension et d’élargissement, le mot « agrément » n’y figure pas (*relevé*) ; (3) assurance chômage : section 5 du code du travail en entier, L. 5422-20 à L. 5422-24, plus L. 5422-25. **Relevé** : l’article 46 de la loi de finances pour 2012 est en `ABROGE_DIFF` jusqu’au 2030-01-01, son I est abrogé ; tableau restant, six lignes, total 100,0 % ; dernière version portant le tableau des plafonds, `LEGIARTI000048497382`, close le 2025-02-16, 70 lignes pour 20 492 587 milliers d’euros. **Introuvable** : la loi de règlement du budget de 2005, absente du dépôt de droit.

### Relevé de droit du 20261202, complément : article 135 de la loi de finances pour 2026 — 20261202

**Demandé par l’auteure** (20261202). **Exécuté.** Deux textes ajoutés au dépôt de droit (`codes.json`) : loi n° 2006-888 du 19 juillet 2006, numéro vérifié sur les dossiers législatifs du Sénat et de l’Assemblée nationale ; loi n° 2026-103 du 19 février 2026, numéro relevé au corpus. **Relevé** : un seul article de la loi de finances pour 2026, le 135 (`LEGIARTI000053511577`), porte la liste des impositions affectées (I) et la modification de l’article 46 de la loi n° 2011-1977 (IX). Comptes *recomptés* sur la base : 135 lignes ; 58 « Non plafonnée », 29 460 060 858 € ; 2 « Non plafonné », 697 227 569 € ; 75 plafonnées, 22 350 430 957 € de plafonds. **Déduit de la comparaison de deux versions**, le texte modificatif n’étant pas dans la base : tableau des plafonds écrit en entier à la loi de finances de l’année ; à l’article 46, six cellules du tableau des agences de l’eau modifiées. **Introuvable** : l’article de la loi de règlement de 2005 sur le rapport des opérateurs — la base porte les articles 1 à 13, aucun au-delà ; l’extrait ne garde pas les versions closes avant le 2025-01-01. **Tranché en propre** : la ligne n° 118 du tableau porte une cellule de moins dans la base, les totaux se lisent sur ses deux dernières cellules.

### Adresse du site : etatpartout.fr — 20261203

**Dit par l’auteure** (20261203 : « c'est etatpartout.fr maintenant, note le toi partout »). L’adresse publique du site est `etatpartout.fr`. **Exécuté** : les trois lettres aux élus du site (Word et texte tiré) écrivent la nouvelle adresse, Site-ETNP#166 ; la consigne est notée aux règles des deux dépôts (`CLAUDE.md`). *Relevé* : `etatpartout.fr` répond et renvoie vers `www.etatpartout.fr`. **Non fait, hors consigne** : les autres mentions de `france-resolution.fr` — au site, 27 fichiers (pages, pieds de source des graphiques, adresses d’images, courriels `contact@` et `lettres@`) ; au dépôt de travail, les générateurs et les pièces qui citent l’ancienne adresse.

### Adresse du site : remplacée partout au site, sauf les courriels — 20261203

**Demandé par l’auteure** (20261203 : « remplace partout sur le site, sauf les courriels »). **Exécuté**, Site-ETNP#167 : pieds de source des quatorze graphiques (pages, galerie, images paysage et portrait, PDF), adresses des images de partage, manifeste et son PDF, classeur du tri et son onglet en ligne, relais d’envoi des lettres. *Recompté* : plus aucune mention de `france-resolution.fr` hors courriels au site, fichiers texte, PDF et classeurs compris ; 14 `contact@` et 2 `lettres@` gardés. **Contrôle** : chaque image est d’abord reproduite au pixel dans son ancien état, puis seule la zone du pied de source change. **Tranché en propre** : les adresses absolues s’écrivent `https://etatpartout.fr`, qui renvoie vers `www.etatpartout.fr` (*relevé*). **Au dépôt de travail** : `appareil/tri_porte/classeur_tri_unique.py` et la copie du classeur du tri sont alignés, parce qu’ils écrivent dans le site. **Non touché** : `livrables/presentation_candidat/sankey.py` et les pièces datées qui citent l’ancienne adresse.
