import networkx as nx
import matplotlib.pyplot as plt

from SensorManager import SensorManager, Hsi88SensorManager
from Accessory import AccessoryManager
from Block import Block
from Route import Route
from Points import Points

import logging

#logging.basicConfig(filename='example.log', filemode='w')
logging.basicConfig(level=logging.DEBUG)

sm = SensorManager()
am = AccessoryManager()

ams = am



    
    
L = nx.MultiDiGraph()
L.add_nodes_from( [left, main, loop, right])

L.add_edges_from([
#    (left, main, route :left2main),
#    (left, loop) route = left2loop, 
#    (main, right), route = main2right, 
#    (loop, right), route = loop2main,
])


nx.draw_networkx(L)
plt.show()
