import random

# Initialisation
ai = ( " rock ", " paper ", " scissor " )

# Randomly select the AI's move
ai = random.choice(ai)
me = input( " " )

# Determine the outcome based on player and AI choices
if (me == ai): print( " its tie " )
elif me == " rock " and ai == " scissor ": print( " win " )
elif me == " paper "and ai == " rock ": print( " win " )
elif me == " scissor " and ai == " paper ": print( " win " )

else: print("lose")



