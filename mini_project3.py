import random

easy_pass=["1234", "password", "abcd", "qwerty", "1111"]
medium_pass=[
    "Accurate", "Balance", "Capture", "Demand", "Effort", "Familiar",
    "Gather", "Honest", "Maintain", "Notice", "Ordinary", "Positive",
    "Respect", "Simple", "Value"
]

hard_pass = [
    "Aberration", "Belligerent", "Capricious", "Debacle", "Egregious",
    "Fastidious", "Garrulous", "Harangue", "Ineffable", "Juxtapose",
    "Kaleidoscopic", "Lugubrious", "Munificent", "Nefarious", "Obfuscate",
    "Perfunctory", "Quixotic", "Recalcitrant", "Sagacious", "Tenacious",
    "Ubiquitous", "Vociferous", "Winsome", "Xenophobia", "Yen", "Zealous"
]

print("WELCOME TO THE PASSWORD GUESSING GAME!")
print("Choose a difficulty level:")
print("1. Easy (4-digit numeric passwords)")    
print("2. Medium (Common English words)")
print("3. Hard (Less common English words)")

difficulty = input("Enter 1, 2, or 3: ")

if difficulty == '1':
    password_list = easy_pass
    print("You have chosen Easy difficulty.")
elif difficulty == '2':
    password_list = medium_pass
    print("You have chosen Medium difficulty.")
elif difficulty == '3':
    password_list = hard_pass
    print("You have chosen Hard difficulty.")
else:
    print("Invalid choice. Defaulting to Easy difficulty.")
    password_list = easy_pass

password = random.choice(password_list)
print("Your password has the length:", len(password))

attempts = 5
revealed = 0   # number of letters to reveal

print("A password has been chosen. You have 5 attempts to guess it!")

while attempts > 0:
    guess = input("Enter your password guess: ")
    
    if guess == password:
        print("🎉 Congratulations! You've guessed the password correctly!")
        break
    else:
        attempts -= 1
        revealed = min(revealed + 1, len(password))  # increase revealed letters
        hint = password[:revealed] + "*" * (len(password) - revealed)

        if attempts > 0:
            print(f"❌ Incorrect guess. You have {attempts} attempts remaining.")
            print("🔎 Hint:", hint)
        else:
            print(f"💀 Game Over! The correct password was: {password}")
            print("Better luck next time!")
