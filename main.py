import player
import logic
import data

pls = {}
for pl in data.base_players_l:
    pls[pl] = player.Player(pl)

with open("log.txt", "w") as file: pass

with sqlite3.connect("player-data.db") as conn:
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS player-data (id INT PRIMARY KEY NOT NULL, name CHAR, stats VARCHAR(60), inventory TEXT)
        CREATE TABLE IF NOT EXISTS player-stats (player-id INT, title CHAR, value INT,
            FOREIGN KEY (player-id) REFERENCES
                player-data (id)
            )
    ''')

    conn.commit()

while True:
    try:
        comm = logic.format(input("> "))
        if comm[0] == "exit":
            break
        
        data.actions[comm[0]](comm[1].execute(comm[2])
    except KeyError:
        print("Action/player don't exists \n")

for pl in pls.values():
    pl.save()
