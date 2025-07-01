require("dotenv").config();

const express = require("express");
const cors = require("cors");
const bcrypt  = require("bcrypt");
const { createUser, getUserByUsername } = require("./db");

const app = express();

app.use(cors({
  origin: "http://localhost:3000",
  credentials: true
}));

app.use(express.json());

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


const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server listening on http://localhost:${PORT}`);
});
