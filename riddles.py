from rich.console import Console
import time
import threading
import os

console = Console(force_terminal=True)

print("Rules and Expectations:\n   Only type in lowercase.\n"
      "   Typing numbers or special characters is futile.\n"
      "   If you have to type a number type the letters out.\n"
      "   You have 30 minutes to answer as many riddles as you can.\n"
      "   Press enter without typing anything to skip a question.\n"
      "   Type 'hint' for a hint if you are stuck.\n\n"
      )
begin = input("Press enter to begin.")
print("-"*40 + "BEGIN!!!" + "-"*40)


# Global variables to track state
game_over = False
start_time = 0
TOTAL_TIME_LIMIT = 1800  # Total game time in seconds


def check_global_timer():
    """Background loop that monitors the clock and forces exit when time hits 0."""
    global game_over
    while not game_over:
        elapsed = time.time() - start_time
        if elapsed >= TOTAL_TIME_LIMIT:
            print("\n\n⏰ TIME'S UP! Your total game time has expired.")
            print("You have " + str(correct_answers) + " correct answers, " + str(wrong_answers) +
                  " wrong answers, you used " + str(skips_used) + " skips, and you used " + str(hints_used) + " hints.")
            print("Game Over. Terminating...")
            # os._exit(0) forcefully kills the script instantly, even mid-input()
            os._exit(0)
        time.sleep(0.1)


def play_game():
    global start_time

    # Record start time and kick off the background background countdown
    start_time = time.time()
    timer_thread = threading.Thread(target=check_global_timer, daemon=True)
    timer_thread.start()


play_game()

skips_used = 0
hints_used = 0
correct_answers = 0
wrong_answers = 0

riddles = {
    {"name": "What occurs once in a minute, twice in a moment, and never in a thousand years? ", "answers":
    {"name": "What can you put in a bucket to make it weigh less? ",
}




while True:
    answer = input("What occurs once in a minute, twice in a moment, and never in a thousand years? ")
    if answer == "the letter m":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: Pay attention to the words, not there meaning.\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What can you put in a bucket to make it weigh less? ")
    if answer == "a hole":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: It is not a physical thing.\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What is greater than God, more evil than the devil, the poor have it, the "
                   "rich need it, and if you eat it, you will die? ")
    if answer == "nothing":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: It is not physical.\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("I am an odd number. Take away a letter and I become even. What number am I? ")
    if answer == "seven":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("I have cities, but no houses. I have mountains, but no trees. "
                   "I have water, but no fish. What am I? ")
    if answer == "a map":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("I cannot talk, but I always reply when spoken to. What am I? ")
    if answer == "an echo":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("You measure my life in hours and I serve you by expiring. "
                   "I’m quick when I’m thin and slow when I’m fat. The wind is my enemy. ")
    if answer == "a candle":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What is seen in the middle of March and April "
                   "that can’t be seen at the beginning or end of either month? ")
    if answer == "the letter r":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("You see a boat filled with people. It has not sunk, but when you look "
                   "again you don’t see a single person on the boat. Why? ")
    if answer == "they all got married":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What word in the English language does the following:\nThe first two "
                   "letters signify a male, the first three letters signify a female, the "
                   "first four letters signify a great, while the entire word signifies a "
                   "great woman. What is the word? ")
    if answer == "heroine":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What starts with T, ends with T, and has T in it? ")
    if answer == "a teapot":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What has a face and two hands, but no arms or legs? ")
    if answer == "a clock":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What has keys but can't open locks? ")
    if answer == "a piano":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What gets wetter the more it dries? ")
    if answer == "a towel":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("I come from a mine and get surrounded by wood always. Everyone uses me. What am I? ")
    if answer == "pencil lead":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        skips_used += 1
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("What kind of ship has two mates but no captain? ")
    if answer == "a relationship":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1
while True:
    answer = input("Who makes it, has no need of it. Who buys it, has no use for it."
                   " Who uses it can neither see nor feel it. What is it? ")
    if answer == "a coffin":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("Paul's height is six feet, he's an assistant at a butcher's shop,"
                   " and wears size 9 shoes. What does he weigh? ")
    if answer == "meat":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("Throw away the outside and cook the inside,"
                   " then eat the outside and throw away the inside. What is it? ")
    if answer == "corn on the cobb":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What is at the end of a rainbow? ")
    if answer == "the letter w":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("Where can you finish a book without finishing a sentence? ")
    if answer == "a prison":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What disappears as soon as you say its name? ")
    if answer == "silence":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("I have keys, but no locks and space, and no rooms."
                   " You can enter, but you can’t go outside. What am I? ")
    if answer == "a keyboard":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("How many letters are in the alphabet? ")
    if answer == "eleven":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("This belongs to you, but everyone else uses it. ")
    if answer == "your name":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("First you eat me, then you get eaten. What am I? ")
    if answer == "a fishhook":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("Which word in the dictionary is always spelled incorrectly? ")
    if answer == "the word incorrectly":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What can you hold in your right hand, but never in your left hand? ")
    if answer == "your left hand":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What is able to go up a chimney when down but unable to go down a chimney when up? ")
    if answer == "an umbrella":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("A man goes out for a walk during a storm with nothing to protect him from the rain. "
                   "He doesn’t have a hat, a hood or an umbrella. But by the end of his walk, "
                   "there isn’t a single wet hair on his head. Why doesn’t the man have wet hair? ")
    if answer == "he is bald":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What is it that no one wants to have, but no one wants to lose either? ")
    if answer == "a lawsuit":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("In a bus, there is a 26-year-old pregnant lady, a 30-year-old policeman, "
                   "a 52-year-old random woman, and the driver who is 65 years old. Who is the youngest? ")
    if answer == "the baby of the pregnant lady":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What kind of room has no walls, door or windows? ")
    if answer == "a mushroom":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What thrives when you feed it but dies when you water it? ")
    if answer == "a fire":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("What do you buy to eat but never consume? ")
    if answer == "cutlery":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("A bus driver goes the wrong way down a one-way street."
                   " He passes the cops, but they don’t stop him. Why? ")
    if answer == "he was walking":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input("Where is the only place where today comes before yesterday? ")
    if answer == "a dictionary":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

while True:
    answer = input(" ")
    if answer == "":
        console.print("[green]✅ Great job. You got the answer right.\n[green]")
        time_left = str(max(0, int(TOTAL_TIME_LIMIT - (time.time() - start_time))))
        print("You have " + time_left + " seconds left.")
        correct_answers += 1
        break
    elif answer == "hint":
        skips_used += 1
        print("HINT: .\n")
        hints_used += 1
    elif answer == "":
        break
    else:
        console.print("[red]❌ Wrong. Try again.\n[red]")
        wrong_answers += 1

print("You have " + str(correct_answers) + " correct answers, " + str(wrong_answers) + " wrong answers, you used " + str(skips_used) + " skips, and you used " + str(hints_used) + " hints.")
