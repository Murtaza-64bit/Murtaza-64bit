// The "old cartoon" look: painted backgrounds behind inked characters, and film wear on top.
(() => {
  const W = 960, H = 540;
  let seed = 7;
  const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  function layer(draw) {
    const c = document.createElement('canvas');
    c.width = W; c.height = H;
    draw(c.getContext('2d'));
    return c;
  }

  // soft watercolour blotch
  function wash(g, x, y, r, color) {
    const grad = g.createRadialGradient(x, y, r * 0.2, x, y, r);
    grad.addColorStop(0, color);
    grad.addColorStop(1, color.replace(/[\d.]+\)$/, '0)'));
    g.fillStyle = grad;
    g.fillRect(x - r, y - r, r * 2, r * 2);
  }

  const sky = layer(g => {
    const grad = g.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0, '#9fbcb4'); grad.addColorStop(0.55, '#e6d8ac'); grad.addColorStop(1, '#eab98a');
    g.fillStyle = grad;
    g.fillRect(0, 0, W, H);
    const tints = ['rgba(255,248,220,0.28)', 'rgba(120,150,150,0.16)', 'rgba(220,150,110,0.14)'];
    for (let i = 0; i < 150; i++) wash(g, rand() * W, rand() * H, 30 + rand() * 90, tints[i % 3]);
  });

  // painted shapes repeat every screen width, so each one is drawn three times
  const wrapped = (g, draw) => [-W, 0, W].forEach(dx => { g.save(); g.translate(dx, 0); draw(); g.restore(); });

  function hills(base, height, color, dark, trees) {
    return layer(g => {
      for (let i = 0; i < 7; i++) {
        const x = i * W / 7 + rand() * 60, rx = 110 + rand() * 90, ry = height * (0.6 + rand() * 0.6);
        const hasTree = trees && i % 2 === 0;
        wrapped(g, () => {
          if (hasTree) {
            g.fillStyle = '#7c6248'; g.fillRect(x - 6, base - ry - 55, 12, 65);
            g.fillStyle = dark;
            [[0, -80, 34], [-24, -60, 26], [24, -60, 26]].forEach(([dx, dy, r]) => {
              g.beginPath(); g.arc(x + dx, base - ry + dy, r, 0, Math.PI * 2); g.fill();
            });
          }
          const grad = g.createLinearGradient(0, base - ry, 0, base);
          grad.addColorStop(0, color); grad.addColorStop(1, dark);
          g.fillStyle = grad;
          g.beginPath(); g.ellipse(x, base, rx, ry, 0, Math.PI, 0); g.fill();
          g.fillRect(x - rx, base - 1, rx * 2, H - base);
        });
      }
    });
  }

  const far = hills(440, 170, 'rgba(146,170,148,0.85)', 'rgba(120,146,132,0.85)', false);
  const near = hills(500, 110, '#b3ad6c', '#8d8b55', true);

  const grain = [0, 1, 2].map(() => {
    const c = document.createElement('canvas');
    c.width = W / 2; c.height = H / 2;
    const g = c.getContext('2d'), img = g.createImageData(c.width, c.height);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = rand() < 0.5 ? 0 : 255;
      img.data.set([v, v, v, rand() * 26], i);
    }
    g.putImageData(img, 0, 0);
    return c;
  });

  const vignette = layer(g => {
    const grad = g.createRadialGradient(W / 2, H / 2, H * 0.42, W / 2, H / 2, W * 0.62);
    grad.addColorStop(0, 'rgba(40,20,5,0)'); grad.addColorStop(1, 'rgba(40,20,5,0.62)');
    g.fillStyle = grad;
    g.fillRect(0, 0, W, H);
  });

  window.Film = {
    background(ctx, camX, lift = 0) {
      ctx.drawImage(sky, 0, 0);
      [[far, 0.15], [near, 0.4]].forEach(([img, speed]) => {
        const x = -((camX * speed) % W);
        ctx.drawImage(img, x, lift * speed);
        ctx.drawImage(img, x + W, lift * speed);
      });
    },
    // grain, scratches, dust and flicker, drawn last; changes 12 times a second like old film
    overlay(ctx, frame) {
      const tick = Math.floor(frame / 5);
      const noise = n => Math.abs(Math.sin(n * 12.9898) * 43758.5453) % 1;
      ctx.drawImage(grain[tick % 3], 0, 0, W, H);
      ctx.fillStyle = 'rgba(150,100,40,0.07)';
      ctx.fillRect(0, 0, W, H);
      ctx.fillStyle = 'rgba(255,245,220,' + noise(tick) * 0.04 + ')';
      ctx.fillRect(0, 0, W, H);
      if (noise(tick + 3) > 0.6) {
        ctx.fillStyle = 'rgba(30,15,5,0.28)';
        ctx.fillRect(noise(tick + 5) * W, 0, 1.2, H);
      }
      for (let i = 0; i < 3; i++) {
        ctx.beginPath();
        ctx.arc(noise(tick + i * 7) * W, noise(tick + i * 13) * H, 1 + noise(tick + i) * 2.5, 0, Math.PI * 2);
        ctx.fillStyle = 'rgba(30,15,5,0.4)';
        ctx.fill();
      }
      ctx.drawImage(vignette, 0, 0);
    },
  };
})();
