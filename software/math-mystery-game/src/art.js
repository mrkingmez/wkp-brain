/* Original art, drawn in code as SVG. No images, no fonts, nothing fetched. */
(function (root) {
  'use strict';
  var SKINS = ['#f3d3b5', '#e6bb92', '#c98e63', '#9a6440', '#6b4128'];

  function portrait(look, id) {
    var skin = SKINS[look.skin] || SKINS[1];
    var hc = look.hairColor || '#333';
    var s = '';
    s += '<svg viewBox="0 0 100 100" role="img" aria-hidden="true" focusable="false">';
    s += '<rect width="100" height="100" fill="' + look.bg + '"/>';
    s += '<circle cx="82" cy="18" r="30" fill="#fff" opacity=".18"/>';
    // hair behind head
    if (look.hair === 'long') {
      s += '<path d="M27 50 Q25 20 50 20 Q75 20 73 50 L77 84 L23 84Z" fill="' + hc + '"/>';
    }
    if (look.hair === 'braids') {
      s += '<rect x="25" y="46" width="8" height="34" rx="4" fill="' + hc + '"/>';
      s += '<rect x="67" y="46" width="8" height="34" rx="4" fill="' + hc + '"/>';
      s += '<path d="M27 52h4M27 60h4M27 68h4M69 52h4M69 60h4M69 68h4" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>';
    }
    // shoulders and shirt
    s += '<path d="M12 100 Q14 72 36 68 L64 68 Q86 72 88 100Z" fill="' + look.shirt + '"/>';
    s += '<path d="M42 68 L50 80 L58 68Z" fill="' + skin + '"/>';
    // neck and head
    s += '<rect x="43" y="58" width="14" height="14" rx="4" fill="' + skin + '"/>';
    s += '<ellipse cx="50" cy="45" rx="19" ry="22" fill="' + skin + '"/>';
    s += '<ellipse cx="31" cy="47" rx="3.2" ry="5" fill="' + skin + '"/><ellipse cx="69" cy="47" rx="3.2" ry="5" fill="' + skin + '"/>';
    // hair front
    var h = look.hair;
    if (h === 'short' || h === 'long' || h === 'bun' || h === 'braids' || h === 'cap') {
      s += '<path d="M30 46 Q28 20 50 21 Q72 20 70 46 Q64 33 50 33 Q36 33 30 46Z" fill="' + hc + '"/>';
    }
    if (h === 'bun') s += '<circle cx="50" cy="15" r="8" fill="' + hc + '"/>';
    if (h === 'curly') {
      var pts = [[32, 36], [40, 26], [50, 23], [60, 26], [68, 36], [31, 46], [69, 46]];
      pts.forEach(function (p) { s += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="9" fill="' + hc + '"/>'; });
    }
    if (h === 'bald') {
      s += '<path d="M31 44 Q31 40 33 38 M69 44 Q69 40 67 38" stroke="' + hc + '" stroke-width="4" fill="none" stroke-linecap="round"/>';
    }
    if (h === 'cap') {
      s += '<path d="M29 38 Q30 18 50 18 Q70 18 71 38Z" fill="' + look.shirt + '"/>';
      s += '<path d="M29 38 L16 41 Q18 45 29 44Z" fill="' + look.shirt + '"/><rect x="29" y="35" width="42" height="5" fill="#000" opacity=".15"/>';
    }
    // face
    s += '<circle cx="43" cy="45" r="2.3" fill="#1b1410"/><circle cx="57" cy="45" r="2.3" fill="#1b1410"/>';
    s += '<path d="M40 40 Q43 38 46 40 M54 40 Q57 38 60 40" stroke="' + hc + '" stroke-width="1.6" fill="none" stroke-linecap="round"/>';
    s += '<path d="M50 47 L48.5 53 L51.5 53" stroke="#000" stroke-opacity=".25" fill="none" stroke-width="1.2" stroke-linecap="round"/>';
    s += '<path d="M43 58 Q50 63 57 58" stroke="#5a2a22" stroke-width="2" fill="none" stroke-linecap="round"/>';
    // accessories
    var a = look.acc;
    if (a === 'glasses') {
      s += '<circle cx="43" cy="45" r="6.2" fill="none" stroke="#2b2b33" stroke-width="1.8"/><circle cx="57" cy="45" r="6.2" fill="none" stroke="#2b2b33" stroke-width="1.8"/><path d="M49.2 45h1.6" stroke="#2b2b33" stroke-width="1.8"/>';
    }
    if (a === 'mustache') {
      s += '<path d="M40 55 Q45 51 50 55 Q55 51 60 55 Q55 58 50 56 Q45 58 40 55Z" fill="' + hc + '"/>';
    }
    if (a === 'beard') {
      s += '<path d="M31 52 Q33 70 50 72 Q67 70 69 52 Q64 62 50 62 Q36 62 31 52Z" fill="' + hc + '"/>';
      s += '<path d="M43 58 Q50 63 57 58" stroke="#5a2a22" stroke-width="2" fill="none" stroke-linecap="round"/>';
    }
    if (a === 'hat') {
      s += '<ellipse cx="50" cy="31" rx="30" ry="6" fill="#4a3a2c"/><path d="M33 31 Q34 12 50 12 Q66 12 67 31Z" fill="#5d4a38"/><rect x="33" y="25" width="34" height="5" fill="' + look.shirt + '"/>';
    }
    if (a === 'scarf') {
      s += '<path d="M34 70 Q50 78 66 70 L68 80 Q50 88 32 80Z" fill="' + look.bg + '"/><path d="M34 70 Q50 78 66 70" stroke="#000" stroke-opacity=".2" fill="none" stroke-width="1.5"/><path d="M60 78 L64 94 L72 92 L68 78Z" fill="' + look.bg + '"/>';
    }
    if (a === 'bow') {
      s += '<path d="M50 74 L38 68 L38 80Z M50 74 L62 68 L62 80Z" fill="#c4382f"/><circle cx="50" cy="74" r="3.2" fill="#8d2a22"/>';
    }
    s += '</svg>';
    return s;
  }

  function scene(name) {
    var s = '<svg viewBox="0 0 400 220" preserveAspectRatio="xMidYMid slice" role="img" aria-hidden="true" focusable="false">';
    if (name === 'harvest') {
      s += '<defs><linearGradient id="skyH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b1646"/><stop offset=".55" stop-color="#b8461f"/><stop offset="1" stop-color="#f2a33a"/></linearGradient></defs>';
      s += '<rect width="400" height="220" fill="url(#skyH)"/>';
      s += '<circle cx="320" cy="62" r="26" fill="#ffe7a8" opacity=".9"/>';
      s += '<path d="M0 150 Q80 120 160 146 T320 140 T400 150 V220 H0Z" fill="#3a1d0b"/>';
      s += '<path d="M0 176 Q120 150 230 172 T400 168 V220 H0Z" fill="#241006"/>';
      // tent
      s += '<path d="M40 150 L100 100 L160 150Z" fill="#f4dfb4"/><path d="M100 100 L100 150" stroke="#b8461f" stroke-width="4"/><path d="M70 150 L100 100 L130 150" fill="#c8512a" opacity=".55"/><rect x="92" y="126" width="16" height="24" fill="#241006"/><path d="M100 100 L100 84 L116 90 L100 96" fill="#e8731a"/>';
      // big pumpkin
      s += '<ellipse cx="262" cy="150" rx="68" ry="50" fill="#e8731a"/>';
      s += '<ellipse cx="236" cy="150" rx="26" ry="48" fill="#cf5f12"/><ellipse cx="288" cy="150" rx="26" ry="48" fill="#cf5f12"/><ellipse cx="262" cy="150" rx="24" ry="50" fill="#f08a2e"/>';
      s += '<path d="M258 102 Q256 88 266 80 L272 84 Q266 92 268 102Z" fill="#4c5b1d"/><path d="M270 96 Q290 86 298 92 Q288 100 272 100Z" fill="#6b8a2a"/>';
      s += '<g fill="#fff" opacity=".7"><circle cx="40" cy="40" r="1.6"/><circle cx="110" cy="26" r="1.2"/><circle cx="180" cy="48" r="1.5"/><circle cx="214" cy="20" r="1.2"/><circle cx="370" cy="30" r="1.4"/></g>';
    } else if (name === 'harbor') {
      s += '<defs><linearGradient id="skyL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06131f"/><stop offset=".7" stop-color="#14465a"/><stop offset="1" stop-color="#1d6f78"/></linearGradient></defs>';
      s += '<rect width="400" height="220" fill="url(#skyL)"/>';
      s += '<g fill="#fff" opacity=".75"><circle cx="40" cy="30" r="1.4"/><circle cx="90" cy="60" r="1"/><circle cx="150" cy="24" r="1.3"/><circle cx="260" cy="40" r="1.1"/><circle cx="360" cy="26" r="1.4"/></g>';
      s += '<path d="M0 150 Q100 140 200 150 T400 148 V220 H0Z" fill="#0b2a3b"/>';
      s += '<polygon points="200,58 400,10 400,92" fill="#ffe9a3" opacity=".28"/><polygon points="200,58 0,18 0,98" fill="#ffe9a3" opacity=".16"/>';
      s += '<path d="M178 190 L190 70 L210 70 L222 190Z" fill="#f2f2ee"/><path d="M184 150 L186 120 L214 120 L216 150Z" fill="#c4382f"/><path d="M188 100 L190 70 L210 70 L212 100Z" fill="#c4382f"/>';
      s += '<rect x="186" y="52" width="28" height="20" fill="#ffe9a3"/><path d="M182 52 L200 36 L218 52Z" fill="#283a48"/><rect x="194" y="56" width="12" height="12" fill="#fff3c4"/>';
      s += '<path d="M120 190 Q200 176 280 190 V220 H120Z" fill="#241a12"/>';
      s += '<g stroke="#9fe1e1" stroke-width="2" fill="none" opacity=".55"><path d="M10 176 q10 -6 20 0 t20 0 t20 0"/><path d="M300 200 q10 -6 20 0 t20 0 t20 0"/><path d="M60 206 q10 -6 20 0 t20 0"/></g>';
      s += '<path d="M310 182 L360 182 L350 196 L320 196Z" fill="#7a2a22"/><path d="M335 182 L335 150 L356 180Z" fill="#f2f2ee"/>';
    } else {
      s += '<defs><linearGradient id="skyR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#120a1a"/><stop offset="1" stop-color="#4a1d36"/></linearGradient></defs>';
      s += '<rect width="400" height="220" fill="url(#skyR)"/>';
      s += '<circle cx="86" cy="52" r="22" fill="#f5e7c0"/><circle cx="96" cy="46" r="20" fill="#2a0f1f" opacity=".0"/>';
      s += '<g fill="#fff" opacity=".7"><circle cx="190" cy="30" r="1.3"/><circle cx="250" cy="52" r="1"/><circle cx="330" cy="26" r="1.4"/><circle cx="372" cy="70" r="1.1"/></g>';
      s += '<path d="M0 150 L60 96 L110 134 L170 80 L240 140 L300 90 L360 130 L400 104 V220 H0Z" fill="#1c0c1a"/>';
      s += '<path d="M0 170 L70 130 L130 160 L210 120 L300 162 L400 134 V220 H0Z" fill="#12071a"/>';
      s += '<rect x="0" y="184" width="400" height="6" fill="#53402a"/><rect x="0" y="196" width="400" height="3" fill="#53402a"/>';
      s += '<g fill="#0b0610"><rect x="60" y="136" width="84" height="46" rx="4"/><rect x="150" y="146" width="70" height="36" rx="3"/><rect x="226" y="146" width="70" height="36" rx="3"/><rect x="302" y="146" width="70" height="36" rx="3"/><rect x="104" y="116" width="24" height="24" rx="2"/><rect x="110" y="98" width="12" height="20"/></g>';
      s += '<g fill="#ffd36b"><rect x="160" y="154" width="12" height="14" rx="2"/><rect x="180" y="154" width="12" height="14" rx="2"/><rect x="200" y="154" width="12" height="14" rx="2"/><rect x="236" y="154" width="12" height="14" rx="2"/><rect x="256" y="154" width="12" height="14" rx="2"/><rect x="276" y="154" width="12" height="14" rx="2"/><rect x="312" y="154" width="12" height="14" rx="2"/><rect x="332" y="154" width="12" height="14" rx="2"/><rect x="352" y="154" width="12" height="14" rx="2"/><rect x="72" y="146" width="14" height="16" rx="2"/></g>';
      s += '<g fill="#fff" opacity=".35"><circle cx="112" cy="86" r="10"/><circle cx="124" cy="70" r="13"/><circle cx="144" cy="56" r="16"/></g>';
    }
    s += '</svg>';
    return s;
  }

  var api = { portrait: portrait, scene: scene };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.MMArt = api;
})(typeof window !== 'undefined' ? window : this);
