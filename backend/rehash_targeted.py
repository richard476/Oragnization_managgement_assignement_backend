# rehash_targeted.py
from pymongo import MongoClient
from app.utils.hashing import Hash

MONGO_URI = "mongodb://localhost:27017"

# Targets discovered from your environment
TARGETS = [
    ("main_database", "org_acmecorp"),
    ("master_database", "organizations"),
]

# Match by org name OR admin email
ORG_NAME = "AcmeCorp"
ADMIN_EMAIL = "admin@acme.com"

def maybe_rehash(coll, doc):
    pw = doc.get("password", "")
    if not pw:
        print(f"  - _id={doc.get('_id')} : no password field, skipping")
        return False
    if isinstance(pw, str) and pw.startswith("$"):
        print(f"  - _id={doc.get('_id')} : already hashed, skipping")
        return False
    # plain text (or unknown format) -> re-hash
    new_hash = Hash.hash_password(pw)
    res = coll.update_one({"_id": doc["_id"]}, {"$set": {"password": new_hash}})
    if res.modified_count:
        print(f"  ✅ Re-hashed _id={doc['_id']}")
        return True
    else:
        print(f"  ❌ Failed to update _id={doc['_id']}")
        return False

def main():
    client = MongoClient(MONGO_URI)
    total_scanned = 0
    total_updated = 0

    for db_name, coll_name in TARGETS:
        db = client[db_name]
        if coll_name not in db.list_collection_names():
            print(f"Collection not found: {db_name}.{coll_name} — skipping")
            continue

        coll = db[coll_name]
        print(f"\nScanning {db_name}.{coll_name} ...")

        # Build query: match org name OR email (case-insensitive)
        query = {"$or": [
            {"organization_name": {"$regex": f"^{ORG_NAME}$", "$options": "i"}},
            {"email": {"$regex": f"^{ADMIN_EMAIL}$", "$options": "i"}}
        ]}

        found_any = False
        for doc in coll.find(query):
            found_any = True
            total_scanned += 1
            print(f" - Found doc _id={doc.get('_id')}, org={doc.get('organization_name')}, email={doc.get('email')}")
            if maybe_rehash(coll, doc):
                total_updated += 1

        if not found_any:
            print(" - No matching documents found in this collection.")

    client.close()
    print(f"\nDone. Scanned: {total_scanned}  Updated: {total_updated}")

if __name__ == "__main__":
    main()
