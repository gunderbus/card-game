import math


def splitLine():
    print(" ")
    print(" ==================== ")
    print(" ")


class card:
    name: str
    rarity: int
    exp: float
    level: int
    desc: str
    rarityStr: str

    def __init__(self, iname: str, irarity: int, idesc: str):
        self.name = iname
        self.rarity = irarity
        self.desc = idesc
        self.level = 0
        self.exp = 0
        self.f = 1
        self.e = 2.71

        match self.rarity:
            case 1:
                self.rarityStr = "Common"

            case 2:
                self.rarityStr = "Uncommon"

            case 3:
                self.rarityStr = "Rare"

            case 4:
                self.rarityStr = "Epic"

            case 5:
                self.rarityStr = "Legendary"

        print("Created card " + self.name + " successfully")

    def getData(self):
        splitLine()
        print("Card Name: " + self.name)
        splitLine()
        print("Rarity: " + self.rarityStr)
        splitLine()
        print(self.desc)
        splitLine()
        print("Level: " + str(self.level))

    def levelUp(self, exp: int):
        self.exp += exp
        i = False
        while i == False:
            self.f *= self.e

            if self.exp >= self.f:
                self.exp -= self.f
