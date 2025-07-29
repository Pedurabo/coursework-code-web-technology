import re

def classify_word(word):
    classification = {}
    word_stripped = word.strip()
    if not word_stripped:
        classification['start'] = 'empty'
    elif word_stripped[0].isdigit():
        classification['start'] = 'digit'
    elif word_stripped[0].isalpha():
        if word_stripped[0].lower() in 'aeiou':
            classification['start'] = 'vowel'
        else:
            classification['start'] = 'consonant'
    else:
        classification['start'] = 'special character'

    if word_stripped.isalpha():
        classification['content'] = 'alphabetic'
    elif word_stripped.isdigit():
        classification['content'] = 'digit'
    elif re.match(r'^[^\w\s]+$', word_stripped):
        classification['content'] = 'special characters only'
    else:
        classification['content'] = 'mixed'

    # Palindrome check (ignoring spaces and case)
    cleaned = re.sub(r'\W', '', word_stripped).lower()
    classification['palindrome'] = cleaned == cleaned[::-1] and len(cleaned) > 0

    # Mathematical symbols check
    math_symbols = set('+-*/=%')
    classification['has_math_symbol'] = any(c in math_symbols for c in word_stripped)

    return classification

def main():
    print("Enter words or phrases separated by commas:")
    user_input = input()
    words = [w.strip() for w in user_input.split(',') if w.strip()]
    if not words:
        print("No valid input provided.")
        return

    for word in words:
        result = classify_word(word)
        print(f"\nWord/Phrase: '{word}'")
        print(f"  Starts with: {result['start']}")
        print(f"  Content type: {result['content']}")
        print(f"  Palindrome: {'Yes' if result['palindrome'] else 'No'}")
        print(f"  Contains math symbol: {'Yes' if result['has_math_symbol'] else 'No'}")

if __name__ == "__main__":
    main() 