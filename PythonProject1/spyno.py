class Physic:
    gravity = 9.8
    def potentialEnergy(self, mass, height):
        return  mass * self.gravity*height

physic = Physic()
print(Physic.potentialEnergy(10, 30))







