from fastapi import FastAPI
from pydantic import BaseModel
import gspread
from google.oauth2.service_account import Credentials
import datetime

# --- 1. CONFIGURATION GOOGLE SHEETS ---
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]
CREDENTIALS_FILE = "credentials.json"
SHEET_ID = "1jFt1rTaJ58nDafZdGNsj12Onrx26RR-4TdF7V9NS3k0" # <-- N'oublie pas de remettre ton ID !

creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
client = gspread.authorize(creds)
sheet = client.open_by_key(SHEET_ID).worksheet("Suivi Candidatures")

# --- 2. INITIALISATION DE L'API ---
app = FastAPI(title="API Job Automator")

# On définit le format attendu quand on envoie une offre
class JobOffer(BaseModel):
    entreprise: str
    poste: str
    lien: str

# --- 3. L'ACTION D'AJOUT ---
@app.post("/api/add-offer")
async def add_offer(offer: JobOffer):
    try:
        # Date du jour
        date_jour = datetime.datetime.now().strftime("%Y-%m-%d")
        
        # Génération d'un ID basique (nombre de lignes actuelles)
        prochain_id = len(sheet.col_values(1))
        
        # Création de la ligne avec tes 20 colonnes exactes
        nouvelle_ligne = [
            prochain_id,          # 1. ID
            offer.entreprise,     # 2. Entreprise
            offer.poste,          # 3. Poste
            "Alternance",         # 4. Type (Fixé par défaut pour tes recherches)
            "",                   # 5. Secteur
            "À postuler",         # 6. Statut
            4,                    # 7. Priorité
            "",                   # 8. Score (calculé par Sheets)
            date_jour,            # 9. Date Candidature (Date d'ajout ici)
            "",                   # 10. Date Relance
            "",                   # 11. Date Entretien
            "",                   # 12. Date Réponse
            "",                   # 13. Jours écoulés
            "",                   # 14. Contact Recruteur
            "",                   # 15. Email/Tel
            "",                   # 16. Personne Rencontrée
            "",                   # 17. CV Version
            "",                   # 18. Lettre Motivation
            offer.lien,           # 19. Lien Offre
            ""                    # 20. Notes/Impressions
        ]
        
        # Insertion tout en bas du tableau
        sheet.append_row(nouvelle_ligne)
        
        return {"status": "success", "message": f"Offre {offer.entreprise} ajoutée avec succès !"}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}