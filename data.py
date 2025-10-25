import actions

base_stats = {
    "dexterity": 5,
    "strength": 5,
    "intellect": 5,
    "luck": 1,
}

base_players_l = (
    "Zhuzh",
    "Nefela",
    "Makaron",
    "Balret",
)

actions = {
    "change-stats": actions.ChangeStatsCommand,
    "do-step": actions.DoStepCommand,
}
