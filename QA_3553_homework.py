# 1 homework
from unicodedata import digit


def print_string_reverse(s):
    if s is None or s == '' or s.isspace():
        return 'wrong string'
    return s [::-1]
text = input('enter your word here >>>')
print(print_string_reverse(text))

# 2
def is_isr_phone_number(phone):
    if phone is None or phone == '' or phone.isspace():
        return False
    if len(phone) != 10:
        return False
    if phone[0] != '0':
        return False
    if not phone.isdigit():
            return False
    return True
phone = input('enter phone number >>>')
print(is_isr_phone_number(phone))

#3
def print_substring_reverse(s,start,finish):
    if s is None or s == '' or s.isspace() or s.isdigit:
        return 'wrong args'

    return s[:start] + s[start:finish+1][::-1] + s[finish + 1:]
your_word = input('введите слово (например - mymoorderisgood) ->')
print(print_substring_reverse(your_word , 2, 8))

#4
def get_words_reverse(s):
    reversed_words = s.split()[::-1]
    return " ".join(reversed_words)
s = input('enter ->')
print(get_words_reverse(s))
