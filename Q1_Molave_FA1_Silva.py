
import math
x1=float(input("please put the first point X: ", ))
y1=float(input("please put the first point Y: ", ))
x2=float(input("please put the second point X: ", ))
y2=float(input("please put the second point Y: ", ))
"""
this part of the code takes the coordinates of the two points into variables
x1,y1,x2,y2 for it to be solved
"""
distance = sqrt(pow(x1-x2, 2)+pow(y1-y2, 2))
"""
this does the math to calculate the distance between the 2 points
given by the user
"""
print ("the distance between", x1,y1, "and",x2,y2, "is",Distance )
#this finally prints the distance and also telling the user what numbers he/she gave the code

"""
the math library helped me by giving me the "pow()" and the "sqrt()" and if it wasnt a thing i wouldve needed to make my own squar root and power which 
might be too hard for me, the two functions help me not to do all of those myself and mad coding my code much easier.
"""
