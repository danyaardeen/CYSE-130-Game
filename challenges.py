from security import ask_int, ask_choice

def challenge_one():
    print('\n--- Challenge 1: Security Terminal ---')
    print('You must enter the correct access code.')
    print('Clue: Multiply 12 by 4, then add 7.')
    print('You have three attempts.')
    attempts = 3
    while attempts > 0:
        code = ask_int('Enter the access code: ', 0, 9999)
        if code == 55:
            print('Access granted!')
            return True
        attempts -= 1
        print('Incorrect code.')
        print('Attempts remaining:', attempts)
    print('Access denied. The terminal is locked.')
    return False


def challenge_two():
    print('\n--- Challenge 2: Phishing Detection ---')
    print('Which email is most likely a phishing attempt?')
    print('A. A scheduled meeting reminder.')
    print('B. An unknown sender requesting your password.')
    print('C. A confirmation for an appointment you booked.')
    answer = ask_choice('Enter A, B, or C: ', {'a', 'b', 'c'})
    if answer == 'b':
        print('Correct! You identified the phishing email.')
        return True
    print('Incorrect! The security challenge failed.')
    return False
