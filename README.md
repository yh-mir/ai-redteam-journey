# AI Red Teaming Journey

## Python drills 1-4

### What it does
the bruteforcer checks the guess value against the secret_pin value to determine the secret_pin. It also has lockout after max attempt are reached, in our case max attempts that are allowed are 3. Drill3 is the version without a lockout.

### What I learned
- break: this takes me out of the loop when my condition is satisfied and I do not need to go through the loop unnecessarily
- Where a counter is incremented decides what it counts: So in our case it reached the correct output but it failed to account it as attempt because of the placement of the counter of attempt so the placement of the counter matters.
- Why secret_pin = 3 fails with max_attempts = 3: because after 3 attempts, attempts < max_attempts (3 < 3) is false so it does not enter the loop again, and guess 3 is never tested.

### Security takeaway
So this prevents the attacker from just brute forcing till he guesses the right answer eventually. The lockout prevents the attacker from doing so after a certain number of failed attempts. In our case the max attempts allowed were 3 so if the secret_pin = 3 before reaching the right answer the while loop condition fails as max amount of attempt are reached thus preventing the attacker from reaching his true goal. A 3-attempt lockout only tests guesses 0, 1 and 2, so 7 of the 10 one-digit PINs are never tried.