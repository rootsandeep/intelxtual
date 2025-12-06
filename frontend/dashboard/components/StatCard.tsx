interface StatCardProps {
    title: string;
    value: string;
    change: string;
    isPositive: boolean;
    icon: string;
}

export default function StatCard({ title, value, change, isPositive, icon }: StatCardProps) {
    return (
        <div className="glass-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '1rem' }}>
                <div style={{
                    width: '40px',
                    height: '40px',
                    borderRadius: '10px',
                    background: 'rgba(255,255,255,0.05)',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontSize: '1.2rem'
                }}>
                    {icon}
                </div>
                <span style={{
                    fontSize: '0.8rem',
                    padding: '4px 8px',
                    borderRadius: '20px',
                    background: isPositive ? 'rgba(34, 197, 94, 0.2)' : 'rgba(239, 68, 68, 0.2)',
                    color: isPositive ? '#4ade80' : '#f87171',
                    fontWeight: 600
                }}>
                    {change}
                </span>
            </div>
            <h3 style={{ fontSize: '2rem', marginBottom: '0.2rem' }}>{value}</h3>
            <p style={{ fontSize: '0.9rem' }}>{title}</p>
        </div>
    );
}
