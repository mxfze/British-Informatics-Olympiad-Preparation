n, s, c, to_encrypt = input().split(" ")
n = int(n)
s = int(s)
c = int(c)

alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

beginning_letters = ""
for i in range(n):
    beginning_letters += alphabet[i] * 2

encrypted = ""

if s != 0:
    for _ in range(s):
        mid = len(beginning_letters) // 2
        top_deck = beginning_letters[:mid]
        bottom_deck = beginning_letters[mid:]

        new = ""
        count = 0
        while len(new) != len(beginning_letters):
            new += bottom_deck[count]
            new += top_deck[count]
            count +=1

        for i in range(c):
            top = new[0]
            new = new[1:]
            new += top

        beginning_letters = new
else:
    new = beginning_letters

alpha = ""
beta = ""

for i in range(len(new)):
    if new[i] not in new[:i]:
        alpha += new[i]
    else:
        beta += new[i]

for letter in to_encrypt:
    while alpha[0] != letter:
        top_beta = beta[0]
        beta = beta[1:]
        beta += top_beta

        top_alpha = alpha[0]
        alpha = alpha[1:]
        alpha += top_alpha

    encrypted_letter = beta[0]
    encrypted += encrypted_letter

    #rearranging alpha
    if len(alpha) > 1:
        mid = len(alpha) // 2
        second = alpha[1]
        new_alpha = ""

        placeholder = alpha.replace(second, "")
        for x in range(mid):
            new_alpha += placeholder[x]
        new_alpha += second
        for x in range(mid, len(placeholder)):
            new_alpha += placeholder[x]
        alpha = new_alpha

    #rearranging beta
    if len(beta) > 1:
        top = beta[0]
        beta = beta[1:]
        beta += top
        
        new_beta = ""
        mid = len(beta) // 2
        third = beta[2]
        placeholder = beta.replace(third, "")
        for x in range(mid):
            new_beta += placeholder[x]
        new_beta += third
        for x in range(mid, len(placeholder)):
            new_beta += placeholder[x]
        beta = new_beta

print(encrypted)

# Part (b) Answer: LOUDER

to_decrypt = "LPWGZZ"
decrypted = ""

alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
beta = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for letter in to_decrypt:
    while beta[0] != letter:

        top_alpha = alpha[0]
        alpha = alpha[1:]
        alpha += top_alpha

        top_beta = beta[0]
        beta = beta[1:]
        beta += top_beta

    decrypted_letter = alpha[0]
    decrypted += decrypted_letter

    #rearranging alpha
    if len(alpha) > 1:
        mid = len(alpha) // 2
        second = alpha[1]
        new_alpha = ""

        placeholder = alpha.replace(second, "")
        for x in range(mid):
            new_alpha += placeholder[x]
        new_alpha += second
        for x in range(mid, len(placeholder)):
            new_alpha += placeholder[x]
        alpha = new_alpha

    #rearranging beta
    if len(beta) > 1:
        top = beta[0]
        beta = beta[1:]
        beta += top
        
        new_beta = ""
        mid = len(beta) // 2
        third = beta[2]
        placeholder = beta.replace(third, "")
        for x in range(mid):
            new_beta += placeholder[x]
        new_beta += third
        for x in range(mid, len(placeholder)):
            new_beta += placeholder[x]
        beta = new_beta

print(decrypted)
