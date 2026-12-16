"""01-A 研究用境界盤面の独立検算。02のゲーム本体試験ではない。"""
import json
from pathlib import Path
p = Path(__file__).with_name('edge-fixtures.json')
doc = json.loads(p.read_text(encoding='utf-8'))
score_chain = {1:0, 2:8, 3:16, 4:32, 5:64}
pass_count = 0
for case in doc['cases']:
    width, height = 6, 12
    rows = ['......'] * (height - len(case['bottom_up'])) + list(reversed(case['bottom_up']))
    board = {(x,y): c for y,row in enumerate(rows) for x,c in enumerate(row) if c != '.'}
    steps = []
    for chain in range(1,6):
        unseen = set(board)
        matches = []
        while unseen:
            first = unseen.pop()
            color = board[first]
            group = {first}
            pending = [first]
            while pending:
                x,y = pending.pop()
                for pos in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if pos in unseen and board[pos] == color:
                        unseen.remove(pos)
                        pending.append(pos)
                        group.add(pos)
            if len(group) >= 4:
                matches.append((color,group))
        if not matches:
            break
        colors = {}
        for color,group in matches:
            colors[color] = colors.get(color,0) + len(group)
            for pos in group:
                board.pop(pos)
        n = sum(colors.values())
        conn = sum(0 if len(group)==4 else 10 if len(group)>=11 else len(group)-3
                   for _,group in matches)
        color_bonus = {1:0,2:3,3:6,4:12,5:24}[len(colors)]
        points = n*10*max(1,score_chain[chain]+conn+color_bonus)
        steps.append({'chain':chain, 'colors':dict(sorted(colors.items())),
                      'removed':n, 'score':points})
        gravity={}
        for x in range(width):
            col=[board[(x,y)] for y in range(height-1,-1,-1) if (x,y) in board]
            for i,c in enumerate(col):
                gravity[(x,height-1-i)]=c
        board=gravity
    n=len(case['expected']['bottom_after'])
    observed={
        'chain_steps':steps,
        'total_removed':sum(x['removed'] for x in steps),
        'remaining':len(board),
        'tsu_style_score_candidate':sum(x['score'] for x in steps),
        'bottom_after':[''.join(board.get((x,y),'.') for x in range(width))
                        for y in range(height-1,height-n-1,-1)]
    }
    assert observed == case['expected'], f"{case['id']} mismatch {observed}"
    pass_count += 1
print(f'PASS {pass_count}/{len(doc["cases"])} independently by Python; game-engine tests: 0')
