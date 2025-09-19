require("dotenv").config();

const express = require("express");
const cors = require("cors");
const bcrypt  = require("bcrypt");
const path = require("path");
const { createUser, getUserByUsername } = require("./db");
const RoomManager = require("./room_manager");

const app = express();

// Initialize room manager
const roomManager = new RoomManager();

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

// === ROOM MANAGEMENT ENDPOINTS ===

// GET /rooms - Get all available rooms
app.get("/rooms", (req, res) => {
  try {
    const rooms = roomManager.getAllRooms();
    res.json({ rooms });
  } catch (error) {
    console.error('[Server] Error getting rooms:', error);
    res.status(500).json({ error: 'Failed to get rooms' });
  }
});

// POST /rooms/:roomId/join - Join a room
app.post("/rooms/:roomId/join", (req, res) => {
  const { roomId } = req.params;
  const { user, character_type, position } = req.body;

  if (!user || !user.id) {
    return res.status(400).json({ error: 'User information required' });
  }

  try {
    const result = roomManager.joinRoom(roomId, user.id, {
      username: user.username,
      name: user.name,
      character_type: character_type || 'boy_brown_red',
      position: position
    });

    if (result.success) {
      const roomStatus = roomManager.getRoomStatus(roomId);
      res.json({
        message: 'Joined room successfully',
        room: roomStatus
      });
    } else {
      res.status(400).json({ error: result.error });
    }
  } catch (error) {
    console.error('[Server] Error joining room:', error);
    res.status(500).json({ error: 'Failed to join room' });
  }
});

// POST /rooms/:roomId/leave - Leave a room
app.post("/rooms/:roomId/leave", (req, res) => {
  const { user } = req.body;

  if (!user || !user.id) {
    return res.status(400).json({ error: 'User information required' });
  }

  try {
    roomManager.leaveCurrentRoom(user.id);
    res.json({ message: 'Left room successfully' });
  } catch (error) {
    console.error('[Server] Error leaving room:', error);
    res.status(500).json({ error: 'Failed to leave room' });
  }
});

// GET /rooms/:roomId/status - Get room status and players
app.get("/rooms/:roomId/status", (req, res) => {
  const { roomId } = req.params;

  try {
    const roomStatus = roomManager.getRoomStatus(roomId);
    if (roomStatus) {
      res.json({ room: roomStatus });
    } else {
      res.status(404).json({ error: 'Room not found' });
    }
  } catch (error) {
    console.error('[Server] Error getting room status:', error);
    res.status(500).json({ error: 'Failed to get room status' });
  }
});

// POST /rooms/player/position - Update player position
app.post("/rooms/player/position", (req, res) => {
  const { user, position, facing_direction, is_moving } = req.body;

  if (!user || !user.id || !position) {
    return res.status(400).json({ error: 'User and position information required' });
  }

  try {
    const result = roomManager.updatePlayerPosition(
      user.id,
      position,
      facing_direction,
      is_moving
    );

    if (result.success) {
      // Get updated room status to return proximity info
      const playerRoom = roomManager.getPlayerRoom(user.id);
      if (playerRoom) {
        const playerData = playerRoom.getPlayerData(user.id);
        res.json({
          message: 'Position updated',
          nearby_players: playerData.nearby_players
        });
      } else {
        res.json({ message: 'Position updated' });
      }
    } else {
      res.status(400).json({ error: result.error });
    }
  } catch (error) {
    console.error('[Server] Error updating position:', error);
    res.status(500).json({ error: 'Failed to update position' });
  }
});

// GET /player/room - Get current player's room info
app.get("/player/room", (req, res) => {
  const { user_id } = req.query;

  if (!user_id) {
    return res.status(400).json({ error: 'User ID required' });
  }

  try {
    const playerRoom = roomManager.getPlayerRoom(user_id);
    if (playerRoom) {
      const roomStatus = playerRoom.getRoomStatus();
      const playerData = playerRoom.getPlayerData(user_id);
      res.json({
        room: roomStatus,
        player: playerData
      });
    } else {
      res.status(404).json({ error: 'Player not in any room' });
    }
  } catch (error) {
    console.error('[Server] Error getting player room:', error);
    res.status(500).json({ error: 'Failed to get player room' });
  }
});

// Cleanup inactive players every 5 minutes
setInterval(() => {
  roomManager.cleanupInactivePlayers();
}, 5 * 60 * 1000);

const PORT = process.env.PORT || 3001;
app.listen(PORT, () => {
  console.log(`Server listening on http://localhost:${PORT}`);
});
