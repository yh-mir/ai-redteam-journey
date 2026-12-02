secret_pin = 2
guess = 0
attempts = 0
max_attempts = 3
while attempts < max_attempts:
    attempts += 1
    if guess == secret_pin:
        print("PIN found:", guess)
        break
    else:
        guess += 1
print("Attempts used:", attempts)
print("Guess reached:", guess)