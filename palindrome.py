def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome, ignoring spaces and case."""
    normalized = ''.join(ch.lower() for ch in text if ch.isalnum())
    return normalized == normalized[::-1]


if __name__ == '__main__':
    examples = [
        'racecar',
        'A man, a plan, a canal, Panama',
        'hello',
        'Was it a car or a cat I saw?'
    ]

    for example in examples:
        print(f'"{example}" -> {is_palindrome(example)}')
