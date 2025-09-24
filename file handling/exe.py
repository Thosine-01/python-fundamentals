with open('text.txt') as text_object:
    content = text_object.read()
    print(content)

with open('text.txt') as text_object:
    for line in text_object:
        print(line)

with open('text.txt') as text_object:
    lines = text_object.readlines()
    print(lines)

for line in lines:
    print(line.rstrip())

with open('text.txt') as text_object:
    lines = text_object.readlines()

    text_string = ""
    for line in lines:
        text_string += line.rstrip()
    print(text_string)
    print(len(text_string))

