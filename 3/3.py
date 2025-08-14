with open('3.txt') as file:
    file = file.read()


def sort(text):
    sp = text.splitlines()

    temp = ''
    count = 0
    while count < len(sp):
        temp += sp[count] + '\n'
        count += 2

    sp2 = temp.splitlines()
    temp2 = ''
    for i in sp2:
        temp2 += i.replace('(', '\n').replace(') ', '\n') + '\n'

    stemp2 = temp2.splitlines()
    temp3 = ''
    count = 2
    while count < len(stemp2):
        temp3 += stemp2[count] + '\n'
        count += 3

    return temp3


print(sort(file))
