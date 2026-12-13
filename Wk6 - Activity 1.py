import re

def is_strong_password(password):
    # Criteria for a strong password:
    # At least 8 characters, contains uppercase, lowercase, digit, and special character
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True

def give_feedback(password):
    feedback = []
    if len(password) < 8:
        feedback.append("Your password should be at least 8 characters long.")
    if not re.search(r'[A-Z]', password):
        feedback.append("Include at least one uppercase letter.")
    if not re.search(r'[a-z]', password):
        feedback.append("Include at least one lowercase letter.")
    if not re.search(r'\d', password):
        feedback.append("Include at least one digit.")
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        feedback.append("Include at least one special character (e.g., !, @, #, $).")
    return feedback

def main():
    max_attempts = 5
    attempts = 0

    print("Hello! Let's create a strong password together.")
    while attempts < max_attempts:
        password = input("Please enter your password: ")
        if is_strong_password(password):
            print("\nFantastic! Your password is strong and secure. Great job!")
            break
        else:
            attempts += 1
            print("\nHmm, your password could be stronger. Here's some advice:")
            for tip in give_feedback(password):
                print("- " + tip)
            if attempts < max_attempts:
                print(f"Let's try again! Attempts left: {max_attempts - attempts}\n")
            else:
                print("\nYou've reached the maximum number of attempts. Please try again later.")
                
if __name__ == "__main__":
    main()