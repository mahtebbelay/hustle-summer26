# Ticket 1

username = "Matuwatu"
print(len(username))
# 8
# Yes, it counted every character



# Ticket 2

print(username[0])
print(username[len(username) - 1])
# the letter M and the letter u print it
# We converted the characters from len to the index number 

# Ticket 3

print("Welcome to Loop, " + username)
print(f"Welcome to Loop, {username}")
# both lines look identical on the string
# the concatention was easier to use

# Ticket 4
# username[0] = "X"
# It will error because the username won't fit 0
# TypeError: 'str' object does not support item assignment
# Immutable means it is unchangable or can't change
print (username.upper()) 

# Ticket 5
feed = ["icl ts was all me", "wowow", "fun day"]
print(len(feed))
# It counted 3
# feed

# Ticket 6
feed.append("yo this fire")
# maybe 4
# Python starts count at 0, therefore making it sit at the third index

# Ticket 7
feed.pop(0)
feed.sort()
print(feed)
# Index 0 will get removed and the rest become alphabetical order
# The feed pop method aka .pop(0) removed the feed in index 0 and .sort(0) sorted it into alphabetical order

# Ticket 8
profile = ["username", "followers", "verified"]