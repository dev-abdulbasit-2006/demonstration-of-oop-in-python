class character:
    def __init__(self,name,health):
        self.name=name
        self.health=health
    def show_status(self):
        print(f"Character: {self.name}\nHealth: {self.health} %")
    def attack(self):    
        print(f"{self.name} is attacking")

class warrior(character):
    def __init__(self,name,health,weapon):
        super().__init__(name,health)
        self.weapon=weapon
    def heavy_attack(self):
        print(f"{self.name} is performing heavy attack with {self.weapon}")
class mage(character):
    def __init__(self,name,health,magic_type):
        super().__init__(name,health)
        self.magic_type=magic_type
    def cast_spell(self):
        print(f"{self.name} is performing {self.magic_type} magic")

kratos=warrior("Kratos",50,"Blade of olympos")
thanos=mage("Thanos",95,"Antino")
kratos.show_status()
kratos.attack()
kratos.heavy_attack()
thanos.show_status()
thanos.cast_spell()