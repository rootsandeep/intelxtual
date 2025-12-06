import Layout from '../../components/Layout';

export default function Trends() {
    return (
        <Layout>
            <h1>Trend Watch</h1>
            <p>Discover emerging trends in your industry.</p>

            <div className="grid-cols-3" style={{ marginTop: '2rem' }}>
                {[1, 2, 3].map((i) => (
                    <div key={i} className="glass-card">
                        <h3>Trend #{i}</h3>
                        <p>Rising popularity in last 24h</p>
                    </div>
                ))}
            </div>
        </Layout>
    );
}
