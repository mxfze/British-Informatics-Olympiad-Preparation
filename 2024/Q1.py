#Total : 24 / 32

#Part a: 17 / 25
string = ""

n,i = map(int, input().split(" "))

counter = 0
digit = 0

while counter < i:

    if counter + len(str(n-1)) < i:
        counter += len(str(n))

    elif counter + len(str(n-1)) == i:
        digit = str(n)[-1]
        break

    elif counter + len(str(n-1)) > i:
        #print(counter, n-1)
        placeholder = i - counter       
        #print(f"Placeholder {placeholder}")
        #print(f"n+1 {n}")
        digit = str(n)[placeholder-1]
        #print(str(n+1))
        #print(placeholder)
        #counter += len(str(n))
        break
    #print(counter, n)
    n += 1

#print(counter)
print(digit)

#Part b: 2/2
n = 1
generated = ""
while len(generated) != 101:
    generated += str(n)
    n +=1
print(generated.count("5"))

#Part c: 5/5
n = 1
generated = ""
while "11111" not in generated:
    generated += str(n)
    n +=1

positons = []
for i in range(len(generated)):
    if generated[i] == "1":
        positons.append(i)

final = max(positons) + 1
beginning = final - 5 + 1
print(f"11111 is between {beginning} and {final}")

#987654321 starts at 198765432
sum_to_900000000 = 0

#digits from 1-9
sum_to_900000000 += (9-1+1) * 1

#digits from 10-99
sum_to_900000000 += ((99-10+1) * 2)

#digits from 100-999
sum_to_900000000 += ((999-100+1) * 3)

#digits from 1000-9999
sum_to_900000000 += ((9999-1000+1) * 4)

#digits from 10000-99999
sum_to_900000000 += ((99999-10000+1) * 5)

#digits from 100000-999999
sum_to_900000000 += ((999999-100000+1) * 6)

#digits from 1000000-9999999
sum_to_900000000 += ((9999999-1000000+1) * 7)

#digits from 10000000-99999999
sum_to_900000000 += ((99999999-10000000+1) * 8)

#digits from 100000000-198765431
sum_to_900000000 += ((198765431-100000000+1) * 9)

beginning = sum_to_900000000+2
end = beginning + 9-1
print(f"987654321 is between {beginning} and {end}")
