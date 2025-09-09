import PropTypes from 'prop-types';
import Cell from './Cell';

const Board = ({ board, onCellClick, winningPieces }) => {
  return (
    <div className="board">
      {board.map((row, rowIndex) => (
        <div key={rowIndex} className="row">
          {row.map((cell, colIndex) => {
            const isWinningPiece =
              Array.isArray(winningPieces) &&
              winningPieces.some(
                ([winningRow, winningCol]) =>
                  winningRow === rowIndex && winningCol === colIndex
              );

            return (
              <Cell
                key={colIndex}
                value={cell}
                onClick={() => onCellClick(colIndex)}
                isWinningPiece={isWinningPiece}
              />
            );
          })}
        </div>
      ))}
    </div>
  );
};

Board.propTypes = {
  // 2D array: each cell can be whatever you're using (string/number/null/etc.)
  board: PropTypes.arrayOf(
    PropTypes.arrayOf(
      PropTypes.oneOfType([
        PropTypes.string,
        PropTypes.number,
        PropTypes.bool,
        PropTypes.object, // if you store richer data per cell
        PropTypes.oneOf([null]),
      ])
    )
  ).isRequired,

  // Called with the column index when a cell is clicked
  onCellClick: PropTypes.func.isRequired,

  // Array of [row, col] pairs that mark winning positions
  winningPieces: PropTypes.arrayOf(
    PropTypes.arrayOf(PropTypes.number) // [row, col]
  ),
};

Board.defaultProps = {
  winningPieces: [],
};

export default Board;
