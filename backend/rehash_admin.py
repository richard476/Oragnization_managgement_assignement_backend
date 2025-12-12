# rehash_admin.py

import argparse
from pymongo import MongoClient
from app.utils.hashing import Hash
import sys

DEFAULT_MONGO_URI = "mongodb://localhost:27017"
DEFAULT_DB_NAME = "main_database"


def rehash_doc(coll, query):
    doc = coll.find_one(query)
    if not doc:
        print("❌ No document found for query:", query)
        return False

    pw = doc.get("password", "")
    print("➡️ Found document with _id:", doc.get("_id"))

    if not pw:
        print("❌ Document has no password field.")
        return False

    if pw.startswith("$"):
        print("✔️ Password already hashed. No action needed.")
        return False

    print("⚠️ Plain text password detected:", pw)
    confirm = input("Re-hash this password? (y/N): ").lower()
    if confirm != "y":
        print("Cancelled.")
        return False

    new_hash = Hash.hash_password(pw)
    result = coll.update_one({"_id": doc["_id"]}, {"$set": {"password": new_hash}})

    if result.modified_count == 1:
        print("✅ Password successfully re-hashed!")
        return True
    else:
        print("❌ Failed to update document.")
        return False


def find_and_rehash_by_org(client, db_name, org_name):
    db = client[db_name]
    coll_name = f"org_{org_name.lower()}"

    if coll_name in db.list_collection_names():
        print("➡️ Using collection:", coll_name)
        return rehash_doc(db[coll_name], {"organization_name": org_name})

    # Search inside any org_* collection
    for name in db.list_collection_names():
        if name.startswith("org_"):
            doc = db[name].find_one({"organization_name": {"$regex": f"^{org_name}$", "$options": "i"}})
            if doc:
                print("➡️ Found matching org in:", name)
                return rehash_doc(db[name], {"_id": doc["_id"]})

    print("❌ Organization not found:", org_name)
    return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--org", help="Organization name (e.g. AcmeCorp)")
    parser.add_argument("--email", help="Admin email (e.g. admin@acme.com)")
    parser.add_argument("--uri", default=DEFAULT_MONGO_URI)
    parser.add_argument("--db", default=DEFAULT_DB_NAME)

    args = parser.parse_args()

    mongo_client = MongoClient(args.uri)

    try:
        if args.org:
            ok = find_and_rehash_by_org(mongo_client, args.db, args.org)
        else:
            print("❌ Please specify at least one argument: --org OR --email")
            return

        if ok:
            print("🎉 Done.")
        else:
            print("⚠️ No changes made.")
    finally:
        mongo_client.close()


if __name__ == "__main__":
    main()
