secret_pin = 4
wrong_guesses = 0
for guess in range(10):
    if guess == secret_pin:
        print("Pin found:", guess)
        break
    else:
        wrong_guesses += 1
print("Wrong guesses:", wrong_guesses)    