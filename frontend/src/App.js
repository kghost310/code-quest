import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, Link } from 'react-router-dom';
import './App.css';

import Auth from './pages/Auth';
import Dashboard from './pages/Dashboard';
import Mission from './pages/Mission';
import Profile from './pages/Profile';

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [user, setUser] = useState(null);

  useEffect(() => {
    const storedUser = localStorage.getItem('user');
    if (storedUser) {
      setUser(JSON.parse(storedUser));
    }
  }, []);

  const handleLogin = (newToken, userData) => {
    localStorage.setItem('token', newToken);
    localStorage.setItem('user', JSON.stringify(userData));
    setToken(newToken);
    setUser(userData);
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setToken(null);
    setUser(null);
  };

  return (
    <Router>
      <div className="app">
        {token && (
          <nav className="nav">
            <div className="nav-logo">🚀 CODE QUEST</div>
            <div className="nav-links">
              <Link to="/dashboard">
                <button className="nav-button btn-primary">🏠 Home</button>
              </Link>
              <Link to="/profile">
                <button className="nav-button btn-success">👤 Profile</button>
              </Link>
              <button onClick={handleLogout} className="nav-button btn-danger">
                🚪 Logout
              </button>
            </div>
          </nav>
        )}

        <Routes>
          <Route
            path="/"
            element={
              token ? <Navigate to="/dashboard" /> : <Auth onLogin={handleLogin} />
            }
          />
          <Route
            path="/dashboard"
            element={
              token ? <Dashboard user={user} /> : <Navigate to="/" />
            }
          />
          <Route
            path="/mission/:missionId"
            element={
              token ? <Mission user={user} /> : <Navigate to="/" />
            }
          />
          <Route
            path="/profile"
            element={
              token ? <Profile user={user} /> : <Navigate to="/" />
            }
          />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
