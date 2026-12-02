class attackMoves:
    def __init__(self):
        self.tackle = -10
        self.bite = -20
        self.backHand = -15
        self.trample = -25
        
    def getattack(self, attack):
        if attack == 1:
            return self.tackle
        elif attack == 2:
            return self.bite
        elif attack == 3:
            return self.backHand
        elif attack == 4:
            return self.trample
        
class DinoHealth:
    def __init__(self, max_health=100):
        self.max_health = max_health
        self.health = max_health
    def changeHealth(self, amount):
        self.health = min(self.max_health, max(0, self.health + amount))
    def getHealth(self):
        return self.health
    def isDefeated(self):
        return self.health <= 0

# power multiplies the damage of every move
DINO_STATS = {
    'images/BigBird.png': {'name': 'Big Bird', 'health': 100, 'power': 1.0},
    'images/ArmoredBird.png': {'name': 'Jakapil', 'health': 160, 'power': 0.85},
    'images/AttackBird.png': {'name': 'Psittacosaurus', 'health': 90, 'power': 1.3},
}

ENEMY_STATS = {
    'images/ladybugEnemy.png': {'name': 'Ladybug', 'health': 45, 'damage': 7},
    'images/lizardEnemy.png': {'name': 'Lizard', 'health': 60, 'damage': 10},
    'images/trikeEnemy.png': {'name': 'Trike', 'health': 80, 'damage': 13},
}

MOVE_NAMES = {1: 'Tackle', 2: 'Bite', 3: 'Backhand'}

HEAL_AFTER_WIN = 15

class Battle:
    def __init__(self, player_image, enemy_image, player_health):
        player = DINO_STATS[player_image]
        enemy = ENEMY_STATS[enemy_image]

        self.player_name = player['name']
        self.player_power = player['power']
        # Shared between fights so damage carries over
        self.player_health = player_health

        self.enemy_name = enemy['name']
        self.enemy_damage = enemy['damage']
        self.enemy_health = DinoHealth(enemy['health'])

        self.moves = attackMoves()
        self.message = f'A {self.enemy_name.lower()} wants to fight'
        # None while fighting, then 'won' or 'lost'
        self.result = None
        # True while waiting for the enemy to hit back
        self.enemy_turn = False

    def moveDamage(self, move):
        return round(-self.moves.getattack(move) * self.player_power)

    def playerAttack(self, move):
        if self.result or self.enemy_turn:
            return

        damage = self.moveDamage(move)
        self.enemy_health.changeHealth(-damage)
        if self.enemy_health.isDefeated():
            self.result = 'won'
            health_before = self.player_health.getHealth()
            self.player_health.changeHealth(HEAL_AFTER_WIN)
            healed = self.player_health.getHealth() - health_before
            self.message = f'{self.enemy_name} was defeated. {self.player_name} got {healed} HP back'
            return

        self.message = f'{self.player_name} used {MOVE_NAMES[move]} for {damage} damage'
        self.enemy_turn = True

    def enemyAttack(self):
        if not self.enemy_turn:
            return

        self.enemy_turn = False
        self.player_health.changeHealth(-self.enemy_damage)
        self.message = f'{self.enemy_name} hit back for {self.enemy_damage} damage'
        if self.player_health.isDefeated():
            self.result = 'lost'
            self.message = f'The {self.enemy_name.lower()} won this fight'