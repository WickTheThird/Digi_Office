class Room {
  constructor(id, name, map_data) {
    this.id = id;
    this.name = name;
    this.map_data = map_data;
    this.players = new Map();
    this.created_at = new Date();
    this.max_players = 50;
  }

  addPlayer(playerId, playerData) {
    if (this.players.size >= this.max_players) {
      return { success: false, error: 'Room is full' };
    }

    this.players.set(playerId, {
      id: playerId,
      username: playerData.username,
      name: playerData.name,
      character_type: playerData.character_type || 'boy_brown_red',
      position: playerData.position || { x: 192, y: 640 },
      last_seen: new Date(),
      is_moving: false,
      facing_direction: 'down',
      in_call: false,
      nearby_players: []
    });

    console.log(`[Room ${this.name}] Player ${playerData.username} joined`);
    return { success: true };
  }

  removePlayer(playerId) {
    const removed = this.players.delete(playerId);
    if (removed) {
      console.log(`[Room ${this.name}] Player ${playerId} left`);
    }
    return removed;
  }

  updatePlayerPosition(playerId, position, facing_direction = null, is_moving = false) {
    const player = this.players.get(playerId);
    if (!player) {
      return { success: false, error: 'Player not found in room' };
    }

    player.position = position;
    player.last_seen = new Date();
    if (facing_direction) player.facing_direction = facing_direction;
    player.is_moving = is_moving;

    // Update proximity with other players
    this.updateProximity(playerId);

    return { success: true };
  }

  updateProximity(playerId) {
    const player = this.players.get(playerId);
    if (!player) return;

    const proximity_distance = 160; // 80px radius * 2
    player.nearby_players = [];

    for (const [otherId, otherPlayer] of this.players) {
      if (otherId === playerId) continue;

      const distance = Math.sqrt(
        Math.pow(player.position.x - otherPlayer.position.x, 2) +
        Math.pow(player.position.y - otherPlayer.position.y, 2)
      );

      if (distance <= proximity_distance) {
        player.nearby_players.push({
          id: otherId,
          username: otherPlayer.username,
          name: otherPlayer.name,
          distance: Math.round(distance)
        });
      }
    }
  }

  getPlayersInRoom() {
    return Array.from(this.players.values());
  }

  getPlayerData(playerId) {
    return this.players.get(playerId);
  }

  getRoomStatus() {
    return {
      id: this.id,
      name: this.name,
      player_count: this.players.size,
      max_players: this.max_players,
      players: this.getPlayersInRoom().map(p => ({
        id: p.id,
        username: p.username,
        character_type: p.character_type,
        position: p.position,
        facing_direction: p.facing_direction,
        is_moving: p.is_moving,
        in_call: p.in_call,
        nearby_players: p.nearby_players
      }))
    };
  }
}

class RoomManager {
  constructor() {
    this.rooms = new Map();
    this.player_to_room = new Map(); // playerId -> roomId

    // Create default office room
    this.createOfficeRoom();
  }

  createOfficeRoom() {
    // Office map data matching our tile system
    const office_map_data = {
      width: 20,
      height: 13,
      tile_size: 32,
      scale: 2,
      spawn_points: [
        { x: 192, y: 640 },   // Near entrance (3*32*2, 10*32*2)
        { x: 128, y: 384 },   // Meeting area (2*32*2, 6*32*2)
        { x: 960, y: 192 },   // Near printer (15*32*2, 3*32*2)
        { x: 320, y: 64 },    // Upper area (5*32*2, 1*32*2)
        { x: 768, y: 512 },   // Break area (12*32*2, 8*32*2)
      ],
      objects: [
        // Desks
        { type: 'desk_left', x: 128, y: 128, collision: true },
        { type: 'desk_right', x: 160, y: 128, collision: true },
        { type: 'desk_left', x: 384, y: 128, collision: true },
        { type: 'desk_right', x: 416, y: 128, collision: true },
        { type: 'desk_left', x: 640, y: 128, collision: true },
        { type: 'desk_right', x: 672, y: 128, collision: true },

        // Chairs
        { type: 'chair_blue', x: 256, y: 128, collision: true },
        { type: 'chair_orange', x: 512, y: 128, collision: true },
        { type: 'chair_green', x: 768, y: 128, collision: true },

        // Meeting area
        { type: 'sofa_orange_left', x: 192, y: 384, collision: true },
        { type: 'sofa_orange_right', x: 224, y: 384, collision: true },
        { type: 'chair_green', x: 192, y: 448, collision: false },
        { type: 'chair_blue', x: 320, y: 448, collision: false },

        // Break area
        { type: 'sofa_blue', x: 704, y: 512, collision: true },
        { type: 'vending_drinks', x: 1088, y: 512, collision: true },
        { type: 'vending_snacks', x: 1152, y: 576, collision: true },
        { type: 'mug_coffee', x: 128, y: 576, collision: false },
        { type: 'mug_tea', x: 192, y: 576, collision: false },

        // Office equipment
        { type: 'printer', x: 1088, y: 192, collision: true },
        { type: 'divider', x: 1088, y: 256, collision: true },

        // Storage
        { type: 'cabinet_blue_left', x: 960, y: 384, collision: true },
        { type: 'cabinet_blue_right', x: 992, y: 384, collision: true },

        // Bins
        { type: 'bin_blue', x: 832, y: 576, collision: false },
        { type: 'bin_red', x: 896, y: 576, collision: false }
      ]
    };

    const office_room = new Room('general-office', 'General Office', office_map_data);
    this.rooms.set('general-office', office_room);

    console.log('[RoomManager] General Office room created and will always be available');
  }

  ensureGeneralOfficeExists() {
    // Ensure general office always exists (in case it gets accidentally removed)
    if (!this.rooms.has('general-office')) {
      console.log('[RoomManager] General Office missing - recreating...');
      this.createOfficeRoom();
    }
  }

  joinRoom(roomId, playerId, playerData) {
    const room = this.rooms.get(roomId);
    if (!room) {
      return { success: false, error: 'Room not found' };
    }

    // Remove player from current room if in one
    this.leaveCurrentRoom(playerId);

    // Add to new room
    const result = room.addPlayer(playerId, playerData);
    if (result.success) {
      this.player_to_room.set(playerId, roomId);
    }

    return result;
  }

  leaveCurrentRoom(playerId) {
    const currentRoomId = this.player_to_room.get(playerId);
    if (currentRoomId) {
      const room = this.rooms.get(currentRoomId);
      if (room) {
        room.removePlayer(playerId);
      }
      this.player_to_room.delete(playerId);
    }
  }

  updatePlayerPosition(playerId, position, facing_direction, is_moving) {
    const roomId = this.player_to_room.get(playerId);
    if (!roomId) {
      return { success: false, error: 'Player not in any room' };
    }

    const room = this.rooms.get(roomId);
    if (!room) {
      return { success: false, error: 'Room not found' };
    }

    return room.updatePlayerPosition(playerId, position, facing_direction, is_moving);
  }

  getRoomStatus(roomId) {
    const room = this.rooms.get(roomId);
    return room ? room.getRoomStatus() : null;
  }

  getPlayerRoom(playerId) {
    const roomId = this.player_to_room.get(playerId);
    return roomId ? this.rooms.get(roomId) : null;
  }

  getAllRooms() {
    // Ensure general office always exists
    this.ensureGeneralOfficeExists();

    return Array.from(this.rooms.values()).map(room => ({
      id: room.id,
      name: room.name,
      player_count: room.players.size,
      max_players: room.max_players
    }));
  }

  // Cleanup inactive players (called periodically)
  cleanupInactivePlayers(timeout_ms = 300000) {
    const now = new Date();

    for (const [roomId, room] of this.rooms) {
      for (const [playerId, player] of room.players) {
        if (now - player.last_seen > timeout_ms) {
          console.log(`[RoomManager] Removing inactive player ${player.username}`);
          room.removePlayer(playerId);
          this.player_to_room.delete(playerId);
        }
      }
    }
  }
}

module.exports = RoomManager;
