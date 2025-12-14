import re

decision_ref_re = re.compile(r'<a\s+href="/decision/(?P<id>[^\?]+)')

#
# Regexps pour le bloc titre
#
# header 1 ressemble à  <h1>11 décembre 2024<br>
#                      Cour de cassation<br>
#                                Pourvoi n°
#                    23-15.672
#        </h1>

title_re = re.compile(
    r"<h1>(?P<jour>\d{1,2})\s"
    r"(?P<mois_litteral>[a-zé]*)\s"
    r"(?P<annee>\d{4})"
    r"(?P<dump>.*?)"  # tout ce qui est pas Pourvoi
    r"Pourvoi\s+n°\s*"
    r"(?P<nombre>\d{2}-\d{2}\.\d{3})"
    r"\s*</h1>",
    re.DOTALL,
)


#
# Regexps pour le "header"
#
# Le bloc "header" est de la forme:
#
# <div class="decision-header">
# <p class="h4-like">Troisième chambre civile
#                          -
#              Formation restreinte RNSM/NA
#                      </p>
#                              <p class="h4-like h4-like--emphase">
#                      </p>
#          <p>ECLI:FR:CCASS:2024:C310675</p>
#        </div>
#
header_re = re.compile(
    r'<div\s+class="decision-header">(?P<header>.*?)</div>', re.DOTALL
)
chambre_re = re.compile(
    r"(?P<chambre>"
    r"Chambre\scommerciale\sfinancière\set\séconomique"
    r"|Chambre\scriminelle"
    r"|Chambre\ssociale"
    r"|Deuxième\schambre\scivile"
    r"|Première\schambre\scivile"
    r"|Première\sprésidence\s\(Ordonnance\)"
    r"|Troisième\schambre\scivile"
    r")",
    re.UNICODE,
)
formation_re = re.compile(
    r"(?P<formation>Formation [^\r\n]*)",
)
publication_re = re.compile(
    r"(?P<publication>Publié au Bulletin)",
)

ecli_re = re.compile(
    r"<p>(?P<ecli>ECLI:.*?)</p>"
)  # syntax ?P<ECLI> defines the name of the group
# ? : used to be non greedy
# also works r'<p>(?P<ECLI>ECLI:[A-Z:0-9]+)</p>'
#
#
