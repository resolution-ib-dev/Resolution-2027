#!/usr/bin/env python3
"""Extrait de la proposition constitutionnelle complète : les seuls articles
liés à la règle d'or (consigne de l'auteure, 10 décembre 2026).

Lit `livrables/PPLC_consolidee_modificative.md` et en tire, sans ressaisie,
`livrables/PPLC_regle_dor_extrait.md` :

- article 34 : impôt retiré du domaine de la loi ordinaire, sécurité sociale
  retirée des principes fondamentaux, règle d'or, pluriannualité, protection
  sociale et impôt en loi de finances avec les deux boucliers ;
- article 47 ; unité de la loi de finances (47-1, 42, 49, 48, 39) ;
  article 47-2 ; article 40.

La coordination de l'article 48 vient de la version remise aux sénateurs le
10 novembre (`archive/audition_senat_20261110/…`) : dans la complète,
l'article 48 est réécrit en entier par un article hors du périmètre. Celle de
l'article 39 est le 1° de l'article 2 de la complète, replacé dans l'article
d'unité.

L'exposé des motifs est fait de phrases de la complète, chacune vérifiée à
l'octet, et des ajustements déclarés à `AJUSTEMENTS`.

Contrôles (sortie non nulle au premier défaut) :
  E1  chaque phrase de l'exposé est dans la complète, ajustements à part ;
  E2  chaque disposition de l'extrait est dans sa source ;
  E3  chaque rang d'alinéa et chaque mot visé existe, une seule fois, dans
      `reference/Constitution_reference.html` ;
  E4  les modifications réappliquées au texte en vigueur redonnent les
      articles cibles de `livrables/PPLC_consolidee_substitution.md`, hors
      les alinéas que l'extrait ne retient pas ;
  E5  aucune mention des lois de financement ne subsiste au texte réappliqué.

    python3 appareil/extrait_pplc_regle_dor.py [racine]
"""
import html
import os
import re
import sys

COMPLETE = 'livrables/PPLC_consolidee_modificative.md'
CIBLE = 'livrables/PPLC_consolidee_substitution.md'
SENAT = ('archive/audition_senat_20261110/'
         'PPLC_garantie_des_droits_consentement_impot_20261110.md')
REFERENCE = 'reference/Constitution_reference.html'
SORTIE = 'livrables/PPLC_regle_dor_extrait.md'

TITRE = 'relative au retour à l’équilibre des comptes publics'
SIGNATURE = 'État partout'

# Rangs retenus à l'article 1er de la complète (article 34).
ITEMS_34 = [3, 7, 8, 9, 10]

# L'exposé : par paragraphe, les phrases retenues, à l'octet de la complète.
EXPOSE = [
    ['Le citoyen a le droit de consentir la contribution publique par ses '
     'représentants, d’en suivre l’emploi et d’en déterminer la quotité, '
     'l’assiette, le recouvrement et la durée.',
     'Les règles institutionnelles rendent ces droits effectifs : la '
     'contrainte se justifie, la contribution se consent, l’emploi se '
     'contrôle.'],
    ['La loi s’est dispersée et ne répond plus de ses effets.',
     'Elle engage des dépenses hors du vote annuel et confie l’impôt à des '
     'organismes qui n’en répondent devant personne, au détriment de '
     'l’équilibre des comptes publics et du consentement à l’impôt.',
     'Le législateur d’hier a ainsi lié celui d’aujourd’hui ; la présente '
     'révision rend à celui de demain les moyens de décider.'],
    ['La présente révision s’inscrit dans l’esprit de la Constitution de '
     '1958 et des droits et libertés proclamés en 1789.',
     'La loi de finances redevient l’acte annuel du consentement : elle '
     'porte l’impôt, les dépenses de l’État et de protection sociale, les '
     'engagements pluriannuels ainsi que la trajectoire annuelle de retour '
     'régulier à l’équilibre effectif des comptes publics.'],
    ['Ce que la présente proposition laisse intact doit être dit aussi '
     'nettement.',
     'Le régime de la Ve République demeure : l’élection du Président de la '
     'République au suffrage universel direct, sa présidence du conseil des '
     'ministres, le droit de dissolution et la responsabilité du '
     'Gouvernement devant l’Assemblée nationale.',
     'Le droit d’amendement demeure entier dans son principe.',
     'Le contrôle de constitutionnalité subsiste.'],
    ['L’application de la présente proposition appelle des lois organiques, '
     'auxquelles elle renvoie pour les conditions du vote de la loi de '
     'finances',
     'Le consentement reçoit son moment : la loi de finances annuelle.'],
    ['*L’article 1er* révise l’article 34.',
     'Les lois de finances reçoivent le monopole de l’impôt et de la '
     'protection sociale : tout prélèvement passe par le vote annuel.',
     'Elles gagnent une compétence nouvelle sur les exercices ultérieurs : '
     'les orientations pluriannuelles des finances publiques leur '
     'reviennent, et les engagements pluriannuels, jusqu’ici contractés '
     'hors du vote, y sont autorisés à titre accessoire sous ajustement '
     'automatique.',
     'Une règle d’or démocratique astreint chaque législature à ramener les '
     'comptes à l’équilibre avant son terme, de sorte qu’elle acquitte les '
     'charges qu’elle consent.',
     'Un bouclier fiscal constitutionnel plafonne le cumul des impositions '
     'à la moitié des ressources du contribuable et à la moitié de la '
     'richesse nationale.',
     'Au-delà de ce seuil, le citoyen travaillerait davantage pour autrui '
     'que pour lui-même.',
     'Un bouclier social le complète : le contribuable conserve le bénéfice '
     'net d’au moins la moitié de tout accroissement de ses ressources, de '
     'sorte que le travail supplémentaire profite d’abord à celui qui le '
     'fournit.'],
    ['*Les articles 3 à 6* donnent au consentement ses outils.',
     'L’universalité du vote et l’examen des charges avant les ressources '
     'remettent le débat dans son ordre.',
     'L’ensemble des ressources couvre l’ensemble des charges, retracées '
     'pour leur montant brut, et l’affectation d’une ressource à une charge '
     'déterminée devient une exception accessoire, motivée et tenue à son '
     'équilibre propre.',
     'Les services votés se resserrent autour d’avances : à défaut de loi '
     'de finances, le décret n’ouvre plus que les crédits indispensables à '
     'la continuité de l’État, plafonnés à un douzième par mois et '
     'rapportés aux obligations exigibles.',
     'Le retard de promulgation prive les élus et le Gouvernement de leurs '
     'indemnités.',
     'L’unité rend la protection sociale à la loi de finances.',
     'La sincérité éclaire le vote et ouvre au contribuable le contentieux '
     'de la dépense.',
     'Un gage réel et effectif est exigé pour empêcher la dégradation des '
     'comptes.'],
]

# Ajustements de l'exposé, appliqués après le contrôle E1 : (avant, après).
AJUSTEMENTS = [
    ('rendent ces droits effectifs : la contrainte se justifie, la '
     'contribution se consent',
     'rendent ce droit effectif : la contribution se consent'),
    ('pour les conditions du vote de la loi de finances Le consentement',
     'pour les conditions du vote de la loi de finances. Le consentement'),
    ('*Les articles 3 à 6* donnent', '*Les articles 2 à 5* donnent'),
]

ORDINAUX = {'premier': 1, 'deuxième': 2, 'troisième': 3, 'quatrième': 4,
            'cinquième': 5, 'dix-septième': 17, 'dix-neuvième': 19,
            'vingtième': 20, 'vingt-deuxième': 22}


def lire(racine, chemin):
    with open(os.path.join(racine, chemin), encoding='utf-8') as f:
        return f.read()


def norm(s):
    """Comparaison : apostrophes, espaces, tirets de liste, ligatures."""
    s = html.unescape(s).replace('’', "'").replace(' ', ' ')
    s = s.replace(' ', ' ').replace('œ', 'oe')
    s = re.sub(r'^[-—]\s*', '— ', s.strip())
    return re.sub(r'\s+', ' ', s)


def articles_md(texte):
    """{numéro: [lignes non vides]} du dispositif, descripteurs retirés."""
    corps = texte.split('# PROPOSITION DE LOI CONSTITUTIONNELLE', 1)[1]
    arts, courant = {}, None
    for ligne in corps.split('\n'):
        ligne = ligne.strip()
        m = re.match(r'\*\*Article (\d+)(?:er)?\*\*$', ligne)
        if m:
            courant = int(m.group(1))
            arts[courant] = []
        elif ligne.startswith('#') or ligne == '---':
            courant = None
        elif courant and ligne and not re.match(r'\*\[.*\]\*$', ligne):
            arts[courant].append(ligne)
    return arts


def items(lignes):
    """(chapeau, {n: [lignes]}) d'un article à 1°, 2°…"""
    chapeau, its, n = [], {}, None
    for ligne in lignes:
        m = re.match(r'(\d+)° ', ligne)
        if m:
            n = int(m.group(1))
            its[n] = [ligne]
        elif n:
            its[n].append(ligne)
        else:
            chapeau.append(ligne)
    return chapeau, its


def renumeroter(its, retenus):
    """Les items retenus, renumérotés ; le dernier clôt l'article."""
    out = []
    for k, n in enumerate(retenus, 1):
        bloc = list(its[n])
        bloc[0] = re.sub(r'^\d+°', f'{k}°', bloc[0])
        bloc[-1] = re.sub(r' ;$', '', bloc[-1])
        if k < len(retenus):
            bloc[-1] += ' ;'
        out += bloc
    return out


def ligne_48(senat):
    """Le IV de l'article d'unité, tel que remis aux sénateurs."""
    s = senat.replace('\\', '')
    m = re.search(r'^IV\. — (Au troisième alinéa de l’article 48 .*)$', s,
                  re.M)
    return m.group(1).strip()


def composer(racine):
    complete = lire(racine, COMPLETE)
    arts = articles_md(complete)
    defauts = []

    # --- exposé
    paragraphes = []
    for phrases in EXPOSE:
        for p in phrases:
            if complete.count(p) != 1:
                defauts.append(f'E1 phrase absente ou répétée : {p[:60]}…')
        paragraphes.append(' '.join(phrases))
    expose = '\n\n'.join(paragraphes)
    for avant, apres in AJUSTEMENTS:
        if expose.count(avant) != 1:
            defauts.append(f'E1 ajustement sans prise : {avant[:50]}…')
        expose = expose.replace(avant, apres)

    # --- dispositif
    chapeau34, its34 = items(arts[1])
    a1 = chapeau34 + renumeroter(its34, ITEMS_34)
    a2 = arts[3]
    _, its39 = items(arts[2])
    m = re.match(r'1° Au deuxième alinéa, (les mots : .* sont supprimés) ;$',
                 its39[1][0])
    v39 = ('Au deuxième alinéa de l’article 39 de la Constitution, '
           + m.group(1) + '.')
    a3 = arts[4] + ['IV. — ' + ligne_48(lire(racine, SENAT)),
                    'V. — ' + v39]
    a4, a5 = arts[5], arts[6]

    def bloc(n, lignes):
        tete = '**Article 1er**' if n == 1 else f'**Article {n}**'
        return tete + '\n\n' + '\n\n'.join(lignes)

    md = '\n\n'.join([
        '**PROPOSITION DE LOI CONSTITUTIONNELLE**',
        TITRE,
        SIGNATURE,
        '---',
        '# EXPOSÉ DES MOTIFS',
        expose,
        '---',
        '# PROPOSITION DE LOI CONSTITUTIONNELLE',
        '### Chapitre Ier — Domaines de la loi et des lois de finances',
        bloc(1, a1),
        '### Chapitre II — Consentement à l’impôt',
        bloc(2, a2), bloc(3, a3), bloc(4, a4), bloc(5, a5),
    ]) + '\n'
    return md, {1: a1, 2: a2, 3: a3, 4: a4, 5: a5}, defauts


# --------------------------------------------------------------- contrôles

def reference(racine):
    """{article: [alinéas]} du texte en vigueur, lignes recousues."""
    s = lire(racine, REFERENCE)
    arts = {}
    for m in re.finditer(r'id="art-([\d-]+)" data-rang.*?</section>', s,
                         re.S):
        lignes = [html.unescape(x) for x in
                  re.findall(r'<p class="alinea">(.*?)</p>', m.group(0))]
        alineas = []
        for ligne in lignes:
            if (alineas and not ligne.startswith('- ')
                    and not re.search(r'[.;:]$', alineas[-1])):
                alineas[-1] += ' ' + ligne
            else:
                alineas.append(ligne)
        arts.setdefault(m.group(1), [norm(a) for a in alineas])
    return arts


def cites(ligne):
    return [norm(c) for c in re.findall(r'«\s*(.*?)\s*»', ligne)]


def nouveaux(lignes):
    """Les alinéas nouveaux qui suivent une ligne d'opération."""
    out = []
    for ligne in lignes:
        t = re.sub(r'^« ', '', ligne)
        t = re.sub(r'( »)?( ;|\.)?$', '', t) if t.endswith(('» ;', '»', '».'))\
            else t
        out.append(norm(re.sub(r' »$', '', t)))
    return out


def phrases(alinea):
    return re.split(r'(?<=\.) (?=[A-ZÉÀ])', alinea)


def reappliquer(ref, arts, defauts):
    """Applique l'extrait au texte en vigueur ; rend les articles obtenus."""
    t = {k: list(v) for k, v in ref.items()}

    def rang(mot, article):
        if mot == 'dernier':
            return len(ref[article]) - 1
        return ORDINAUX[mot] - 1

    def remplacer_mots(article, i, avant, apres, portee=None):
        cible = t[article][i]
        zone = cible if portee is None else phrases(cible)[portee]
        if zone.count(avant) != 1:
            defauts.append(f'E3 art. {article}, alinéa {i + 1} : « {avant} » '
                           f'trouvé {zone.count(avant)} fois')
            return
        neuf = zone.replace(avant, apres)
        neuf = re.sub(r'\s+', ' ', neuf).replace(' ,', ',').strip()
        t[article][i] = cible.replace(zone, neuf)

    def appliquer(article, bloc):
        """bloc : la ligne d'opération et les alinéas cités qui la suivent."""
        op, suite = bloc[0], nouveaux(bloc[1:])
        op = re.sub(r'^(\d+°|[IVX]+\. —) ', '', op)
        m = re.match(r'(?:Le|Au) (\S+) alinéa(?: de l’article \S+ de la '
                     r'Constitution)?,? ', op)
        if re.match(r'Le \S+ alinéa est ainsi rédigé', op):
            t[article][rang(m.group(1), article)] = suite[0]
        elif re.match(r'Le \S+ alinéa est remplacé par deux alinéas', op):
            i = rang(m.group(1), article)
            t[article][i:i + 1] = suite
        elif re.match(r'Après le (\S+) alinéa, il est inséré', op):
            i = rang(re.match(r'Après le (\S+)', op).group(1), article)
            # rang du texte en vigueur : le premier alinéa n'est pas encore
            # dédoublé quand cette insertion s'applique.
            t[article][i + 1:i + 1] = suite
        elif op.startswith('L’article est complété par'):
            t[article] += suite
        elif 'sont remplacés par les mots' in op and m:
            a, b = cites(op)
            remplacer_mots(article, rang(m.group(1), article), a, b)
        elif op.endswith(('sont supprimés ;', 'sont supprimés.')) and m:
            remplacer_mots(article, rang(m.group(1), article), cites(op)[0],
                           '')
        elif op.startswith('À la seconde phrase du dernier alinéa'):
            a, b = cites(op)
            remplacer_mots(article, len(t[article]) - 1, a, b, portee=1)
        elif op.startswith('À la première phrase du premier alinéa, après'):
            mot, ajout = cites(op)
            remplacer_mots(article, 0, mot, mot + ' ' + ajout, portee=0)
        elif op.startswith('À la deuxième phrase du même alinéa'):
            remplacer_mots(article, 0, cites(op)[0], '', portee=1)
        else:
            defauts.append(f'E3 opération non lue : {op[:70]}')

    def blocs(lignes):
        out = []
        for ligne in lignes:
            if ligne.startswith('«'):
                out[-1].append(ligne)
            else:
                out.append([ligne])
        return out

    # article 1er : article 34
    for b in blocs(arts[1][1:]):
        appliquer('34', b)
    # article 2 : article 47
    for b in blocs(arts[2][1:]):
        appliquer('47', b)
    # article 3 : unité
    for b in blocs(arts[3]):
        tete = b[0]
        if 'L’article 47-1 de la Constitution est abrogé' in tete:
            t.pop('47-1')
        elif 'L’article 42 de la Constitution est ainsi modifié' in tete:
            continue
        elif re.match(r'\d+° ', tete):
            appliquer('42', b)
        else:
            art = re.search(r'de l’article (\S+) de la Constitution',
                            tete).group(1)
            appliquer(art, b)
    # article 4 : article 47-2
    for b in blocs(arts[4][1:]):
        appliquer('47-2', b)
    # article 5 : article 40
    t['40'] = [re.sub(r'^Art\. 40\. — ', '', nouveaux(arts[5][1:])[0])]
    return t


def cibles(racine):
    """{article: [alinéas]} de la version en substitution intégrale."""
    s = lire(racine, CIBLE)
    out = {}
    for m in re.finditer(r'^« Art\. ([\d-]+)\. — (.*?)(?=^\*\*Article|^###|'
                         r'^## |^---)', s, re.M | re.S):
        al = [x.strip() for x in m.group(2).split('\n') if x.strip()]
        al = [a for a in al if not a.startswith(('*[', 'L’article', 'I'))
              or a.startswith('«')]
        al = [norm(re.sub(r' »$', '', re.sub(r'^« ', '', a))) for a in al
              if a.startswith('«') or a is al[0]]
        out[m.group(1)] = al
    return out


def controler(racine, arts, defauts):
    ref = reference(racine)
    obtenu = reappliquer(ref, arts, defauts)
    cible = cibles(racine)
    rapport = []
    for art in ('34', '39', '40', '47', '47-2'):
        a, c = obtenu[art], cible[art]
        hors = [x for x in a if x not in c]
        manque = [x for x in c if x not in a]
        rapport.append((art, len(a), len(c), hors, manque))
        if art in ('40', '47', '47-2') and (hors or manque):
            defauts.append(f'E4 art. {art} : écart avec la cible')
        if art == '39' and (hors or len(manque) != 1):
            defauts.append('E4 art. 39 : écart avec la cible')
        if art == '34' and (len(hors), len(manque)) != (6, 6):
            defauts.append('E4 art. 34 : écart inattendu avec la cible')
    for art, alineas in obtenu.items():
        for a in alineas:
            if 'financement de la sécurité sociale' in a:
                defauts.append(f'E5 art. {art} : mention subsistante')
    return obtenu, rapport


def main(racine='.'):
    md, arts, defauts = composer(racine)
    complete = norm(lire(racine, COMPLETE)) + norm(
        lire(racine, SENAT).replace('\\', ''))
    for n, lignes in arts.items():
        for ligne in lignes:
            if ligne.startswith('«') and norm(
                    re.sub(r'( ;|\.)$', '', ligne)) not in complete:
                defauts.append(f'E2 art. {n} : {ligne[:60]}…')
    obtenu, rapport = controler(racine, arts, defauts)
    with open(os.path.join(racine, SORTIE), 'w', encoding='utf-8') as f:
        f.write(md)
    print(f'{SORTIE} : {len(md.split())} mots, 5 articles')
    for art, na, nc, hors, manque in rapport:
        print(f'E4 art. {art} : {na} alinéas obtenus, {nc} à la cible ; '
              f'{len(hors)} propres à l’extrait, {len(manque)} propres à la '
              f'complète')
        for x in hors:
            print(f'     extrait   : {x[:110]}')
        for x in manque:
            print(f'     complète  : {x[:110]}')
    for d in defauts:
        print(d)
    print(f'{len(defauts)} défaut(s)')
    return 1 if defauts else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
