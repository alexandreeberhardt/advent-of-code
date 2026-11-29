import sys
from pathlib import Path

def part1(lines):
    lines = padding(lines) 
    for line in lines :
        print(line)   
    score = 0
    print(lines)
    for i in range (1,len(lines)-1):
        for j in range (1,len(lines[1])-1):
            score+=check_seuil(lines, i, j, 4)
    for line in lines :
        print(line)
    return score, lines

def padding(lines) :
    n = len(lines[0])
    tab = []
    tab.append("."*(n+2))
    for ligne in lines:
        tab.append( "."+ligne+".")
    tab.append("."*(n+2))
    return tab

    
def check_seuil(tab, i, j, seuil):
    voisins = 0
    for k in range (-1,2):
        for l in range (-1,2):
            if (k!=0 or l!=0) and (tab[i+k][j+l] == "@" or tab[i+k][j+l] == "x"): voisins+=1
    if voisins < seuil :
        if tab[i][j]=="@":
            tab[i]=tab[i][:j]+"x"+tab[i][j+1:]
            return 1

    return 0


def part2(lines):
    score = 0
    score_add =1
    while score_add !=0 :
        score_add, lines = part1(lines)
        for line in lines :
            line.replace(".","x")
        score+=score_add


    return score


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "input"
    data = (Path(__file__).parent / f"{name}.txt").read_text()
    lines = data.splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))
