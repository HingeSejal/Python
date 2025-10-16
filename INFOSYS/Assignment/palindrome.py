# def check_palindrome(word):
#    reversed_str = word[::-1]
#    if(reversed_str==word):
#        print("word is palindrome")
#    else:
#     print("word is not palindrome")


# check_palindrome("sejal")

def check_palindrome(word):
    reversed_str = word[::-1]
    if(reversed_str==word):
        return True
    else:
        return False

status=check_palindrome("malayalam")
if(status):
    print("word is palindrome")
else:
    print("word is not palindrome")

