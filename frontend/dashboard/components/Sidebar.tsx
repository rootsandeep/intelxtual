import Link from 'next/link';
import { useRouter } from 'next/router';

const menuItems = [
    { name: 'Dashboard', path: '/', icon: '📊' },
    { name: 'Sentiment Analysis', path: '/insights/sentiment', icon: '🎭' },
    { name: 'Crisis Detection', path: '/insights/crisis', icon: '🚨' },
    { name: 'Trend Watch', path: '/insights/trends', icon: '📈' },
    { name: 'Reports', path: '/reports', icon: '📑' },
];

export default function Sidebar() {
    const router = useRouter();

    return (
        <aside className="glass" style={{
            position: 'fixed',
            left: 0,
            top: 0,
            bottom: 0,
            width: '280px',
            padding: '2rem',
            display: 'flex',
            flexDirection: 'column',
            zIndex: 50
        }}>
            <div style={{ marginBottom: '3rem', display: 'flex', alignItems: 'center', gap: '10px' }}>
                <div style={{
                    width: '40px',
                    height: '40px',
                    background: 'linear-gradient(135deg, #38bdf8 0%, #818cf8 100%)',
                    borderRadius: '10px',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: '20px'
                }}>
                    ⚡
                </div>
                <h2 style={{ fontSize: '1.5rem', margin: 0, background: 'linear-gradient(to right, #fff, #38bdf8)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                    Intelxtual
                </h2>
            </div>

            <nav style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                {menuItems.map((item) => {
                    const isActive = router.pathname === item.path;
                    return (
                        <Link key={item.path} href={item.path} style={{
                            display: 'flex',
                            alignItems: 'center',
                            gap: '12px',
                            padding: '12px 16px',
                            borderRadius: '12px',
                            background: isActive ? 'rgba(56, 189, 248, 0.15)' : 'transparent',
                            border: isActive ? '1px solid rgba(56, 189, 248, 0.3)' : '1px solid transparent',
                            color: isActive ? '#fff' : '#94a3b8',
                            transition: 'all 0.2s ease',
                            fontWeight: isActive ? 600 : 400
                        }}>
                            <span>{item.icon}</span>
                            {item.name}
                        </Link>
                    );
                })}
            </nav>

            <div style={{ marginTop: 'auto' }}>
                <div className="glass-card" style={{ padding: '16px', background: 'linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(129, 140, 248, 0.1) 100%)' }}>
                    <h4 style={{ fontSize: '0.9rem', marginBottom: '4px' }}>Pro Plan</h4>
                    <p style={{ fontSize: '0.8rem', marginBottom: '12px' }}>Get advanced AI insights</p>
                    <button className="glass-btn" style={{ width: '100%', fontSize: '0.8rem', padding: '8px' }}>Upgrade</button>
                </div>
            </div>
        </aside>
    );
}
