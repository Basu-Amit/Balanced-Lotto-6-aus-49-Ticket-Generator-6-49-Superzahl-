
import random
import statistics

def generate_balanced_ticket():
    # 3 low numbers (1-24) and 3 high numbers (25-49)
    low_numbers = random.sample(range(1, 25), 3)
    high_numbers = random.sample(range(25, 50), 3)
    
    numbers = low_numbers + high_numbers
    
    # Ensure 3 even / 3 odd
    while sum(n % 2 == 0 for n in numbers) != 3:
        low_numbers = random.sample(range(1, 25), 3)
        high_numbers = random.sample(range(25, 50), 3)
        numbers = low_numbers + high_numbers
    
    numbers.sort()
    superzahl = random.randint(0, 9)
    
    return numbers, superzahl

def generate_tickets(count=2):
    tickets = []
    for _ in range(count):
        numbers, sz = generate_balanced_ticket()
        tickets.append((numbers, sz))
    return tickets

if __name__ == "__main__":
    print("Balanced Lottery Ticket Generator (6/49 + Superzahl)")
    print("-" * 50)
    
    try:
        count = int(input("How many tickets do you want to generate? (default 2): ") or 2)
    except ValueError:
        count = 2
    
    tickets = generate_tickets(count)
    
    for i, (numbers, sz) in enumerate(tickets, 1):
        print(f"Ticket {i}: {numbers} | Superzahl: {sz}")
