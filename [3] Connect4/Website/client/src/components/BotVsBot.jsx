import { useState, useEffect, useCallback, useMemo } from 'react';
import Board from './Board';
import Cell from './Cell';
import io from 'socket.io-client';

import MenuIcon from '../assets/MenuIcon.svg';
import RestartIcon from '../assets/RestartIcon.svg';

const BotVsBot = ({ setPage }) => {
  const [board, setBoard] = useState(Array.from({ length: 6 }, () => Array(7).fill(0)));
  const [webSocket, setWebSocket] = useState(null);
  const [currentPlayer, setCurrentPlayer] = useState(1);
  const [isEmpty, setIsEmpty] = useState(true);
  const [winningPieces, setWinningPieces] = useState([]);

  // Mount-only socket setup (no reference to webSocket inside to satisfy exhaustive-deps)
  useEffect(() => {
    const socket = io('http://localhost:5000');

    socket.on('update_board', (data) => {
      console.log('Received updated board:', data.board);
      setBoard(data.board);
      setIsEmpty(false);
    });

    setWebSocket(socket);

    return () => {
      socket.disconnect();
    };
  }, []);

  const handleRestart = () => {
    setBoard(Array.from({ length: 6 }, () => Array(7).fill(0)));
    setCurrentPlayer(1);
    setWinningPieces([]);
    setIsEmpty(true);
  };

  // Stable helpers so we can safely include them in deps
  const win = useCallback(
    (piece) => {
      // Horizontal
      for (let row = 0; row < 6; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row][col + 1] === piece &&
            board[row][col + 2] === piece &&
            board[row][col + 3] === piece
          ) {
            return true;
          }
        }
      }
      // Vertical
      for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 7; col++) {
          if (
            board[row][col] === piece &&
            board[row + 1][col] === piece &&
            board[row + 2][col] === piece &&
            board[row + 3][col] === piece
          ) {
            return true;
          }
        }
      }
      // Diagonal down-right
      for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row + 1][col + 1] === piece &&
            board[row + 2][col + 2] === piece &&
            board[row + 3][col + 3] === piece
          ) {
            return true;
          }
        }
      }
      // Diagonal up-right
      for (let row = 3; row < 6; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row - 1][col + 1] === piece &&
            board[row - 2][col + 2] === piece &&
            board[row - 3][col + 3] === piece
          ) {
            return true;
          }
        }
      }
      return false;
    },
    [board]
  );

  const getWinningPieces = useCallback(
    (piece) => {
      // Horizontal
      for (let row = 0; row < 6; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row][col + 1] === piece &&
            board[row][col + 2] === piece &&
            board[row][col + 3] === piece
          ) {
            return [
              [row, col],
              [row, col + 1],
              [row, col + 2],
              [row, col + 3],
            ];
          }
        }
      }
      // Vertical
      for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 7; col++) {
          if (
            board[row][col] === piece &&
            board[row + 1][col] === piece &&
            board[row + 2][col] === piece &&
            board[row + 3][col] === piece
          ) {
            return [
              [row, col],
              [row + 1, col],
              [row + 2, col],
              [row + 3, col],
            ];
          }
        }
      }
      // Diagonal down-right
      for (let row = 0; row < 3; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row + 1][col + 1] === piece &&
            board[row + 2][col + 2] === piece &&
            board[row + 3][col + 3] === piece
          ) {
            return [
              [row, col],
              [row + 1, col + 1],
              [row + 2, col + 2],
              [row + 3, col + 3],
            ];
          }
        }
      }
      // Diagonal up-right
      for (let row = 3; row < 6; row++) {
        for (let col = 0; col < 4; col++) {
          if (
            board[row][col] === piece &&
            board[row - 1][col + 1] === piece &&
            board[row - 2][col + 2] === piece &&
            board[row - 3][col + 3] === piece
          ) {
            return [
              [row, col],
              [row - 1, col + 1],
              [row - 2, col + 2],
              [row - 3, col + 3],
            ];
          }
        }
      }
      return [];
    },
    [board]
  );

  const isGameOver = useMemo(
    () => win(1) || win(2) || !board.some((row) => row.includes(0)),
    [board, win]
  );

  // Emit board updates whenever board/currentPlayer changes (and socket is ready)
  useEffect(() => {
    if (webSocket) {
      webSocket.emit('update_board', { board, currentPlayer });
    }
  }, [board, currentPlayer, webSocket]);

  // Turn management + winning pieces extraction
  useEffect(() => {
    if (isEmpty) return;

    if (isGameOver) {
      if (win(1)) setWinningPieces(getWinningPieces(1));
      else if (win(2)) setWinningPieces(getWinningPieces(2));
      return;
    }

    setCurrentPlayer((p) => (p === 1 ? 2 : 1));
  }, [board, isEmpty, isGameOver, win, getWinningPieces]);

  return (
    <>
      <div className="game">
        <div className="buttons">
          <button onClick={() => setPage('Menu')}>
            <div className="buttonInfo">
              <img src={MenuIcon} width="50" height="50" alt="Menu" />
              <h3>Menu</h3>
            </div>
          </button>
          <button onClick={handleRestart}>
            <div className="buttonInfo">
              <img src={RestartIcon} width="50" height="50" alt="Restart" />
              <h3>Restart</h3>
            </div>
          </button>
        </div>
        <div className="currentPlayer">
          <Cell value={1} onClick={null} />
          <div className={`triangle ${currentPlayer === 1 ? '' : 'flipped'}`}></div>
          <Cell value={2} onClick={null} />
        </div>

        {/* Pass a no-op onCellClick so Board's Cell onClick handler is safe */}
        <Board board={board} winningPieces={winningPieces} onCellClick={() => {}} />

        {isGameOver && (
          <div className="gameState">
            <h2>{win(1) ? 'Bot 1 Won!' : win(2) ? 'Bot 2 Won!' : 'Tie!'}</h2>
          </div>
        )}
      </div>
    </>
  );
};

export default BotVsBot;
