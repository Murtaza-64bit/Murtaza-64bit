// The swordsman: black scarf, black clothes, a long sword. Front is +z. Its arm, legs and scarf move in 'animate'.
import * as THREE from "three";

// Black cloth with a woven grain, so that it does not look like plastic.
const clothTexture = (() => {
  const size = 128, canvas = document.createElement("canvas");
  canvas.width = canvas.height = size;
  const g = canvas.getContext("2d");
  g.fillStyle = "#ffffff";
  g.fillRect(0, 0, size, size);
  const image = g.getImageData(0, 0, size, size), d = image.data;
  for (let i = 0; i < d.length; i += 4) {
    const n = 200 + Math.random() * 55;
    d[i] = d[i + 1] = d[i + 2] = n;
  }
  g.putImageData(image, 0, 0);
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.wrapS = texture.wrapT = THREE.RepeatWrapping;
  return texture;
})();
const cloth = new THREE.MeshStandardMaterial({ color: "#16131d", map: clothTexture, roughness: 0.8 });
const skin = new THREE.MeshStandardMaterial({ color: "#e2b48c", roughness: 0.7 });
const steel = new THREE.MeshStandardMaterial({ color: "#d9e2ee", roughness: 0.3, metalness: 0.6 });
const gold = new THREE.MeshStandardMaterial({ color: "#d6a64a", roughness: 0.5, metalness: 0.3 });
const eyes = new THREE.MeshStandardMaterial({ color: "#0b0a10", roughness: 1 });

export function createKnight() {
  const group = new THREE.Group();
  const add = (width, height, depth, material, x, y, z, parent = group) => {
    const mesh = new THREE.Mesh(new THREE.BoxGeometry(width, height, depth), material);
    mesh.position.set(x, y, z);
    mesh.castShadow = true;
    parent.add(mesh);
    return mesh;
  };
  const pivot = (x, y, z, parent = group) => {
    const joint = new THREE.Group();
    joint.position.set(x, y, z);
    parent.add(joint);
    return joint;
  };

  add(0.46, 0.62, 0.3, cloth, 0, 1.05, 0);            // torso
  add(0.26, 0.26, 0.26, skin, 0, 1.5, 0);             // head
  add(0.3, 0.1, 0.3, cloth, 0, 1.67, -0.01);          // hood
  add(0.05, 0.04, 0.02, eyes, -0.07, 1.52, 0.14);     // eyes
  add(0.05, 0.04, 0.02, eyes, 0.07, 1.52, 0.14);

  const legL = pivot(-0.12, 0.7, 0), legR = pivot(0.12, 0.7, 0);
  add(0.17, 0.7, 0.19, cloth, 0, -0.35, 0, legL);
  add(0.17, 0.7, 0.19, cloth, 0, -0.35, 0, legR);

  const armL = pivot(-0.33, 1.3, 0);
  add(0.14, 0.52, 0.14, cloth, 0, -0.26, 0, armL);
  add(0.14, 0.12, 0.14, skin, 0, -0.56, 0, armL);

  // The sword arm: the hilt is in the hand, the blade hangs along the arm.
  const armR = pivot(0.33, 1.3, 0);
  add(0.14, 0.52, 0.14, cloth, 0, -0.26, 0, armR);
  add(0.14, 0.12, 0.14, skin, 0, -0.56, 0, armR);
  add(0.22, 0.06, 0.07, gold, 0, -0.62, 0, armR);
  add(0.06, 1.0, 0.025, steel, 0, -1.15, 0, armR);

  // Scarf: a long strip behind the neck that flutters when running.
  const scarf = pivot(0, 1.4, -0.12);
  add(0.2, 0.1, 0.9, cloth, 0, -0.02, -0.42, scarf);

  let swing = null, clock = 0;
  return {
    group,
    /** Starts a slash. A big one (the seventh charged hit) is wider and slower. */
    swing(big) { swing = { t: 0, big, length: big ? 0.5 : 0.34 }; },
    /** Seconds since the slash began, or -1 when no slash is on. */
    get elapsed() { return swing ? swing.t : -1; },
    get big() { return swing ? swing.big : false; },
    animate(dt, speed) {
      clock += dt;
      const run = Math.min(1, speed / 4.5);
      legL.rotation.x = Math.sin(clock * 9) * 0.7 * run;
      legR.rotation.x = -Math.sin(clock * 9) * 0.7 * run;
      armL.rotation.x = -Math.sin(clock * 9) * 0.5 * run;
      scarf.rotation.x = -0.25 - 0.35 * run + Math.sin(clock * 6) * 0.08;
      if (!swing) {
        armR.rotation.x = 0.2 + Math.sin(clock * 3) * 0.03 - 0.25 * run;
        armR.rotation.z = -0.15;
        return;
      }
      swing.t += dt;
      const k = Math.min(1, swing.t / swing.length);
      // Souls-style: the blade starts out to the side and sweeps flat across the front, at the height of the chest.
      armR.rotation.x = -0.3 - 0.25 * k;
      armR.rotation.z = swing.big ? THREE.MathUtils.lerp(1.9, -1.3, k) : THREE.MathUtils.lerp(1.5, -1.0, k);
      if (k >= 1) swing = null;
    },
  };
}
