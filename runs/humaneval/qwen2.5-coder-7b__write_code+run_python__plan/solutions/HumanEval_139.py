import math

# Helper function to calculate factorial
def factorial(num):
    return math.factorial(num)

# Main function to calculate Brazilian factorial
def special_factorial(n):
    brazilian_fact = 1
    for i in range(1, n + 1):
        brazilian_fact *= factorial(i)
    return brazilian_fact

# Example usage
if __name__ == '__main__':
    print(special_factorial(4))  # Output should be 288