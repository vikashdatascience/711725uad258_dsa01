def is_palindrome(s):
    left, right = 0, len(s) - 1

    while left < right:

        # Skip non-alphanumeric characters
        if not s[left].isalnum():
            left += 1
            continue

        if not s[right].isalnum():
            right -= 1
            continue

        # Compare characters ignoring uppercase/lowercase
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


# Test cases
print(is_palindrome("A man, a plan, a canal: Panama"))
print(is_palindrome("race a car"))
print(is_palindrome(" "))