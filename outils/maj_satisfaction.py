"""Met à jour les résultats du questionnaire de satisfaction (Jotform 263323027454048) dans satisfaction/index.html.

Usage : python3 outils/maj_satisfaction.py reponses.json satisfaction/index.html [index.html page.html ...]
(la page publique et l'onglet « Satisfaction » de la page d'orga)

reponses.json : [{"vendredi", "dab", "pred_sam", "pred_dim", "louange", "cuisine", "intensite",
  "atelier", "avis_atelier" ("Très bien" | "Bien" | "À améliorer"),
  "remarques": {"<clé de la question>": "texte laissé avec « À améliorer »"}, "general": "texte"}]
Questionnaire anonyme : ne jamais y mettre de nom.
"""
import json, re, sys, datetime
rep, pages = sys.argv[1], sys.argv[2:]
data = json.load(open(rep, encoding="utf-8"))
mois = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
d = datetime.date.today()
for page in pages:
    html = open(page, encoding="utf-8").read()
    new = re.sub(r"^const REPONSES = .*;$", lambda m: "const REPONSES = " + json.dumps(data, ensure_ascii=False) + ";", html, count=1, flags=re.M)
    changed = new != html
    if changed:
        new = re.sub(r'^const MAJ = ".*";$', f'const MAJ = "{d.day} {mois[d.month-1]} {d.year}";', new, count=1, flags=re.M)
        open(page, "w", encoding="utf-8").write(new)
    print(json.dumps({"page": page, "changed": changed, "reponses": len(data)}))
