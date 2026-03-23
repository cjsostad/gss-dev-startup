import pandas
import dotenv
import os

# new for .env example
from dotenv import load_dotenv
load_dotenv()

print ("Hello Demo")

key =True if os.getenv('API_KEY') else False
print (f"API_KEY exists: {key}")

SECRET = os.getenv('SECRET_FILE')

print (f"SECRET_FILE: {SECRET}")

# If secret file found, load the secret file and display a print message, if not found display an error message
if SECRET:
    load_dotenv(SECRET)
    print(f"Secret file {SECRET} found")

else:
    print("Secret file not found")


# Assign secret file data to variables    
DB_USER = os.getenv('BCGW_USER')
DB_PASS = os.getenv('BCGW_PASS')


# If DB_USER and DB_PASS found display a print message, if not found display an error message
if DB_USER and DB_PASS:
    print(f"Database user {DB_USER} and password found")

else:
    print("Database user and password not found")
