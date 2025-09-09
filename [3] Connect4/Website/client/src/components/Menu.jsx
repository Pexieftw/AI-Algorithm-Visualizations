const Menu = ({ setPage }) => {
  return (
    <div className="menu">
      <button onClick={() => setPage('PlayerVsBot')}>Player vs Bot</button>
      <button onClick={() => setPage('BotVsBot')}>Bot vs Bot</button>
    </div>
  );
};	

export default Menu;