def ask_choice(prompt: str, valid: set[str]) -> str:
    while True:
        answer = input(prompt).strip().lower()
        if answer in valid:
            return answer
        print('Invalid choice. Try one of:', ', '.join(sorted(valid)))


def ask_int(prompt: str, lo: int, hi: int) -> int:
    while True:
        try:
            value = int(input(prompt))
            if lo <= value <= hi:
                return value
            print(f'Number must be between {lo} and {hi}.')
        except ValueError:
            print('Please type a whole number.')