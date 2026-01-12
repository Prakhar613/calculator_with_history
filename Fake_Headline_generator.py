#improt random modules
from ast import While
import random

#list of fake headlines
subjects = ["Scientists", "Politicians", "Celebrities", "Aliens", "Robots"]
actions = ["discover", "debate", "reveal", "conquer", "transform"]
places = ["lab","city hall","hollywood","Mars","silicon valley"]

#start the headline generation loop
  While true:
    #generate a random headline
    subject=random.choice(subjects)
    action=random.choice(actions)
    places=random.choice(places)

    headline= f"{subject} {action} in {places}!"
    print("\n"+headline)

    user_input=input('\do you want another headline?(y/n)').strip().
    if user_input=="no":
        break
        #print goodbye message
    print("\nThanks for using a fake headline generator. Goodbye!")
