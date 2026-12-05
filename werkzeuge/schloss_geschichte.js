// =====================================================================
// 10d) DIE GESCHICHTE IM SCHLOSS: Das mythische Monster von Karl
//      Karl Wilhelm schlief 1715 im Wald ein und träumte von einer Stadt wie ein Fächer – und von einem
//      kleinen Monster mit Zipfelmütze. Seine geheimen Tagebuchseiten sind im Schloss versteckt …
// =====================================================================
stand.schloss ||= { seiten: [], gehoert: false, fertig: false }; // gefundene Tagebuchseiten, Legende gehört?, Geschichte geschafft?
const schlossBaronWeg = () => !!stand.besiegt["schloss-baron"];
const schlossTurmOffen = () => schlossBaronWeg();
const karlsMonsterGefunden = () => [...stand.team, ...(stand.lager || [])].some(t => t.art === 247 || t.art === 248);

const KARL_SEITEN = {
  1: { wo: "am Ende der Gemäldegalerie (linker Flügel)",
       text: "„12. Juni 1715. Heute war ich auf der Jagd im Hardtwald. Ich war so müde, dass ich unter einem Baum eingeschlafen bin. Da hatte ich einen wunderschönen Traum …“" },
  2: { wo: "am Ende vom Spiegelsaal (rechter Flügel)",
       text: "„… ich träumte von einer Stadt, deren Straßen wie die Stäbe eines Fächers vom Schloss in alle Richtungen laufen. Und mitten in meinem Traum saß ein kleines Monster mit einer gestreiften Zipfelmütze. Es leuchtete wie ein Stern!“" },
  3: { wo: "im Thronsaal, in der linken Ecke",
       text: "„… das Monster sagte zu mir: ‚Bau diese Stadt, und ich werde über ihren Schlaf wachen.‘ Ich nannte die Stadt KARLS RUHE. Das Monster schläft seitdem oben im Turm, auf meinem alten Kissen. Wecken kann es nur, wer meinen Traum vorliest.“" },
};
const seitenZahl = () => stand.schloss.seiten.length;

function schlossFenster(wer, aussehen, text, extra = "") {
  oeffneFenster(`${aussehen ? `<div>${npcBild({ id: wer, aussehen })}</div>` : ""}<h2>${wer}</h2><p>${text}</p>${extra}${extra.includes("aktionen") ? "" : weiterKnopf}`);
}
// Leertaste im Schloss: Wer oder was steht vor dir?
function schlossAktion(ch) {
  const s = stand.schloss, raum = RAEUME.schloss;
  if (ch === "N") { // Schlossführerin Charlotte
    const wer = "Schlossführerin Charlotte";
    if (!s.gehoert) {
      s.gehoert = true;
      schlossFenster(wer, raum.person, "„Willkommen im Karlsruher Schloss! Kennst du die Legende? 1715 schlief Markgraf Karl Wilhelm im Wald ein und träumte von dieser Stadt. Aber nur wenige wissen: In seinem Traum war auch ein <b>Monster</b>! Karl hat alles in seinem geheimen Tagebuch aufgeschrieben. Drei Seiten davon sind hier im Schloss versteckt. Findest du sie?“",
        `<p class="klein">🏰 Neue Geschichte: <b>Das Geheimnis von Karls Traum</b> – suche die 3 Tagebuchseiten (📜).</p>`);
    } else if (karlsMonsterGefunden() && !s.fertig) {
      s.fertig = true; stand.muenzen += 500; stand.tasche.meisterkugeln += 1;
      schlossFenster(wer, raum.person, "„Du hast es geschafft! Das Monster aus Karls Traum ist aufgewacht – und es hat DICH ausgesucht! Seit über 300 Jahren hat das niemand geschafft. Ich schreibe deinen Namen in das Schloss-Buch. Hier, das ist für dich: 500 Münzen und ein Meisterkristall.“",
        `<div>${monsterBild(247, "gross")}</div><p class="klein">✅ Geschichte geschafft: <b>Das Geheimnis von Karls Traum</b></p>`);
    } else if (s.fertig) schlossFenster(wer, raum.person, "„Pass gut auf Karls Monster auf! Es wacht jetzt über die ganze Stadt – und über dich.“");
    else if (seitenZahl() < 3) schlossFenster(wer, raum.person, `„Du hast schon <b>${seitenZahl()} von 3</b> Tagebuchseiten. Such noch ${[1, 2, 3].filter(n => !s.seiten.includes(n)).map(n => KARL_SEITEN[n].wo).join(" und ")}!“`);
    else if (!schlossBaronWeg()) schlossFenster(wer, raum.person, "„Alle drei Seiten! Aber oh nein – im Thronsaal sitzt dieser Baron von Finster auf Karls Thron und hat die Treppe zum Turm abgesperrt! Er will das Monster für seine Schattenbande. Halt ihn auf!“");
    else schlossFenster(wer, raum.person, "„Der Weg zum Turm ist frei! Geh hinauf, lies dem Monster Karls Traum vor – und dann versuch, es zu fangen. Es ist sehr stark, also schwäch es zuerst!“");
    speichere(); return true;
  }
  if (ch === "5") { // Oin von der Donut-Gang
    const text = !s.gehoert ? "„Oin hier! Ich forsche schon lange über das Monster von Karl. Alle Spuren führen hierher ins Schloss! Frag mal die Schlossführerin.“"
      : karlsMonsterGefunden() ? "„WAHNSINN! Du hast Karls Monster! Das muss ich sofort Chef Mail erzählen. Die ganze Donut-Gang wird Donuts mit Zipfelmützen-Glasur backen!“"
      : seitenZahl() < 3 ? `„In Karls Tagebuch steht bestimmt, wo das Monster ist! Du hast ${seitenZahl()} von 3 Seiten.“`
      : "„Der Baron! Ich wusste, dass die Schattenbande auch hinter dem Monster her ist. Zeig's ihm!“";
    schlossFenster("Oin (Donut-Gang)", raum.personen[5], text); return true;
  }
  if (["1", "2", "3"].includes(ch)) { // Tagebuchseiten auf einem Pult
    const nr = +ch;
    if (!s.gehoert) { zeigeMeldung("📖 Hier liegt ein altes Buch. Frag erst die Schlossführerin am Eingang, was es damit auf sich hat."); return true; }
    if (s.seiten.includes(nr)) { zeigeMeldung(`📖 Hier lag Karls Tagebuchseite ${nr}. Du hast sie schon.`); return true; }
    s.seiten.push(nr); speichere();
    schlossFenster(`📜 Karls Tagebuch – Seite ${nr}`, null, `<i>${KARL_SEITEN[nr].text}</i>`,
      `<p class="klein">${seitenZahl() < 3 ? `Du hast ${seitenZahl()} von 3 Seiten.` : "🎉 Du hast alle 3 Seiten! Erzähl es der Schlossführerin."}</p>`);
    return true;
  }
  if (ch === "4" && !schlossBaronWeg()) { // Baron von Finster auf dem Thron
    const wer = "Baron von Finster";
    if (seitenZahl() < 3) { schlossFenster(wer, raum.personen[4], "„Hehehe. Ich sitze auf Karls Thron und warte. Sobald irgendein Kind die drei Tagebuchseiten findet, nehme ich sie ihm ab – und dann gehört das Monster MIR!“"); return true; }
    schlossFenster(wer, raum.personen[4], "„Du hast die drei Seiten?! Gib sie her! Mit Karls Monster wird meine Schattenbande unbesiegbar – dann gehen in der Fächerstadt für immer die Lichter aus!“",
      `<div class="aktionen"><button onclick="kaempfeGegenSchlossBaron()">⚔️ Niemals! Kämpfen!</button></div>`);
    return true;
  }
  if (ch === "y") { // das Kissen im Turm
    if (karlsMonsterGefunden()) { zeigeMeldung("🛏️ Nur noch Karls altes Kissen liegt hier. Sein Monster ist jetzt bei dir."); return true; }
    schlossFenster("🌙 Das Turmzimmer", null, "Auf einem alten, samtigen Kissen schläft ein kleines Monster mit einer gestreiften Zipfelmütze. Es leuchtet ganz leise. „Zzz … Zzz …“",
      `<div>${monsterBild(247, "gross")}</div><div class="aktionen"><button onclick="weckeKarlsMonster()">📜 Karls Traum vorlesen</button><button onclick="schliesseFenster()">Leise wieder gehen</button></div>`);
    return true;
  }
  const flaeche = { x: "🚧 Eine rote Absperrung. Auf einem Schild steht: „Turm gesperrt – Befehl von Baron von Finster!“",
    t: "👑 Der Thron von Markgraf Karl Wilhelm. Ganz schön prächtig!", r: "🛡️ Eine alte Ritterrüstung. Hat sie sich gerade bewegt?",
    b: "🖼️ Ein altes Gemälde von den Markgrafen von Baden.", m: "🪞 Ein goldener Spiegel. Du siehst dich selbst – und hinter dir … nichts. Puh.",
    s: "🏛️ Eine Marmorsäule.", R: "📚 Alte Bücher über die Geschichte von Baden." }[ch];
  if (flaeche) { zeigeMeldung(flaeche); return true; }
  return false;
}
function kaempfeGegenSchlossBaron() {
  const team = [[67, 22], [165, 23], [73, 24], [68, 26]].map(([id, st]) => neuesMonster(id, st));
  starteKampf(team, { id: "schloss-baron", name: "Baron von Finster", preis: 800,
    nachher: "Neiiin! Schon WIEDER besiegt! Na gut, behalt dein Tagebuch … aber die Schattenbande kommt wieder!",
    beiSieg: () => "<br>🏰 Der Baron flieht aus dem Schloss. Die Absperrung zum Turm ist jetzt offen!" },
    "Baron von Finster springt vom Thron und schickt <b>Gruselratte</b> (Stufe 22)!");
}
function weckeKarlsMonster() { // Karls Traum vorlesen → das Monster wacht auf (Stufe 20)
  const monster = neuesMonster(247, 20);
  monster.attacken = ["Ultra Licht", "Lichtzerstörung", "Zerstörflug"]; // seine drei Attacken von Anfang an
  starteKampf([monster], null, "Du liest Karls Traum vor … Die Mütze zuckt, ein Auge öffnet sich – und <b>Schlummerkarl</b> (Stufe 20) erwacht in einem Lichtblitz!");
}

// --- Wie die Schloss-Kacheln aussehen (gibt true zurück, wenn die Kachel fertig gemalt ist)
function zeichneSchlossKachel(ch, rx, ry, P, x, y, u, zeit) {
  const unten = raumZeichen(rx, ry + 1), raumUnten = unten !== "#" && unten !== " " && !"bm".includes(unten);
  const wandFront = () => { P(0, 0, 16, 16, "#efe3c8"); P(0, 0, 16, 2, "#c9a227"); P(0, 13, 16, 3, "#b09a78"); }; // helle Wand mit Goldleiste
  if (ch === "#") {
    if (raumUnten) { wandFront(); if ((rx + ry) % 4 === 0) { P(4, 3, 8, 9, "#5b4a3a"); P(5, 4, 6, 7, "#90caf9"); P(5, 4, 2, 3, "#e3f2fd"); P(7, 4, 1, 7, "#5b4a3a"); } }
    else { P(0, 0, 16, 16, "#5d6d7e"); P(0, 0, 16, 1, "#7f8c9a"); P(0, 8, 16, 1, "#4a5866"); } // Mauer von oben (Schieferdach-Farbe)
    return true;
  }
  if (ch === "b") { wandFront(); P(2, 3, 12, 9, "#c9a227"); P(3, 4, 10, 7, ["#33691e", "#4e342e", "#1a237e", "#880e4f"][(rx * 3 + ry) % 4]); P(5, 5, 4, 3, "#ffe0b2"); P(4, 9, 7, 1, "#8d6e63"); return true; } // Gemälde
  if (ch === "m") { wandFront(); P(4, 2, 8, 11, "#ffd54f"); P(5, 3, 6, 9, "#b3e5fc"); P(5, 3, 2, 4, "#ffffff"); return true; } // Spiegel
  if (ch === "~" || ch === "c") { // roter Teppich mit goldenem Rand (auf "~" leben Monster)
    P(0, 0, 16, 16, "#b71c1c");
    const gleich = (dx, dy) => { const n = raumZeichen(rx + dx, ry + dy); return n === "~" || n === "c"; };
    if (!gleich(-1, 0)) P(0, 0, 2, 16, "#ffca28"); if (!gleich(1, 0)) P(14, 0, 2, 16, "#ffca28");
    if (!gleich(0, -1)) P(0, 0, 16, 2, "#ffca28"); if (!gleich(0, 1)) P(0, 14, 16, 2, "#ffca28");
    if (ch === "~" && (rx + ry) % 2) { P(7, 5, 2, 6, "#e53935"); P(5, 7, 6, 2, "#e53935"); } // Muster
    return true;
  }
  if (ch === "x") { // Absperrung (offen: nur noch Teppich)
    if (schlossTurmOffen()) { P(0, 0, 16, 16, "#b71c1c"); return true; }
    P(1, 4, 2, 11, "#c9a227"); P(13, 4, 2, 11, "#c9a227"); P(1, 3, 2, 2, "#ffd54f"); P(13, 3, 2, 2, "#ffd54f"); P(3, 7, 10, 2, "#c62828"); return true;
  }
  if (ch === "t") { P(3, 1, 10, 9, "#7b1fa2"); P(4, 2, 8, 7, "#9c27b0"); P(2, 9, 12, 5, "#c9a227"); P(3, 13, 2, 3, "#8d6e63"); P(11, 13, 2, 3, "#8d6e63"); P(6, 0, 4, 2, "#ffd54f"); return true; } // Thron
  if (ch === "r") { P(5, 1, 6, 5, "#b0bec5"); P(6, 3, 4, 1, "#263238"); P(4, 6, 8, 6, "#90a4ae"); P(5, 12, 2, 4, "#78909c"); P(9, 12, 2, 4, "#78909c"); P(12, 2, 1, 12, "#cfd8dc"); P(7, 0, 2, 1, "#e53935"); return true; } // Rüstung
  if (ch === "s") { P(3, 0, 10, 16, "#eeeeee"); P(4, 0, 2, 16, "#ffffff"); P(11, 0, 2, 16, "#bdbdbd"); P(2, 0, 12, 2, "#e0e0e0"); P(2, 14, 12, 2, "#e0e0e0"); return true; } // Säule
  if ("123".includes(ch)) { // Lesepult mit Tagebuchseite (leuchtet, solange sie noch da ist)
    P(6, 8, 4, 8, "#5d4037"); P(2, 5, 12, 4, "#8d6e63");
    if (!stand.schloss.seiten.includes(+ch)) { P(4, 2, 8, 5, "#fff8e1"); P(5, 3, 6, 1, "#8d6e63"); P(5, 5, 4, 1, "#8d6e63");
      const glanz = (Math.sin(zeit / 250 + +ch) + 1) / 2; P(13, 0, 1, 3, `rgba(255,235,130,${glanz})`); P(12, 1, 3, 1, `rgba(255,235,130,${glanz})`); }
    return true;
  }
  if (ch === "y") { // Kissen im Turm – mit dem schlafenden Monster
    P(1, 8, 14, 7, "#6a1b9a"); P(2, 9, 12, 5, "#8e24aa"); P(1, 8, 2, 2, "#ffd54f"); P(13, 8, 2, 2, "#ffd54f"); P(1, 13, 2, 2, "#ffd54f"); P(13, 13, 2, 2, "#ffd54f");
    if (!karlsMonsterGefunden()) {
      const bild = monsterImg(247);
      if (bild.complete) ctx.drawImage(bild, x - 2 * u, y - 6 * u, 20 * u, 20 * u);
      ctx.font = `bold ${5 * u}px system-ui`; ctx.fillStyle = `rgba(255,255,255,${0.5 + Math.sin(zeit / 400) * 0.4})`; ctx.textAlign = "left";
      ctx.fillText("z", x + 14 * u, y - 4 * u - (zeit / 60) % (4 * u)); ctx.fillText("Z", x + 17 * u, y - 9 * u - (zeit / 80) % (4 * u));
    }
    return true;
  }
  return false;
}

// --- Die Tür vom Schloss auf der Karte: vor der Mitte der Südseite (dort ist auch beim echten Schloss der Eingang)
const SCHLOSS_TUER = (() => {
  if (!SCHLOSS) return null;
  let unten = -1;
  for (const k of SCHLOSS.kacheln) { const tx = k % KW, ty = (k - tx) / KW; if (Math.abs(tx - SCHLOSS.mx) <= 1) unten = Math.max(unten, ty); }
  if (unten < 0) return null;
  for (let r = 0; r < 12; r++) for (const dx of [0, -r, r]) for (let dy = 1; dy <= 6; dy++) {
    const tx = SCHLOSS.mx + dx, ty = unten + dy;
    if (begehbar(tx, ty) && stationBei(tx, ty) < 0 && npcBei(tx, ty) < 0 && marktBei(tx, ty) < 0 && heilBei(tx, ty) < 0 && laborBei(tx, ty) < 0 && brunnenBei(tx, ty) < 0) return { tx, ty };
  }
  return null;
})();
function zeichneSchlossTuer(kx, ky, kp, fx, fy) {
  if (!SCHLOSS_TUER) return;
  const x = SCHLOSS_TUER.tx * kp - kx, y = SCHLOSS_TUER.ty * kp - ky, u = ZOOM;
  if (x < -kp * 4 || y < -kp * 2 || x > canvas.width + kp * 4 || y > canvas.height + kp) return;
  ctx.fillStyle = "#b71c1c"; ctx.fillRect(x + 2 * u, y + 2 * u, kp - 4 * u, kp - 4 * u); // roter Teppich vor der Tür
  ctx.fillStyle = "#ffca28"; ctx.fillRect(x + 2 * u, y + 2 * u, kp - 4 * u, u); ctx.fillRect(x + 2 * u, y + kp - 3 * u, kp - 4 * u, u);
  if (Math.abs(SCHLOSS_TUER.tx - fx) <= 5 && Math.abs(SCHLOSS_TUER.ty - fy) <= 5) beschrifte("🏰 Eingang ins Schloss", x + kp / 2, y - kp * 0.3, "#6a1b9a");
}
// Fortschritt für das Buch der Nebengeschichten
function schlossFortschrittHtml() {
  const s = stand.schloss;
  if (s.fertig) return `<p>✅ <b>🏰 Das Geheimnis von Karls Traum</b></p>`;
  if (!s.gehoert) return `<p>❔ <b>🏰 Das Geheimnis von Karls Traum</b><br><span class="klein">Geh ins Schloss Karlsruhe und sprich mit der Schlossführerin.</span></p>`;
  const schritt = seitenZahl() < 3 ? `Finde Karls Tagebuchseiten im Schloss (${seitenZahl()}/3).`
    : !schlossBaronWeg() ? "Halte Baron von Finster im Thronsaal auf!"
    : !karlsMonsterGefunden() ? "Geh hinauf in den Turm und lies Karls Traum vor. Fang das Monster!"
    : "Erzähl der Schlossführerin, dass du Karls Monster gefunden hast!";
  return `<p>🔸 <b>🏰 Das Geheimnis von Karls Traum</b><br><span class="klein">${schritt}</span></p>`;
}

