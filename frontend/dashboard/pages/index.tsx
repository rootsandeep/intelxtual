import { useEffect, useState } from "react";
import Layout from "../components/Layout";
import StatCard from "../components/StatCard";
import api from "../lib/api";
import { motion } from "framer-motion";
import dynamic from 'next/dynamic';

const DashboardChart = dynamic(() => import('../components/DashboardChart'), { ssr: false });

// Types
interface Analysis {
  sentiment_score: number;
  sentiment_label: string;
  is_crisis: boolean;
}

interface Post {
  id: number;
  platform: string;
  content: string;
  author: string;
  published_at: string;
  likes_count: number;
  analysis: Analysis;
}

export default function Home() {
  const [posts, setPosts] = useState<Post[]>([]);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    mentions: 0,
    sentiment: 0,
    crisis: 0,
    reach: 0,
    chartData: [] as any[]
  });
  const [searchQuery, setSearchQuery] = useState("");
  const [isSearching, setIsSearching] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const handleSearch = async () => {
    if (!searchQuery.trim()) return;

    setIsSearching(true);
    try {
      // Trigger collection for all platforms with query
      await api.post('/api/collect/', {
        platform: 'all',
        query: searchQuery
      });

      // Wait a bit for tasks to start/finish (simple approach)
      setTimeout(() => {
        fetchData();
        setIsSearching(false);
      }, 5000);

    } catch (err) {
      console.error("Failed to trigger search", err);
      setIsSearching(false);
    }
  };

  const fetchData = async () => {
    try {
      const res = await api.get('/api/posts/');
      const data: Post[] = res.data;
      setPosts(data);

      // Calculate stats from real data
      const totalMentions = data.length;
      const avgSentiment = data.reduce((acc, curr) => acc + (curr.analysis?.sentiment_score || 0), 0) / (totalMentions || 1);
      const crisisCount = data.filter(p => p.analysis?.is_crisis).length;
      const totalReach = data.reduce((acc, curr) => acc + (curr.likes_count || 0), 0); // Using likes as proxy for reach

      // Process data for chart (count posts per day for the last 7 days)
      const last7Days = [...Array(7)].map((_, i) => {
        const d = new Date();
        d.setDate(d.getDate() - i);
        return d.toISOString().split('T')[0];
      }).reverse();

      const chartData = last7Days.map(date => {
        const count = data.filter(p => p.published_at.startsWith(date)).length;
        const dayName = new Date(date).toLocaleDateString('en-US', { weekday: 'short' });
        return { name: dayName, value: count };
      });

      setStats({
        mentions: totalMentions,
        sentiment: avgSentiment,
        crisis: crisisCount,
        reach: totalReach,
        chartData: chartData
      });
    } catch (err) {
      console.error("Failed to fetch posts", err);
    } finally {
      setLoading(false);
    }
  };

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1
      }
    }
  };

  const itemVariants = {
    hidden: { y: 20, opacity: 0 },
    visible: {
      y: 0,
      opacity: 1,
      transition: { type: "spring" as const, stiffness: 100 }
    }
  };

  return (
    <Layout>
      <motion.div
        initial="hidden"
        animate="visible"
        variants={containerVariants}
      >
        <div style={{ marginBottom: '2rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '1rem' }}>
          <div>
            <motion.h1
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.5 }}
            >
              Dashboard Overview
            </motion.h1>
            <p>Real-time insights across all your social channels.</p>
          </div>

          <div style={{ display: 'flex', gap: '10px' }}>
            <input
              type="text"
              placeholder="Search topic (e.g. 'Bitcoin')"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              style={{
                padding: '10px 16px',
                borderRadius: '8px',
                border: '1px solid rgba(255,255,255,0.1)',
                background: 'rgba(255,255,255,0.05)',
                color: '#fff',
                outline: 'none',
                minWidth: '250px'
              }}
            />
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="glass-btn"
              onClick={handleSearch}
              disabled={isSearching}
              style={{ background: isSearching ? 'rgba(56, 189, 248, 0.2)' : undefined }}
            >
              {isSearching ? 'Searching...' : 'Search 🔍'}
            </motion.button>
            <motion.button
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="glass-btn"
              onClick={fetchData}
            >
              Refresh 🔄
            </motion.button>
          </div>
        </div>

        {/* Stats Grid */}
        <div className="grid-cols-4" style={{ marginBottom: '2rem' }}>
          <motion.div variants={itemVariants}>
            <StatCard
              title="Total Mentions"
              value={stats.mentions.toLocaleString()}
              change="+12%"
              isPositive={true}
              icon="📢"
            />
          </motion.div>
          <motion.div variants={itemVariants}>
            <StatCard
              title="Sentiment Score"
              value={stats.sentiment.toFixed(2)}
              change={stats.sentiment > 0 ? "+0.2" : "-0.1"}
              isPositive={stats.sentiment >= 0}
              icon="❤️"
            />
          </motion.div>
          <motion.div variants={itemVariants}>
            <StatCard
              title="Potential Crisis"
              value={stats.crisis.toString()}
              change={stats.crisis === 0 ? "0" : "+1"}
              isPositive={stats.crisis === 0}
              icon="⚠️"
            />
          </motion.div>
          <motion.div variants={itemVariants}>
            <StatCard
              title="Est. Reach"
              value={stats.reach.toLocaleString()}
              change="+5%"
              isPositive={true}
              icon="🌍"
            />
          </motion.div>
        </div>

        <div className="grid-cols-2">
          {/* Recent Activity */}
          <motion.div variants={itemVariants} className="glass-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
              <h3>Recent Mentions</h3>
              <button className="glass-btn" style={{ fontSize: '0.8rem', padding: '6px 12px' }}>View All</button>
            </div>

            {loading ? (
              <p>Loading...</p>
            ) : (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem', maxHeight: '400px', overflowY: 'auto' }}>
                {posts.slice(0, 5).map((post) => (
                  <motion.div
                    key={post.id}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    whileHover={{ scale: 1.02, backgroundColor: 'rgba(255,255,255,0.05)' }}
                    style={{
                      padding: '12px',
                      borderRadius: '12px',
                      background: 'rgba(255,255,255,0.03)',
                      border: '1px solid rgba(255,255,255,0.05)',
                      display: 'flex',
                      gap: '1rem',
                      cursor: 'pointer'
                    }}
                  >
                    <div style={{
                      width: '40px',
                      height: '40px',
                      borderRadius: '50%',
                      background: post.platform === 'twitter' ? '#1DA1F2' : '#64748b',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      color: '#fff',
                      fontSize: '1.2rem',
                      flexShrink: 0
                    }}>
                      {post.platform === 'twitter' ? '🐦' : '📝'}
                    </div>
                    <div style={{ flex: 1 }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '4px' }}>
                        <span style={{ fontWeight: 600, fontSize: '0.9rem', textTransform: 'capitalize' }}>{post.platform}</span>
                        <span style={{ fontSize: '0.8rem', color: '#94a3b8' }}>
                          {new Date(post.published_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                        </span>
                      </div>
                      <p style={{ fontSize: '0.9rem', marginBottom: '8px' }}>{post.content}</p>
                      <div style={{ display: 'flex', gap: '8px' }}>
                        <span style={{
                          fontSize: '0.75rem',
                          padding: '2px 8px',
                          borderRadius: '10px',
                          background: post.analysis?.sentiment_label === 'positive' ? 'rgba(34, 197, 94, 0.2)' : post.analysis?.sentiment_label === 'negative' ? 'rgba(239, 68, 68, 0.2)' : 'rgba(148, 163, 184, 0.2)',
                          color: post.analysis?.sentiment_label === 'positive' ? '#4ade80' : post.analysis?.sentiment_label === 'negative' ? '#f87171' : '#cbd5e1',
                          textTransform: 'capitalize'
                        }}>
                          {post.analysis?.sentiment_label || 'Neutral'}
                        </span>
                        {post.analysis?.is_crisis && (
                          <span style={{ fontSize: '0.75rem', padding: '2px 8px', borderRadius: '10px', background: 'rgba(239, 68, 68, 0.2)', color: '#f87171' }}>
                            CRISIS
                          </span>
                        )}
                      </div>
                    </div>
                  </motion.div>
                ))}
                {posts.length === 0 && <p style={{ textAlign: 'center', color: '#94a3b8' }}>No posts found. Run the collector!</p>}
              </div>
            )}
          </motion.div>

          {/* AI Insights Preview */}
          <motion.div variants={itemVariants} className="glass-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
              <h3>AI Insights</h3>
              <span style={{ fontSize: '0.8rem', color: '#38bdf8' }}>Live Analysis</span>
            </div>

            <div style={{
              height: '220px',
              background: 'linear-gradient(180deg, rgba(56, 189, 248, 0.05) 0%, rgba(0,0,0,0) 100%)',
              borderRadius: '12px',
              marginBottom: '1rem',
              padding: '10px'
            }}>
              <DashboardChart data={stats.chartData} />
            </div>

            <motion.div
              whileHover={{ scale: 1.02 }}
              style={{ padding: '12px', background: 'rgba(56, 189, 248, 0.1)', borderRadius: '8px', borderLeft: '4px solid #38bdf8' }}
            >
              <h4 style={{ fontSize: '0.9rem', marginBottom: '4px', color: '#fff' }}>Trend Alert</h4>
              <p style={{ fontSize: '0.85rem' }}>&quot;Sustainable Packaging&quot; is trending up by 45% in your industry sector this week.</p>
            </motion.div>
          </motion.div>
        </div>
      </motion.div>
    </Layout>
  );
}