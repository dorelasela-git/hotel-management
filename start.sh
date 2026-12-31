#!/bin/bash

# Hotel Management - Start Both Frontend and Backend

echo "🏨 Hotel Management System - Starting..."
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Start Backend
echo -e "${BLUE}Starting Python Backend...${NC}"
cd backend
source venv/bin/activate
python app.py &
BACKEND_PID=$!
echo -e "${GREEN}Backend started (PID: $BACKEND_PID)${NC}"
echo ""

# Give backend time to start
sleep 2

# Start Frontend
echo -e "${BLUE}Starting React Frontend...${NC}"
cd ../guest-web
npm run dev &
FRONTEND_PID=$!
echo -e "${GREEN}Frontend started (PID: $FRONTEND_PID)${NC}"
echo ""

echo -e "${GREEN}✓ Both services are running!${NC}"
echo ""
echo "Frontend:  http://localhost:5173"
echo "Backend:   http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop both services"
echo ""

# Wait for processes
wait $BACKEND_PID $FRONTEND_PID
