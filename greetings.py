import sys

def main():
    # Read the input line and strip any trailing whitespace/newlines
    greeting = sys.stdin.read().strip()
    
    # Count the number of 'e's in the input greeting
    e_count = greeting.count('e')
    
    # Generate the response containing twice as many 'e's
    response = 'h' + ('e' * (e_count * 2)) + 'y'
    
    # Output the result
    print(response)

if __name__ == '__main__':
    main()
