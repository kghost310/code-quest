import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { getWorlds, getMissions } from '../utils/api';

function Dashboard({ user }) {
  const navigate = useNavigate();
  const [worlds, setWorlds] = useState([]);
  const [missions, setMissions] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [worldsRes, missionsRes] = await Promise.all([
        getWorlds(),
        getMissions()
      ]);
      setWorlds(worldsRes.data);
      setMissions(missionsRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleWorldClick = (world) => {
    if (world.unlocked) {
      // Find first incomplete mission in this world
      const worldMissions = missions.filter(m => m.world_number === world.number);
      const nextMission = worldMissions.find(m => !m.completed) || worldMissions[0];
      if (nextMission) {
        navigate(`/mission/${nextMission.id}`);
      }
    }
  };

  if (loading) {
    return <div className="loading">🚀 Loading your adventure...</div>;
  }

  const completedCount = missions.filter(m => m.completed).length;
  const totalMissions = missions.length;
  const completionPercentage = Math.round((completedCount / totalMissions) * 100);

  return (
    <div className="dashboard">
      <div className="welcome-banner">
        <h1>Welcome back, {user?.username}! 🎮</h1>
        <p style={{ fontSize: '1.2rem', marginBottom: '1rem' }}>
          Ready to continue your coding adventure?
        </p>
        <div className="stats-container">
          <div className="stat-box">
            <h3>Level</h3>
            <p>{user?.level || 1} ⭐</p>
          </div>
          <div className="stat-box">
            <h3>XP</h3>
            <p>{user?.xp || 0} 💎</p>
          </div>
          <div className="stat-box">
            <h3>Coins</h3>
            <p>{user?.total_coins || 0} 🪙</p>
          </div>
          <div className="stat-box">
            <h3>Progress</h3>
            <p>{completionPercentage}% 📊</p>
          </div>
        </div>
      </div>

      <h2 style={{ color: 'white', marginBottom: '1.5rem', fontSize: '2rem' }}>
        🌍 Choose Your World!
      </h2>

      <div className="worlds-grid">
        {worlds.map((world) => (
          <div
            key={world.number}
            className={`world-card ${world.unlocked ? '' : 'locked'}`}
            onClick={() => handleWorldClick(world)}
          >
            <div className="world-emoji">{world.emoji}</div>
            <h3 className="world-title">{world.name}</h3>
            <p className="world-theme">{world.theme}</p>
            <div className="world-progress">
              <div
                className="world-progress-bar"
                style={{
                  width: `${(world.completed / world.total) * 100}%`
                }}
              >
                {world.completed}/{world.total}
              </div>
            </div>
            {!world.unlocked && (
              <p style={{ textAlign: 'center', marginTop: '1rem', color: '#999' }}>
                Complete previous world to unlock!
              </p>
            )}
          </div>
        ))}
      </div>

      {completedCount === 0 && (
        <div style={{
          background: 'white',
          padding: '2rem',
          borderRadius: '20px',
          textAlign: 'center',
          boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
        }}>
          <h2 style={{ fontSize: '2rem', marginBottom: '1rem' }}>
            🎯 Ready to Start?
          </h2>
          <p style={{ fontSize: '1.2rem', marginBottom: '1.5rem', color: '#666' }}>
            Begin your adventure in the Candy Kingdom! Learn Python while having fun! 🍭
          </p>
          <button
            className="btn btn-primary"
            style={{ fontSize: '1.3rem' }}
            onClick={() => handleWorldClick(worlds[0])}
          >
            🚀 Start First Mission!
          </button>
        </div>
      )}
    </div>
  );
}

export default Dashboard;
