

s = "aabbaamadam"

def get_non_palindrome_letters(s):
    """
    Returns the substring that is NOT part of the largest palindromic substring.
    """
    left, right = 0, len(s) - 1
    chars = []
    # Find the largest palindromic prefix and suffix
    while left < right:
        is_no_ploy = s[left] != s[right]
        if is_no_ploy:
            break
        left += 1
        right -= 1
        chars.append(s[left])

    
    
    # Return the non-palindromic part
    # return s[left:right + 1]

    return chars #s[:left] + s[right + 1:]


def extract_non_palindrome_words(text):
    """
    Extracts non-palindrome words from a given string using the two-pointer method.

    Args:
        text (str): The input string containing words.

    Returns:
        list: A list of non-palindrome words found in the input string.
    """
    words = text.split()  # Split the string into words
    non_palindromes = []

    for word in words:
        # Clean the word for palindrome check (e.g., remove punctuation, convert to lowercase)
        cleaned_word = ''.join(filter(str.isalnum, word)).lower()

        if not cleaned_word:  # Skip empty strings after cleaning
            continue

        left = 0
        right = len(cleaned_word) - 1
        is_palindrome = True

        while left < right:
            if cleaned_word[left] != cleaned_word[right]:
                is_palindrome = False
                break
            left += 1
            right -= 1

        if not is_palindrome:
            non_palindromes.append(word)  # Add the original word if it's not a palindrome

    return non_palindromes

# Example usage:
input_string = "madam racecar hello world level noon"
result = extract_non_palindrome_words(input_string)
print(result)

# print(get_non_palindrome_letters(s))  # Output: aabbaa 