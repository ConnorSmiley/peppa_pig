with open('8.txt') as file:
    file = file.read()

def sort(text):
    s = text.splitlines()
    temp = ''
    for i in s:
        temp += i.replace("(", '\n').replace(')', '\n').replace(' - ', '') +'\n'
    s2 = temp.splitlines()
    temp2 = ''
    count = 0
    while count < len(s2):
        temp2 += s2[count] + '\n'
        count += 3
    return temp2


print(sort(file))
