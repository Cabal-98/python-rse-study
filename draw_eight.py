
#This writing allows as to save the notebook in a .py file
#Only this cell will be saved in this file if we don't append it

#Importing libraries and modules
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import math


#We can write modules and import them in another script
#Calling for example our file draw_eight.py and defining a function we can achieve it

def make_eight_figure():
    theta = np.arange(0, 4*math.pi, 0.1) #create a range from 0 to 4pi spaced by 0.1
    eight = plt.figure() #we create the figure to fill
    axes = eight.add_axes([0,0,1,1])
    axes.plot(0.5 * np.sin(theta), np.cos(theta/2))
    return eight
