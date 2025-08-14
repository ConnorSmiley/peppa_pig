with open('6.txt') as file:
    file = file.read()


def sort(text):
    sp = text.splitlines()

    temp = ''
    count = 0
    while count < len(sp):
        temp += sp[count] + '\n'
        count += 2

    ss = temp.splitlines()
    temp2 = ''
    for i in ss:
        temp2 += i.replace('(', '\n').replace('): ', '\n') + '\n'
    s3 = temp2.splitlines()
    temp3 = ''
    count = 2
    while count < len(s3):
        temp3 += s3[count] + '\n'
        count += 3

    return temp3


print(sort(file))
