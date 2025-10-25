# Game Score Tracker
# Azhi Amin
# 25/10/2025
# OCR AS Computer Science

import sys
import os
os.chdir(os.path.dirname(__file__))

#Reads file 'score.txt' and returns a 2D list (matrix) of the data.
def readFile():
    try:
        scoreTable = []
        with open("score.txt","r") as file:
            for line in file:
                statLine = line.strip().split()
                statLine[0] = statLine[0][:-1]
                statLine[1] = statLine[1][:-1]
                scoreTable.append(statLine)
        return scoreTable
    except Exception as e:
        print("Error occurred:",e)

#Finds the rows of the matrix where the string in the games column (column of index 1) is the same as variable 'game'. Stores players and scores in two separate and independent lists. Highscore found by linear search and comparison to the current 'highscore'. Returns the list of players, and the highscore, in a 2D list.
def viewStats(table,game):
    try:
        players = []
        scores = []
        highscore = None
        for i in range(0,len(table)):
            if table[i][1] == game:
                players.append(table[i][0])
                scores.append(table[i][2])
        if players != [] and scores != []:
            highscore = scores[0]
            for i in scores:
                if highscore < i:
                    highscore = i
        else:
            print("The game you wanted the stats for does not exist.")
            quit()
        return [players,highscore]
    except Exception as e:
        print("Error occurred:",e)

#Executes the function readFile(), and displays a 2D matrix of the data. Then, prompts the user to input a game they want to look at the stats for. Then executes the function viewStats(table,game). Outputs the players of that game, and the highscore.
def main():
    try:
        table = None
        game = None
        table = readFile()
        for line in table:
            print(line)
        game = str(input("\nWhat game's stats would you like to view? "))
        stats = viewStats(table,game)
        players = " and ".join(stats[0])
        highscore = stats[1]
        print(f"\nThe player(s) that play {game} are {players}.")
        print(f"The highscore for {game} is {highscore}.")
    except Exception as e:
        print("Error occurred:",e)

#program starts here
if (__name__ == "__main__"):
    main()
