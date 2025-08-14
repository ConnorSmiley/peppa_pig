with open('2/2.txt') as file:
    text = file.read()

def sort(text):
    sp = text.splitlines()

    temp = ''
    for i in sp:
        temp += i.replace('(', '\n').replace(')', '').replace('- ', '\n') + '\n'
    s = temp.splitlines()
    temp2 = ''
    count = 0
    while count < len(s):
        temp2 += s[count] + '\n'
        count += 3

    return temp2

print(sort(text))
