import random

#2-create subjects
subjects=[
    "Shahrukh khan",
    "Virat Kohli",
    "Nirmala Sitharaman",
    "A Mumbai Cat",
    "A Group of Monkeys",
    "Prime Minister Modi",
    "Auto Rickshaw Driver from Delhi"
]

actions=[
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "order",
    "celebrates"
]

places_or_things=[
    "at Red Fort",
    "in mumbai local train",
    "a plate of samosa",
    "inside parliament",
    "at Ganga Ghat",
    "during IPL match",
    "at India Gate"
]

# 3 start the headline generation loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    place_or_thing=random.choice(places_or_things)

    headline=f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print("\n"+ headline)

    user_input=input("\nDo you want another headline?(yes/no)").strip().lower()
    if user_input=="no":
     break
#print goodbye message
print("\nThanks for using the fake news headline generator.have a fun day")