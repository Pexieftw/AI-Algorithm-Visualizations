import { useState } from 'react'
import './css/App.css'
import PlayerVsBot from './components/PlayerVsBot';
import BotVsBot from './components/BotVsBot';
import Menu from './components/Menu';

function App() {
  const [page, setPage] = useState('Menu');

  return (
    <div className="App">
      <h1>Connect 4</h1>
      {page === 'Menu' && <Menu setPage={setPage} />}
      {page === 'PlayerVsBot' && <PlayerVsBot setPage={setPage} />}
      {page === 'BotVsBot' && <BotVsBot setPage={setPage} />}
    </div>
  );
}


export default App
