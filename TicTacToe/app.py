from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

board = [''] * 9
winner = None
winning_line = []

def check_winner():
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] != '':
            return board[a], [a, b, c]
    return None, []

@app.route('/move', methods=['POST'])
def move():
    global board, winner, winning_line
    data = request.get_json()
    index = data['index']
    player = data['player']

    if board[index] == '' and not winner:
        board[index] = player
        winner, winning_line = check_winner()
        message = f"{player} 的回合" if not winner else f"{winner} 獲勝！"
    else:
        message = "無效的移動"

    return jsonify({
        'board': board,
        'winner': winner,
        'winningLine': winning_line,
        'message': message
    })

@app.route('/reset', methods=['POST'])
def reset():
    global board, winner, winning_line
    board = [''] * 9
    winner = None
    winning_line = []
    return jsonify({
        'board': board,
        'winner': None,
        'winningLine': [],
        'message': '遊戲已重置'
    })

if __name__ == '__main__':
    app.run(debug=True)