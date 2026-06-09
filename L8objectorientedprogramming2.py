class Games():
    type="digital"
    mode="shooting"
    fun=True
    def win(self):
        print("congrats on winning!")
    
    def play(self):
        print("the player has started playing")


fortnite=Games()
valorant=Games()
callofduty=Games()

print(fortnite.type)
print(valorant.fun)
valorant.win()
callofduty.play()


