import sqlite3
import random
import data 

class Player:
    def __init__(self, id_):
        self.id = id_
        self.name = name
        self.stats = data.base_stats
        self.inventory = {}

    def load(self):
        with sqlite3.connect("players-data.db") as conn:
            cur = conn.cursor()

            cur.execute(f'''
                SELECT (pl-d.name, pl-st.title, pl-st.value, pl-inv.title, pl-inv.data) 
                FROM player-data as pl-d,
                    player-stats as pl-st, 
                    player-inventory as pl-inv
                WHERE pl-d.id == {self.id} 
                    and pl-st.player-id == {self.id}
                    and pl-inv.player-id == {self.id}
            ''')

            data = cur.fetchall()
            #forming dicts
            stats = {data[1][i]: int(data[2][i]) for i in range(len(data[1]))}
            inv = {data[3][i]: data[4][i] for i in range(len(data[4]))}
            
            self.name = data[0]
            self.inventory = inv
            self.stats = stats

            conn.commit()

    def save(self):
        with sqlite3.connect("player-data.db") as conn:
            cur = conn.cursor()

            stats = self.stats.items()
            inv = self.inventory.items()
            
            cur.execute(f'''
                SELECT (name, stats, inventory) FROM player-data
            ''')

            if cur.fetchall():
                cur.execute(f'''
                    UPDATE player-data
                    FROM stats = {stats}, inventory = {inv}
                    WHERE name = {self.name}
                ''')
                for i in range(len(inv)):
                    cur.execute
            else:
                cur.execute(f'''
                    INSERT INTO player-data (name)
                    SET name = {self.name}
                ''')
                for i in range(len(stats)):
                    cur.execute('''
                        INSERT INTO player-stats (player-id, title, value)
                        SET player-id = {self.id}, title = {stats[i][0]}, value = {stats[i][1]}
                    ''')
                for i in range(len(inv)):
                    cur.execute(f'''
                        INSERT INTO players-inventory (title, data)
                        SET player-id = {self.id}, title = {inv[i][0]}, data = {inv[i][1]}
                    ''')

            conn.commit()

    def do_step(self):
        with open("log.txt", "a") as file:
            discr = input("Describe step: ")
            state = input("Choose state: ")

            luck_v = random.randint(1, 20)
            luck_v = luck_v + self.stats[state]
            print(f"Fall out: {luck_v} \n")

            lines = "\n".join((discr, state, str(luck_v)))
            
            file.write(f"{self.name} is doing step: \n")
            file.write(lines)
            file.write("\n")

    def change_stat(self, stat):
        i = self.stats.find(stat[0])
        add = input(f"{stat[0]} ({stat[1]}): ")
        if '-' in add:
            add = add.remove('-')
        add = int(add)
        
        self.stats[i] = self.stats[i+1] + add
