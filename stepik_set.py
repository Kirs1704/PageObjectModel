from math import *
from collections import Counter

# def is_anagram(word1: str, word2: str) -> bool:
#     return sorted(word1) == sorted(word2)
#
# result = is_anagram('hello', 'ollhe')
# print(result)
#
#
# def is_palindrom(word: str) -> bool:
#     return word == word[::-1]
# result1 = is_palindrom('шалаш')
#
# def is_palindrom2(s: str) -> bool:
#     n = len(s)
#     for i in range(n//2):
#         if s[i] != s[n-1-i]:
#             return False
#     return True
#
# a, b = map(int, input().split())
# gypot = sqrt(a**2 + b**2)
# res = round(gypot, 2)

# def parse_url(url: str) -> dict[str, str]:
#     parts = url.split('://')
#     protocol = parts[0]
#     domain_and_path_split = parts[1].split('/')
#     domain = domain_and_path_split[0]
#     path = '/' + '/'.join(domain_and_path_split[1:])
#     return {'protocol' : protocol, 'domain': domain, 'path': path}
#
#
# url= parse_url("https://www.google.com/search/results")
# print(url)
def my_decorator(func):
    def wrapper():
        print('Hello')
        func()
        print('By')
    return wrapper()

@my_decorator
def some_func():
    print('Good morning!')

