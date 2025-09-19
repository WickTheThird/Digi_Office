require("dotenv").config();

const express = require("express");
const cors = require("cors");
const bcrypt  = require("bcrypt");
const path = require("path");
const { createUser, getUserByUsername } = require("./db");

const app = express();

app.use(cors({
  origin: ["http://localhost:3000", "http://127.0.0.1:3000"],
  credentials: true
}));

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve static HTML files
app.use(express.static(path.join(__dirname, 'public')));

// Web routes
app.get("/login", (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'login.html'));
});

app.get("/signup", (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'signup.html'));
});

// Handle web login
app.post("/web-login", (req, res) => {
  const { username, password } = req.body;
  if (!username || !password) {
    return res.status(400).send(`
      <html><body>
        <h2>Error: Username and password required</h2>
        <a href="/login">Try again</a>
      </body></html>
    `);
  }

  const user = getUserByUsername(username);
  if (!user) {
    return res.status(401).send(`
      <html><body>
        <h2>Error: Invalid credentials</h2>
        <a href="/login">Try again</a>
      </body></html>
    `);
  }

  const valid = bcrypt.compareSync(password, user.password);
  if (!valid) {
    return res.status(401).send(`
      <html><body>
        <h2>Error: Invalid credentials</h2>
        <a href="/login">Try again</a>
      </body></html>
    `);
  }

  // Store token in user's local storage via script
  const userToken = JSON.stringify({ id: user.id, username: user.username, name: user.name });
  res.send(`
    <html><body>
      <h2>Login Successful!</h2>
      <p>Welcome, ${user.name}!</p>
      <p>You can now close this window and return to the Digital Office application.</p>
      <p>Click "Check Login Status" in the application to continue.</p>
      <script>
        // Save token to a file that the Python app can read
        fetch('/save-token', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ token: '${userToken}' })
        });
      </script>
    </body></html>
  `);
});

// Handle web signup
app.post("/web-signup", (req, res) => {
  const { username, name, password } = req.body;
  if (!username || !name || !password) {
    return res.status(400).send(`
      <html><body>
        <h2>Error: All fields required</h2>
        <a href="/signup">Try again</a>
      </body></html>
    `);
  }

  const result = createUser(username, name, password);
  if (result.success) {
    res.send(`
      <html><body>
        <h2>Account Created!</h2>
        <p>Welcome, ${name}!</p>
        <p><a href="/login">Click here to login</a></p>
      </body></html>
    `);
  } else if (result.errorCode === "USERNAME_TAKEN") {
    res.status(409).send(`
      <html><body>
        <h2>Error: ${result.message}</h2>
        <a href="/signup">Try again</a>
      </body></html>
    `);
  } else {
    res.status(500).send(`
      <html><body>
        <h2>Error: ${result.message}</h2>
        <a href="/signup">Try again</a>
      </body></html>
    `);
  }
});

// POST /register
app.post("/register", (req, res) => {
  const { username, name, password } = req.body;
  if (!username || !name || !password) {
    return res
      .status(400)
      .json({ error: "username, name and password are required" });
  }

  const result = createUser(username, name, password);
  if (result.success) {
    return res.status(201).json({ message: "User created!" });
  }
  if (result.errorCode === "USERNAME_TAKEN") {
    return res.status(409).json({ error: result.message });
  }
  return res.status(500).json({ error: result.message });
});

// POST /login
app.post("/login", (req, res) => {
  const { username, password } = req.body;
  if (!username || !password) {
    return res
      .status(400)
      .json({ error: "username and password required" });
  }

  const user = getUserByUsername(username);
  if (!user) {
    return res.status(401).json({ error: "Invalid credentials" });
  }

  const valid = bcrypt.compareSync(password, user.password);
  if (!valid) {
    return res.status(401).json({ error: "Invalid credentials" });
  }

  return res.status(200).json({
    message: "Login successful",
    user: { id: user.id, username: user.username, name: user.name }
  });
});


// Save token for Python app
app.post("/save-token", (req, res) => {
  const { token } = req.body;
  const fs = require('fs');
  const os = require('os');
  const tokenFile = path.join(os.homedir(), '.digi_office_web_token');

  console.log('[Server] /save-token endpoint called');
  console.log('[Server] Token to save:', token ? token.substring(0, 50) + '...' : 'undefined');
  console.log('[Server] Token file path:', tokenFile);

  try {
    fs.writeFileSync(tokenFile, token);
    console.log('[Server] Token saved successfully');
    res.json({ success: true });
  } catch (error) {
    console.log('[Server] Error saving token:', error.message);
    res.status(500).json({ error: 'Failed to save token' });
  }
});

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => {
  console.log(`Server listening on http://localhost:${PORT}`);
});
