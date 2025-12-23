#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

// Get API base URL from environment variable or use default
const apiBaseUrl = process.env.API_BASE_URL || 'http://localhost:3000';

// Read the config template
const configTemplate = fs.readFileSync(path.join(__dirname, 'frontend', 'config.js'), 'utf8');

// Replace the placeholder
const configContent = configTemplate.replace('${API_BASE_URL}', apiBaseUrl);

// Write the updated config
fs.writeFileSync(path.join(__dirname, 'frontend', 'config.js'), configContent);

console.log(`Built config.js with API_BASE_URL: ${apiBaseUrl}`);