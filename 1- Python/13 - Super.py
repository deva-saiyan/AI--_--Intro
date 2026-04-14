class animal():

    def sound(self):
        print(f'is a sound of animal')

class dog(animal):

    def dogg(self):
        print('barking') 
        super().sound()
        self.next()

    def next (self):
        print('dsfhsofi')

puppy =dog()
puppy.dogg()