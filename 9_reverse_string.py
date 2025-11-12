# 9. Reverse string
A = input()
words = A.split()
rev_words = [w[::-1] for w in words]
print(" ".join(rev_words))