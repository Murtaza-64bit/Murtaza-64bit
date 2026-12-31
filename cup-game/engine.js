// Small 2D platformer engine: fixed-step loop, keyboard input, tile map physics and camera.
// It knows nothing about the game's art, so it can be reused for other levels or games.
(root => {
  const STEP = 1000 / 60; // the game logic always runs at 60 updates a second

  function createInput() {
    const keys = {}, pressed = {};
    // Physical key codes, so controls also work with an Arabic keyboard layout.
    const set = (code, down) => {
      if (down && !keys[code]) pressed[code] = true;
      keys[code] = down;
    };
    addEventListener('keydown', e => {
      if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Space'].includes(e.code)) e.preventDefault();
      set(e.code, true);
    });
    addEventListener('keyup', e => set(e.code, false));
    addEventListener('blur', () => { for (const k in keys) keys[k] = false; });
    return {
      set, // on-screen buttons press the same codes as the keyboard
      down: (...codes) => codes.some(c => keys[c]),
      hit: (...codes) => codes.some(c => pressed[c]),
      endStep: () => { for (const k in pressed) delete pressed[k]; },
    };
  }

  function createLoop(update, render) {
    let last = null, pending = 0;
    function frame(now) {
      pending += last === null ? STEP : Math.min(now - last, 250); // no spiral after a hidden tab
      last = now;
      while (pending >= STEP) { update(); pending -= STEP; }
      render();
      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  // Map legend: '#' ground, '?' block (both solid), '=' platform you can jump up through.
  // Any other letter marks where something starts and is otherwise empty space.
  function createTileMap(rows, size) {
    const cols = Math.max(...rows.map(r => r.length));
    const grid = rows.map(r => r.padEnd(cols, '.').split(''));
    const map = {
      size, cols, rows: grid.length, width: cols * size, height: grid.length * size,
      at: (c, r) => (grid[r] && grid[r][c]) || '.',
      solid: (c, r) => '#?'.includes(map.at(c, r)),
      solidAt: (x, y) => map.solid(Math.floor(x / size), Math.floor(y / size)),
      // Remove every marker of one kind from the grid and return their tile centres.
      take(letter) {
        const found = [];
        grid.forEach((row, r) => row.forEach((ch, c) => {
          if (ch !== letter) return;
          found.push({ x: (c + 0.5) * size, y: (r + 0.5) * size });
          row[c] = '.';
        }));
        return found;
      },
    };
    return map;
  }

  // Move a body {x: centre, y: feet, w, h, vx, vy} through the map.
  // Speeds must stay below one tile per step.
  function moveBody(body, map) {
    const s = map.size, half = body.w / 2;
    body.hitWall = false;
    body.x += body.vx;
    if (body.x < half) { body.x = half; body.hitWall = true; }
    if (body.x > map.width - half) { body.x = map.width - half; body.hitWall = true; }
    if (body.vx !== 0) {
      const col = Math.floor((body.x + Math.sign(body.vx) * half) / s);
      for (let r = Math.floor((body.y - body.h) / s); r <= Math.floor((body.y - 1) / s); r++) {
        if (!map.solid(col, r)) continue;
        body.x = body.vx > 0 ? col * s - half - 0.01 : (col + 1) * s + half + 0.01;
        body.hitWall = true;
        break;
      }
    }

    const prevY = body.y;
    body.y += body.vy;
    body.onGround = false;
    const first = Math.floor((body.x - half) / s), end = Math.floor((body.x + half - 0.01) / s);
    for (let c = first; c <= end; c++) {
      if (body.vy >= 0) {
        const r = Math.floor(body.y / s), top = r * s;
        if (map.solid(c, r) || (map.at(c, r) === '=' && prevY <= top)) {
          body.y = top; body.vy = 0; body.onGround = true;
        }
      } else {
        const r = Math.floor((body.y - body.h) / s);
        if (map.solid(c, r)) { body.y = (r + 1) * s + body.h; body.vy = 0; }
      }
    }
    return body;
  }

  // One step of the player: running, jumping, sliding down walls and jumping off them.
  // Returns 'jump' or 'walljump' when one happens. `wall` is -1, 0 or 1 afterwards.
  function stepHero(p, map, move, jumped, held = true) {
    let event = null;
    p.lock = Math.max(0, (p.lock || 0) - 1);
    if (!p.lock) { p.vx = move * 4.2; if (move) p.face = move; }
    p.wall = !p.onGround && !p.lock && move && map.solidAt(p.x + move * (p.w / 2 + 3), p.y - 50) ? move : 0;
    // forgiving jumps: a little late off a ledge, or a little early before landing, still counts
    p.coyote = p.onGround ? 7 : Math.max(0, (p.coyote || 0) - 1);
    p.buffer = jumped ? 7 : Math.max(0, (p.buffer || 0) - 1);
    if (p.buffer && p.coyote) { p.vy = -12.5; p.rising = true; p.buffer = p.coyote = 0; p.onGround = false; event = 'jump'; }
    else if (jumped && p.wall) {
      p.vy = -12; p.vx = -p.wall * 4.6; p.face = -p.wall; p.lock = 10; p.wall = 0; p.rising = true; p.buffer = 0; event = 'walljump';
    }
    // letting go of jump early makes a shorter hop
    if (p.vy >= 0) p.rising = false;
    else if (p.rising && !held && p.vy < -6) { p.vy = -6; p.rising = false; }
    p.vy = Math.min(p.vy + 0.65, p.wall && p.vy > 0 ? 2.2 : 14);
    moveBody(p, map);
    return event;
  }

  // Keeps the target a bit left of centre and never scrolls past the map edges.
  function followCamera(cam, target, viewWidth, viewHeight, map) {
    const clamp = (v, max) => Math.max(0, Math.min(max, v));
    cam.x += (clamp(target.x - viewWidth * 0.4, map.width - viewWidth) - cam.x) * 0.15;
    cam.y += (clamp(target.y - viewHeight * 0.65, map.height - viewHeight) - cam.y) * 0.12;
  }

  root.Engine = { STEP, createInput, createLoop, createTileMap, moveBody, stepHero, followCamera };
})(typeof window !== 'undefined' ? window : globalThis);
