#!/usr/bin/env python3
"""
Utilitaire CLI d'exploration du jeu de données de veille entrepreneurs & éditeurs web
(veille_entrepreneurs_dataset.json) : recherche par mot-clé et synthèse par thématique.
Bibliothèque standard Python 3 uniquement.
"""
import argparse
import json
import os


def charger_donnees():
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), "veille_entrepreneurs_dataset.json")
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(
        description="Explore les dossiers de veille entrepreneurs et leurs guides PDF associés."
    )
    parser.add_argument("--recherche", "-q", type=str, default="", help="Filtrer par mot-clé (ex: seo, affiliation, ia)")
    parser.add_argument("--stats", action="store_true", help="Afficher la répartition thématique du corpus")
    parser.add_argument("--json", action="store_true", help="Sortie au format JSON")
    args = parser.parse_args()

    data = charger_donnees()
    dossiers = data.get("dossiers", [])

    if args.stats:
        synthese = {
            "total_dossiers": data.get("total_dossiers", 0),
            "total_guides_pdf": data.get("total_guides_pdf", 0),
            "repartition_thematique": data.get("repartition_thematique", {}),
        }
        if args.json:
            print(json.dumps(synthese, indent=2, ensure_ascii=False))
        else:
            print(f"Dossiers indexés : {synthese['total_dossiers']} (dont {synthese['total_guides_pdf']} guides PDF)")
            for theme, nb in sorted(synthese["repartition_thematique"].items(), key=lambda x: -x[1]):
                print(f"  - {theme} : {nb}")
        return

    terme = args.recherche.strip().lower()
    resultats = [
        d for d in dossiers
        if not terme
        or terme in d.get("titre", "").lower()
        or terme in d.get("description", "").lower()
        or terme in d.get("thematique", "").lower()
    ]

    if args.json:
        print(json.dumps(resultats, indent=2, ensure_ascii=False))
    else:
        print(f"{len(resultats)} dossier(s) trouvé(s) :")
        for d in resultats:
            pdf_info = d["url_guide_pdf"] if d.get("url_guide_pdf") else "Aucun PDF"
            print(f"* [{d['date_publication']}] {d['titre']}")
            print(f"  Article : {d['url_dossier']}")
            print(f"  PDF     : {pdf_info}")


if __name__ == "__main__":
    main()
