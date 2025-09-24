usernames = ['Thosine', 'Limoblaze', 'Joel', 'Damife', 'Tantoluwa', 'Bacco', 'Admin']
#for username in usernames:
  #  if username == 'Admin':
   #     print(f'Hello {username} would you like to see status proofs')
  #  else:
 #       print(f'Hello {username} Thank you for logging in again')


current_user = ['thosine', 'rahmzy', 'yethy', 'damife', 'tantoluwa', 'bacco', 'admin']
new_users = ['yethy', 'bosunic', 'rahmzy', 'viccy', 'bybath']

for new_user in new_users:
    if new_user in current_user:
        print(f'{new_user} please you will need to enter a new username')
    else:
        print(f'Thank you {new_user}, the username is available')



