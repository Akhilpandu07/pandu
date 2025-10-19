from flask import Flask, request, jsonify
from flask_cors import CORS
from collections import deque

app = Flask(__name__)
CORS(app)  # allows connection from HTML frontend

N = 8  # 8x8 chessboard

# Knight possible moves
moves = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N

def bfs_max_moves(start, end):
    visited = [[False]*N for _ in range(N)]
    queue = deque([(start[0], start[1], 0, [start])])  # (x, y, dist, path)
    visited[start[0]][start[1]] = True
    max_dist = 0
    best_path = []

    while queue:
        x, y, dist, path = queue.popleft()
        if (x, y) == tuple(end):
            if dist > max_dist:
                max_dist = dist
                best_path = path[:]
        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny) and not visited[nx][ny]:
                visited[nx][ny] = True
                queue.append((nx, ny, dist + 1, path + [(nx, ny)]))
    return max_dist, best_path

@app.route('/knight_max', methods=['POST'])
def knight_max():
    data = request.get_json()
    start = data.get('start')
    end = data.get('end')

    if not start or not end:
        return jsonify({'error': 'Missing start or end positions'}), 400

    max_moves, path = bfs_max_moves(start, end)
    return jsonify({'max_moves': max_moves, 'path': path})

if __name__ == '__main__':
    app.run(debug=True)
