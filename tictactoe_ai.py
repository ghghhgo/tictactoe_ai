# 틱택토 AI: 미니맥스 vs 알파-베타 가지치기 탐색 노드 수 비교
import time

WIN_LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for a, c, d in WIN_LINES:
        if b[a] != ' ' and b[a] == b[c] == b[d]:
            return b[a]
    return None

def full(b):
    return ' ' not in b

# ---------- 1. 미니맥스 ----------
nodes = 0
def minimax(b, is_max):
    global nodes
    nodes += 1
    w = winner(b)
    if w == 'O': return 1      # AI 승
    if w == 'X': return -1     # 사람 승
    if full(b): return 0       # 무승부
    best = -2 if is_max else 2
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O' if is_max else 'X'
            s = minimax(b, not is_max)
            b[i] = ' '
            best = max(best, s) if is_max else min(best, s)
    return best

# ---------- 2. 알파-베타 가지치기 ----------
def alphabeta(b, is_max, alpha, beta):
    global nodes
    nodes += 1
    w = winner(b)
    if w == 'O': return 1
    if w == 'X': return -1
    if full(b): return 0
    if is_max:
        best = -2
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                best = max(best, alphabeta(b, False, alpha, beta))
                b[i] = ' '
                alpha = max(alpha, best)
                if alpha >= beta:   # 더 볼 필요 없음 → 가지치기
                    break
        return best
    else:
        best = 2
        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                best = min(best, alphabeta(b, True, alpha, beta))
                b[i] = ' '
                beta = min(beta, best)
                if alpha >= beta:
                    break
        return best

# ---------- 실험: 빈 판에서 탐색 노드 수 비교 ----------
def experiment():
    global nodes
    print("=== 빈 판에서 전체 게임 트리 탐색 ===")
    for name, fn in [("미니맥스", lambda b: minimax(b, True)),
                     ("알파-베타", lambda b: alphabeta(b, True, -2, 2))]:
        nodes = 0
        b = [' '] * 9
        t = time.time()
        result = fn(b)
        print(f"{name:6s} | 결과값 {result:2d} | 탐색 노드 {nodes:7d}개 | {time.time()-t:.3f}초")

# ---------- AI와 대결 ----------
def best_move(b):
    best, move = -2, None
    for i in range(9):
        if b[i] == ' ':
            b[i] = 'O'
            s = alphabeta(b, False, -2, 2)
            b[i] = ' '
            if s > best:
                best, move = s, i
    return move

def show(b):
    for r in range(3):
        print(' ' + ' | '.join(b[r*3:r*3+3]))
        if r < 2: print('---+---+---')

def play():
    b = [' '] * 9
    print("\n=== AI와 대결 (당신: X, 칸 번호 1~9) ===")
    while True:
        show(b)
        m = int(input("둘 칸 번호: ")) - 1
        if m < 0 or m > 8 or b[m] != ' ':
            print("그 칸에는 둘 수 없어요."); continue
        b[m] = 'X'
        if winner(b) or full(b): break
        b[best_move(b)] = 'O'
        if winner(b) or full(b): break
    show(b)
    w = winner(b)
    print("무승부!" if not w else ("당신 승!" if w == 'X' else "AI 승!"))

if __name__ == "__main__":
    experiment()
    if input("\nAI와 대결할까요? (y/n): ").lower() == 'y':
        play()
