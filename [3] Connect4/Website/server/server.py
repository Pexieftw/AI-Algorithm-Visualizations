from flask import Flask, render_template
from flask_socketio import SocketIO
from flask_cors import CORS
from utils.play import Play

app = Flask(__name__)
socketio = SocketIO(
    app,
    cors_allowed_origins=["http://localhost:5173", "http://127.0.0.1:5173"]
)


CORS(app, resources={r"/*": {"origins": ["http://localhost:5173", "http://127.0.0.1:5173"]}})

@socketio.on('connect')
def handle_connect():
	print('Client connected')

@socketio.on('disconnect')
def handle_disconnect():
	print('Client disconnected')

@socketio.on('update_board')
def handle_update_board(data):
	board = data.get('board')
	currentPlayer = data.get('currentPlayer')
	game = Play(board, currentPlayer)
	if (currentPlayer == 1):
		game.computerTurn(currentPlayer, 2, 1)
	else:
		game.computerTurn(currentPlayer, 1, 2)

	json_data = {'board': game.connect_four_board.board}
	socketio.emit('update_board', json_data, room=None)

if __name__ == '__main__':
	socketio.run(app, debug=True)
