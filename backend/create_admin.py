# create_admin.py
from pymongo import MongoClient
from app.utils.hashing import Hash
import sys

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "master_database"
COLL_NAME = "organizations"

ORG_NAME = "AcmeCorp"
ADMIN_EMAIL = "admin@acme.com"
PLAIN_PASSWORD = "pass1234"   # change here if you want a different password

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
coll = db[COLL_NAME]

# Find an existing org doc for AcmeCorp (case-insensitive)
doc = coll.find_one({"organization_name": {"$regex": f"^{ORG_NAME}$", "$options": "i"}})

if not doc:
    print(f"No document for organization '{ORG_NAME}' found in {DB_NAME}.{COLL_NAME}.")
    print("Inserting new organization document with admin email + hashed password...")
    new_doc = {
        "organization_name": ORG_NAME,
        "email": ADMIN_EMAIL,
        "password": Hash.hash_password(PLAIN_PASSWORD)
    }
    res = coll.insert_one(new_doc)
    print("Inserted new document _id:", res.inserted_id)
    client.close()
    sys.exit(0)

# If doc exists, check if it already has email or password
print("Found existing org doc _id:", doc.get("_id"))
if doc.get("email"):
    print("Existing email:", doc.get("email"))
if doc.get("password"):
    print("Existing password field detected. (No changes made)")
    client.close()
    sys.exit(0)

# Update existing doc: set email and hashed password
hashed = Hash.hash_password(PLAIN_PASSWORD)
res = coll.update_one({"_id": doc["_id"]}, {"$set": {"email": ADMIN_EMAIL, "password": hashed}})
if res.modified_count:
    print("Updated existing doc with email and hashed password.")
else:
    print("No changes made (maybe values already match).")

client.close()
