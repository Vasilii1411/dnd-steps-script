import data
import sqlite3

def do_steps(players):
    for player in players:
        player.do_step()

def format(comm):
    comm = comm.split()
    return (comm[0], comm[1], comm[2:])


