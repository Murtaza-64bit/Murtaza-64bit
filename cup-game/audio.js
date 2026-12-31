// Original ragtime-style tune and sound effects, synthesised in the browser (no audio files).
(() => {
  let ac, out, muted = false, step = 0, next = 0;
  const BEAT = 0.2; // one eighth note
  const CHORDS = [[48, 64, 67, 70], [53, 63, 65, 69], [48, 64, 67, 70], [55, 62, 65, 71]]; // C7 F7 C7 G7
  const TUNE = [76, 0, 75, 76, 79, 0, 76, 72,  77, 0, 75, 77, 81, 0, 77, 72,
                76, 79, 82, 79, 76, 0, 72, 75,  74, 77, 79, 0, 83, 79, 74, 0];
  const hz = n => 440 * Math.pow(2, (n - 69) / 12);

  function tone(freq, at, length, type, volume, slideTo) {
    const o = ac.createOscillator(), g = ac.createGain();
    o.type = type;
    o.frequency.setValueAtTime(freq, at);
    if (slideTo) o.frequency.exponentialRampToValueAtTime(slideTo, at + length);
    g.gain.setValueAtTime(volume, at);
    g.gain.exponentialRampToValueAtTime(0.001, at + length);
    o.connect(g).connect(out);
    o.start(at);
    o.stop(at + length + 0.02);
  }

  function schedule() {
    while (next < ac.currentTime + 0.25) {
      const chord = CHORDS[Math.floor(step / 8) % CHORDS.length];
      const swing = step % 2 ? BEAT * 0.28 : 0;
      if (step % 4 === 0) tone(hz(chord[0] - 12), next, 0.3, 'triangle', 0.3);
      if (step % 4 === 2) chord.slice(1).forEach(n => tone(hz(n), next, 0.14, 'square', 0.035));
      const note = TUNE[step % TUNE.length];
      if (note) tone(hz(note), next + swing, 0.22, 'sawtooth', 0.05);
      next += BEAT;
      step++;
    }
  }

  function unlock() {
    if (ac) return ac.resume();
    const Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) return;
    ac = new Ctx();
    out = ac.createGain();
    out.gain.value = muted ? 0 : 0.6;
    out.connect(ac.destination);
    next = ac.currentTime + 0.1;
    setInterval(schedule, 60);
  }
  addEventListener('keydown', unlock);
  addEventListener('pointerdown', unlock);

  const EFFECTS = {
    jump: [300, 600, 0.14, 'square', 0.12], shoot: [900, 500, 0.06, 'square', 0.05],
    dash: [200, 900, 0.16, 'sawtooth', 0.1], parry: [700, 1500, 0.2, 'triangle', 0.3],
    coin: [1100, 1600, 0.12, 'triangle', 0.2], hurt: [400, 90, 0.35, 'sawtooth', 0.22],
    pop: [500, 120, 0.15, 'square', 0.14], ex: [150, 1200, 0.3, 'sawtooth', 0.18],
    win: [500, 1500, 0.6, 'triangle', 0.3],
  };

  window.Sound = {
    play(name) {
      if (!ac) return;
      const [from, to, length, type, volume] = EFFECTS[name];
      tone(from, ac.currentTime, length, type, volume, to);
    },
    toggle() { muted = !muted; if (out) out.gain.value = muted ? 0 : 0.6; },
  };
})();
