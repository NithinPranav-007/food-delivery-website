const express = require('express');

const app = express();
app.use(express.json());

let users = [];

// Routes
app.get('/users', (req, res) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.json(users);
});

app.post('/users', (req, res) => {
  const user = { id: users.length + 1, ...req.body };
  users.push(user);
  res.header('Access-Control-Allow-Origin', '*');
  res.json(user);
});

app.options('/users', (req, res) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.header('Access-Control-Allow-Headers', 'Content-Type');
  res.sendStatus(200);
});

app.listen(4000, () => {
  console.log('User Service running on port 4000');
});