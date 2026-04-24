##1-m
class Salom:
    def __init__(self, hellol, how_are_youl, byel):
        self.hellol = hellol
        self.how_are_youl = how_are_youl
        self.byel = byel
        
    def hello(self):
        print(self.hellol)
        
    def how_are_you(self):
        print(f"{self.hello} {self.how_are_youl}")
        
    def bye(self):
        print(f"{self.how_are_youl} {self.byel}")
        
u1 = Salom("Salom", "Qalaysiz", "Xayr!")
u1.hello()
u1.how_are_you()
u1.bye()
