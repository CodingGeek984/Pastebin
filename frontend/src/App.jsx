import './App.css';
import { BrowserRouter, Routes, Route } from 'react-router-dom';

import Navbar from './components/Navbar';
import Home from './pages/Home';
import MyPastes from './pages/MyPastes';
import Create from './pages/Create';
import PasteDetails from './pages/Paste-Details';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import Profile from './pages/Profile';
import Search from './pages/Search';

function App() {

  return (
    
    <BrowserRouter>
      <Navbar/>

      <Routes>

        <Route path='/' element={<Home/>} />
        <Route path='/pastes' element={<MyPastes/>} />
        <Route path='/my-pastes' element={<MyPastes onlyMine/>} />
        <Route path='/create' element={<Create/>} />
        <Route path='/new-paste' element={<Create/>} />
        <Route path='/pastes/:id' element={<PasteDetails/>} />
        <Route path='/login' element={<Login/>} />
        <Route path='/register' element={<Register/>} />
        <Route path='/signup' element={<Register/>} />
        <Route path='/dashboard' element={<Dashboard/>} />
        <Route path='/profile' element={<Profile/>} />
        <Route path='/search' element={<Search/>} />

      </Routes>

    </BrowserRouter>
    
  );
};

export default App;
