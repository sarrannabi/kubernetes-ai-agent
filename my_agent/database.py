import chromadb
from chromadb.utils import embedding_functions

# Initialise ChromaDB en local
client = chromadb.PersistentClient(path="./bank_db")

# Fonction d'embedding
ef = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

# Crée la collection "comptes"
collection = client.get_or_create_collection(
    name="accounts",
    embedding_function=ef
)

# Données initiales
accounts = [
    {"id": "ACC001", "owner": "Alice Martin", "balance": "15000", "pin": "1234"},
    {"id": "ACC002", "owner": "Bob Dupont",   "balance": "8500",  "pin": "0000"},
    {"id": "ACC003", "owner": "Carol Smith",  "balance": "32000", "pin": "9999"},
]

# Insère les comptes si la collection est vide
if collection.count() == 0:
    collection.add(
        documents=[f"Account {a['id']} owned by {a['owner']}" for a in accounts],
        metadatas=[{"owner": a["owner"], "balance": a["balance"], "pin": a["pin"]} for a in accounts],
        ids=[a["id"] for a in accounts]
    )

def search_account(query: str) -> dict:
    """Recherche un compte par texte (nom, ID...)"""
    results = collection.query(query_texts=[query], n_results=1)
    if results["ids"][0]:
        return {
            "id": results["ids"][0][0],
            **results["metadatas"][0][0]
        }
    return {"error": "No account found"}

def get_account_by_id(account_id: str) -> dict:
    """Récupère un compte par son ID exact"""
    result = collection.get(ids=[account_id])
    if result["ids"]:
        return {"id": account_id, **result["metadatas"][0]}
    return {"error": "Account not found"}

def update_balance(account_id: str, new_balance: float) -> dict:
    """Met à jour le solde d'un compte"""
    account = get_account_by_id(account_id)
    if "error" in account:
        return account
    collection.update(
        ids=[account_id],
        metadatas=[{**account, "balance": str(new_balance)}]
    )
    return {"success": True, "account": account_id, "new_balance": new_balance}