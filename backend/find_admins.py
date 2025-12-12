# find_admins.py
from pymongo import MongoClient
from pprint import pprint

MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)

needle_email = "admin@acme.com"

print("Scanning databases for email or password fields...\n")
for dbname in client.list_database_names():
    db = client[dbname]
    for collname in db.list_collection_names():
        # narrow to likely places to avoid huge scans; include org_* and likely user collections
        if collname.startswith("org_") or collname in ("organizations", "users", "admins"):
            coll = db[collname]
            # check for documents with that email
            ecount = coll.count_documents({"email": {"$regex": needle_email, "$options": "i"}})
            if ecount:
                print(f"[FOUND EMAIL] {dbname}.{collname} -> {ecount} doc(s)")
                for d in coll.find({"email": {"$regex": needle_email, "$options": "i"}}):
                    pprint(dict(d))
                    print("----")
            # also check for any doc that has a 'password' field
            pcount = coll.count_documents({"password": {"$exists": True}})
            if pcount:
                print(f"[HAS PASSWORD FIELD] {dbname}.{collname} -> {pcount} doc(s). Sample:")
                for d in coll.find({"password": {"$exists": True}}).limit(5):
                    pprint(dict(d))
                    print("----")

client.close()
