class Results:
    def __init__(self, victories, draws, losses):
        self.victories = victories
        self.draws = draws
        self.losses = losses

class Football(Results):


    def number_of_wins(self):
        return f"Футбольных побед: {self.victories}"
    
    def numbers_of_draws(self):
        return f"Футбольных ничьих: {self.draws}"

    def numbers_of_losses(self):
        return f"Футбольных поражений: {self.losses}"

    def total_points(self):
        return f"Общее количество очков: {(self.victories + self.draws)*3}"

class Hockey(Results):

    def number_of_wins(self):
        return f"Хоккейных побед: {self.victories}"
    
    def numbers_of_draws(self):
        return f"Хоккейных ничьих: {self.draws}"

    def numbers_of_losses(self):
        return f"Хоккейных поражений: {self.losses}"

    def total_points(self):
        return f"Общее количество очков: {(self.victories + self.draws)*2}"


football_team = Football(2,2,2)
hockey_team = Hockey(2,2,2)

for team in (football_team, hockey_team):
    print(team.number_of_wins())
    print(team.numbers_of_draws())
    print(team.numbers_of_losses())
    print(team.total_points())
