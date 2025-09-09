const Cell = ({ value, onClick, isWinningPiece }) => {
  const cellClassName = `cell${value !== 0 ? (value === 1 ? ' red' : ' yellow') : ' empty'}${isWinningPiece ? '-winning'  : ''}`;
  return (
    <div className={cellClassName} onClick={onClick}></div>
  );
};

export default Cell;