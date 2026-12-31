// نقطة ضعف 3D: a swordsman fights the giant baker in a round arena. Keep the parts (world, rules, picture, flow), replace what is in them.
// The giant has its own file, giant.js; the swordsman, knight.js.
import * as THREE from "three";
import { createBursts, createShake, createSound } from "./kit/feel.js";
import { createHud, createRecord } from "./kit/hud.js";
import { createInput } from "./kit/input.js";
import { createStage } from "./kit/stage.js";
import { createWalker, createWorld } from "./kit/walker.js";
import { createGiant, MAX_HP } from "./giant.js";
import { createKnight } from "./knight.js";

const ARENA = 13, HEARTS = 5, PIPS = 7, SWING_HIT = 0.16, INVULNERABLE = 1.1, DODGE = 0.9;
// Reach of the blade, measured from the giant's centre. The giant is about 1.5 wide, the blade about 2 long.
const REACH = 4.6, GIANT_REACH = 5.2, WEAK_REACH = 3.6;
const stage = createStage({ sky: "#1b1530", sun: "#ffe7c8", sunFrom: [6, 14, 8], ambient: 0.4, fog: [30, 70], shadowRadius: 24, look: "film", exposure: 0.95 });
// A cool rim light from behind, so that the figures stand out of the dark arena.
const rim = new THREE.DirectionalLight("#8fa8ff", 1.6);
rim.position.set(-9, 7, -12);
stage.scene.add(rim);
// A dark edge around the picture, as in a film still.
const vignette = document.createElement("div");
vignette.style.cssText = "position:fixed;inset:0;pointer-events:none;background:radial-gradient(ellipse at center,transparent 45%,#000b 100%);z-index:5";
document.body.append(vignette);
const input = createInput(stage.canvas, { buttons: ["jump", "action", "run"], stick: "anywhere" });
const sound = createSound(), bursts = createBursts(stage.scene), shake = createShake(stage.camera);
const hud = createHud({ hearts: "القلوب", boss: "الزعيم", charge: "الشحن" }, { onSound: () => (sound.mute(), sound.muted) });
const record = createRecord("weak-point-3d-best");
const world = createWorld();
const game = { phase: "loading", time: 0, hearts: HEARTS, pips: 0, invulnerable: 0, dodge: 0 };
window.__game = game;

// ---- World -------------------------------------------------------------------------------------------------------------
// A surface with grain, so that stone and cloth do not look like flat paint.
function grain(base, spread, repeat = 3) {
  const size = 256, canvas = document.createElement("canvas");
  canvas.width = canvas.height = size;
  const g = canvas.getContext("2d");
  g.fillStyle = base;
  g.fillRect(0, 0, size, size);
  const image = g.getImageData(0, 0, size, size), d = image.data;
  for (let i = 0; i < d.length; i += 4) {
    const n = (Math.random() - 0.5) * spread;
    d[i] = Math.min(255, Math.max(0, d[i] + n));
    d[i + 1] = Math.min(255, Math.max(0, d[i + 1] + n));
    d[i + 2] = Math.min(255, Math.max(0, d[i + 2] + n));
  }
  g.putImageData(image, 0, 0);
  const texture = new THREE.CanvasTexture(canvas);
  texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
  texture.repeat.set(repeat, repeat);
  texture.colorSpace = THREE.SRGBColorSpace;
  return texture;
}
const stone = new THREE.MeshStandardMaterial({ color: "#ffffff", map: grain("#3a3446", 46, 4), roughness: 0.95 });
const rimMaterial = new THREE.MeshStandardMaterial({ color: "#8f7cc4", roughness: 0.45, metalness: 0.2, emissive: "#3b2a6b", emissiveIntensity: 0.3 });

function buildArena() {
  const floor = new THREE.Mesh(new THREE.CylinderGeometry(ARENA, ARENA + 0.6, 0.6, 56), stone);
  floor.position.y = -0.3;
  floor.receiveShadow = true;
  stage.scene.add(floor);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(ARENA, 0.18, 8, 80), rimMaterial);
  rim.rotation.x = Math.PI / 2;
  rim.position.y = 0.02;
  stage.scene.add(rim);
  const pillarGeometry = new THREE.CylinderGeometry(0.55, 0.7, 3.2, 10);
  for (let i = 0; i < 24; i++) {
    const angle = (i / 24) * Math.PI * 2, x = Math.cos(angle) * ARENA, z = Math.sin(angle) * ARENA;
    const pillar = new THREE.Mesh(pillarGeometry, stone);
    pillar.position.set(x, 1.6, z);
    pillar.castShadow = pillar.receiveShadow = true;
    stage.scene.add(pillar);
    world.post({ x, z, radius: 0.6, height: 3.2 });
  }
  // The ground for the walker. Its top is at y = 0.
  world.box({ x: 0, y: -1, z: 0, width: 80, height: 1, length: 80 });
  world.build();
}

// ---- Setup -------------------------------------------------------------------------------------------------------------
buildArena();
const knight = createKnight();
stage.scene.add(knight.group);
const walker = createWalker({ world, object: knight.group, x: 0, z: ARENA - 3, facing: Math.PI, height: 1.8, radius: 0.35 });
const giant = createGiant(stage.scene, {
  player: () => walker.position,
  height: () => walker.position.y,
  hurt: (from) => hurtKnight(from),
  burst: (at, colors, count = 14) => bursts.burst({ x: at.x, y: 0.6, z: at.z }, { colors, count, speed: 4 }),
  shake: amount => shake.add(amount),
  form: n => {
    sound.play("hit", { loud: 1.5 });
    shake.add(0.8);
    hud.note(n === 2 ? "الزعيم يغضب! تظهر القرون" : "المرحلة الأخيرة: الجمرُ يشتعل");
  },
  won: () => finish(true),
});
game.player = walker.position;
game.giant = giant;
game.hurt = hurtKnight; // for tests in the browser

// ---- Camera: behind the swordsman, as seen from the giant ---------------------------------------------------------
let cameraAngle = 0;
function placeCamera(dt) {
  const p = walker.position, b = giant.pos;
  if (Math.hypot(p.x - b.x, p.z - b.z) > 0.5) {
    const target = Math.atan2(p.x - b.x, p.z - b.z);
    cameraAngle += Math.atan2(Math.sin(target - cameraAngle), Math.cos(target - cameraAngle)) * (1 - Math.exp(-4 * dt));
  }
  const distance = 7.2;
  stage.camera.position.set(p.x + Math.sin(cameraAngle) * distance, 3.8, p.z + Math.cos(cameraAngle) * distance);
  stage.camera.lookAt((p.x + b.x) / 2, 1.8, (p.z + b.z) / 2);
}

// ---- Rules -------------------------------------------------------------------------------------------------------------
function hurtKnight(from) {
  if (game.phase !== "play" || game.invulnerable > 0) return;
  game.hearts = Math.max(0, game.hearts - 1);
  game.invulnerable = INVULNERABLE;
  hud.set("hearts", game.hearts + " / " + HEARTS);
  const p = walker.position, dx = p.x - from.x, dz = p.z - from.z, d = Math.hypot(dx, dz) || 1;
  walker.velocity.x += (dx / d) * 7;
  walker.velocity.z += (dz / d) * 7;
  walker.velocity.y = 4;
  sound.play("hit", { loud: 1.4 });
  shake.add(0.7);
  bursts.burst({ x: p.x, y: 1, z: p.z }, { colors: ["#ff3046", "#ffd0d6"], count: 20 });
  if (game.hearts <= 0) void finish(false);
}

function setPips(value) {
  game.pips = value;
  hud.set("charge", value + " / " + PIPS);
}

// The swordsman's slash. A hit on the giant adds a charge. The seventh charge makes the next slash a giant strike, which does most
// damage when the weak point is open.
function resolveSlash(big) {
  const b = giant.pos, p = walker.position;
  const d = Math.hypot(p.x - b.x, p.z - b.z);
  const weak = giant.weakPoint();
  const weakDistance = Math.hypot(weak.x - p.x, weak.z - p.z);
  if (big) {
    if (d < GIANT_REACH) {
      if (giant.exposed && weakDistance < WEAK_REACH) {
        giant.hurt(12);
        freeze(0.18);
        shake.add(1);
        hud.note("نقطة الضعف! ضربة كبرى");
        bursts.burst(weak, { colors: ["#ff3046", "#fff"], count: 40, speed: 6 });
        sound.play("pickup", { pitch: 0.7 });
      } else {
        giant.hurt(4);
        bursts.burst(b, { colors: ["#fff", "#c9a7ff"], count: 36, speed: 6 });
        giant.flash();
        freeze(0.1);
        sound.play("hit", { loud: 1.2 });
      }
      shake.add(0.8);
    }
    setPips(0);
    return;
  }
  if (d < REACH) {
    const onWeak = giant.exposed && weakDistance < WEAK_REACH;
    giant.hurt(onWeak ? 3 : 1);
    giant.flash();
    freeze(onWeak ? 0.12 : 0.07);
    shake.add(onWeak ? 0.6 : 0.3);
    // Sparks where the blade meets the giant's side.
    bursts.burst({ x: (p.x + b.x) / 2, y: 1.6, z: (p.z + b.z) / 2 }, { colors: ["#fff3b0", "#ffd166", "#ff8a3d"], count: 22, speed: 5, life: 0.45 });
    if (onWeak) {
      bursts.burst(weak, { colors: ["#ff3046", "#ffd0d6"], count: 18 });
      hud.note("نقطة الضعف!", 0.8);
    }
    sound.play("step", { pitch: 1.6, loud: 2 });
    setPips(Math.min(PIPS, game.pips + 1));
  }
}

function begin() {
  giant.reset();
  walker.moveTo(new THREE.Vector3(0, 0, ARENA - 3), Math.PI);
  cameraAngle = 0;
  Object.assign(game, { phase: "play", time: 0, hearts: HEARTS, invulnerable: 0, dodge: 0 });
  setPips(0);
  hud.set("hearts", HEARTS + " / " + HEARTS);
  hud.set("boss", "100%");
  hud.note("اصمد. ابحث عن النقطة الحمراء.", 2.2);
}

async function finish(won) {
  if (game.phase !== "play") return;
  game.phase = "end";
  sound.play(won ? "win" : "lose");
  const took = Math.ceil(game.time);
  const best = record.offer(took);
  await hud.card(won
    ? { title: "انتهت المعركة", text: "أنهيت الخباز الجائع في " + took + " ثانية.\nأفضل زمن: " + best + " ثانية.", button: "أعد المعركة" }
    : { title: "سقطت", text: "الخباز ما زال واقفاً. هل تعود؟", button: "حاول مجدداً" });
  begin();
}

// ---- Loop --------------------------------------------------------------------------------------------------------------
let swingHit = false, mouseAttack = false, hitStop = 0;
// A brief freeze when a blow lands, so that the hit reads as a hit.
const freeze = seconds => { hitStop = Math.max(hitStop, seconds); };
// A left click on the scene is a slash too, the same as E.
stage.canvas.addEventListener("pointerdown", e => { if (e.pointerType === "mouse" && e.button === 0) mouseAttack = true; });
stage.onStep(dt => {
  input.update();
  if (game.phase !== "play") return;
  if (hitStop > 0) { hitStop -= dt; return; }
  game.time += dt;
  game.invulnerable = Math.max(0, game.invulnerable - dt);
  game.dodge = Math.max(0, game.dodge - dt);

  // Dodge roll: a short push in the direction you press (away from the giant if you press nothing).
  if (input.pressed("run") && game.dodge <= 0) {
    const p = walker.position, b = giant.pos;
    let dx = input.x * Math.cos(cameraAngle) - input.y * Math.sin(cameraAngle);
    let dz = -input.x * Math.sin(cameraAngle) - input.y * Math.cos(cameraAngle);
    if (Math.hypot(dx, dz) < 0.1) { dx = p.x - b.x; dz = p.z - b.z; }
    const d = Math.hypot(dx, dz) || 1;
    walker.velocity.x += (dx / d) * 13;
    walker.velocity.z += (dz / d) * 13;
    game.dodge = DODGE;
    game.invulnerable = Math.max(game.invulnerable, 0.3);
    sound.play("jump", { pitch: 1.4 });
  }

  walker.step(dt, input, cameraAngle);

  // The giant is a body: the swordsman cannot walk through it.
  const p = walker.position, b = giant.pos;
  const dx = p.x - b.x, dz = p.z - b.z, d = Math.hypot(dx, dz);
  if (d < 2.2 && d > 0.001) {
    walker.moveTo(new THREE.Vector3(b.x + (dx / d) * 2.2, p.y, b.z + (dz / d) * 2.2), walker.facing);
  }

  // The slash: it starts on a press, and hits a moment later when the blade is out.
  const wantsSlash = input.pressed("action") || mouseAttack;
  mouseAttack = false;
  if (wantsSlash && knight.elapsed < 0) {
    knight.swing(game.pips >= PIPS);
    swingHit = false;
    sound.play("tick", { pitch: game.pips >= PIPS ? 0.6 : 1.4 });
  }
  if (knight.elapsed >= SWING_HIT && !swingHit) {
    swingHit = true;
    resolveSlash(knight.big);
  }

  giant.update(dt);
  hud.set("boss", Math.ceil((giant.hp / MAX_HP) * 100) + "%");
});

stage.onFrame(dt => {
  placeCamera(dt);
  stage.focus(walker.position);
  knight.animate(dt, walker.velocity.length());
  bursts.update(dt);
  // Dust in the air, drifting slowly in the light.
  if (Math.random() < dt * 4) {
    const angle = Math.random() * Math.PI * 2, distance = Math.random() * 11;
    bursts.burst({ x: Math.cos(angle) * distance, y: 0.5 + Math.random() * 4, z: Math.sin(angle) * distance }, { colors: ["#e6dcff", "#ffd9a8"], count: 1, speed: 0.15, life: 5 });
  }
  shake.apply(dt);
});

// ---- Start -------------------------------------------------------------------------------------------------------------
stage.start();
game.phase = "start";
hud.card({
  title: "نقطة ضعف",
  text: "اهزم الخباز الجائع. اضرب 7 مرات لتشحن سيفك، ثم الضربة السابعة تصيب نقطة الضعف الحمراء حين تنفتح.\n"
    + (input.touch ? "إبهام يسار للحركة، أزرار للهجوم والقفز والتدحرج." : "WASD للحركة، J للضرب، Space للقفز، Shift للتدحرج."),
  button: "ابدأ",
}).then(() => {
  sound.wake();
  begin();
});
hud.set("hearts", HEARTS + " / " + HEARTS);
hud.set("boss", "100%");
hud.set("charge", "0 / " + PIPS);
game.ready = true;
