@echo off
echo Starting Food Delivery App Services...

REM Start User Service in background
start cmd /k "cd user-service && npm install && npm start"

REM Start Order Service in background
start cmd /k "cd order-service && python app.py"

REM Start API Gateway
cd api-gateway
npm install
npm start