# list_orgs.py
from pymongo import MongoClient

c = MongoClient("mongodb://localhost:27017")
print("Databases:", c.list_database_names())
for dbname in c.list_database_names():
    db = c[dbname]
    cols = [n for n in db.list_collection_names() if n.startswith("org_") or n == "organizations"]
    if cols:
        print(f"\nDatabase: {dbname}\n  org_* collections: {cols}")
c.close()
