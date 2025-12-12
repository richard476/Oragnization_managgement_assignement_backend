# inspect_admin.py
from pymongo import MongoClient
import pprint
import sys

MONGO_URI = "mongodb://localhost:27017"
ORG = "AcmeCorp"  # change if needed

c = MongoClient(MONGO_URI)
print("Databases:", c.list_database_names())

# check master_database.organizations
db = c["master_database"]
coll = db["organizations"]
print("\nmaster_database.organizations  (matching org):")
for doc in coll.find({"organization_name": ORG}):
    pprint.pprint(doc)

# check main_database.<org_collection>
db2 = c["main_database"]
colls = [n for n in db2.list_collection_names() if n.startswith("org_")]
print("\nmain_database collections that start with 'org_':", colls)
for name in colls:
    print(f"\nChecking {name}:")
    for doc in db2[name].find({"organization_name": ORG}):
        pprint.pprint(doc)

c.close()
