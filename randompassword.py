import random
character_library = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
def generate_random_password(length):
    password = ""
    for i in range(length):
        password += random.choice(character_library)
    return password
def main():
    print("Welcome to the random password generator!")
    print("How long would you like your password to be?")
    length = int(input())
    password = generate_random_password(length)
    print("Your random password is: " + password)
if __name__ == "__main__":    main()












