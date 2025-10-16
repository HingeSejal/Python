import random

# Constants
MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 1
ROWS = 3
COLS = 3

# Symbol setup
symbol_count = {"A": 2, "B": 4, "C": 6, "D": 8}
symbol_value = {"A": 5, "B": 4, "C": 3, "D": 2}

def check_winnings(columns, lines, bet, value):
    winnings = 0
    winning_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            if column[line] != symbol:
                break
        else:  # Only executed if no break occurs in the loop
            winnings += value[symbol] * bet
            winning_lines.append(line + 1)
    return winnings, winning_lines

def get_slotmachine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, count in symbols.items():
        all_symbols.extend([symbol] * count)
    
    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    return columns

def print_slotmachine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()

def deposit():
    while True:
        amount = input("Please Enter the Amount: ")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                return amount
            else:
                print("Amount must be greater than zero.")
        else:
            print("Please enter a valid amount.")

def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                return lines
            else:
                print(f"Please enter a number between 1 and {MAX_LINES}.")
        else:
            print("Please enter a valid number.")

def get_bet():
    while True:
        bet = input(f"Enter your bet per line ({MIN_BET}-{MAX_BET}): ")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                return bet
            else:
                print(f"Bet must be between {MIN_BET} and {MAX_BET}.")
        else:
            print("Please enter a valid amount.")

def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = lines * bet
        if total_bet > balance:
            print(f"Insufficient balance. Your current balance is {balance}.")
        else:
            break

    print(f"You are betting {bet} on {lines} lines. Total bet is {total_bet}.")
    slots = get_slotmachine_spin(ROWS, COLS, symbol_count)
    print_slotmachine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_value)
    print(f"You won {winnings}.")
    if winning_lines:
        print(f"You won on lines:", *winning_lines)
    else:
        print("No winning lines.")
    return winnings - total_bet

def main():
    balance = deposit()
    while True:
        print(f"Current balance: {balance}")
        answer = input("Press Enter to play (q to quit): ")
        if answer.lower() == "q":
            break
        balance += spin(balance)
    
    print(f"You left with {balance}. Thanks for playing!")

if _name_ == "_main_":
    main()