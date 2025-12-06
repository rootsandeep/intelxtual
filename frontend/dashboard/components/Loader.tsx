export default function Loader() {
    return (
        <div style={{
            display: 'flex',
            justifyContent: 'center',
            alignItems: 'center',
            height: '100%',
            width: '100%',
            minHeight: '200px'
        }}>
            <div className="glass" style={{
                width: '50px',
                height: '50px',
                borderRadius: '50%',
                border: '4px solid rgba(255, 255, 255, 0.1)',
                borderTopColor: '#38bdf8',
                animation: 'spin 1s linear infinite'
            }} />
            <style jsx>{`
        @keyframes spin {
          to { transform: rotate(360deg); }
        }
      `}</style>
        </div>
    );
}
