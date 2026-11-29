number = int(input())
valid_pairs = []
valid_triplets = []
sum54 = []


def is_palindrome(num):
    if str(num) == str(num)[::-1]:
        return True
    return False

def check_pairs(num, list):
    a = 1
    b = num - 1

    while a+b == num and a > 0 and b > 0:
        if is_palindrome(a) and is_palindrome(b):
            list.append([a,b])
        a +=1
        b -=1 

def check_triplets(num, list):
    a = 1
    b = 1
    c = num - 2
    

    while a + b + c == num and a > 0 and b > 0 and c > 0 and (a <= b <= c):
        if is_palindrome(a) and is_palindrome(b) and is_palindrome(c):  
            list.append([a,b,c])

        while a <= (num): # and (a <= b <= c):
            while b+c == (num-a) and b > 0 and c > 0:
                b += 1
                c -= 1
                #print(a,b,c)
            
                if is_palindrome(a) and is_palindrome(b) and is_palindrome(c):  
                    list.append([a,b,c])
            
            a +=1
            b = 1
            c = num - (a+b)


found = False

if is_palindrome(number):
    print(number)
    found = True
else:
    check_pairs(number, valid_pairs)

min_pairs = []
final_minumum_pair = []
min_pair_counter = 0
max_pairs = []

min_triplets = []
final_minimum_triplets = []
min_triplet_counter = 0
max_triplets = []

if len(valid_pairs) != 0:
    for i in valid_pairs:
        min_pairs.append(min(i))

    single_min_pair = min(min_pairs)
    for i in valid_pairs:
        if single_min_pair in i:
            min_pair_counter +=1
            final_minumum_pair.append(i)
            
    if min_pair_counter > 1: #pass if more than one minimum, find the maximum
        for i in final_minumum_pair:
            greatest = max(i)
            max_pairs.append(str(greatest))
        max_pairs = list(map(int, max_pairs))  
        single_max_pair = max(max_pairs)
        for i in final_minumum_pair:
            if single_max_pair in i:
                print(i)
                break
    else:
        print(final_minumum_pair[0])

    found = True

elif found == False:
    check_triplets(number, valid_triplets)

    for i in valid_triplets:
        min_triplets.append(min(i))

    single_min_triplet = min(min_triplets)
    for i in valid_triplets:
        if single_min_triplet in i:
            min_triplet_counter +=1
            final_minimum_triplets.append(i)

    if min_triplet_counter > 1: #multiple miminums, so needs to find the maximum
        #print("checkpoint")
        for i in final_minimum_triplets:
            greatest = max(i)
            max_triplets.append(str(greatest))
        max_triplets = list(map(int, max_triplets))
        single_max_triplet = max(max_triplets)
        
        #print(single_max_triplet)

        for i in final_minimum_triplets:
            if single_max_triplet in i:
                print(i)
                break

    else:
        print(final_minimum_triplets[0])

    #print(min(valid_triplets))


#1b -  Listing the palindromic sum for 54
pairs54 = []
triplets54 = []

check_pairs(54, pairs54)
check_triplets(54, triplets54)
print("The palindromic sums that represent 54 are:")
if len(pairs54) > 0:
    unique_pairs_54 = set()
    for i in pairs54:
        unique_pairs_54.add(tuple(sorted(i)))
    print(unique_pairs_54)
else:
    unique_triplets_54 = set()
    for i in triplets54:
        unique_triplets_54.add(tuple(sorted(i)))
    print(unique_triplets_54)


#1c - Integers between 1 and 1,000,000 inclusive

def palindromic_pair(num):
    a = 1
    b = num - 1

    while a+b == num and a > 0 and b > 0:
        if is_palindrome(a) and is_palindrome(b):
            return True
        a +=1
        b -=1 

counter = 0
limit = 1000000
palindromes = []
invalid = set()

for i in range(1, limit+1):
    if is_palindrome(i):
        palindromes.append(i)
for i in range(len(palindromes)):
    for x in range(len(palindromes[i+1:])):
        sum = palindromes[i] + palindromes[i+1:][x]
        if sum <= limit:
            invalid.add(sum)
        if palindromes[i] + palindromes[i] < limit:
            invalid.add(palindromes[i] + palindromes[i])
for i in range(1, limit+1):
    if not is_palindrome(i) and i not in invalid:
        counter +=1
        #print(counter)

print("Question 1c: ")
print(counter)
