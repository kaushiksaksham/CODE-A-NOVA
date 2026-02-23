'''
comment multi-line
'''
import random

def generate_basic_password(length):
    # 1. Manually define our character sets (String Manipulation)
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numbers = "0123456789"
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Combine them into one big pool
    all_characters = lowercase + uppercase + numbers + symbols
    
    password = ""
    
    # 2. Use a loop to build the password (Loops)
    for i in range(length):
        # 3. Pick a random index from the pool (Randomization)
        random_index = random.randrange(len(all_characters))
        
        # Add the character at that index to our string
        password = password + all_characters[random_index]
    
    return password

# Ask the user for input
user_length = int(input("How many characters should the password be? "))
print("Your new password is:", generate_basic_password(user_length))