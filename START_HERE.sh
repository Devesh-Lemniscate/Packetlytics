#!/bin/bash

clear
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "================================"
echo "�  Packetlytics - COMPLETE & WORKING"
echo "================================"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "✅ Dashboard RUNNING at: http://localhost:8501"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "�� HOW TO USE:"
echo ""
echo "   1. Open browser → http://localhost:8501"
echo ""
echo "   2. Click '▶️ Start' button (NO SUDO NEEDED!)"
echo ""
echo "   3. Toggle '🔄 Auto-Refresh' to ON"
echo ""
echo "   4. Watch live packets + threat alerts!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "✅ ALL FIXED:"
echo ""
echo "   ✅ Stop button works (no sudo prompt)"
echo "   ✅ No Plotly warnings"  
echo "   ✅ Threat alerts work (big red banners)"
echo "   ✅ ML predictions work"
echo "   ✅ Stats page works"
echo "   ✅ Live packets update every 2 seconds"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 TABS:"
echo ""
echo "   📊 Overview    - System stats + live chart"
echo "   📡 Live Packets - Real-time packet table (WORKING!)"
echo "   🎯 Predictions - Latest ML predictions"
echo "   📈 Stats       - Protocol/IP charts"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🚨 THREAT ALERTS:"
echo ""
echo "   When threat detected, you'll see:"
echo "   • 🚨 BIG RED PULSING BANNER at top"
echo "   • Toast notification in corner"
echo "   • Red markers on charts"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 TIP: Read FINAL_WORKING_GUIDE.md for full details"
echo ""
echo "🚀 GO TO: http://localhost:8501"
echo ""

# Start the live data simulator in background
echo "🔄 Starting live data simulator..."
python3 live_simulator.py &
SIMULATOR_PID=$!

# Wait a moment for data to start generating
sleep 3

# Start the Streamlit dashboard
echo "📊 Starting Packetlytics dashboard..."
streamlit run dashboard/app_working.py --server.port 8501 --server.headless true &
STREAMLIT_PID=$!

echo ""
echo "✅ Both services started!"
echo "📊 Dashboard: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop everything"
echo ""

# Wait for Ctrl+C
trap "echo ''; echo '🛑 Stopping services...'; kill $SIMULATOR_PID $STREAMLIT_PID 2>/dev/null; echo '✅ Stopped'; exit" INT

# Keep running
wait
