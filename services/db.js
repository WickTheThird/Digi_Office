require("dotenv").config();
const Database = require("better-sqlite3");
const bcrypt = require("bcrypt");

const SALT_ROUNDS = 10;
const db = new Database("server.db");

db.prepare(`
     CREATE TABLE IF NOT EXISTS users (
       id       INTEGER PRIMARY KEY AUTOINCREMENT,
       username TEXT    UNIQUE NOT NULL,
       name     TEXT    NOT NULL,
       password TEXT    NOT NULL
     ) 
  `).run()


function createUser(username, name, plainPass) {

  try {

    const hash = bcrypt.hashSync(plainPass, SALT_ROUNDS);
    const stmt = db.prepare(`
        INSERT INTO users (username, name, password)
        VALUES (?, ?, ?)
      `);
    stmt.run(username, name, hash);
    return {success: true};

  } catch (err) {

    if (err.code == "SQLITE_CONSTRAINT_UNIQUE") {
      return {
        success: false,
        errorCode: "USERNAME_TAKEN",
        message: "That username is already in use."
      };
    }
    return {
      success: false,
      errorCode: "DB_ERROR",
      message: "An unexpected database error occured."
    };
  }
}

function getUserByUsername(username) {
  const stmt = db.prepare(`
      SELECT id, username, name, password
      FROM users
      WHERE username = ?
    `);
  return stmt.get(username);
}

module.exports = {
  createUser,
  getUserByUsername
};
