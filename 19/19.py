with open('19/19.txt') as file:
    file = file.read()

def everyother(text):
    s = text.splitlines()
    temp = ''
    count = 0
    count2 = 1
    while count2 < len(s):
        temp += s[count]
        temp += s[count2] + '\n'
        count += 2
        count2 += 2
    return temp

def sort(text):
    s = text.splitlines()
    temp = ''
    for i in s:
        temp += i.replace('(', '\n').replace(')', '\n').replace(' - ', '') + '\n'
    s2 = temp.splitlines()
    temp2 = ''
    count = 0
    while count < len(s2):
        temp2 += s2[count] + '\n'
        count += 3
    # return temp
    return temp2


def space(text):
    s = text.splitlines()
    temp = ''
    for i in s:
        temp += i.replace(' ', '\n').replace('(', '').replace(')', '\n')
    s2 = temp.splitlines()
    temp2 = ''
    count = 0
    while count < len(s2):
        temp2 += s2[count] + '\n'
        count += 3
    return temp2


# print(everyother(file))
print(sort(file))
# print(space(file))

