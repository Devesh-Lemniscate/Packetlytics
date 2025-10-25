"""
📊 Packetlytics - Complete Working Dashboard
NO sudo prompts, live data generation, threat detection with proper ML integration
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import json
import os
import sys
from datetime import datetime, timedelta
import time
import subprocess
import signal

# Configure page
st.set_page_config(
    page_title="Packetlytics | Network Security Monitor",
    page_icon="�",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS styling
st.markdown("""
<style>
    /* Global styling */
    .main {
        background-color: #0a0e27;
    }
    
    /* Header styling */
    h1, h2, h3 {
        font-family: 'Inter', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-weight: 600;
        letter-spacing: -0.5px;
    }
    
    /* Threat alert box */
    .threat-alert {
        padding: 24px;
        background: linear-gradient(135deg, #dc2626 0%, #991b1b 100%);
        border-left: 6px solid #ef4444;
        border-radius: 8px;
        color: #ffffff;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(220, 38, 38, 0.3);
    }
    
    .threat-alert-title {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 8px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .threat-alert-content {
        font-size: 15px;
        font-weight: 500;
        line-height: 1.6;
    }
    
    /* Normal status box */
    .status-normal {
        padding: 20px;
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        border-left: 6px solid #10b981;
        border-radius: 8px;
        color: #ffffff;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(5, 150, 105, 0.2);
    }
    
    .status-normal-title {
        font-size: 16px;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    
    /* Metric cards */
    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: 700;
        color: #ffffff;
    }
    
    div[data-testid="stMetricLabel"] {
        font-size: 13px;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #9ca3af;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3 {
        color: #f1f5f9;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100%;
        border-radius: 6px;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.2s ease;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #1e293b;
        border-radius: 6px 6px 0 0;
        padding: 12px 24px;
        font-weight: 500;
        color: #94a3b8;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #334155;
        color: #ffffff;
    }
    
    /* Dataframe styling */
    .dataframe {
        font-size: 13px;
        border-radius: 6px;
    }
    
    /* Info/warning/error boxes */
    .stAlert {
        border-radius: 6px;
        border: none;
        font-weight: 500;
    }
    
    /* Divider */
    hr {
        margin: 24px 0;
        border: none;
        border-top: 1px solid #1e293b;
    }
</style>
""", unsafe_allow_html=True)

# Paths
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKETS_LOG = os.path.join(base_dir, 'data', 'packets_log.csv')
THREATS_LOG = os.path.join(base_dir, 'data', 'threat_logs.json')
ML_PREDICTIONS = os.path.join(base_dir, 'data', 'ml_predictions.json')
ML_STATS = os.path.join(base_dir, 'data', 'ml_stats.json')

# Session state
if 'auto_refresh' not in st.session_state:
    st.session_state.auto_refresh = False
if 'last_threat' not in st.session_state:
    st.session_state.last_threat = None

def load_packets():
    """Load packet data"""
    if os.path.exists(PACKETS_LOG):
        try:
            df = pd.read_csv(PACKETS_LOG)
            if 'Timestamp' in df.columns:
                df['Timestamp'] = pd.to_datetime(df['Timestamp'])
            return df
        except:
            pass
    return pd.DataFrame()

def load_ml_predictions():
    """Load ML predictions"""
    if os.path.exists(ML_PREDICTIONS):
        try:
            with open(ML_PREDICTIONS, 'r') as f:
                data = json.load(f)
                return data if isinstance(data, list) else [data]
        except:
            pass
    return []

def load_ml_stats():
    """Load ML stats"""
    if os.path.exists(ML_STATS):
        try:
            with open(ML_STATS, 'r') as f:
                return json.load(f)
        except:
            pass
    return {}

def check_analyzer():
    """Check if simulator is running"""
    try:
        result = subprocess.run(['pgrep', '-f', 'live_simulator.py'], 
                              capture_output=True, text=True)
        return bool(result.stdout.strip())
    except:
        return False

def start_analyzer():
    """Start live simulator - NO SUDO NEEDED!"""
    try:
        python_path = os.path.join(base_dir, '.venv', 'bin', 'python')
        simulator_script = os.path.join(base_dir, 'live_simulator.py')
        
        # Start simulator
        cmd = [python_path, simulator_script]
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, 
                        start_new_session=True)
        
        return True, "Live simulator started!"
    except Exception as e:
        return False, str(e)

def stop_analyzer():
    """Stop simulator - NO SUDO NEEDED"""
    try:
        # Kill simulator
        subprocess.run(['pkill', '-9', '-f', 'live_simulator.py'], 
                      capture_output=True)
        time.sleep(0.3)
        return True
    except:
        return False

def generate_sample():
    """Generate sample data"""
    try:
        python_path = os.path.join(base_dir, '.venv', 'bin', 'python')
        cmd = f'{python_path} -c "from utils.data_preprocess import generate_sample_data, generate_sample_threats; generate_sample_data(100); generate_sample_threats(20)"'
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=base_dir)
        return result.returncode == 0
    except:
        return False

# ========== HEADER ==========
st.title("Packetlytics")
st.markdown("**Network Security Monitoring & Threat Detection Platform**")

# ========== SIDEBAR ==========
with st.sidebar:
    st.header("Control Panel")
    
    # Auto-refresh
    st.session_state.auto_refresh = st.toggle("Auto-Refresh (2s)", st.session_state.auto_refresh)
    
    st.markdown("---")
    
    # Analyzer
    st.subheader("Packet Analyzer")
    analyzer_on = check_analyzer()
    
    if analyzer_on:
        st.success("Status: Running")
        if st.button("Stop Analyzer", use_container_width=True):
            if stop_analyzer():
                st.success("Analyzer stopped")
                time.sleep(0.3)
                st.rerun()
            else:
                st.error("Failed to stop analyzer")
    else:
        st.warning("Status: Stopped")
        if st.button("Start Analyzer", use_container_width=True):
            success, msg = start_analyzer()
            if success:
                st.success(msg)
                time.sleep(0.5)
                st.rerun()
            else:
                st.error(msg)
    
    st.markdown("---")
    
    # Sample data
    st.subheader("Sample Data")
    if st.button("Generate Sample Data", use_container_width=True):
        with st.spinner("Generating..."):
            if generate_sample():
                st.success("Sample data generated successfully")
                time.sleep(0.3)
                st.rerun()
            else:
                st.error("Generation failed")

# ========== LOAD DATA ==========
packets_df = load_packets()
predictions = load_ml_predictions()
stats = load_ml_stats()

# ========== THREAT ALERTS ==========
st.markdown("---")

if predictions:
    latest = predictions[-1]
    is_threat = latest.get('is_threat', False)
    
    if is_threat:
        threat_type = latest.get('threat_type', 'Unknown').upper().replace('_', ' ')
        confidence = latest.get('confidence', 0) * 100
        timestamp = latest.get('timestamp', '')
        
        # Show alert
        st.markdown(f"""
        <div class="threat-alert">
            <div class="threat-alert-title">THREAT DETECTED</div>
            <div class="threat-alert-content">
                <strong>Type:</strong> {threat_type}<br>
                <strong>Confidence:</strong> {confidence:.1f}%<br>
                <strong>Time:</strong> {timestamp}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Toast
        if st.session_state.last_threat != threat_type:
            st.toast(f"Threat detected: {threat_type}", icon="⚠️")
            st.session_state.last_threat = threat_type
    else:
        confidence = latest.get('confidence', 0) * 100
        st.markdown(f"""
        <div class="status-normal">
            <div class="status-normal-title">System Status: Normal | Confidence: {confidence:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
        st.session_state.last_threat = None
else:
    st.info("Waiting for data... Start the analyzer or generate sample data to begin monitoring")

st.markdown("---")

# ========== TABS ==========
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Overview", "Live Packets", "ML Analysis", "Threat Intelligence", "Statistics"])

# ========== TAB 1: OVERVIEW ==========
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total = stats.get('total_packets', len(packets_df))
        st.metric("Total Packets", f"{total:,}")
    
    with col2:
        preds = len(predictions)
        st.metric("Predictions", f"{preds:,}")
    
    with col3:
        threats = sum(1 for p in predictions if p.get('is_threat', False))
        st.metric("Threats Detected", threats)
    
    with col4:
        if predictions:
            ts = predictions[-1].get('timestamp', 'N/A')
            if 'T' in ts:
                ts = ts.split('T')[1][:8]
            st.metric("Last Update", ts)
        else:
            st.metric("Last Update", "N/A")
    
    st.markdown("---")
    
    # Timeline chart
    if predictions and len(predictions) > 1:
        st.subheader("Activity Timeline")
        
        times = []
        confs = []
        colors = []
        
        for p in predictions[-50:]:
            ts = p.get('timestamp', '')
            if 'T' in ts:
                ts = ts.split('T')[1][:8]
            times.append(ts)
            confs.append(p.get('confidence', 0) * 100)
            colors.append('#dc2626' if p.get('is_threat', False) else '#059669')
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=times,
            y=confs,
            mode='lines+markers',
            line=dict(color='#3b82f6', width=2),
            marker=dict(size=8, color=colors, line=dict(width=1, color='white'))
        ))
        
        fig.update_layout(
            xaxis_title="Time",
            yaxis_title="Confidence (%)",
            height=350,
            showlegend=False,
            margin=dict(l=20, r=20, t=20, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#94a3b8')
        )
        
        st.plotly_chart(fig, config={"displayModeBar": False})

# ========== TAB 2: LIVE PACKETS ==========
with tab2:
    st.header("Live Network Packets")

# ========== TAB 2: LIVE PACKETS ==========
with tab2:
    st.header("📡 Live Network Packets")
    
    time_filter = st.selectbox("Time Range", 
        ["Last 1 minute", "Last 5 minutes", "Last 15 minutes", "Last 1 hour", "All time"],
        index=1)
    
    if not packets_df.empty:
        now = datetime.now()
        
        if time_filter == "Last 1 minute":
            df = packets_df[packets_df['Timestamp'] > now - timedelta(minutes=1)]
        elif time_filter == "Last 5 minutes":
            df = packets_df[packets_df['Timestamp'] > now - timedelta(minutes=5)]
        elif time_filter == "Last 15 minutes":
            df = packets_df[packets_df['Timestamp'] > now - timedelta(minutes=15)]
        elif time_filter == "Last 1 hour":
            df = packets_df[packets_df['Timestamp'] > now - timedelta(hours=1)]
        else:
            df = packets_df
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Packets", len(df))
        with col2:
            src = 'Src_IP' if 'Src_IP' in df.columns else 'Source IP'
            st.metric("Unique IPs", df[src].nunique() if src in df.columns else 0)
        with col3:
            st.metric("Protocols", df['Protocol'].nunique())
        with col4:
            size = 'Size' if 'Size' in df.columns else 'Packet Size'
            avg = df[size].mean() if size in df.columns else 0
            st.metric("Avg Size", f"{avg:.0f}B")
        
        st.markdown("---")
        st.subheader(f"Recent Activity: {len(df)} packets")
        
        display = df.sort_values('Timestamp', ascending=False).head(100)
        st.dataframe(display, height=400)
    else:
        st.warning("No packet data available. Start the analyzer or generate sample data.")

# ========== TAB 3: ML ANALYSIS ==========
with tab3:
    st.header("Machine Learning Prediction Analysis")
    
    if predictions:
        # Summary metrics
        total_preds = len(predictions)
        threat_preds = sum(1 for p in predictions if p.get('is_threat', False))
        normal_preds = total_preds - threat_preds
        threat_rate = (threat_preds / total_preds * 100) if total_preds > 0 else 0
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Predictions", total_preds)
        with col2:
            st.metric("Normal Traffic", normal_preds, delta=f"{(normal_preds/total_preds*100):.1f}%")
        with col3:
            st.metric("Threats", threat_preds, delta=f"{threat_rate:.1f}%", delta_color="inverse")
        with col4:
            avg_conf = sum(p.get('confidence', 0) for p in predictions) / len(predictions) * 100
            st.metric("Avg Confidence", f"{avg_conf:.1f}%")
        
        st.markdown("---")
        
        # Prediction timeline
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Prediction Distribution")
            
            fig = go.Figure(data=[go.Pie(
                labels=['Normal', 'Threat'],
                values=[normal_preds, threat_preds],
                marker=dict(colors=['#059669', '#dc2626']),
                hole=0.5
            )])
            
            fig.update_layout(
                height=300,
                margin=dict(l=20, r=20, t=40, b=20),
                annotations=[dict(text=f'{threat_rate:.1f}%<br>Threat Rate', x=0.5, y=0.5, font_size=16, showarrow=False)],
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#94a3b8')
            )
            
            st.plotly_chart(fig, config={"displayModeBar": False})
        
        with col2:
            st.subheader("Confidence Distribution")
            
            confidences = [p.get('confidence', 0) * 100 for p in predictions]
            
            fig = go.Figure(data=[go.Histogram(
                x=confidences,
                nbinsx=20,
                marker=dict(color='#3b82f6')
            )])
            
            fig.update_layout(
                xaxis_title="Confidence (%)",
                yaxis_title="Count",
                height=300,
                margin=dict(l=20, r=20, t=40, b=20),
                showlegend=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#94a3b8')
            )
            
            st.plotly_chart(fig, config={"displayModeBar": False})
        
        st.markdown("---")
        
        # Recent predictions
        st.subheader("Recent Predictions")
        
        for pred in reversed(predictions[-10:]):
            is_threat = pred.get('is_threat', False)
            threat_type = pred.get('threat_type', 'normal')
            conf = pred.get('confidence', 0) * 100
            ts = pred.get('timestamp', '')
            
            if 'T' in ts:
                ts = ts.split('T')[1][:8]
            
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                if is_threat:
                    st.error(f"**THREAT**: {threat_type.replace('_', ' ').upper()}")
                else:
                    st.success(f"**NORMAL TRAFFIC**")
            
            with col2:
                st.write(f"**Confidence**: {conf:.1f}%")
                st.progress(conf / 100)
            
            with col3:
                st.caption(f"Time: {ts}")
            
            st.markdown("---")
    else:
        st.info("No predictions available. Start the analyzer to see machine learning analysis.")

# ========== TAB 4: THREAT INTELLIGENCE ==========
with tab4:
    st.header("Threat Intelligence Dashboard")
    
    if predictions:
        threats = [p for p in predictions if p.get('is_threat', False)]
        
        if threats:
            # Threat metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Threats", len(threats))
            
            with col2:
                # Threat types
                threat_types = {}
                for t in threats:
                    tt = t.get('threat_type', 'unknown')
                    threat_types[tt] = threat_types.get(tt, 0) + 1
                most_common = max(threat_types, key=lambda x: threat_types[x]) if threat_types else "N/A"
                st.metric("Most Common Type", str(most_common).replace('_', ' ').title())
            
            with col3:
                avg_threat_conf = sum(t.get('confidence', 0) for t in threats) / len(threats) * 100
                st.metric("Avg Threat Confidence", f"{avg_threat_conf:.1f}%")
            
            with col4:
                recent_threats = len([t for t in threats[-10:] if t in threats[-5:]])
                st.metric("Recent Threats (last 5)", recent_threats)
            
            st.markdown("---")
            
            # Threat visualization
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Threat Types Distribution")
                
                if threat_types:
                    labels = [k.replace('_', ' ').title() for k in threat_types.keys()]
                    values = list(threat_types.values())
                    
                    fig = go.Figure(data=[go.Bar(
                        x=labels,
                        y=values,
                        marker=dict(color='#dc2626')
                    )])
                    
                    fig.update_layout(
                        xaxis_title="Threat Type",
                        yaxis_title="Count",
                        height=300,
                        margin=dict(l=20, r=20, t=20, b=20),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#94a3b8')
                    )
                    
                    st.plotly_chart(fig, config={"displayModeBar": False})
            
            with col2:
                st.subheader("Threat Severity Timeline")
                
                # Create timeline of threats
                times = []
                confs = []
                for t in threats[-20:]:
                    ts = t.get('timestamp', '')
                    if 'T' in ts:
                        ts = ts.split('T')[1][:8]
                    times.append(ts)
                    confs.append(t.get('confidence', 0) * 100)
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=times,
                    y=confs,
                    mode='lines+markers',
                    marker=dict(size=10, color='#dc2626'),
                    line=dict(color='#dc2626', width=2),
                    fill='tozeroy',
                    fillcolor='rgba(220, 38, 38, 0.2)'
                ))
                
                fig.update_layout(
                    xaxis_title="Time",
                    yaxis_title="Confidence (%)",
                    height=300,
                    margin=dict(l=20, r=20, t=20, b=20),
                    showlegend=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#94a3b8')
                )
                
                st.plotly_chart(fig, config={"displayModeBar": False})
            
            st.markdown("---")
            
            # Detailed threat list
            st.subheader("Threat Details")
            
            threat_data = []
            for t in reversed(threats[-15:]):
                ts = t.get('timestamp', '')
                if 'T' in ts:
                    ts = ts.split('T')[1][:8]
                
                threat_data.append({
                    'Time': ts,
                    'Type': t.get('threat_type', 'unknown').replace('_', ' ').title(),
                    'Confidence': f"{t.get('confidence', 0) * 100:.1f}%",
                    'Severity': 'High' if t.get('confidence', 0) > 0.8 else 'Medium'
                })
            
            if threat_data:
                df_threats = pd.DataFrame(threat_data)
                st.dataframe(df_threats, height=300, use_container_width=True)
        else:
            st.success("No threats detected. System is secure.")
            st.info("All network traffic appears normal. Continue monitoring for any anomalies.")
    else:
        st.info("No threat data available. Start the analyzer to begin threat monitoring.")

# ========== TAB 5: ADVANCED STATISTICS ==========
with tab5:
    st.header("Network Statistics")
    
    if not packets_df.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            # Protocol pie
            proto = packets_df['Protocol'].value_counts()
            
            fig = go.Figure(data=[go.Pie(
                labels=proto.index,
                values=proto.values,
                hole=0.4
            )])
            
            fig.update_layout(
                title="Protocols",
                height=350,
                margin=dict(l=20, r=20, t=40, b=20),
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#94a3b8')
            )
            
            st.plotly_chart(fig, config={"displayModeBar": False})
        
        with col2:
            # Top IPs
            src = 'Src_IP' if 'Src_IP' in packets_df.columns else 'Source IP'
            if src in packets_df.columns:
                top = packets_df[src].value_counts().head(10)
                
                fig = go.Figure(data=[go.Bar(
                    x=top.values,
                    y=top.index,
                    orientation='h',
                    marker=dict(color='#3b82f6')
                )])
                
                fig.update_layout(
                    title="Top 10 IPs",
                    xaxis_title="Count",
                    height=350,
                    margin=dict(l=20, r=20, t=40, b=20),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#94a3b8')
                )
                
                st.plotly_chart(fig, config={"displayModeBar": False})
        
        st.markdown("---")
        
        # Additional charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Packet Size Distribution")
            size_col = 'Size' if 'Size' in packets_df.columns else 'Packet Size'
            if size_col in packets_df.columns:
                fig = go.Figure(data=[go.Histogram(
                    x=packets_df[size_col],
                    nbinsx=30,
                    marker=dict(color='#059669')
                )])
                
                fig.update_layout(
                    xaxis_title="Packet Size (bytes)",
                    yaxis_title="Frequency",
                    height=300,
                    margin=dict(l=20, r=20, t=20, b=20),
                    showlegend=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#94a3b8')
                )
                
                st.plotly_chart(fig, config={"displayModeBar": False})
        
        with col2:
            st.subheader("Top Destination Ports")
            dst_port_col = 'Dst_Port' if 'Dst_Port' in packets_df.columns else 'Destination Port'
            if dst_port_col in packets_df.columns:
                top_ports = packets_df[dst_port_col].value_counts().head(10)
                
                fig = go.Figure(data=[go.Bar(
                    x=top_ports.index.astype(str),
                    y=top_ports.values,
                    marker=dict(color='#dc2626')
                )])
                
                fig.update_layout(
                    xaxis_title="Port",
                    yaxis_title="Count",
                    height=300,
                    margin=dict(l=20, r=20, t=20, b=20),
                    showlegend=False,
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#94a3b8')
                )
                
                st.plotly_chart(fig, config={"displayModeBar": False})
        
        st.markdown("---")
        
        # Traffic timeline
        if 'Timestamp' in packets_df.columns:
            st.subheader("Network Traffic Over Time")
            
            packets_df['Minute'] = pd.to_datetime(packets_df['Timestamp']).dt.floor('1min')
            traffic = packets_df.groupby('Minute').size().reset_index(name='count')
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=traffic['Minute'],
                y=traffic['count'],
                mode='lines+markers',
                marker=dict(size=6, color='#3b82f6'),
                line=dict(color='#3b82f6', width=2),
                fill='tozeroy',
                fillcolor='rgba(59, 130, 246, 0.2)'
            ))
            
            fig.update_layout(
                xaxis_title="Time",
                yaxis_title="Packets per Minute",
                height=300,
                margin=dict(l=20, r=20, t=20, b=20),
                showlegend=False,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#94a3b8')
            )
            
            st.plotly_chart(fig, config={"displayModeBar": False})
    else:
        st.info("No data available for statistics. Start the analyzer or generate sample data.")

# ========== AUTO REFRESH ==========
if st.session_state.auto_refresh:
    time.sleep(2)
    st.rerun()
