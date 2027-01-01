# المرحلة الأولى: من أين تُبنى

- `../art-src/` يرسم الشخصيات والقطع من الصفر: `python3 sheets.py <مجلد>` ثم `python3 props.py <مجلد>`.
- `build.py` يأخذ نسخة اللعبة في الالتزام `d5da9f8` ويضع فوقها ملفات هذا المجلد، ويكتب `game.html`.
- `stage1.js` الرسم والقواعد، `map1.js` الطريق، `scenery.js` و`sky.glsl.js` المكان، `slots.js` الحفظ والقدرات، `reward.js` المكافآت، `words.js` الكلام، `style.css` الشاشات.
