sandwich_order = ['regular', 'open', 'wrap', 'pinwheel']
finished_sandwich = []

while sandwich_order:
    sandwich = sandwich_order.pop()
    print(f'i made you a {sandwich} sandwich')
    finished_sandwich .append(sandwich)
for sandwich in finished_sandwich:
    print(f'{sandwich} was finished')