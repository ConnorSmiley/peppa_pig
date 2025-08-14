with open('30.txt') as file:
    file = file.read()

def space(text):
    s = text.splitlines()
    temp = ''
    count = 0
    count2 = 1
    while count2 < len(s):
        temp += s[count]
        temp += s[count2] + '\n'
        count +=3
        count2 += 3
    return temp

def sort(text):
    s = text.splitlines()
    temp = ''
    for i in s:
        temp += i.replace('(', '\n').replace(')', '\n').replace(' - ', '') + '\n'
    s2 = temp.splitlines()
    temp2 = ''
    count = 2
    while count < len(s2):
        temp2 += s2[count] + '\n'
        count += 3
    # return temp
    return temp2

print(sort(file))
# print(space(file))

