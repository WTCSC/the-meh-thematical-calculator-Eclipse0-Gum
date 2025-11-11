import time
import sys
import random

# Prints text dramatically (one char at a time)
def dramatic_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Math functions
def multiply(a, b):
    return a * b

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def divide(a, b):
    if b == 0: 
        return None 
    return a / b

def greetings():
    dramatic_print("Oh boy... here we go again...")
    time.sleep(1.2)
    dramatic_print("Welcome... to the uh...")
    time.sleep(0.02)
    dramatic_print("Math calculator thingy or whatever")
    time.sleep(1.2)

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            dramatic_print("That's not even a number, genius. Give it another shot")

def get_operation():
    valid_operations = {"+", "-", "*", "/"}
    while True:
        operation = input("What do you want to do? (+, -, *, /): ")
        if operation in valid_operations:
            return operation 
        dramatic_print("Bruh... that's not even a choice! What are you doing? Again.")
        
if __name__ == "__main__":
    greetings()
    
    while True:
        first = get_number("Put your stupid first number: ")
        second = get_number("Next number, hurry up: ")
        operation = get_operation()
        
        if operation == "+":
            result = add(first, second)
            responses = [
                f"Tch. The sum is {result}. Can't count pal?",
                f"Wow... {result}. Even my toaster could figure that out.",
                f"{result}. You needed me for THAT?"]
            dramatic_print(random.choice(responses))
        
        elif operation == "-":
            result = subtract(first, second)
            responses = [
                f"Amazing. The reduction is {result}. It's as easy as your life.",
                f"{result}. Did you expect confetti or something?",
                f"Subtracting... wow, real groundbreaking. Anyway it's {result}."]
            dramatic_print(random.choice(responses))
        
        elif operation == "*":
            result = multiply(first, second)
            responses = [
                f"Dear Lord... The combination is {result}. Grow some brains.",
                f"{result}. It's literally just multiplying... Congrats?",
                f"{result}. Bet you feel smart now huh?"
                ]
            dramatic_print(random.choice(responses))
        
        elif operation == "/":
            result = divide(first, second)
        
        if result is None:
            dramatic_print("You damn idiot... didn't you take 5th grade math? You can't do that Boozo")
        else:
            responses = [
                f"Dummy the universal answer is {result}. You're really pushing it pal.",
                f"{result}. Division, wow, such rocket science. Low IQ Loser!.",
                f"Congrats genius, {result}. What a legacy your gonna leave."
            ]
            dramatic_print(random.choice(responses))
            
            again = input("Wanna waste more of my time? Type 'exit' to leave, anything else to continue: ").strip().lower()
            if again in {"exit", "quit"}:
                goodbyes = [
                    "Finally... I thought you'd never leave.",
                    "Later, math genius. Don’t trip over your own brain cells.",
                    "Good riddance. My circuits were getting dumber talking to you.",
                    "Bye loser. Don’t let that dumbass brain get any smaller than necessary.",
                    "At last. Sweet silence. Don't come back... Like Ever."
                    ]
                dramatic_print(random.choice(goodbyes))
                
                break
