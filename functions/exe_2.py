def get_formatted_name(first_name, last_name):
    full_name = f"{first_name} {last_name}"
    return full_name.title()

while True:
    print(f'\nEnter your name please and we will greet you')
    print(f'\nEnter q to quit')
    f_name = input("\nFirst name: ")
    if f_name == 'q':
        break
    l_name = input("Last name: ")
    if l_name == 'q':
        break

    formatted_name = get_formatted_name(f_name, l_name)
    print(f"\nHello, {formatted_name}!")

def show_message(messages, sent_messages):
    while messages:
        print(f'\n{messages}')
        viewed_message = messages.pop()
        sent_messages.append(viewed_message)
        print(f'\n{sent_messages}')




messages = ['lord This is me', 'the one you want', 'lord this is me', 'I am desperate for you lord', 'oh oh oh oh oh oh ']
show_messages = []
show_message(messages, show_messages)