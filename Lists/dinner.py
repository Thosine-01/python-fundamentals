invitee = ['tobi', 'tantoluwa', 'yetunde', 'rahman']
print(f'Hey {invitee[0]} you are invited to my dinner party')
print(f'Hey {invitee[1]} you are invited to my dinner party')
print(f'Hey {invitee[2]} you are invited to my dinner party')
print(f'Hey {invitee[3]} you are invited to my dinner party')

poopedInvitee =  invitee.pop(2)

print(f'I understand your constraint {poopedInvitee} since you are no more coming for tonight dinner try to make it next time')

invitee.insert(2, 'bosun')
print(f'Hey {invitee[0]} you are invited to my dinner party')
print(f'Hey {invitee[1]} you are invited to my dinner party')
print(f'Hey {invitee[2]} you are invited to my dinner party')
print(f'Hey {invitee[3]} you are invited to my dinner party')

print('sorry guys i just found out that the table i booked for the dinner wont be available. The table available can only accomodate two persons')

firstPoppedInvitee = invitee.pop(3)
print(f'So sorry {firstPoppedInvitee} i have to decline your invite i will try and make it up to you')

secondPoppedInvitee = invitee.pop(2)
print(f'So sorry {secondPoppedInvitee} i have to decline your invite i will try and make it up to you')

print(f'Hey {invitee[0]} you are still invited to my dinner party')
print(f'Hey {invitee[1]} you are still invited to my dinner party')
