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

## Deployment on Render

### Option 1: Blueprint Deployment (Recommended)
1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com)
3. Click "New" → "Blueprint"
4. Connect your GitHub repository
5. Render will automatically detect the `render.yaml` file
6. Click "Apply" to deploy all services at once

### Option 2: Manual Deployment (Alternative)
Follow the step-by-step manual deployment instructions below.

### Prerequisites
- Render account (https://render.com)
- GitHub repository with this project

### Step 1: Set up MongoDB Database
1. Go to Render Dashboard → New → MongoDB
2. Choose a name (e.g., `food-delivery-db`)
3. Select Free plan
4. Click "Create Database"
5. Copy the connection string from the dashboard (it will look like: `mongodb://user:pass@host:port/db`)

### Step 2: Deploy User Service
1. Go to Render Dashboard → New → Web Service
2. Connect your GitHub repository
3. Configure the service:
   - **Name**: `food-delivery-user-service`
   - **Environment**: `Node`
   - **Build Command**: `npm install`
   - **Start Command**: `npm start`
   - **Root Directory**: `user-service`
4. Add Environment Variable:
   - **Key**: `MONGODB_URI`
   - **Value**: Your MongoDB connection string
5. Click "Create Web Service"

### Step 3: Deploy Order Service
1. Go to Render Dashboard → New → Web Service
2. Connect your GitHub repository
3. Configure the service:
   - **Name**: `food-delivery-order-service`
   - **Environment**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python app.py`
   - **Root Directory**: `order-service`
4. Add Environment Variable:
   - **Key**: `MONGODB_URI`
   - **Value**: Your MongoDB connection string
5. Click "Create Web Service"

### Step 4: Deploy API Gateway
1. Go to Render Dashboard → New → Web Service
2. Connect your GitHub repository
3. Configure the service:
   - **Name**: `food-delivery-api-gateway`
   - **Environment**: `Node`
   - **Build Command**: `npm install`
   - **Start Command**: `npm start`
   - **Root Directory**: `api-gateway`
4. Add Environment Variables:
   - **USER_SERVICE_URL**: `https://food-delivery-user-service.onrender.com`
   - **ORDER_SERVICE_URL**: `https://food-delivery-order-service.onrender.com`
5. Click "Create Web Service"

### Step 5: Deploy Frontend
1. Go to Render Dashboard → New → Static Site
2. Connect your GitHub repository
3. Configure the site:
   - **Name**: `food-delivery-frontend`
   - **Build Command**: `npm run build-frontend`
   - **Publish Directory**: `frontend`
4. Add Environment Variable:
   - **API_BASE_URL**: `https://food-delivery-api-gateway.onrender.com`
5. Click "Create Static Site"

### Step 6: Update API Gateway URLs
After all services are deployed, update the API Gateway environment variables with the actual Render URLs:
- Update `USER_SERVICE_URL` with the actual user service URL
- Update `ORDER_SERVICE_URL` with the actual order service URL

### Step 7: Update Frontend API Calls
The frontend needs to call the API Gateway. Make sure the frontend JavaScript uses the `API_BASE_URL` environment variable.

### Connecting MongoDB Compass
1. Open MongoDB Compass
2. Use the connection string from your Render MongoDB dashboard
3. Click "Connect"
4. You can now view and manage your database collections

### Troubleshooting
- Check Render service logs for any errors
- Ensure all environment variables are set correctly
- Verify MongoDB connection strings are correct
- Make sure services can communicate with each other using the correct URLs