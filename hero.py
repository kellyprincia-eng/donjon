class Hero:

def __init__(self, nom, pv_max=100):


self.nom = nom

self.pv_max = pv_max

self.pv = pv_max
self.xp = 0

def recevoir_degats(self, degats):
self.pv -= degats

def est_vivant(self):
return self.pv > 0