import json
FICHIER = "countries.json"
def charger_pays():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
def sauvegarder_pays(pays):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(pays, f, ensure_ascii=False, indent=2)