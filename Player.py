class Player:
    def __init__(self,name,match,inn,no,run,balls,hs,hundred,fifty,zeros)->None:
        self.name=name
        self.match=match
        self.inn=inn
        self.no=no
        self.run=run
        self.balls=balls
        self.hs=hs
        self.hundred=hundred
        self.fifty=fifty
        self.zeros=zeros
    
    def playerinfo(self):
        print(self.name,self.match,self.inn,self.no,self.run,self.balls,self.hs,self.hundred,self.fifty,self.zeros)

    def average(self):
        try:
            avg=self.run/(self.inn-self.no)
        except ZeroDivisionError:
            pass
        else:
            return avg

    def strikerate(self):
        try:
            SR=(self.run/self.balls)*100
        except ZeroDivisionError:
            pass
        else:
            return SR
    
def main():
    p=Player("rahul",70,60,10,6500,5200,250,25,10,5)
    
    print("(name,match,inn,no,run,balls,hs,hundred,fifty,zeros)")

    p.playerinfo()

    print("AVERAGE:{:5.2f}".format(p.average()))

    print("STRIKERATE:{:5.2f}".format(p.strikerate()))              

main()