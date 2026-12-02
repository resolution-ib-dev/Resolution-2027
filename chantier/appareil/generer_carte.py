# -*- coding: utf-8 -*-
"""Carte du projet — le classement du corpus par contenu, et l'affectation.

Un seul fichier à ouvrir pour savoir ce que le chantier porte, dans quelle
famille, à quelle adresse réelle, et ce qui manque. Il se régénère : rien ne s'y
écrit à la main.

Trois surfamilles, neuf familles. Les règles vivent dans
`methode/classement_corpus.md` ; **l'affectation vit ici**, et nulle part
ailleurs. `appareil/generer_index.py` importe la table ci-dessous pour porter le
champ `famille` de chaque artefact : un seul point de vérité pour le classement.

La colonne « adresse » n'est pas curée. Elle se déduit de l'index : le chemin au
coffre d'un artefact, un badge « replié » quand il est dans une archive, un badge
« pièce jointe » quand c'est un document du projet que Claude ne peut pas
déplacer. Ce qui n'existe pas encore porte un badge « à écrire ».

Usage : python3 generer_carte.py ../methode/index.json ../livrables/carte_du_projet.html
"""
import html
import json
import os
import posixpath
import sys

# --------------------------------------------------------------- l'affectation
# Une ligne de carte : (titre lisible, chemins au dépôt, adresse forcée, propos)
#
# `chemins` rattache la ligne à un ou plusieurs artefacts de l'index — c'est par
# là que le champ `famille` se propage. Une ligne sans chemin décrit quelque
# chose qui n'est pas encore un artefact : son adresse est alors forcée.
#
# `adresse` vaut None dans le cas courant — elle se déduit de l'index. Les deux
# seules valeurs forcées sont ('au', libellé) pour ce qui reste à écrire.

FAMILLES = [
 {'surfamille': 'Input',
  'intro': 'Ce sur quoi tout s’appuie. Lecture seule.',
  'familles': [

   {'titre': 'Doctrine', 'compte': None,
    'intro': 'Le manuscrit et ses annexes. Ils font vérité, et ne se révisent '
             'jamais depuis l’aval.',
    'colonnes': ('document', 'adresse', 'ce qu’il porte'),
    'apres': 'Des annexes formelles compléteront, versées par l’auteur.',
    'lignes': [
     ('Livre imprimé', ['livre/texte_livre.json'], None,
      'strate 1 du verbatim citable depuis le 20260911. Le texte de la '
      'troisième épreuve, validée par l’auteur : 180 pages, une entrée par '
      'page, les lignes de composition verbatim. Ce qui se cite du livre se '
      'cite de lui.'),
     ('Manuscrit', ['manuscrit/manuscrit.html'], None,
      'strate 1 de la doctrine. Corps et notes de fin, 141 notes dont 37 '
      'chiffrées. Il ancre le référentiel de doctrine, les notes et les '
      'chiffres, et il est le troisième terme de tout relevé d’épreuve — il '
      'ne se cite plus pour le livre, dont 858 écarts le séparent.'),
     ('Synthèse Calculs Résolution',
      ['sources/Synthèse_Calculs_Résolution_0819.xlsx'], None,
      'chiffrage. Onglets Manuscrit, Détail Économies, Perdants.'),
     ('Synthèse ETP et agences',
      ['sources/Synthèse_ETP_et_agences_Résolution_0819.xls'], None,
      'décompte des agences, opérateurs et effectifs.'),
     ('PLF 2026 — taxes affectées',
      ['sources/PLF_2026_VM_tome_I__Annexe_2__Taxes_affectees_IB_1113.xls'],
      None, 'tome I, annexe 2.'),
     ('PLF 2026 — dépenses fiscales',
      ['sources/PLF_2026_VM_tome_II__Annexe_3__Depenses_fiscales__IB__1126.xls'],
      None, 'tome II, annexe 3. Les 486 niches.'),
     ('PLF 2026 — dépenses du budget général',
      ['sources/PLF26__Depenses_2026_du_BG_et_des_BA_selon_nomenclatures_'
       'destination_et_nature_IB_1127.xls'], None,
      'par destination et par nature.'),
     ('Comptes des communes', ['sources/T_3207_Communes_IB_1113.xlsx'], None,
      'Insee, tableau 3207.'),
     ('Comptes des APUL', ['sources/T_3305_APUL_IB_1118.xlsx'], None,
      'Insee, tableau 3305.'),
     ('Dépense pour l’éducation',
      ['sources/deppee2025donneesfiche09ladepensepourleducation25_12_19IB.xlsx'],
      None, 'Depp, fiche 9.'),
    ]},

   {'titre': 'Extensions', 'compte': None,
    'intro': 'Textes gelés et validés qui complètent la doctrine. Strate '
             'maître : une mise à jour ciblée se fait ici, puis on rejoue les '
             'outputs concernés. Les trois pièces forment aujourd’hui un '
             'ensemble, la réforme budgétaire.',
    'colonnes': ('document', 'adresse', 'ce qu’il porte'),
    'apres': 'Dans le trois colonnes, la première colonne est le texte actuel : '
             'verbatim entre guillemets pour 26 blocs sur 37, résumé ou constat '
             'de vacance pour les onze autres. <b>Le point de vérité du texte en '
             'vigueur reste la Constitution en vigueur</b>, en références '
             'externes. Le texte projeté est en troisième colonne, la '
             'justification en deuxième et en note de la troisième.',
    'lignes': [
     ('Constitution — trois colonnes',
      ['sources/Constitution_3col_20260730_v44.html'], None,
      'texte actuel, réforme visée, rédaction révisée. 37 blocs. Fait paire '
      'avec la présentation, même millésime.'),
     ('Note de réforme budgétaire',
      ['sources/note_reforme_budgetaire_20260730_v12.html'], None,
      'externalisée, donc gelée. Promue de l’output vers l’input.'),
     ('Précédents restes à payer',
      ['sources/Precedents_restes_a_payer_20260721.md'], None,
      'précédents historiques, source dure de la réforme budgétaire.'),
     ('Constitution — trois colonnes, 20260914',
      ['reference/Constitution_3col_20260914_v45.html'], None,
      'nouveau millésime de la trois colonnes. Fait paire avec la '
      'présentation du 20260916. La version du 20260730 garde sa propre '
      'entrée, datée et non remplacée.'),
     ('Constitution — trois colonnes, 20260916',
      ['reference/Constitution_3col.html'], None,
      'millésime en vigueur. Deux alinéas rétablis en colonne C — la clause '
      'de remplacement temporaire de l’article 25, l’alinéa de suspension '
      'des délais de l’article 47 — sortis par '
      '`appareil/controle_colonne_c.py`. Les millésimes antérieurs gardent '
      'leur entrée, datés et non remplacés.'),
    ]},

   {'titre': 'Références externes', 'compte': None,
    'intro': 'Sources de confiance où la doctrine puise sans s’y aligner. '
             'Elles se citent au dehors.',
    'colonnes': ('document', 'adresse', 'ce qu’il porte'),
    'apres': None,
    'lignes': [
     ('Constitution en vigueur',
      ['sources/Constitution_reference_20260806_v1.html'], None, 'texte nu.'),
     ('Déclaration de 1789', ['sources/DDHC_20260806_v1.html'], None,
      'texte nu. Articles 13, 14, 15.'),
     ('LOLF en vigueur', ['sources/LOLF_reference_20260507.html'], None,
      'texte nu.'),
     ('DGFiP statistiques 2025', ['sources/dgfip_stat_32_2025.pdf'], None,
      'recettes fiscales.'),
     ('Liste des impôts et taxes — Ifrap',
      ['sources/etude_fondation_ifrap_liste_des_impots_et_taxes.pdf'], None,
      'source des 438 taxes.'),
     ('Justice fiscale : comment nous avons trahi 1789',
      ['sources/Note_n__1_Justice_fiscalecomment_nous_avons_trahi_1789.pdf'],
      None, 'doctrine tierce.'),
     ('L’impasse de la taxe Zucman — Fondapol',
      ['sources/fondapollimpassedelataxezucman_fr_20260608_formatweb_w.pdf'],
      None, 'doctrine tierce.'),
     ('Plan stratégique réseaux',
      ['sources/France_Resolution_Strategie_Reseaux_2.pdf'], None,
      'vocabulaire et cinq postures de diffusion.'),
     ('Exposé sommaire — principes de rédaction, Génération Libre',
      ['sources/Expose_des_motifs_redaction_GL.docx'], None,
      'forme des amendements du contre-budget GL 2026. Docx à la racine du '
      'coffre, non déplaçable. Le chantier entre par sa digestion, '
      '<code>reference/gabarit_expose_sommaire.md</code>.'),
     ('Guide de légistique — digestion',
      ['reference/guide_legistique.md'], None,
      'digestion intégrale du guide du SGG : structure d’une proposition, '
      'frontière loi/règlement, renvoi au décret, langue et formules '
      'modificatives, entrée en vigueur, domaine des lois financières. '
      'Original au dépôt, <code>sources/guide_legistique_2026.pdf</code>.'),
     ('Projet de loi constitutionnelle de 2011 sur l’équilibre des '
      'finances publiques — digestion',
      ['reference/pjlc_equilibre_finances_publiques_2011.md'], None,
      'texte déposé n° 3253 du 16 mars 2011 : lois-cadres d’équilibre, '
      'monopole fiscal des lois financières, programmes de stabilité ; '
      'dispositif au verbatim et rapprochement avec la proposition du '
      'corpus. Original au dépôt, <code>sources/'
      'pjlc_equilibre_finances_publiques_an3253_20110316.pdf</code>.'),
     ('Projet de loi constitutionnelle de 2011 sur l’équilibre des '
      'finances publiques, texte adopté — digestion',
      ['reference/pjlc_equilibre_finances_publiques_2011_adopte.md'], None,
      'texte adopté n° 722 rectifié du 13 juillet 2011, voté en termes '
      'identiques : dispositif au verbatim, table des écarts avec le texte '
      'déposé, confrontation de l’exposé de la proposition du corpus. '
      'Original au dépôt, <code>sources/'
      'pjlc_equilibre_finances_publiques_ta722rect_20110713.pdf</code>.'),
     ('Le budget de l’État en 2025, Cour des comptes — digestion',
      ['reference/budget_etat_2025_cour_des_comptes.md'], None,
      'rapport d’avril 2026 sur l’exécution 2025 : synthèse, neuf '
      'recommandations au verbatim, les trois chapitres au plan de la Cour, '
      'suivi des recommandations, annexes ; chaque chiffre à sa page. '
      'Original et texte par page au dépôt, '
      '<code>sources/Cour_RBDE_2025.pdf</code> et <code>.txt</code>.'),
     ('Règles d’amendement des crédits',
      ['reference/regles_credits.md'], None,
      'LOLF au verbatim et Guide du budgétaire de la direction du Budget. '
      'Original au dépôt, '
      '<code>sources/guide-public-du-budgetaire-2023.pdf</code>.'),
    ]},

   {'titre': 'Références internes', 'compte': None,
    'intro': 'Brouillons et proto-doctrine. On y puise, on ne s’y engage pas, '
             'et <b>ils ne se citent jamais au dehors</b> : ce sont nos propres '
             'textes.',
    'colonnes': ('document', 'adresse', 'ce qu’il porte'),
    'apres': 'Les quatre derniers sont des documents finis, écrits avant '
             'l’existence du référentiel et des contrôles. Leur texte tient, '
             'leurs chiffres n’ont jamais été confrontés au corpus, et certains '
             'le contredisent probablement.',
    'lignes': [
     ('Réserve d’arguments', ['sources/Reserve_arguments_20260806_v1.html'],
      None, 'matière argumentative.'),
     ('Input gagnants-perdants',
      ['sources/Input_gagnants_perdants_20260820_v1_brouillon.html'], None,
      'brouillon.'),
     ('Input HLM', ['sources/Input_HLM_20260806_v1_proto.html'], None,
      'proto sur le logement social.'),
     ('Note retraite', ['sources/20250619_Note_Retraite_IB.docx'], None,
      'note non validée. Ne rejoint pas la doctrine.'),
     ('Données', ['sources/Donnees_20260806_v1_proto.html'], None,
      '109 candidats chiffrés non sourcés, une soixantaine avec un calcul non '
      'documenté. Alimenterait REF_chiffres. Porte aussi une section '
      '« Perdants » rédigée, et une comparaison de régulateurs hors sujet.'),
     ('Q&A', ['sources/QA_20260806_v1_proto.html'], None,
      '152 questions, antérieures aux contrôles.'),
     ('Une page', ['sources/1pager_20260806_v1_proto.html'], None,
      'synthèse d’une page, antérieure aux contrôles.'),
     ('Note entreprises', ['sources/Note_entreprises_20260806_v1_proto.html'],
      None, 'antérieure aux contrôles.'),
    ]},
  ]},

 {'surfamille': 'Travail',
  'intro': 'Ce avec quoi on lit la doctrine, et ce qui la transforme.',
  'familles': [

   {'titre': 'Grilles', 'compte': '1 visible',
    'intro': 'Les lectures de la doctrine. Elles portent des jugements — '
             'verdict, degré, rattachement — et se corrigent dès qu’elles '
             's’écartent du manuscrit.',
    'colonnes': ('grille', 'adresse', 'ce qu’elle porte'),
    'apres': 'Le référentiel des faits naît sourcé par ce que le corpus '
             'énonçait déjà, et déclare le reste. Sur 257 entrées, 59 viennent '
             'du manuscrit, 89 du référentiel de doctrine, et 109 sont les '
             'candidats du proto Données, tous à sourcer. <b>Un chiffre sans '
             'source traçable reste déclaré sans source.</b>',
    'lignes': [
     ('Recensement des innovations',
      ['sources/Recensement_innovations_20260731_v1.md'], None,
      'travail de fond sur les strates normatives.'),
     ('Recensement des innovations, 20260914',
      ['livrables/Recensement_innovations_20260914_v2.md'], None,
      'travail de fond sur les strates normatives. La version du 20260731 '
      'garde sa propre entrée, datée et non remplacée.'),
     ('REF_doctrine', ['referentiels/REF_doctrine.json'], None,
      'la doctrine en nœuds. Lu par cinq skills et tous les générateurs.'),
     ('REF_chiffres', ['referentiels/REF_chiffres.json'], None,
      'le référentiel des faits. Un point de vérité par chiffre, et la '
      'déclaration de ce qui n’est pas sourcé.'),
     ('Justifications, apports et sources',
      ['appareil/justifications.py', 'appareil/apports.py',
       'appareil/sources_chiffres.py'], None,
      'les champs rédigés à la main — les quatre du côté des positions, le '
      'sourçage du côté des chiffres. Du code par le format, de la rédaction '
      'par le contenu.'),
    ]},

   {'titre': 'Bac à sable', 'compte': None,
    'intro': 'Mes travaux, non relus. Ce qui n’est pas validé n’est pas de '
             'l’input.',
    'colonnes': ('document', 'adresse', 'état'),
    'apres': None,
    'lignes': [
     ('LOLF — trois colonnes', ['sources/LOLF_3col_20260507_v7.html'], None,
      'texte verbatim Légifrance, catégorie et motif, proposition. 29 blocs, '
      'dont 21 en verbatim. Transcription aboutie, jamais validée. Monterait '
      'en extensions une fois relue.'),
     ('Extrait gagnants-perdants',
      ['livrables/extrait_gagnants_perdants.html'], None,
      'généré, contrôles à zéro. Quatre catégories rédigées sur cinquante-six.'),
    ]},

   {'titre': 'Méthode', 'compte': None,
    'intro': 'Les règles qu’on s’est données. Ce qui est écrit ici ne se '
             'redemande pas.',
    'colonnes': ('document', 'adresse'),
    'apres': '<b>Structure d’une PPL</b> est la digestion du guide de '
             'légistique du SGG — fiche 3.1.1 du 5 décembre 2024, décisions du '
             'Conseil constitutionnel de 2009 et 2023, Conseil d’État Bailly '
             '1975 — augmentée de nos propres règles. Une référence externe '
             'entre au corpus par sa digestion, jamais par son fichier.',
    'lignes': [
     ('Classement du corpus', ['methode/classement_corpus.md'], None, None),
     ('Registre des arbitrages', ['methode/arbitrages.md'], None, None),
     ('Registre des arbitrages — archive',
      ['methode/arbitrages_archive.md'], None, None),
     ('Journal du corpus', ['methode/journal.md'], None, None),
     ('Index de résolution', ['methode/index.json'], None, None),
     ('Empreintes du coffre', ['methode/empreintes.json'], None, None),
     ('Localisation', ['methode/localisation.md'], None, None),
     # Renommé le 20260902 ; la ligne de carte pointait encore l'ancien
     # chemin, et la carte levait à chaque rejeu — invisible tant qu'aucun
     # fil ne la rejouait. Corrigé le 20260904.
     ('Rapport gagnants-perdants du 20260820',
      ['sources/rapport_gagnants_perdants_20260820.md'], None, None),
     ('Contrat de projection', ['methode/contrat_projection.md'], None, None),
     ('Règles de forme canonique', ['methode/regles_forme_canonique.md'],
      None, None),
     ('Règles rédactionnelles', ['methode/regles_redactionnelles.md'],
      None, None),
     ('Procédure de contrôle', ['methode/procedure_controle.md'], None, None),
     ('Croisements du corpus', ['methode/croisements_corpus.md'], None, None),
     ('Dérivation de l’axe D2', ['methode/derivation_D2.md'], None, None),
     ('Prompt du fil courant', ['methode/prompt_fil_courant.md'], None, None),
     ('Carte des trois chantiers', ['methode/carte_des_chantiers.md'],
      None, None),
     ('Procédure du contre-PLF', ['methode/procedure_contre_plf.md'],
      None, None),
     ('Test de rattachement', ['methode/test_rattachement.md'], None, None),
     ('Appui des passes', ['methode/appui_des_passes.md'], None, None),
     ('Procédure de fin de chantier — dépôt 2027',
      ['methode/procedure_fin_de_chantier_depot_2027.md'], None, None),
     ('Procédure des vecteurs', ['methode/procedure_vecteurs.md'],
      None, None),
     ('Gabarit de l’exposé sommaire',
      ['reference/gabarit_expose_sommaire.md'], None, None),
     ('Prompt de la session d’organisation',
      ['sources/prompt_session_organisation_20260827.md'], None, None),
     ('Plan de la présentation', ['sources/Plan_presentation_20260730_v6.md'],
      None, None),
     ('Instructions permanentes', ['CLAUDE.md'], None, None),
     ('Démarrage', ['DEMARRAGE.md'], None, None),
     ('État de la révision constitutionnelle',
      ['methode/etat_revision_constitutionnelle.md'], None, None),
    ]},

   {'titre': 'Outillage', 'compte': 'depot+pieces',
    'intro': 'Générateurs et contrôles. Tu n’as jamais à les ouvrir.',
    'colonnes': ('pièce', 'adresse'),
    'apres': None,
    'lignes': [
     ('L’appareil, au dépôt', [], ('depot',), None),
    ]},
  ]},

 {'surfamille': 'Output',
  'intro': 'Le grand objet du travail. Trois codes formels, trois métiers.',
  'familles': [

   {'titre': 'Juridique', 'compte': None,
    'intro': 'Code légistique. Projections du texte à trois colonnes.',
    'colonnes': ('document', 'adresse', 'état'),
    'apres': 'Rien en organique, rien en ordinaire. C’est un trou, pas un '
             'oubli de rangement.',
    'lignes': [
     ('PPLC — dispositions modificatives',
      ['sources/PPLC_consolidee_modificative_20260730_v6.md'], None,
      'consolidée. À rejouer si la révision bouge.'),
     ('PPLC — substitution intégrale',
      ['sources/PPLC_consolidee_substitution_20260730_v6.md'], None,
      'consolidée. Même exposé des motifs que la modificative.'),
     ('PPLC — dispositions modificatives, 20260914',
      ['livrables/PPLC_consolidee_modificative.md'], None,
      'consolidée. La version du 20260730 garde sa propre entrée, datée et '
      'non remplacée.'),
     ('PPLC — substitution intégrale, 20260914',
      ['livrables/PPLC_consolidee_substitution.md'], None,
      'consolidée. Même exposé des motifs que la modificative du 20260914.'),
    ]},

   {'titre': 'Rédactionnel', 'compte': None,
    'intro': 'Code des règles de forme. Un texte qui se lit sans sa mise en '
             'forme est rédactionnel.',
    'colonnes': ('document', 'adresse', 'état'),
    'apres': None,
    'lignes': [
     ('Récapitulatif de transposabilité',
      ['sources/Recap_transposabilite_20260731_v6.md'], None,
      'externalisé, donc gelé à son millésime. Une version neuve serait un '
      'artefact neuf.'),
     ('Présentation de la révision',
      ['sources/Presentation_20260731_v44.md'], None,
      'fait paire avec le texte à trois colonnes.'),
     ('Récapitulatif de transposabilité, 20260914',
      ['livrables/Recap_transposabilite_20260914_v7.md'], None,
      'la version du 20260731 garde sa propre entrée, datée et non '
      'remplacée.'),
     ('Présentation de la révision, 20260916',
      ['livrables/Presentation_20260916_v46.md'], None,
      'fait paire avec la trois colonnes du 20260914.'),
    ]},

   {'titre': 'Rédactionnel', 'compte': None,
    'intro': 'Texte suivi. Il se lit sans sa mise en forme.',
    'colonnes': ('document', 'adresse', 'état'),
    'apres': None,
    'lignes': [
     ('Le manifeste', ['site/manifeste.html'], None,
      'le proto 1-pager remis à jour, corrections déclarées à '
      '`appareil/manifeste.py` (A-206, A-211). Charte du livre, affichable et '
      'téléchargeable en PDF.'),
    ]},

   {'titre': 'Graphique', 'compte': None,
    'intro': 'Code de la charte. Une pièce dont la mise en forme porte le sens.',
    'colonnes': ('document', 'adresse', 'état'),
    'apres': None,
    'lignes': [
     ('Galerie des fiches gagnants-perdants',
      ['livrables/galerie_fiches.html'], None,
      'dix-huit fiches, un persona par fiche. Premier jet arrêté par '
      'l’auteur le 20260828, esthétique provisoire. Régénéré par '
      '`generer_fiches.py`, jamais corrigé à la main.'),
     ('Le site', ['site/index.html'], None,
      'un index et dix-huit fiches à leur adresse (A-195). Vingt et un '
      'fichiers, régénérés par `generer_site.py`, poussés au dépôt de '
      'publication par `make publier`, déployés par Vercel. Jamais corrigé '
      'en ligne.'),
    ]},
  ]},
]

# Artefacts qui appartiennent à une famille sans y avoir de ligne propre : la
# carte ne montre que ce que l'auteur peut ouvrir, et un référentiel replié ou
# une vue de travail interne n'a pas à encombrer sa lecture. Le classement, lui,
# doit être total : tout artefact déclaré porte une famille.
IMPLICITES = {
    # --- rattrapage du 20261001, fil courroies : familles affectées par
    # l'adresse du document, au sens de l'arbitrage du 20260917 — un fait
    # vérifiable sur où le document vit, que toute ligne de carte contredit.
    'methode/fragments/journal/20260930-table-de-passage.md': 'méthode',
    'methode/fragments/journal/20260930-correction-forfaits-cotisation.md': 'méthode',
    'methode/fragments/journal/20260930-perimetre-fiscal.md': 'méthode',
    'methode/fragments/journal/20260930-sort-prelevements.md': 'méthode',
    'methode/fragments/journal/20260930-arbitrages-phase1.md': 'méthode',
    'methode/fragments/journal/20261001-courroies.md': 'méthode',
    'methode/fragments/journal/20261001-lecture-2027.md': 'méthode',
    'methode/fragments/arbitrages/20261006-digestion-guide-legistique.md': 'méthode',
    'methode/fragments/arbitrages/20261006-digestion-complements-guide.md': 'méthode',
    'methode/fragments/arbitrages/20261006-digestion-sections-budgetaires.md': 'méthode',
    'methode/fragments/arbitrages/20261007-fusion-digestions-appui.md': 'méthode',
    'methode/fragments/arbitrages/20261007-corrections-methode-fil-code.md': 'méthode',
    'methode/fragments/arbitrages/20261007-geste2-restauration.md': 'méthode',
    'methode/appui_des_passes.md': 'méthode',
    'methode/procedure_fin_de_chantier_depot_2027.md': 'méthode',
    'reference/guide_legistique.md': 'références externes',
    'sources/guide_legistique.md': 'références externes',
    'sources/regles_credits.md': 'références externes',
    'reference/regles_credits.md': 'références externes',
    'methode/fragments/arbitrages/20260930-cle-de-passage.md': 'méthode',
    'methode/fragments/arbitrages/20260930-correction-cle-de-passage.md': 'méthode',
    'methode/fragments/arbitrages/20260930-csa-forfaits-de-cotisation.md': 'méthode',
    'methode/fragments/arbitrages/20260930-defauts-reconciliation.md': 'méthode',
    'methode/fragments/arbitrages/20260930-perimetre-fiscal.md': 'méthode',
    'methode/fragments/arbitrages/20260930-sort-prelevements.md': 'méthode',
    'methode/fragments/arbitrages/20260930-arbitrages-phase1.md': 'méthode',
    'methode/fragments/arbitrages/20260930-sort-prelevements-decisions.md': 'méthode',
    'methode/fragments/arbitrages/20261001-epargne-salariale-et-affectataires.md': 'méthode',
    'methode/fragments/arbitrages/20261001-courroies.md': 'méthode',
    'methode/fragments/a_trancher/20260930-sort-prelevements.md': 'méthode',
    'methode/fragments/a_trancher/20261001-courroies.md': 'méthode',
    'methode/socle_prompt_fil.md': 'méthode',
    'methode/prompt_fil_courroies.md': 'méthode',
    'methode/prompt_fil_lecture_textes_2027.md': 'méthode',
    'methode/prompt_fil_carto.md': 'méthode',
    'methode/prompt_fil_design_graphique.md': 'méthode',
    'methode/prompt_fil_site_pages_bande.md': 'méthode',
    'methode/prompt_fil_window_dressing_site.md': 'méthode',
    'methode/audit_derives_20260924.md': 'méthode',
    'methode/cr_site_arret_mesure_20260923.md': 'méthode',
    'reference/charte_visuelle.md': 'méthode',
    'livre/index_livre_EP3.md': 'doctrine',
    'referentiels/sort_prelevements_20260930.tsv': 'grilles',
    'referentiels/table_passage_schema_prelevements_20260930.tsv': 'grilles',
    'livrables/sort_prelevements_20260930.md': 'bac à sable',
    'livrables/reconciliation_sources_fiscales_20260930.md': 'bac à sable',
    'livrables/couverture_table_de_passage_20260930.md': 'bac à sable',
    'livrables/graphiques/index.md': 'graphique',
    'livrables/etat_carto_20260924.md': 'bac à sable',
    'livrables/manifeste_20260924.md': 'bac à sable',
    'livrables/manifeste_20260923.md': 'bac à sable',
    'livrables/releve_passe_825_534_20260923.md': 'bac à sable',
    'livrables/rapprochement_proto_20260921.md': 'bac à sable',
    'livrables/etat_site_20260921.md': 'bac à sable',
    'livrables/digestion_archives_20260921.md': 'bac à sable',
    'livrables/reconfirmation_chiffres_20260921.md': 'bac à sable',
    'livrables/zip_doctrine_lisezmoi.md': 'bac à sable',
    'livrables/zip_doctrine_regles_de_lecture.md': 'bac à sable',
    'livrables/extrait_classeurs_anterieurs_20260917.md': 'bac à sable',
    'livrables/ecart_classeurs_20260917.md': 'bac à sable',
    'methode/prompt_disposition_cible.md': 'méthode',
    'methode/prompt_eval_disposition_cible.md': 'méthode',
    'methode/prompt_fil_strategie_machine.md': 'méthode',
    # --- déclarés le 20260903
    'methode/sas.md': 'méthode',
    'methode/banc_chouchous.md': 'méthode',
    'methode/banc_gl.md': 'méthode',
    'methode/prompt_fil_joueur_banc_gl.md': 'méthode',
    'reference/digestions_attendues.md': 'méthode',
    'reference/imposition_du_capital_fondapol.md': 'références externes',
    'reference/justice_fiscale_1789_fondapol.md': 'références externes',
    'reference/pjlc_equilibre_finances_publiques_2011.md': 'références externes',
    'sources/pjlc_equilibre_finances_publiques_an3253_20110316.pdf': 'références externes',
    'reference/pjlc_equilibre_finances_publiques_2011_adopte.md': 'références externes',
    'sources/pjlc_equilibre_finances_publiques_ta722rect_20110713.pdf': 'références externes',
    'reference/budget_etat_2025_cour_des_comptes.md': 'références externes',
    'sources/Cour_RBDE_2025.pdf': 'références externes',
    'sources/Cour_RBDE_2025.txt': 'références externes',
    'appareil/controle_digestion_pages.py': 'outillage',
    'reference/releve_droit_affectations_objectifs_agrements.md': 'références externes',
    'reference/nomenclature_prelevements_ifrap.md': 'références externes',
    'reference/sourcage_ir_dgfip.md': 'références externes',
    'referentiels/articles_ouverts_plf.tsv': 'grilles',
    'referentiels/articles_ouverts_plfss.tsv': 'grilles',
    'livrables/eval_gl/reponses_vecteur_mesure_plf.json': 'bac à sable',
    'livrables/eval_gl/reponses_vecteur_mesure_plfss.json': 'bac à sable',
    'sources/accroche_politique_revision_20260901.md': 'références internes',
    'sources/prelevements_ifrap.tsv': 'références externes',
    # --- la relecture comparée des épreuves, 20260907
    # Le relevé d'écarts est une grille : une ligne par écart, que l'auteur
    # parcourt pour arbitrer. Ce n'est pas un rédactionnel — il ne se lit pas,
    # il se dépouille.
    'livrables/releve_epreuve_EP2.tsv': 'grilles',
    'livrables/releve_epreuve_EP2.md': 'grilles',
    'livrables/releve_epreuve_EP3.tsv': 'grilles',
    'livrables/releve_epreuve_EP3.md': 'grilles',
    'appareil/texte_livre.py': 'outillage',
    'sources/ETAT_PARTOUT_JUSTICE_NULLE_PART_EP3.pdf': 'doctrine',
    # --- rattrapage de l'index, 20260930 : familles reportées de l'index du
    # coffre, pour les artefacts qu'aucune ligne de carte ne range.
    'livrables/blocs_lot_C.md': 'bac à sable',
    'livrables/blocs_lot_C_lecture.md': 'bac à sable',
    'methode/cr_lot_C_20260917.md': 'méthode',
    'methode/prompt_fil_organisation_methode.md': 'méthode',
    'methode/prompt_lot_D_tri_vehicule.md': 'méthode',
    'methode/a_trancher.md': 'méthode',
    'methode/cr_lecture_textes_2026.md': 'méthode',
    'methode/cr_confrontation_20260916.md': 'méthode',
    'methode/prompt_fil_bilan_methode.md': 'méthode',
    'methode/prompt_fil_socle_second_cercle.md': 'méthode',
    'methode/prompt_fil_strategie_chantier.md': 'méthode',
    'methode/prompt_fil_verif_listes_2026.md': 'méthode',
    'methode/sas_lot_A_resume_attendu.md': 'méthode',
    'methode/sas_pplc_regle_dor.md': 'méthode',
    'methode/paquet_depot_20260914.md': 'méthode',
    'methode/paquet_depot_20260916.md': 'méthode',
    'methode/paquet_depot_machine_20260916.md': 'méthode',
    'methode/paquet_depot_confrontation_20260916.md': 'méthode',
    'methode/paquet_depot_application_20260917.md': 'méthode',
    'methode/fragments/arbitrages/20260917-fil-application.md': 'méthode',
    'methode/fragments/journal/20260917-fil-application.md': 'méthode',
    'livrables/comblement_termes_manquants.md': 'bac à sable',
    'livrables/PLF2026_liste.md': 'bac à sable',
    'livrables/PLFSS2026_liste.md': 'bac à sable',
    'livrables/PLF_PLFSS_differences.md': 'bac à sable',
    'livrables/PLF_PLFSS_formats.md': 'bac à sable',
    'livrables/PLF2026_annexe_technique.md': 'bac à sable',
    'livrables/index_mesures_plf.md': 'bac à sable',
    'referentiels/index_mesures_plf.tsv': 'grilles',
    'livrables/resume_attendu_texte_financier_2026.md': 'bac à sable',
    'referentiels/reperes_resume_2026.tsv': 'grilles',
    'livrables/confrontation_resume_2026.tsv': 'bac à sable',
    'livrables/bordereau_confrontation_resume_2026.md': 'bac à sable',
    'livrables/Presentation.md': 'bac à sable',
    'livrables/Recensement_innovations.md': 'bac à sable',
    'livrables/Recap_transposabilite.md': 'bac à sable',
    'livrables/PPLC_regle_dor_modificative.md': 'bac à sable',
    'livrables/Presentation_regle_dor.md': 'bac à sable',
    'methode/fragments/arbitrages/20260917-socle.md': 'méthode',
    'methode/fragments/journal/20260917-socle.md': 'méthode',
    'methode/paquet_depot_socle_20260917.md': 'méthode',
    'methode/prompt_fil_noeud_mise_en_oeuvre.md': 'méthode',
    'methode/cr_socle_second_cercle_20260917.md': 'méthode',
    'referentiels/cgi_expert_articles.tsv': 'grilles',
    'referentiels/cgi_expert_insertions.tsv': 'grilles',
    'referentiels/cgi_expert_suppressions.tsv': 'grilles',
    'referentiels/cgi_expert_articles_bouges.tsv': 'grilles',
    'referentiels/cgi_expert_parametres.tsv': 'grilles',
    'livrables/cgi_expert_couverture_20260929.md': 'bac à sable',
    'livrables/cgi_expert_comblements_20260929.md': 'bac à sable',
    'livrables/cgi_expert_commentaires_20260929.md': 'bac à sable',
    'reference/cgi_expert_regles_de_lecture.md': 'méthode',
    'livrables/predigestion_cgi_20260929.md': 'bac à sable',
    'methode/fragments/a_trancher/20260929-cgi-expert.md': 'méthode',
    'livrables/mecanique_gages_restitutions_20260929.md': 'bac à sable',
    'referentiels/prelevements_forces_20260930.tsv': 'grilles',
    'livrables/recensement_prelevements_20260930.md': 'bac à sable',
    'methode/prompt_fil_sort_prelevements.md': 'méthode',
    'livrables/arborescence_mesures_20260928.md': 'bac à sable',
    'methode/plan_sept_phases_20260930.md': 'méthode',
    'methode/fragments/journal/20260930-inscription-registre.md': 'méthode',
    'methode/fragments/journal/20260930-versement-reprise.md': 'méthode',
    # --- la digestion du texte déposé, 20260903
    # Les deux socles et leurs coupes sont des grilles : de la matière rangée
    # qu'un outil consomme, jamais un livrable qu'on lit.
    'referentiels/socle_plf_texte.json': 'grilles',
    'referentiels/socle_plfss_texte.json': 'grilles',
    'referentiels/redaction_plf.json': 'grilles',
    'referentiels/redaction_plfss.json': 'grilles',
    'referentiels/socle_texte_plf2027.json': 'grilles',
    'referentiels/socle_texte_plfss2027.json': 'grilles',
    'referentiels/redaction_plf2027.json': 'grilles',
    'referentiels/redaction_plfss2027.json': 'grilles',
    'referentiels/articles_ouverts_plf.json': 'grilles',
    'referentiels/articles_ouverts_plfss.json': 'grilles',
    'livrables/articles_ouverts_plf.txt': 'bac à sable',
    'livrables/articles_ouverts_plfss.txt': 'bac à sable',
    # --- absorbés du sas de la lecture en creux, 20260902
    'appareil/socle_plf_texte.py': 'outillage',
    'appareil/plages_articles.py': 'outillage',
    'appareil/lecture_en_creux.py': 'outillage',
    'appareil/portes_domaine_lfss.py': 'grilles',
    'referentiels/plages_articles.json': 'grilles',
    'referentiels/lecture_en_creux_plf.json': 'grilles',
    'referentiels/lecture_en_creux_plfss.json': 'grilles',
    'livrables/plages_articles.txt': 'bac à sable',
    'livrables/lecture_en_creux_plf.txt': 'bac à sable',
    'livrables/lecture_en_creux_plfss.txt': 'bac à sable',
    'livrables/portes_domaine_lfss.md': 'bac à sable',
    'methode/passation_lecture_en_creux.md': 'méthode',
    'methode/passation_site.md': 'méthode',
    'methode/regle_enonces_eval.md': 'méthode',
    'appareil/controle_lexique.py': 'outillage',
    'appareil/controle_generateurs.py': 'outillage',
    'livrables/eval_disposition/enonces.json': 'bac à sable',
    'livrables/eval_disposition/releve.json': 'bac à sable',
    'livrables/eval_disposition/notation.json': 'bac à sable',
    'methode/inventaire_coffre.tsv': 'méthode',
    # --- machine à amendements, 20260902
    'methode/contrat_chaine_amendement.md': 'méthode',
    'referentiels/lots_epreuve.json': 'grilles',
    'livrables/etat_machine.html': 'graphique',
    # Digestions et relevés écrits par nous et vérifiables contre une source
    # externe : ce sont des références, et elles sont internes au corpus.
    'reference/gabarit_expose_sommaire.md': 'méthode',
    'reference/depot_droit.md': 'méthode',
    'reference/domaine_lfss_LO111-3.md': 'références externes',
    'reference/passation_droit_renvois.md': 'méthode',
    # Rapport de clôture gelé, renommé le 20260902.
    'sources/rapport_gagnants_perdants_20260820.md': 'références internes',
    'referentiels/positions.json': 'grilles',
    'referentiels/socle_budgetaire.json': 'grilles',
    'referentiels/reconciliation_operateurs.json': 'grilles',
    'referentiels/economies.json': 'grilles',
    'livrables/reconciliation_operateurs.txt': 'bac à sable',
    'livrables/economies_tracees.txt': 'bac à sable',
    'methode/grille_lecture_budgetaire.md': 'méthode',
    'referentiels/notes_manuscrit.json': 'grilles',
    'livrables/interface_positions.html': 'bac à sable',
    'livrables/inventaire_gagnants_perdants.html': 'bac à sable',
    'livrables/ref_doctrine_arbre.html': 'bac à sable',
    'livrables/notes_manuscrit_releve.txt': 'bac à sable',
    'livrables/releve_protos.txt': 'bac à sable',
    'livrables/appariement_operateurs.txt': 'bac à sable',
    'livrables/synthese_budgetaire.xlsx': 'bac à sable',
    'livrables/donnees.json': 'bac à sable',
    'livrables/carte_attribution.html': 'bac à sable',
    'appareil/manifeste.py': 'grilles',
    'appareil/portes_domaine.py': 'grilles',
    'appareil/ventilation_vehicule.py': 'grilles',
    'appareil/axe_transparence.py': 'outillage',
    'appareil/porter_bloc.py': 'outillage',
    'livrables/portes_domaine.md': 'bac à sable',
    'livrables/axe_transparence.md': 'bac à sable',
    'livrables/ventilation_vehicule.md': 'bac à sable',
    'appareil/leviers_collocs.py': 'grilles',
    'appareil/chantier_vecteurs.py': 'outillage',
    'livrables/leviers_collocs.md': 'bac à sable',
    'livrables/chantier_vecteurs.md': 'bac à sable',
    'appareil/vecteurs.py': 'grilles',
    'appareil/ref_norme.py': 'outillage',
    'appareil/controle_norme.py': 'outillage',
    'referentiels/REF_norme.json': 'grilles',
    'livrables/etat_vecteurs.html': 'graphique',
    'livrables/etat_vecteurs.csv': 'grilles',
    # --- extension de la machine, 20260916
    'methode/plan_bataille.md': 'méthode',
    'methode/methode_decoupage_bloc.md': 'méthode',
    'methode/prompt_lot_A_resume_attendu.md': 'méthode',
    'methode/prompt_lot_C_decoupage_blocs.md': 'méthode',
    'methode/prompt_lot_ecart.md': 'méthode',
    # Le paquet diffusable est un travail non relu par l'auteur : ce qui n'est
    # pas validé n'est pas de l'input, donc bac à sable, et il ne se promeut
    # qu'après relecture. `plier_paquet.py` et `controle_projection.py` ne
    # sont pas affectés ici : ils ne sont pas au dépôt (voir generer_index.py).
    'livrables/paquet_machine.md': 'bac à sable',
    # --- paquet du 20261008 (C-4) : familles affectées par l'adresse, comme au
    # rattrapage du 20261001. `methode/` en méthode, `livrables/` en juridique —
    # pièces, assemblages, lots et registres du dépôt 2027 —, `paquet/` en
    # outillage. Les scripts d'`appareil/` prennent la leur par leur rang.
    'MANIFESTE.md': 'méthode',
    'livrables/clause_generale_niches_20261004.md': 'juridique',
    'livrables/depot_2027/LIASSE_20261008.md': 'juridique',
    'livrables/depot_2027/LIASSE_P1_20261008.md': 'juridique',
    'livrables/depot_2027/LIASSE_P2_20261008.md': 'juridique',
    'livrables/depot_2027/LIASSE_PLFSS_20261008.md': 'juridique',
    'livrables/depot_2027/LISEZ-MOI_20261008.md': 'juridique',
    'livrables/depot_2027/P1/2_4_armateurs_tonnage.md': 'juridique',
    'livrables/depot_2027/P1/2_4_credit_impot_famille.md': 'juridique',
    'livrables/depot_2027/P1/2_4_credit_impot_recherche.md': 'juridique',
    'livrables/depot_2027/P1/2_4_deductions_exceptionnelles.md': 'juridique',
    'livrables/depot_2027/P1/2_4_exonerations_par_zone.md': 'juridique',
    'livrables/depot_2027/P1/2_4_sortie_agricole_trois_ans.md': 'juridique',
    'livrables/depot_2027/P1/2_4_tarifs_reduits_accise.md': 'juridique',
    'livrables/depot_2027/P1/4_2_refonte_taxes_A_taxes_etat.md': 'juridique',
    'livrables/depot_2027/P1/4_2_refonte_taxes_B_taxes_affectees.md': 'juridique',
    'livrables/depot_2027/P1/4_2_refonte_taxes_C_dmto_franchise.md': 'juridique',
    'livrables/depot_2027/P1/4_2_refonte_taxes_D_plus_values.md': 'juridique',
    'livrables/depot_2027/P1/4_3_aide_fondamentale_et_taux_unique.md': 'juridique',
    'livrables/depot_2027/P1/4_4_taxe_fonciere_unique.md': 'juridique',
    'livrables/depot_2027/P1/4_5_solde_refonte_is_tf.md': 'juridique',
    'livrables/depot_2027/P1/4_6_tva_taux_reduits.md': 'juridique',
    'livrables/depot_2027/P1/4_7_abrogations_cgi.md': 'juridique',
    'livrables/depot_2027/P1/coll_P1_01_dotations_face_aux_reductions_de_champ.md': 'juridique',
    'livrables/depot_2027/P1/coll_P1_02_fusion_dotation_forfaitaire_taxe_fonciere.md': 'juridique',
    'livrables/depot_2027/P1/coll_P1_03_tva_sur_justification.md': 'juridique',
    'livrables/depot_2027/P1/n5_compte_epargne_personnel.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_01_rendre_le_don.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_04_pret_taux_zero.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_05_investissement_industriel.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_06_cession_reprise_entreprise.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_07_credit_impot_competitivite.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_08_avantages_culturels.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_09_impot_agricole.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_10_impot_selon_adresse.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_11_abroger_mises_a_jour.md': 'juridique',
    'livrables/depot_2027/P1/nuitp1_12_affectation_article_42.md': 'juridique',
    'livrables/depot_2027/P2/2_1_dissolution_structures_facultatives.md': 'juridique',
    'livrables/depot_2027/P2/2_1_etablissements_ressources_propres.md': 'juridique',
    'livrables/depot_2027/P2/2_1_missions_rendues_aux_ministeres.md': 'juridique',
    'livrables/depot_2027/P2/2_2_indemnite_depart_agents.md': 'juridique',
    'livrables/depot_2027/P2/2_6_cheque_energie.md': 'juridique',
    'livrables/depot_2027/P2/2_6_extinction_aide_logement.md': 'juridique',
    'livrables/depot_2027/P2/2_6_socle_hebergement_urgence.md': 'juridique',
    'livrables/depot_2027/P2/coll_P2_01_abrogation_concours_discretionnaires.md': 'juridique',
    'livrables/depot_2027/P2/coll_P2_02_credits_etat_B.md': 'juridique',
    'livrables/depot_2027/P2/coll_P2_03_suppression_articles_85_86_87.md': 'juridique',
    'livrables/depot_2027/P2/coll_P2_04_facultes_et_obligations_de_baisse.md': 'juridique',
    'livrables/depot_2027/P2/etatB_01_structures_facultatives.md': 'juridique',
    'livrables/depot_2027/P2/etatB_02_subventions_associations.md': 'juridique',
    'livrables/depot_2027/P2/etatB_03_aides_ciblees.md': 'juridique',
    'livrables/depot_2027/P2/etatB_04_titre2_plafond_emplois.md': 'juridique',
    'livrables/depot_2027/P2/n6_defaisance_participations.md': 'juridique',
    'livrables/depot_2027/P2/n6_logement_social_flux.md': 'juridique',
    'livrables/depot_2027/P2/n6_typologies_de_depenses.md': 'juridique',
    'livrables/depot_2027/PPL_CESSION_PARTICIPATIONS_20261008.md': 'juridique',
    'livrables/depot_2027/SOMMAIRE_20261008.md': 'juridique',
    'livrables/depot_2027/SS/2_3_subventions_associations_social.md': 'juridique',
    'livrables/depot_2027/SS/3_3_restitution_salariale_coordination.md': 'juridique',
    'livrables/depot_2027/SS/3_3_restitution_salariale_principale.md': 'juridique',
    'livrables/depot_2027/SS/arrets_04_m024_prolongation_droits_soins.md': 'juridique',
    'livrables/depot_2027/SS/n5_amorce_extinction_repartition.md': 'juridique',
    'livrables/depot_2027/SS/n5_cadre_bouclier_sanitaire.md': 'juridique',
    'livrables/depot_2027/SS/n5_extinction_aides_fondues.md': 'juridique',
    'livrables/depot_2027/SS/n7b_m037a_gel_indexations_lfss.md': 'juridique',
    'livrables/depot_2027/SS/n7b_ss03_liste_niches_sociales.md': 'juridique',
    'livrables/depot_2027/SS/nuit1c_suppression_taxe_salaires.md': 'juridique',
    'livrables/depot_2027/clause_generale_niches_20261005.md': 'juridique',
    'livrables/depot_2027/sans_colonne/n7b_m022_certificats_energie.md': 'juridique',
    'livrables/depot_2027/sans_colonne/n7b_m037b_gel_indexations_plf.md': 'juridique',
    'livrables/depot_2027/sans_colonne/n7b_m070_depenses_nouvelles.md': 'juridique',
    'livrables/depot_2027/sans_colonne/nuit1c_ppl_cession_participations.md': 'juridique',
    'livrables/liasse_2_6_aides_ciblees_20261002.PERIME.md': 'juridique',
    'livrables/liasse_2_6_aides_ciblees_20261002.md': 'juridique',
    'livrables/liasse_aides_entreprises_plf2027_p1.PERIME.md': 'juridique',
    'livrables/liasse_aides_entreprises_plf2027_p1.md': 'juridique',
    'livrables/liasse_arrets_immediats/01_M037_indexations.md': 'juridique',
    'livrables/liasse_arrets_immediats/02_M070_depenses_nouvelles.md': 'juridique',
    'livrables/liasse_arrets_immediats/03_M022_certificats_energie.md': 'juridique',
    'livrables/liasse_arrets_immediats/04_M024_soins_jambe_lfss.PERIME.md': 'juridique',
    'livrables/liasse_arrets_immediats/04_M024_soins_jambe_lfss.md': 'juridique',
    'livrables/liasse_m025_restitution_salariale.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/00_LISEZMOI.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/01_J1_article_4.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/01_J1_article_4.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/02_J2_article_additionnel.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/03_J3_article_2.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/04_J4-7_article_7.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/04_J4-7_article_7.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/05_J4-9_article_9.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/05_J4-9_article_9.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/06_J4-10_article_10.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/06_J4-10_article_10.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/07_J4-11_article_11.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/07_J4-11_article_11.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/08_J4-12_article_12.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/08_J4-12_article_12.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/09_J4-13_article_13.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/09_J4-13_article_13.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/10_J4-26_article_26.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/10_J4-26_article_26.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/11_J4-28_article_28.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/11_J4-28_article_28.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/12_J5_article_42.PERIME.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/12_J5_article_42.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/01_J1_article_4.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/02_J2_article_additionnel.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/03_J3_article_2.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/04_J4-7_article_7.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/05_J4-9_article_9.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/06_J4-10_article_10.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/07_J4-11_article_11.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/08_J4-12_article_12.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/09_J4-13_article_13.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/10_J4-26_article_26.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/11_J4-28_article_28.md': 'juridique',
    'livrables/liasse_nuit_plf2027_p1/exposes/12_J5_article_42.md': 'juridique',
    'livrables/lot_2_1_structures_facultatives_20261002.PERIME.md': 'juridique',
    'livrables/lot_2_1_structures_facultatives_20261002.md': 'juridique',
    'livrables/lot_2_2_effectifs/13_J6_article_63.md': 'juridique',
    'livrables/lot_2_2_effectifs/14_J6_article_additionnel.PERIME.md': 'juridique',
    'livrables/lot_2_2_effectifs/14_J6_article_additionnel.md': 'juridique',
    'livrables/lot_2_2_effectifs/exposes/13_J6_article_63.md': 'juridique',
    'livrables/lot_2_2_effectifs/exposes/14_J6_article_additionnel.md': 'juridique',
    'livrables/lot_2_3_subventions_associations.PERIME.md': 'juridique',
    'livrables/lot_2_3_subventions_associations.md': 'juridique',
    'livrables/lot_4_3_aide_fondamentale_et_taux_unique.md': 'juridique',
    'livrables/piece_4_4_taxe_fonciere_unique.md': 'juridique',
    'livrables/registre_colonnes_depot_2027.md': 'juridique',
    'livrables/registre_exceptions_dates.md': 'juridique',
    'livrables/registre_sources_gage.md': 'juridique',
    'methode/COMMUN.md': 'méthode',
    'methode/analyse_constitutionnelle_collectivites_20261005.md': 'méthode',
    'methode/consignes_auteure_20261005.md': 'méthode',
    'methode/controle_avant_transmission.md': 'méthode',
    'methode/cr_consolidation_20261007.md': 'méthode',
    'methode/cr_fil_de_tete_20261007.md': 'méthode',
    'methode/etats/APP_anomalies_pieces.md': 'méthode',
    'methode/etats/APP_anomalies_registres.md': 'méthode',
    'methode/etats/APP_arrets_immediats.md': 'méthode',
    'methode/etats/APP_classeur_20261007.md': 'méthode',
    'methode/etats/APP_collectivites.md': 'méthode',
    'methode/etats/APP_compte_epargne.md': 'méthode',
    'methode/etats/APP_divisions_en_clair_20261007.md': 'méthode',
    'methode/etats/APP_etatB.md': 'méthode',
    'methode/etats/APP_fiscal.md': 'méthode',
    'methode/etats/APP_social.md': 'méthode',
    'methode/etats/APP_taxe_fonciere_20261007.md': 'méthode',
    'methode/etats/CALENDRIER_20261007.md': 'méthode',
    'methode/etats/CLOTURE_gage_20261007.md': 'méthode',
    'methode/etats/CROISEMENTS_20261007.md': 'méthode',
    'methode/etats/GAGE_taxes_affectees_20261007.md': 'méthode',
    'methode/etats/INSCRIPTION_arbitrages_20261007.md': 'méthode',
    'methode/etats/L1.md': 'méthode',
    'methode/etats/L10_L11.md': 'méthode',
    'methode/etats/L12.md': 'méthode',
    'methode/etats/L13.md': 'méthode',
    'methode/etats/L14_L16_L18.md': 'méthode',
    'methode/etats/L15_L17_L19.md': 'méthode',
    'methode/etats/L2.md': 'méthode',
    'methode/etats/L3_L5.md': 'méthode',
    'methode/etats/L6_L8.md': 'méthode',
    'methode/etats/MESURE_taxes_affectees_20261007.md': 'méthode',
    'methode/etats/N1.md': 'méthode',
    'methode/etats/N2.md': 'méthode',
    'methode/etats/N3.md': 'méthode',
    'methode/etats/N4.md': 'méthode',
    'methode/etats/N5.md': 'méthode',
    'methode/etats/N6.md': 'méthode',
    'methode/etats/N7a.md': 'méthode',
    'methode/etats/N7b.md': 'méthode',
    'methode/etats/NUIT_10_impression_trois_liasses_20261008.md': 'méthode',
    'methode/etats/NUIT_1A_accroches_20261008.md': 'méthode',
    'methode/etats/NUIT_1B_versement_20261008.md': 'méthode',
    'methode/etats/NUIT_1C_pieces_dues_20261008.md': 'méthode',
    'methode/etats/NUIT_2_colonnes_20261008.md': 'méthode',
    'methode/etats/NUIT_2bis_versement_20261008.md': 'méthode',
    'methode/etats/NUIT_3A_exposes_20261008.md': 'méthode',
    'methode/etats/NUIT_3B_controles_1_2_20261008.md': 'méthode',
    'methode/etats/NUIT_3ter_corrections_20261008.md': 'méthode',
    'methode/etats/NUIT_4_rattachement_contestabilite_20261008.md': 'méthode',
    'methode/etats/NUIT_5_6_liasse_20261008.md': 'méthode',
    'methode/etats/NUIT_7_exposes_appliques_20261008.md': 'méthode',
    'methode/etats/NUIT_8_impression_20261008.md': 'méthode',
    'methode/etats/NUIT_9_tri_trois_liasses_20261008.md': 'méthode',
    'methode/etats/PLAFOND_30_20261008.md': 'méthode',
    'methode/etats/RECONCILIATION_impositions_maintenues.md': 'méthode',
    'methode/etats/REPRISE_bilan_20261008.md': 'méthode',
    'methode/etats/REPRISE_depenses_20261007.md': 'méthode',
    'methode/etats/RETABLISSEMENT_taxes_affectees_20261007.md': 'méthode',
    'methode/etats/S1.md': 'méthode',
    'methode/etats/S2.md': 'méthode',
    'methode/etats/S3.md': 'méthode',
    'methode/etats/T1.md': 'méthode',
    'methode/etats/T2.md': 'méthode',
    'methode/etats/T3.md': 'méthode',
    'methode/etats/U1.md': 'méthode',
    'methode/etats/U3.md': 'méthode',
    'methode/etats/U4.md': 'méthode',
    'methode/etats/U5.md': 'méthode',
    'methode/etats/U6.md': 'méthode',
    'methode/etats/U7.md': 'méthode',
    'methode/etats/V1.md': 'méthode',
    'methode/etats/V2.md': 'méthode',
    'methode/etats/application_corrections_20261007.md': 'méthode',
    'methode/etats/controle_extraction_p1_fiscale_20261007.md': 'méthode',
    'methode/etats/cr_relecture_p1_fiscale_20261007.md': 'méthode',
    'methode/etats/file_attente.md': 'méthode',
    'methode/etats/mesure_paquet_20261007.md': 'méthode',
    'methode/fragments/arbitrages/20261005-reponses-audit-declinaison.md': 'méthode',
    'methode/fragments/arbitrages/20261005-revue-lot1-clause.md': 'méthode',
    'methode/fragments/arbitrages/20261006-digestion-regles-credits.md': 'méthode',
    'methode/fragments/journal/20261007-integration-reprise.md': 'méthode',
    'methode/gestion_depot_projet.md': 'méthode',
    'methode/mode_de_production.md': 'méthode',
    'methode/objectifs_depot_2027.md': 'méthode',
    'methode/ordre_des_fils.md': 'méthode',
    'methode/passation_20261005.md': 'méthode',
    'methode/passation_20261007.md': 'méthode',
    'methode/passation_20261008.md': 'méthode',
    'methode/passation_relecture_export_20261008.md': 'méthode',
    'methode/pingpong_depot_2027_20261005.md': 'méthode',
    'methode/plan_liasse_2027_20261005.md': 'méthode',
    'methode/premier_versement_propose.tsv': 'méthode',
    'methode/procedure_nuit_20261008.md': 'méthode',
    'methode/registre_exposes_depot_2027.md': 'méthode',
    'methode/reprise_20261007.md': 'méthode',
    'methode/revue_dispositifs_20261005.md': 'méthode',
    'methode/suivi_depenses_20261007.md': 'méthode',
    'paquet/machine_v1_2_a3/LISEZ-MOI.md': 'outillage',
    'paquet/machine_v1_2_a3/appareil/controle_sortie.py': 'outillage',
    'paquet/machine_v1_2_a3/appareil/installer_droit.py': 'outillage',
    'paquet/machine_v1_2_a3/appareil/portes_ouvertes.py': 'outillage',
    'paquet/machine_v1_2_a3/procedures/contrat_chaine_amendement.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/domaine_lfss_LO111-3.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/gabarit_expose_sommaire.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/gabarit_liste_articles.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/passation_droit_renvois.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/procedure_vecteurs.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/structure_ppl.md': 'outillage',
    'paquet/machine_v1_2_a3/procedures/test_rattachement.md': 'outillage',
    'machine/00_COMMENCER_ICI.md': 'outillage',
    'machine/01_DEMARRER.md': 'outillage',
    'machine/02_PROCEDURE_conduite.md': 'outillage',
    'machine/03_PROCEDURE_rattachement.md': 'outillage',
    'machine/04_PROCEDURE_vecteurs.md': 'outillage',
    'machine/05_PROCEDURE_gage.md': 'outillage',
    'machine/06_PROCEDURE_contrat_chaine.md': 'outillage',
    'machine/07_PROCEDURE_gabarit_liste_articles.md': 'outillage',
    'machine/10_OUTIL_vecteur_mesure.md': 'outillage',
    'machine/11_OUTIL_disposition_cible.md': 'outillage',
    'machine/12_OUTIL_expose_sommaire.md': 'outillage',
    'machine/13_OUTIL_expose_sommaire_releves.md': 'outillage',
    'machine/14_OUTIL_redaction_legistique.md': 'outillage',
    'machine/15_OUTIL_redaction_formules.md': 'outillage',
    'machine/16_OUTIL_redaction_legifrance.md': 'outillage',
    'machine/17_OUTIL_redaction_structure_ppl.md': 'outillage',
    'machine/18_OUTIL_regles_redactionnelles.md': 'outillage',
    'machine/19_OUTIL_impression_docx.md': 'outillage',
    'machine/20_OUTIL_confrontation.md': 'outillage',
    'machine/30_REFERENCE_domaine_lfss.md': 'outillage',
    'machine/31_REFERENCE_socles_2027.sha256': 'outillage',
    'machine/40_SCRIPT_imprimer_liasse.py': 'outillage',
    'machine/41_SCRIPT_controles_expose.py': 'outillage',
    'machine/42_SCRIPT_controle_sortie.py': 'outillage',
    'machine/43_SCRIPT_diff_cible.py': 'outillage',
    'machine/44_SCRIPT_article_ouvert.py': 'outillage',
    'machine/50_RECETTE_enonce.md': 'outillage',
    'machine/51_RECETTE_sortie_attendue.md': 'outillage',
    'machine/52_RECETTE_mode_emploi.md': 'outillage',
    'machine/53_RECETTE_lot2_enonces.md': 'outillage',
    'machine/54_RECETTE_lot2_sorties_attendues.md': 'outillage',
    'machine/60_CONTROLE_socle.py': 'outillage',
    'machine/61_CONTROLE_jouer.py': 'outillage',
    'machine/62_CONTROLE_integrite.py': 'outillage',
    'machine/63_CONTROLE_docx.py': 'outillage',
    'machine/64_CONTROLE_droit.py': 'outillage',
    'machine/65_CONTROLE_socles.py': 'outillage',
    'machine/66_CONTROLE_recette.py': 'outillage',
    'machine/67_CONTROLE_fuite.py': 'outillage',
    'machine/68_CONTROLE_atelier.py': 'outillage',
    'machine/69_CONTROLE_doctrine.py': 'outillage',
    'machine/90_SCRIPT_relever_manifeste.py': 'outillage',
    'machine/99_MANIFESTE.md': 'outillage',
    # --- 20261011, arbitrage de l'auteure : les fichiers de `livrables/`
    # relevés du dossier, que la règle de majorité rangeait en bac à sable,
    # sont juridiques. Les classements écrits plus haut ne bougent pas.
    'livrables/L1_solde_2027.md': 'juridique',
    'livrables/L3_L4_ecart_2027.md': 'juridique',
    'livrables/PLF2027_liste.md': 'juridique',
    'livrables/PLFSS2027_liste.md': 'juridique',
    'livrables/attendus_scelles_P1_PLF_20261002.md': 'juridique',
    'livrables/attendus_scelles_phase1_20261002.md': 'juridique',
    'livrables/croisement_tva_20261002.md': 'juridique',
    'livrables/fiche_reservoir_arguments_livre_20261003.md': 'juridique',
    'livrables/fiches_mesures_plf2027.md': 'juridique',
    'livrables/fiches_mesures_plfss_2027.md': 'juridique',
    'livrables/index_mesures_plf2027.md': 'juridique',
    'livrables/index_mesures_plfss_2027.md': 'juridique',
    'livrables/lecture_plf2027_lisible.md': 'juridique',
    'livrables/lecture_plfss2027_lisible.md': 'juridique',
    'livrables/niches_creees_ou_prorogees_plf2027.md': 'juridique',
    'livrables/portes_ouvertes_plf2027.md': 'juridique',
    'livrables/registre_calcul_etatB.md': 'juridique',
    'livrables/releve_siege_prelevements_20261001.md': 'juridique',
    'livrables/reservoir_arguments_livre.md': 'juridique',
    'livrables/valise_phase1_20261002.md': 'juridique',
}

# La carte se lit en haut du projet, hors famille : elle est la vue, non une
# pièce de ce qu'elle range.
# Deux artefacts sont **délibérément** hors famille : la carte, qui est la vue
# et non une pièce de ce qu'elle range, et la feuille de route, qui dit ce qu'on
# produit et ne se range pas dans ce qu'on produit. `controle_index.py` les lit
# ici, faute de quoi il les sortirait en anomalie à chaque exécution.
HORS_FAMILLE = {'livrables/carte_du_projet.html',
                'methode/feuille_de_route.md'}

# Tout artefact de ce rang qui n'est ni une grille rédigée ni hors famille
# relève de l'outillage. Écrit en règle plutôt qu'en liste : une pièce
# d'appareil nouvelle se classe alors sans qu'on y pense.
FAMILLE_PAR_RANG = {'appareil': 'outillage'}

# ------------------------------------------------------------ reste à produire
# (produit, spécification, genre de spécification, état)
RESTE = [
    ('Fiches mesures', 'fiche-mesure', 'spec',
     '54 annoncées, aucune régénérée depuis les contrôles.'),
    ('Q&A', 'qa-riposte', 'spec',
     '152 questions antérieures aux contrôles, redescendues en matière.'),
    ('Propositions organique et ordinaire', 'redaction-legistique', 'spec',
     'aucun véhicule au-delà de la révision constitutionnelle.'),
    ('Site, vitrine du manuscrit', 'à spécifier', 'au',
     'sur le modèle de la page de garde. L’extrait en deviendrait une page.'),
    ('Infographies de diffusion', 'à spécifier', 'au',
     'aucune n’existe dans le projet.'),
    ('Charte graphique', 'à spécifier', 'au',
     'appelle la couverture du livre.'),
    ('Analyse du projet de loi de finances', 'à spécifier', 'au',
     'les trois classeurs d’entrée sont au projet.'),
]

CSS = """
:root{--enc:#1a1a1a;--pap:#fdfcfa;--fil:#ddd7cd;--vert:#1f5c3a;--rouge:#8a2f22;
--ocre:#6b5b3e;--gris:#6d6a64}
*{box-sizing:border-box}
body{margin:0;padding:2.4rem 1.4rem 5rem;background:var(--pap);color:var(--enc);
font:16px/1.6 Georgia,"Iowan Old Style",serif;max-width:58rem;margin-inline:auto}
h1{font-size:1.9rem;line-height:1.2;margin:0 0 .4rem;font-weight:600}
.chapeau{color:var(--gris);font-size:.95rem;margin:0 0 2rem}
h2{font-size:1.45rem;margin:3rem 0 .3rem;padding-bottom:.35rem;
border-bottom:3px solid var(--enc);font-weight:600;letter-spacing:.02em}
h3{font-size:1.02rem;margin:1.8rem 0 .2rem;font-weight:600;color:var(--ocre);
text-transform:uppercase;letter-spacing:.07em;font-family:system-ui,sans-serif}
h3 .n{float:right;font-family:"JetBrains Mono",Consolas,monospace;
font-size:.72rem;color:var(--gris);font-weight:400;text-transform:none;
letter-spacing:0}
.intro{font-size:.92rem;color:var(--gris);margin:.4rem 0 .8rem}
table{width:100%;border-collapse:collapse;font-size:.89rem;margin:.5rem 0 1.2rem}
th{text-align:left;font-family:system-ui,sans-serif;font-size:.7rem;
text-transform:uppercase;letter-spacing:.06em;color:var(--ocre);
border-bottom:1.5px solid var(--enc);padding:.3rem .5rem .25rem}
td{border-bottom:1px solid var(--fil);padding:.42rem .5rem;vertical-align:top}
td.t{font-weight:600;width:17rem}
td.m{font-family:"JetBrains Mono",Consolas,monospace;font-size:.74rem;
color:var(--gris);width:15rem;word-break:break-all}
.b{display:inline-block;font-family:system-ui,sans-serif;font-size:.66rem;
padding:.06rem .38rem;border:1px solid;border-radius:2px;white-space:nowrap}
.b-pj{border-color:var(--ocre);background:#f7f3e8;color:#5a4c30}
.b-ge{border-color:var(--gris);background:#f2f2f0;color:#55534e}
.b-au{border-color:var(--rouge);background:#fbeae7;color:#7a2519;font-weight:600}
.manque{background:#fbeae7;border-left:3px solid var(--rouge);
padding:.6rem 1rem;margin:.8rem 0}
.manque p{margin:.25rem 0;font-size:.9rem}
.manque .q{font-weight:600}
.regime{background:#f6f2ea;border-left:3px solid var(--enc);
padding:.8rem 1.1rem;margin:1.2rem 0;font-size:.92rem}
.regime p{margin:.35rem 0}
.avert{background:#f6f2ea;border:1px solid var(--fil);padding:.7rem 1rem;
margin:1.4rem 0;font-size:.86rem;color:var(--gris)}
footer{margin-top:3.5rem;padding-top:.9rem;border-top:1px solid var(--fil);
color:var(--gris);font-size:.8rem}
"""


def e(x):
    return html.escape(str(x), quote=False) if x is not None else ''


# ------------------------------------------------------------------ classement
def affectation():
    """chemin de dépôt → famille. Le seul point de vérité du classement."""
    par_chemin = {}
    for bloc in FAMILLES:
        for fam in bloc['familles']:
            for _titre, chemins, _adr, _propos in fam['lignes']:
                for c in chemins:
                    par_chemin[c] = fam['titre'].lower()
    par_chemin.update(IMPLICITES)
    return par_chemin


def familles_par_dossier(table):
    """dossier → famille la plus portée par les artefacts affectés qu'il contient."""
    comptes = {}
    for c, fam in table.items():
        d = comptes.setdefault(posixpath.dirname(c), {})
        d[fam] = d.get(fam, 0) + 1
    return {d: max(n, key=n.get) for d, n in comptes.items()}


def famille_de(artefact, table):
    """La famille d'un artefact : sa ligne de carte, sa règle de rang, ou son
    adresse.

    Depuis que l'index se relève du dossier (20261009), il porte des artefacts
    qu'aucune ligne de carte ne nomme. Ils prennent la famille de l'adresse, au
    sens de l'arbitrage du 20260917 déjà appliqué à `IMPLICITES` : celle que
    portent en majorité les artefacts affectés de leur dossier, ou à défaut du
    plus proche dossier parent qui en porte. Une ligne de carte ou une entrée
    d'`IMPLICITES` l'emporte toujours sur cette règle.
    """
    c = artefact['chemin']
    if c in HORS_FAMILLE:
        return None
    if c in table:
        return table[c]
    if artefact['rang'] in FAMILLE_PAR_RANG:
        return FAMILLE_PAR_RANG[artefact['rang']]
    par_dossier = familles_par_dossier(table)
    d = posixpath.dirname(c)
    while d not in par_dossier and d:
        d = posixpath.dirname(d)
    return par_dossier.get(d)


# --------------------------------------------------------------------- adresse
def adresse(chemins, forcee, index):
    """La colonne « adresse » : où la chose vit réellement, au coffre."""
    if forcee is not None:
        if forcee[0] == 'au':
            return f'<span class="b b-au">{e(forcee[1])}</span>'
        if forcee[0] == 'depot':
            d = index.get('depot', {})
            return (f'<span class="b b-ge">au dépôt</span> '
                    f'{e(d.get("nom", ""))} — {e(d.get("sous_racine", ""))}/')
    par_chemin = {a['chemin']: a for a in index['artefacts']}
    a = par_chemin[chemins[0]]
    if a.get('voie') == 'depot':
        return f'<span class="b b-ge">au dépôt</span> {e(a["chemin_coffre"])}'
    if a['rang'] == 'source' and not a['coffre']:
        return '<span class="b b-pj">pièce jointe</span>'
    return e(a['chemin_coffre'])


def compte(fam, familles_index):
    if fam['compte'] is None:
        return str(len(fam['lignes']))
    if fam['compte'] == 'depot+pieces':
        n = len(familles_index.get(fam['titre'].lower(), []))
        return f'au dépôt, {n} pièces'
    return fam['compte']


# --------------------------------------------------------------- la génération
def generer(src_index, dst):
    index = json.load(open(src_index, encoding='utf-8'))
    table = affectation()
    par_famille = {}
    for a in index['artefacts']:
        f = famille_de(a, table)
        if f:
            par_famille.setdefault(f, []).append(a['chemin'])

    o = ['<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>Carte du projet Résolution</title>',
         '<style>' + CSS + '</style></head><body>',
         '',
         '<h1>Carte du projet</h1>',
         '<p class="chapeau">Tout ce que le chantier porte, rangé par contenu. '
         'Trois surfamilles — ce qui entre, ce avec quoi on travaille, ce qui '
         'sort. Un seul fichier à ouvrir.</p>',
         '',
         '<div class="regime">',
         '<p><b>Ce classement est la vue.</b> Les adresses techniques des '
         'fichiers ne suivent pas : déplacer un document du projet suppose de '
         'le recopier entièrement, et recopier le manuscrit ou un texte '
         'normatif risquerait d’en altérer le verbatim. La colonne '
         '<i>adresse</i> dit où chaque chose vit réellement.</p>',
         '<p><b>Une matière de fond et le document qu’on en tire sont deux '
         'artefacts.</b> Ils ne se rangent jamais ensemble. Le texte à trois '
         'colonnes est de l’input, les propositions de loi qui en sortent sont '
         'de l’output.</p>',
         '<p><b>Un output gelé et validé monte en input.</b> C’est la '
         'promotion : il devient la strate sur laquelle s’appuient les '
         'suivantes.</p>',
         '</div>']

    for bloc in FAMILLES:
        o.append('')
        o.append(f'<h2>{e(bloc["surfamille"])}</h2>')
        o.append(f'<p class="intro">{bloc["intro"]}</p>')
        for fam in bloc['familles']:
            o.append('')
            o.append(f'<h3>{e(fam["titre"])}'
                     f'<span class="n">{compte(fam, par_famille)}</span></h3>')
            o.append(f'<p class="intro">{fam["intro"]}</p>')
            entetes = ''.join(f'<th>{e(c)}</th>' for c in fam['colonnes'])
            o.append(f'<table><tr>{entetes}</tr>')
            for titre, chemins, forcee, propos in fam['lignes']:
                cellules = [f'<td class="t">{e(titre)}</td>',
                            f'<td class="m">{adresse(chemins, forcee, index)}</td>']
                if len(fam['colonnes']) > 2:
                    cellules.append(f'<td>{e(propos)}</td>')
                o.append('<tr>' + ''.join(cellules) + '</tr>')
            o.append('</table>')
            if fam['apres']:
                o.append(f'<p class="intro">{fam["apres"]}</p>')

    # ------------------------------------------------------------- ce qui manque
    manq = index.get('manquants', [])
    o.append('')
    o.append('<h2>Ce qui manque</h2>')
    for m in manq:
        o.append('')
        o.append(f'<div class="manque"><p class="q">{e(m["intitule"])}</p>'
                 f'<p>{e(m["motif"])}</p></div>')

    # -------------------------------------------------------- reste à produire
    o.append('')
    o.append('<h2>Ce qui reste à produire</h2>')
    o.append('<table><tr><th>produit</th><th>spécifié par</th><th>état</th></tr>')
    for produit, spec, genre, etat in RESTE:
        cellule = (e(spec) if genre == 'spec'
                   else f'<span class="b b-au">{e(spec)}</span>')
        o.append(f'<tr><td class="t">{e(produit)}</td>'
                 f'<td class="m">{cellule}</td><td>{e(etat)}</td></tr>')
    o.append('</table>')

    o.append('')
    o.append('<footer>Classement par contenu validé bloc à bloc le 20260821. '
             'Voir <code>methode/classement_corpus.md</code> pour les règles, '
             '<code>methode/arbitrages.md</code> pour les décisions.</footer>')
    o.append('</body></html>')

    open(dst, 'w', encoding='utf-8').write('\n'.join(o) + '\n')

    total = sum(len(v) for v in par_famille.values())
    sans = [a['chemin'] for a in index['artefacts']
            if not famille_de(a, table) and a['chemin'] not in HORS_FAMILLE]
    print(f'{dst} écrit — {len(par_famille)} familles, {total} artefacts '
          f'classés, {len(manq)} renvoi(s) mort(s)')
    if sans:
        print(f'    {len(sans)} artefact(s) sans famille :')
        for c in sans:
            print(f'        {c}')
    return 0


if __name__ == '__main__':
    sys.exit(generer(sys.argv[1], sys.argv[2]))
