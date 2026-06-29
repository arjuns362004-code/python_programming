class Grandfather:
    def skill(self):
        print("Reading Current Affairs")

class father(Grandfather):
    def fatherskill(self):
        print("Makes Money")

class son(father):
    def sonskill(self):
        print("1.Watching Reels\n2.Sleeping\n3.Studying")

#Instance of SON
son=son()
son.sonskill()
son.fatherskill()
son.skill()
