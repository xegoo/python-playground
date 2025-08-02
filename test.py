import sys

def is_prime(n):
    """
    Check if a number is prime
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def get_prime_numbers(limit):
    """
    Generate a list of prime numbers up to the specified limit
    """
    prime_numbers = []
    for num in range(2, limit + 1):
        if is_prime(num):
            prime_numbers.append(num)
    return prime_numbers

def main():
    """
    Main function that handles command line arguments and prints prime numbers
    """
    if len(sys.argv) != 2:
        print("Usage: python test.py <limit>")
        print("Example: python test.py 100")
        sys.exit(1)
    
    try:
        limit = int(sys.argv[1])
        if limit < 2:
            print("Please provide a number greater than or equal to 2")
            sys.exit(1)
    except ValueError:
        print("Please provide a valid integer")
        sys.exit(1)
    
    primes = get_prime_numbers(limit)
    print(f"Prime numbers up to {limit}:")
    print(primes)

if __name__ == "__main__":
    main()
