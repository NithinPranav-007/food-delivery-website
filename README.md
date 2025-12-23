# Food Delivery Application - High Level Design

This is a high-level design for a food delivery application using microservices architecture.

## Architecture Overview

- **Frontend**: HTML/JS web app served by Express server.
- **API Gateway**: Node.js server that handles requests from the frontend and routes them to appropriate backend services.
- **User Service**: Node.js service for managing user data.
- **Order Service**: Python service for managing orders.
- **Load Balancing**: For production, use PM2 for Node.js clustering or Gunicorn for Python load balancing.

## Prerequisites

- Node.js installed
- Python installed

## Running the Application Locally

1. Start User Service:
   ```
   cd user-service
   npm install
   npm start
   ```

2. Start Order Service:
   ```
   cd order-service
   python app.py
   ```

3. Start API Gateway:
   ```
   cd api-gateway
   npm install
   npm start
   ```

4. Start Frontend Server:
   ```
   node frontend-server.js
   ```

5. Open http://localhost:8080 in a web browser.

## Services

### Frontend Server (Port 8080)
- Serves the static HTML/JS web interface.

### API Gateway (Port 3000)
- Routes requests to user and order services.
- Handles inter-service communication via HTTP.

### User Service (Port 4000)
- Manages user registration and profiles.

### Order Service (Port 5000)
- Manages order creation and processing.

## Load Balancing

For load balancing in production:
- Use PM2 to cluster Node.js services: `npm run cluster`
- For Python service, use Gunicorn: `gunicorn --bind 0.0.0.0:5000 --workers 4 app:app`
- Use Nginx as reverse proxy for load balancing across multiple instances.

## Inter-Service Communication

Services communicate via HTTP REST APIs through the API Gateway.