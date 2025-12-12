# fix_admin_pw.py
from pymongo import MongoClient
from passlib.context import CryptContext
import argparse
import pprint

MONGO_URI = "mongodb://localhost:27017"

pwd_ctx = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

parser = argparse.ArgumentParser()
parser.add_argument("--org", required=True, help="Organization name (e.g. AcmeCorp)")
parser.add_argument("--password", required=True, help="New admin password to set")
args = parser.parse_args()

org = args.org
new_pw = args.password

c = MongoClient(MONGO_URI)

master = c["master_database"]["organizations"]
main_db = c["main_database"]

# Update master doc(s)
res = master.find({"organization_name": org})
found = list(res)
if not found:
    print(f"❌ No docs found in master_database.organizations for org={org}")
else:
    print(f"Found {len(found)} doc(s) in master_database.organizations")
    hashs = []
    for d in found:
        doc_id = d["_id"]
        hashed = pwd_ctx.hash(new_pw)
        update = {"$set": {"password": hashed}}
        master.update_one({"_id": doc_id}, update)
        print(f"Updated master_database.organizations _id={doc_id} with new hash")
        hashs.append(hashed)

# Update documents in main_database org collection (if exists)
coll_name = f"org_{org.lower()}"
if coll_name in main_db.list_collection_names():
    coll = main_db[coll_name]
    docs = list(coll.find({"organization_name": org}))
    if not docs:
        print(f"No documents in {coll_name} matching organization_name={org}")
    else:
        for d in docs:
            doc_id = d["_id"]
            hashed = pwd_ctx.hash(new_pw)
            coll.update_one({"_id": doc_id}, {"$set": {"password": hashed}})
            print(f"Updated {coll_name} _id={doc_id} with new hash")
else:
    print(f"Collection {coll_name} not present in main_database (skipping)")

c.close()
print("Done.")
