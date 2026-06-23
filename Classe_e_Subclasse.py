class Animal:
    def comer(self):
        print("O animal está comendo.")

    def dormir(self):
        print("O animal está dormindo.")

class Cachorro(Animal):
    def latir(self):
        print("O cachorro está latindo.")

dog = Cachorro()
dog.comer()     # Herdado da classe Animal
dog.dormir()    # Herdado da classe Animal
dog.latir()     # Específico do Cachorro