// The giant baker, "الخباز الجائع". Three forms, seven attacks. Each attack is a small script: 'yield seconds' waits, and
// 'yield 0' lets it run once per frame (it reads 'giant.dt'). Every attack shows a red warning first, then hits. The weak point (the
// red crystal on the chest) opens after a few of them: a stagger, a landing or a stun. Hitting it then does the most damage.
import * as THREE from "three";

export const MAX_HP = 60;
const RED = "#ff3046", ARENA = 13;
const warnMaterial = () => new THREE.MeshBasicMaterial({ color: RED, transparent: true, opacity: 0.4, depthWrite: false, side: THREE.DoubleSide });
const clamp = (value, low, high) => Math.min(high, Math.max(low, value));

export function createGiant(scene, ctx) {
  const root = new THREE.Group(), pivot = new THREE.Group(), warn = new THREE.Group();
  root.add(pivot);
  scene.add(root, warn);

  const mat = (color, roughness = 0.9) => new THREE.MeshStandardMaterial({ color, roughness });
  // Dough and crust with a mottled surface, so that the baker looks baked, not painted.
  const flour = (base, spread) => {
    const size = 256, canvas = document.createElement("canvas");
    canvas.width = canvas.height = size;
    const g = canvas.getContext("2d");
    g.fillStyle = "#ffffff";
    g.fillRect(0, 0, size, size);
    const image = g.getImageData(0, 0, size, size), d = image.data;
    for (let i = 0; i < d.length; i += 4) {
      const n = 255 - Math.random() * spread;
      d[i] = d[i + 1] = d[i + 2] = n;
    }
    g.putImageData(image, 0, 0);
    const texture = new THREE.CanvasTexture(canvas);
    texture.colorSpace = THREE.SRGBColorSpace;
    texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
    return new THREE.MeshStandardMaterial({ color: base, map: texture, roughness: 0.9 });
  };
  const dough = flour("#c58b56", 60), crust = flour("#8a5230", 90), apron = flour("#f3eee2", 25), hat = flour("#fbfbf5", 15), dark = mat("#2a1b14");
  const horn = mat("#3b2a24"), flame = new THREE.MeshStandardMaterial({ color: "#ff6a3d", emissive: "#ff3d1a", emissiveIntensity: 0.6 });
  const part = (geometry, material, x, y, z, parent = pivot) => {
    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    parent.add(mesh);
    return mesh;
  };

  part(new THREE.CylinderGeometry(1.25, 1.5, 3, 18), dough, 0, 2.0, 0);            // body
  part(new THREE.CylinderGeometry(1.52, 1.52, 0.5, 18), crust, 0, 0.7, 0);         // belt of crust
  part(new THREE.BoxGeometry(1.6, 2.1, 0.16), apron, 0, 1.8, 1.2);                 // apron
  const armL = new THREE.Group(), armR = new THREE.Group();
  armL.position.set(-1.45, 3.2, 0); armR.position.set(1.45, 3.2, 0);
  pivot.add(armL, armR);
  part(new THREE.CylinderGeometry(0.38, 0.45, 2.2, 12), dough, 0, -1.1, 0, armL);
  part(new THREE.SphereGeometry(0.5, 12, 10), crust, 0, -2.3, 0.1, armL);
  part(new THREE.CylinderGeometry(0.38, 0.45, 2.2, 12), dough, 0, -1.1, 0, armR);
  part(new THREE.SphereGeometry(0.5, 12, 10), crust, 0, -2.3, 0.1, armR);
  part(new THREE.CylinderGeometry(0.14, 0.14, 1.8, 10), mat("#b07a46"), 0, -2.1, 0.95, armR); // rolling pin
  const head = new THREE.Group();
  head.position.set(0, 4.3, 0);
  pivot.add(head);
  part(new THREE.SphereGeometry(0.98, 20, 14), dough, 0, 0, 0, head);
  part(new THREE.CylinderGeometry(0.9, 1.0, 0.75, 16), hat, 0, 0.9, 0, head);      // chef hat
  part(new THREE.SphereGeometry(0.13, 8, 6), dark, -0.36, 0.1, 0.9, head);          // eyes
  part(new THREE.SphereGeometry(0.13, 8, 6), dark, 0.36, 0.1, 0.9, head);
  const mouth = part(new THREE.TorusGeometry(0.3, 0.07, 8, 16, Math.PI), dark, 0, -0.38, 0.9, head);
  mouth.rotation.z = Math.PI;
  const horns = new THREE.Group();
  horns.visible = false;
  head.add(horns);
  for (const side of [-1, 1]) {
    const tip = part(new THREE.ConeGeometry(0.16, 0.95, 6), horn, side * 0.75, 0.8, 0, horns);
    tip.rotation.z = -side * 0.5;
  }
  // The weak point: a crystal on the chest. Dull while covered, bright when open.
  const weakMaterial = new THREE.MeshStandardMaterial({ color: "#5a1d2a", emissive: RED, emissiveIntensity: 0.2, roughness: 0.3 });
  const weak = part(new THREE.OctahedronGeometry(0.5), weakMaterial, 0, 2.5, 1.32);

  const giant = {
    pos: root.position,
    exposed: false,
    raise: 0,
    dt: 0,
    hp: MAX_HP,
    form: 1,
    dead: false,
    weakPoint(out = new THREE.Vector3()) { return weak.getWorldPosition(out); },
    reset() {
      Object.assign(root.position, { x: 0, y: 0, z: 0 });
      root.rotation.set(0, 0, 0);
      root.visible = true;
      this.hp = MAX_HP;
      this.form = 1;
      this.dead = false;
      this.exposed = false;
      this.raise = 0;
      this.setForm(1);
      script = null;
      wait = 1.6;
      clearWarn();
    },
    /** Takes damage. 'weak' only matters for the message. Forms change at 2/3 and 1/3 of the health. */
    hurt(amount) {
      if (this.dead) return;
      this.hp = Math.max(0, this.hp - amount);
      const form = this.hp > MAX_HP * 2 / 3 ? 1 : this.hp > MAX_HP / 3 ? 2 : 3;
      if (form !== this.form) {
        this.setForm(form);
        ctx.form(form);
      }
      if (this.hp <= 0) {
        this.dead = true;
        script = null;
        clearWarn();
        ctx.won();
      }
    },
    setForm(form) {
      this.form = form;
      const s = [1, 1.12, 1.26][form - 1];
      pivot.scale.set(s, s, s);
      horns.visible = form >= 2;
      horns.scale.setScalar(form === 3 ? 1.4 : 1);
      dough.color.set(form === 3 ? "#b5642e" : form === 2 ? "#c58b56" : "#c58b56");
      flame.emissiveIntensity = form === 3 ? 1.2 : 0.6;
    },
    /** A short white flash on the body, so that every hit can be seen. */
    flash() { flashTime = 0.14; },
    update(dt) {
      this.dt = dt;
      flashTime = Math.max(0, flashTime - dt);
      dough.emissive.set("#ffffff");
      dough.emissiveIntensity = flashTime * 5;
      const t = performance.now() / 1000;
      if (this.dead) {
        root.rotation.x = Math.min(Math.PI / 2, root.rotation.x + dt * 1.2);
        root.position.y = Math.max(-2.5, root.position.y - dt * 0.9);
        return;
      }
      // Breathing, and arms raised for the overhead cut.
      pivot.position.y = Math.sin(t * 2.2) * 0.05;
      armL.rotation.x = Math.sin(t * 2.2) * 0.05 - this.raise * 2.6;
      armR.rotation.x = Math.sin(t * 2.2 + 1) * 0.05 - this.raise * 2.6;
      // The weak point glows and pulses while open.
      weakMaterial.emissiveIntensity = this.exposed ? 1.4 + Math.sin(t * 14) * 0.6 : 0.2;
      weakMaterial.color.set(this.exposed ? "#ff3d5c" : "#5a1d2a");
      // The script.
      if (wait > 0) wait -= dt;
      else if (script) {
        const step = script.next();
        if (step.done) { script = null; clearWarn(); wait = 0.9; }
        else wait = step.value ?? 0;
      } else {
        wait = 0.9;
        script = attack(pick());
      }
      root.position.x = clamp(root.position.x, -ARENA + 2, ARENA - 2);
      root.position.z = clamp(root.position.z, -ARENA + 2, ARENA - 2);
    },
  };

  let script = null, wait = 1.6, last = -1, flashTime = 0;

  // ---- Helpers for attacks ----
  const planar = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
  const yawTo = p => Math.atan2(p.x - root.position.x, p.z - root.position.z);
  const faceTo = p => { root.rotation.y = yawTo(p); };
  const add = object => { warn.add(object); return object; };
  function clearWarn() { warn.clear(); }
  function disc(radius, x, z) {
    const mesh = new THREE.Mesh(new THREE.CircleGeometry(1, 40), warnMaterial());
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set(x, 0.05, z);
    mesh.scale.setScalar(radius);
    return add(mesh);
  }
  /** A sector in front of the giant: 'arc' radians wide, facing where it looks. */
  function sector(radius, arc) {
    const group = new THREE.Group();
    group.position.copy(root.position);
    group.rotation.y = root.rotation.y + Math.PI;
    const mesh = new THREE.Mesh(new THREE.CircleGeometry(radius, 32, Math.PI / 2 - arc / 2, arc), warnMaterial());
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.y = 0.05;
    group.add(mesh);
    return add(group);
  }
  /** A thin strip from the giant towards where it looks. */
  function strip(length, width) {
    const group = new THREE.Group();
    group.position.copy(root.position);
    group.rotation.y = root.rotation.y + Math.PI;
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(width, length), warnMaterial());
    mesh.rotation.x = -Math.PI / 2;
    mesh.position.set(0, 0.05, -length / 2);
    group.add(mesh);
    return add(group);
  }
  const inSector = (p, radius, arc) => {
    const dx = p.x - root.position.x, dz = p.z - root.position.z, d = Math.hypot(dx, dz);
    if (d > radius) return false;
    const fx = Math.sin(root.rotation.y), fz = Math.cos(root.rotation.y);
    return d < 0.01 || (dx * fx + dz * fz) / d >= Math.cos(arc / 2);
  };
  const cracks = () => ctx.burst(root.position, ["#e8b070", "#8a5230"], 24);

  // ---- The seven attacks ----
  function* stomp() {
    disc(6, root.position.x, root.position.z);
    yield 1.1;
    if (planar(ctx.player(), root.position) < 6 && ctx.height() < 0.5) ctx.hurt(root.position);
    cracks();
    clearWarn();
    yield 0.4;
  }
  function* bread() {
    for (let i = 0; i < 3; i++) {
      const target = ctx.player();
      disc(1.6, target.x, target.z);
      yield 0.9;
      if (planar(ctx.player(), target) < 1.7) ctx.hurt(target);
      ctx.burst(target, ["#f4c27a", "#9a5a2a"], 18);
      clearWarn();
      yield 0.3;
    }
  }
  function* sweep() {
    faceTo(ctx.player());
    sector(7, Math.PI * 0.9);
    yield 1.1;
    if (inSector(ctx.player(), 7, Math.PI * 0.9) && ctx.height() < 1.2) ctx.hurt(root.position);
    cracks();
    clearWarn();
    yield 0.5;
  }
  function* charge() {
    faceTo(ctx.player());
    const dx = Math.sin(root.rotation.y), dz = Math.cos(root.rotation.y);
    strip(16, 2.6);
    yield 1.0;
    let travelled = 0, hitWall = false, hitPlayer = false;
    while (travelled < 9.6 && !hitWall && !hitPlayer) {
      const step = 15 * giant.dt;
      root.position.x += dx * step;
      root.position.z += dz * step;
      travelled += step;
      if (Math.hypot(root.position.x, root.position.z) > ARENA - 2.2) hitWall = true;
      if (planar(ctx.player(), root.position) < 2.2 && ctx.height() < 1.0) { ctx.hurt(root.position); hitPlayer = true; }
      yield 0;
    }
    clearWarn();
    if (hitWall) {
      // It stuck itself on the arena wall: the weak point is open for a moment.
      ctx.shake(0.9);
      cracks();
      giant.exposed = true;
      yield 2.6;
      giant.exposed = false;
    } else yield 0.5;
  }
  function* spikes() {
    faceTo(ctx.player());
    const dx = Math.sin(root.rotation.y), dz = Math.cos(root.rotation.y);
    strip(11, 1.5);
    yield 0.9;
    clearWarn();
    for (let i = 1; i <= 6; i++) {
      const x = root.position.x + dx * i * 1.8, z = root.position.z + dz * i * 1.8;
      const spike = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.5, 6), warnMaterial());
      spike.material.opacity = 0.9;
      spike.material.color.set("#c9405a");
      spike.position.set(x, 0.75, z);
      add(spike);
      const p = ctx.player();
      if (planar(p, { x, z }) < 1.0 && ctx.height() < 0.9) ctx.hurt({ x, y: 0, z });
      yield 0.08;
    }
    yield 0.5;
  }
  function* jumpslam() {
    const target = ctx.player();
    const tx = clamp(target.x, -ARENA + 3, ARENA - 3), tz = clamp(target.z, -ARENA + 3, ARENA - 3);
    disc(4.5, tx, tz);
    yield 1.0;
    const sx = root.position.x, sz = root.position.z;
    let t = 0;
    while (t < 0.8) {
      t += giant.dt;
      const k = Math.min(1, t / 0.8);
      root.position.x = sx + (tx - sx) * k;
      root.position.z = sz + (tz - sz) * k;
      root.position.y = 4 * 4.5 * k * (1 - k);
      yield 0;
    }
    root.position.y = 0;
    clearWarn();
    ctx.shake(1);
    cracks();
    if (planar(ctx.player(), root.position) < 4.5 && ctx.height() < 1.2) ctx.hurt(root.position);
    giant.exposed = true;
    yield 2.4;
    giant.exposed = false;
  }
  function* cleave() {
    faceTo(ctx.player());
    sector(4.5, Math.PI / 3);
    giant.raise = 1;
    yield 1.3;
    if (inSector(ctx.player(), 4.5, Math.PI / 3)) ctx.hurt(root.position);
    giant.raise = 0;
    clearWarn();
    cracks();
    giant.exposed = true;
    yield 1.8;
    giant.exposed = false;
  }

  const ATTACKS = { stomp, bread, sweep, charge, spikes, jumpslam, cleave };
  const pool = () => ["stomp", "bread", "sweep", ...(giant.form >= 2 ? ["charge", "spikes"] : []), ...(giant.form >= 3 ? ["jumpslam", "cleave"] : [])];
  function pick() {
    const options = pool().filter(name => name !== last);
    last = options[Math.floor(Math.random() * options.length)];
    return last;
  }
  function attack(name) {
    return ATTACKS[name]();
  }

  giant.setForm(1);
  return giant;
}
