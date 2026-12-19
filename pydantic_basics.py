from pydantic import BaseModel

class Game(BaseModel):
    name : str
    rating : float

g1 = Game(name="RDR2", rating=9.7)
print(g1.name)
print(g1.rating)
print(type(g1))

g2 = Game(name="COD", rating="9.7")
print(g2.rating)
print(type(g2.rating))