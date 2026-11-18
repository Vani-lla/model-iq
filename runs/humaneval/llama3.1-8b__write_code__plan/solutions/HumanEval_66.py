import string

def digitSum(s):
    # Define a function to extract upper case characters
    def extract_upper(s):
        return ''.join(c for c in s if c.isupper())

    # Calculate the ASCII sum of the extracted characters
    return sum(ord(c) for c in extract_upper(s))

# Test the function
print(digitSum(""))  # => 0
print(digitSum("abAB"))  # => 131
print(digitSum("abcCd"))  # => 67
print(digitSum("helloE"))  # => 69
print(digitSum("woArBld"))  # => 131
print(digitSum("aAaaaXa"))  # => 153