import hashlib

# Function to hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Simulated database (username: hashed_password)
user_db = {}

# Register user
def register():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    hashed = hash_password(password)
    user_db[username] = hashed
    print("User registered successfully!\n")

# Login user
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    hashed = hash_password(password)
    
    if username in user_db and user_db[username] == hashed:
        print("Login successful ✅\n")
    else:
        print("Invalid username or password ❌\n")

# Main program
while True:
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    
    choice = input("Choose option: ")
    
    if choice == '1':
        register()
    elif choice == '2':
        login()
    elif choice == '3':
        break
    else:
        print("Invalid choice\n")