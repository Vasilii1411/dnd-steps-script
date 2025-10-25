import data
import player


class Command:
    def __init__(self, *, player):
        self.player = player

    def execute(self):
        pass


class ChangeStatsCommand(Command):
    def execute(self):
        try:
            stats = ", ".join(self.player.stats)
            print(f"{self.player.name}: ({stats}))")

            data = input("Stats for changing: ")
            if data == "all":
                data = self.player.stats
            for stat in data:
                self.player.change_stat(stat)
        except KeyError:
            print("Some stats don't exist \n")


class DoStepCommand(Command):
    def execute(self):
        self.player.do_step()
