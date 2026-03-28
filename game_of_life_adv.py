#!/usr/bin/env python3
"""Conway's Game of Life with pattern library."""
import sys
PATTERNS={"glider":[(0,1),(1,2),(2,0),(2,1),(2,2)],
          "blinker":[(1,0),(1,1),(1,2)],
          "block":[(0,0),(0,1),(1,0),(1,1)],
          "beacon":[(0,0),(0,1),(1,0),(2,3),(3,2),(3,3)],
          "rpentomino":[(0,1),(0,2),(1,0),(1,1),(2,1)],
          "gosper_gun":[(0,24),(1,22),(1,24),(2,12),(2,13),(2,20),(2,21),(2,34),(2,35),(3,11),(3,15),(3,20),(3,21),(3,34),(3,35),(4,0),(4,1),(4,10),(4,16),(4,20),(4,21),(5,0),(5,1),(5,10),(5,14),(5,16),(5,17),(5,22),(5,24),(6,10),(6,16),(6,24),(7,11),(7,15),(8,12),(8,13)]}
def step(cells):
    neighbors={}
    for r,c in cells:
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr or dc: neighbors[(r+dr,c+dc)]=neighbors.get((r+dr,c+dc),0)+1
    return {pos for pos,n in neighbors.items() if n==3 or (n==2 and pos in cells)}
def display(cells,rows=20,cols=40):
    minr=min(r for r,c in cells) if cells else 0
    minc=min(c for r,c in cells) if cells else 0
    for r in range(rows):
        print(''.join('█' if (r+minr,c+minc) in cells else '·' for c in range(cols)))
def main():
    if "--demo" in sys.argv:
        pat=sys.argv[2] if len(sys.argv)>2 else "rpentomino"
        cells=set(PATTERNS.get(pat,PATTERNS["glider"]))
        gens=int(sys.argv[3]) if len(sys.argv)>3 else 50
        print(f"Pattern: {pat}, {gens} generations")
        for g in range(gens): cells=step(cells)
        print(f"Population: {len(cells)}")
        display(cells)
    else:
        print(f"Available: {', '.join(PATTERNS.keys())}")
        print("Usage: game_of_life_adv.py --demo [pattern] [generations]")
if __name__=="__main__": main()
