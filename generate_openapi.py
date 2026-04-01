import json
from main import app

# Génère le schéma OpenAPI
openapi_schema = app.openapi()

# Sauvegarde dans un fichier
with open("openapi.json", "w") as f:
    json.dump(openapi_schema, f, indent=2)

print("openapi.json généré")