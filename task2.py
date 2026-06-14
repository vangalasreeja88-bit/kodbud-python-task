import random

print("\n" + "="*55)
print("        🎯 NUMBER GUESSING GAME 🎯")
print("="*55)

secret_number = random.randint(1, 100)
attempts = 0

print("\nI have chosen a number between 1 and 100.")
print("Try to guess the number!")

while True:
    try:
        guess = int(input("\nEnter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("🔻 Too Low! Try a higher number.")

        elif guess > secret_number:
            print("🔺 Too High! Try a lower number.")

        else:
            print("\n🎉 Congratulations! You guessed it correctly.")
            print(f"✅ The number was: {secret_number}")
            print(f"📊 Attempts Taken: {attempts}")

            if attempts <= 3:
                print("🏆 Excellent! You're a Guessing Master!")
            elif attempts <= 7:
                print("⭐ Great Job! Well Played!")
            else:
                print("👍 Good Effort! Keep Practicing!")

            break

    except ValueError:
        print("❌ Please enter a valid number only.")

print("\nThank you for playing the game! 😊")
