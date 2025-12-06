import Layout from '../components/Layout';

export default function Reports() {
    return (
        <Layout>
            <h1>Reports</h1>
            <p>Generate and view detailed analysis reports.</p>

            <div className="glass-card" style={{ marginTop: '2rem', textAlign: 'center', padding: '4rem' }}>
                <p>No reports generated yet.</p>
                <button className="glass-btn" style={{ marginTop: '1rem' }}>Generate New Report</button>
            </div>
        </Layout>
    );
}
