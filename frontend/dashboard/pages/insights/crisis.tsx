import Layout from '../../components/Layout';

export default function Crisis() {
    return (
        <Layout>
            <h1>Crisis Detection</h1>
            <p>Monitor potential PR crises in real-time.</p>

            <div className="grid-cols-2" style={{ marginTop: '2rem' }}>
                <div className="glass-card">
                    <h3>Active Alerts</h3>
                    <p>No active crisis alerts at the moment.</p>
                </div>
                <div className="glass-card">
                    <h3>Risk Assessment</h3>
                    <p>Current Risk Level: <span style={{ color: '#4ade80' }}>Low</span></p>
                </div>
            </div>
        </Layout>
    );
}
