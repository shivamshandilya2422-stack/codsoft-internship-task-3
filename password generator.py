import random
import string

# Function to generate a password
def generate_password(length, use_uppercase, use_digits, use_special_chars):
    # Define the character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase if use_uppercase else ""
    digits = string.digits if use_digits else ""
    special_chars = string.punctuation if use_special_chars else ""
    
    # Combine all the character sets
    all_characters = lowercase + uppercase + digits + special_chars
    
    if not all_characters:
        raise ValueError("At least one character set (uppercase, digits, or special characters) must be included.")
    
    # Generate a random password
    password = ''.join(random.choice(all_characters) for _ in range(length))
    
    return password

# Function to get user input and generate the password
def main():
    # Get user input
    try:
        length = int(input("Enter the desired length of the password: "))
        if length < 8:
            print("Password length should be at least 8 characters for better security.")
            return
    except ValueError:
        print("Please enter a valid number for password length.")
        return
    
    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include digits? (y/n): ").lower() == 'y'
    use_special_chars = input("Include special characters? (y/n): ").lower() == 'y'
    
    try:
        password = generate_password(length, use_uppercase, use_digits, use_special_chars)
        print("\nGenerated Password: ", password)
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
