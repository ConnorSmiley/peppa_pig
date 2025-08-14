with open('10.txt') as file:
    file = file.read()

def sort(text):
    s = text.splitlines()
    temp = ''
    count = 0
    count2 = 1
    while count<len(s):
        temp += s[count]
        temp += s[count2] + '\n'
        count += 2
        count2 += 2
    s2 = temp.splitlines()
    temp2 = ''
    for i in s2:
        temp2 += i.replace('(', '\n').replace(')', '\n') + '\n'
    s3 = temp2.splitlines()
    temp3 = ''
    count = 0
    while count < len(s3):
        temp3 += s3[count] + '\n'
        count += 3

    return temp3

print(sort(file))
