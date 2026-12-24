from pymongo import MongoClient
import psycopg2
import uuid

# MongoDB connection
mongo_client = MongoClient("")
mongo_db = mongo_client[""]
users = mongo_db[""]

# PostgreSQL connection
pg_conn = psycopg2.connect("dbname=mydb user=postgres password=secret")
cursor = pg_conn.cursor()

for user in users.find():
    user_id = str(uuid.uuid4())
    cursor.execute("INSERT INTO users (id, name, email) VALUES (%s, %s, %s)",
    (user_id, user["name"], user["email"]))

for order in user.get("orders", []):
    cursor.execute("INSERT INTO orders (user_id, amount) VALUES (%s, %s)",
    (user_id, order["amount"]))

pg_conn.commit()
cursor.close()
pg_conn.close()