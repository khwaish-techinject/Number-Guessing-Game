import random

secret_number = None
attempts = 0
game_over = False
lower_bound=1
upper_bound=100

def start_game():
    global secret_number, attempts, game_over

    secret_number = random.randint(lower_bound, upper_bound)
    attempts = 0
    game_over = False
    return {
        "message": "Game started! Guess a number between 1 and 100"
    }

def make_guess(guess: int):
    global attempts, game_over

    if secret_number is None:
        return {"error": "Game not started. Please start the game first."}
    if game_over:
        return {"message": "Game is already over. Start a new game."}

    attempts += 1

    if guess < secret_number:
        return {
            "result": "Your guess is lower than the actual number. Try again.",
            "attempts": attempts
        }
    elif guess > secret_number:
        return {
            "result": "Your guess is higher than the actual number. Try again.",
            "attempts": attempts
        }
    else:
        game_over = True
        return {
            "result": "Hurrah! Correct Guess",
            "attempts": attempts
        }

def get_status():
    return {
        "attempts": attempts,
        "game_over": game_over
    }

def update_game_range(min_val: int, max_val: int):
    global lower_bound, upper_bound
    lower_bound = min_val
    upper_bound = max_val
    return {"message": f"Range updated to {min_val}-{max_val}"}
