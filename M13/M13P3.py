# M13P3 - Load players and batting averages from a file into a dictionary
def display_players(players):
    print(f"{'Player':<12}{'Average':>8}")
    print("-" * 20)
    for name in players:
        print(f"{name:<12}{players[name]:>8.3f}")


players = {}

player_file = open("players.txt", "r")
name = player_file.readline().rstrip("\n")
while name != "":
    average = float(player_file.readline().rstrip("\n"))
    players[name] = average
    name = player_file.readline().rstrip("\n")
player_file.close()

display_players(players)
