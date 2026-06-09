class Dog():
#properties
    legs=4
    structure="wolf like"
    ears=2
    eyes=2
    fly=False
    skin="fluffy"
    #class functions
    def bark(self):
        print("woof-woof")

    def play(self):
        print("the dog plays with the ball")

husky=Dog()
chihuahua=Dog()
g_ret=Dog()

print(husky.ears)
print(chihuahua.eyes)
g_ret.bark()
husky.play()


