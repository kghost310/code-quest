import React, { useState, useEffect } from 'react';
import { getProfile } from '../utils/api';

function Profile({ user }) {
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchProfile();
  }, []);

  const fetchProfile = async () => {
    try {
      const response = await getProfile();
      setProfile(response.data);
    } catch (error) {
      console.error('Error fetching profile:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">⏳ Loading your profile...</div>;
  }

  return (
    <div className="dashboard">
      <div className="welcome-banner">
        <h1>{user?.avatar} {user?.username}</h1>
        <p style={{ fontSize: '1.3rem' }}>Level {profile?.user?.level} Coder</p>
      </div>

      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))',
        gap: '2rem'
      }}>
        {/* Stats Card */}
        <div style={{
          background: 'white',
          borderRadius: '20px',
          padding: '2rem',
          boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
        }}>
          <h2 style={{ marginBottom: '1.5rem', color: '#333' }}>📊 Your Stats</h2>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div style={{
              background: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
              padding: '1rem',
              borderRadius: '15px',
              color: 'white'
            }}>
              <h3 style={{ fontSize: '0.9rem' }}>Experience Points</h3>
              <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>{profile?.user?.xp} XP 💎</p>
            </div>
            <div style={{
              background: 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
              padding: '1rem',
              borderRadius: '15px',
              color: 'white'
            }}>
              <h3 style={{ fontSize: '0.9rem' }}>Total Coins</h3>
              <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>{profile?.user?.total_coins} 🪙</p>
            </div>
            <div style={{
              background: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
              padding: '1rem',
              borderRadius: '15px',
              color: 'white'
            }}>
              <h3 style={{ fontSize: '0.9rem' }}>Current Level</h3>
              <p style={{ fontSize: '2rem', fontWeight: 'bold' }}>Level {profile?.user?.level} ⭐</p>
            </div>
          </div>
        </div>

        {/* Progress Card */}
        <div style={{
          background: 'white',
          borderRadius: '20px',
          padding: '2rem',
          boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
        }}>
          <h2 style={{ marginBottom: '1.5rem', color: '#333' }}>🎯 Your Progress</h2>
          <div style={{
            background: '#f0f0f0',
            padding: '1.5rem',
            borderRadius: '15px',
            marginBottom: '1rem'
          }}>
            <h3 style={{ marginBottom: '0.5rem' }}>Missions Completed</h3>
            <p style={{ fontSize: '2rem', color: '#333' }}>
              {profile?.stats?.completed_missions} / {profile?.stats?.total_missions}
            </p>
            <div style={{
              background: '#e0e0e0',
              height: '20px',
              borderRadius: '10px',
              overflow: 'hidden',
              marginTop: '1rem'
            }}>
              <div style={{
                background: 'linear-gradient(90deg, #43e97b 0%, #38f9d7 100%)',
                height: '100%',
                width: `${profile?.stats?.completion_percentage || 0}%`,
                transition: 'width 0.5s'
              }}></div>
            </div>
            <p style={{ textAlign: 'center', marginTop: '0.5rem', color: '#666' }}>
              {profile?.stats?.completion_percentage}% Complete
            </p>
          </div>

          <div style={{
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            padding: '1.5rem',
            borderRadius: '15px'
          }}>
            <h3>Current World</h3>
            <p style={{ fontSize: '1.5rem', marginTop: '0.5rem' }}>
              {profile?.user?.current_world === 1 && '🍭 Candy Kingdom'}
              {profile?.user?.current_world === 2 && '🦕 Dino Island'}
              {profile?.user?.current_world === 3 && '🚀 Space Station'}
              {profile?.user?.current_world === 4 && '🏰 Magic Castle'}
            </p>
          </div>
        </div>

        {/* Achievements Card */}
        <div style={{
          background: 'white',
          borderRadius: '20px',
          padding: '2rem',
          boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
        }}>
          <h2 style={{ marginBottom: '1.5rem', color: '#333' }}>🏆 Achievements</h2>
          {profile?.user?.achievements && profile.user.achievements.length > 0 ? (
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
              {profile.user.achievements.map((achievement, index) => (
                <div key={index} style={{
                  background: 'linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%)',
                  padding: '1rem',
                  borderRadius: '15px',
                  fontSize: '1.1rem'
                }}>
                  {achievement}
                </div>
              ))}
            </div>
          ) : (
            <div style={{
              textAlign: 'center',
              padding: '2rem',
              color: '#999'
            }}>
              <p style={{ fontSize: '3rem' }}>🎯</p>
              <p>Complete missions to unlock achievements!</p>
            </div>
          )}
        </div>
      </div>

      {/* Motivational Message */}
      <div style={{
        background: 'white',
        borderRadius: '20px',
        padding: '2rem',
        marginTop: '2rem',
        textAlign: 'center',
        boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)'
      }}>
        <h2 style={{ fontSize: '2rem', marginBottom: '1rem' }}>
          {profile?.stats?.completion_percentage === 0 && "🚀 Your adventure awaits!"}
          {profile?.stats?.completion_percentage > 0 && profile?.stats?.completion_percentage < 25 && "🌟 Great start! Keep going!"}
          {profile?.stats?.completion_percentage >= 25 && profile?.stats?.completion_percentage < 50 && "💪 You're doing amazing!"}
          {profile?.stats?.completion_percentage >= 50 && profile?.stats?.completion_percentage < 75 && "🔥 You're on fire!"}
          {profile?.stats?.completion_percentage >= 75 && profile?.stats?.completion_percentage < 100 && "🏆 Almost there, champion!"}
          {profile?.stats?.completion_percentage === 100 && "👑 You're a coding master!"}
        </h2>
        <p style={{ fontSize: '1.2rem', color: '#666' }}>
          {profile?.stats?.completion_percentage < 100
            ? "Keep learning and coding to unlock new worlds and achievements!"
            : "Congratulations! You've completed all missions! 🎉"}
        </p>
      </div>
    </div>
  );
}

export default Profile;
