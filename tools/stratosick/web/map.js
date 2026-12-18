let m = L.map("map", {
  zoomControl: false,
  zoomSnap: 0.25,
  minZoom: 0.5,
  maxZoom: 8,
  preferCanvas: true,
  maxBounds: [
    [-85, -182],
    [85, 182],
  ],
  maxBoundsViscosity: 1,
});
m.attributionControl.setPrefix("Leaflet");
m.attributionControl.addAttribution("Natural Earth");
let geo = L.geoJSON(land, {
  style: {
    color: "#65f2ff",
    weight: 1.2,
    fillColor: "#110d2c",
    fillOpacity: 0.92,
  },
  interactive: false,
}).addTo(m);
let borders = L.geoJSON(states, {
  interactive: false,
  style: { color: "#ae91ee", weight: 0.8, fill: false },
}).addTo(m);
m.createPane("weatherPane").style.zIndex = 430;
m.getPane("weatherPane").style.pointerEvents = "none";
m.createPane("pinPane").style.zIndex = 480;
let names = L.layerGroup().addTo(m);
let street = false;
let regional = false;
function detail(v) {
  regional = v;
  $("street").classList.toggle("on", v);
  $("street").setAttribute("aria-pressed", String(v));
  if (v) m.setView([loc[1], loc[2]], 6.5, { animate: false });
}
$("street").onclick = () => {
  detail(!regional);
  if (!regional) choose(loc);
};
const cities = places.map((a) => a[0] + " · " + a[4]),
  countries = land.features.map((a) => a.properties.NAME || "");
[...cities, ...countries]
  .filter(Boolean)
  .sort()
  .forEach((n) => $("opts").append(new Option(n, n)));
let loc = places.find((a) => a[0] === "Chicago"),
  layer = 0,
  day = 0,
  hr = 15,
  timer,
  radar,
  marker,
  scale = 1;
function streetLink() {
  let y = loc[1].toFixed(5),
    x = loc[2].toFixed(5);
  $("streetLink").href = "https://www.openstreetmap.org/#map=14/" + y + "/" + x;
}
const majorCities = new Set([
  "Chicago",
  "New York",
  "Los Angeles",
  "Vancouver",
  "Mexico City",
  "Miami",
  "Toronto",
  "Sao Paulo",
  "São Paulo",
  "Buenos Aires",
  "Santiago",
  "London",
  "Paris",
  "Berlin",
  "Rome",
  "Moscow",
  "Istanbul",
  "Cairo",
  "Lagos",
  "Nairobi",
  "Cape Town",
  "Dubai",
  "Riyadh",
  "Karachi",
  "Mumbai",
  "Kolkata",
  "Dhaka",
  "Bangkok",
  "Singapore",
  "Jakarta",
  "Manila",
  "Hong Kong",
  "Shanghai",
  "Beijing",
  "Seoul",
  "Tokyo",
  "Sydney",
  "Perth",
  "Auckland",
  "Honolulu",
  "Anchorage",
  "Reykjavik",
  "Lima",
  "Bogota",
  "Bogotá",
  "Casablanca",
  "Lisbon",
  "Madrid",
  "Algiers",
  "Vladivostok",
]);
function labels() {
  names.clearLayers();
  if (street) return;
  let taken = [],
    box = m.getBounds();
  const priority = places.filter((a) => majorCities.has(a[0]));
  const rest =
    m.getZoom() < 3.5 ? [] : places.filter((a) => !majorCities.has(a[0]));
  if (m.getZoom() >= 5) {
    borders.eachLayer((l) => {
      const center = l.getBounds().getCenter(),
        pt = m.latLngToContainerPoint(center);
      if (
        !box.contains(center) ||
        !l.feature.properties.name ||
        taken.some((a) => a.distanceTo(pt) < 118) ||
        m.latLngToContainerPoint([loc[1], loc[2]]).distanceTo(pt) < 90
      )
        return;
      let label = document.createElement("span");
      label.textContent = l.feature.properties.name;
      L.marker(center, {
        interactive: false,
        icon: L.divIcon({
          className: "region018",
          iconSize: [132, 24],
          html: label,
        }),
      }).addTo(names);
      taken.push(pt);
    });
  }
  for (let [n, y, x] of [loc, ...priority, ...rest]) {
    if (!box.contains([y, x])) continue;
    let pt = m.latLngToContainerPoint([y, x]);
    if (
      pt.x < 38 ||
      pt.x > m.getSize().x - 38 ||
      pt.y < 12 ||
      pt.y > m.getSize().y - 36
    )
      continue;
    if (
      taken.some((a) => Math.abs(a.x - pt.x) < 103 && Math.abs(a.y - pt.y) < 42)
    )
      continue;
    taken.push(pt);
    L.marker([y, x], {
      interactive: false,
      icon: L.divIcon({
        className: "label",
        iconSize: [110, 20],
        iconAnchor: [55, -8],
        html: String(n).replace(
          /[&<>"]/g,
          (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c],
        ),
      }),
    }).addTo(names);
  }
}
m.on("moveend", labels);
function choose(a, go = true) {
  loc = a;
  streetLink();
  if (go) {
    detail(false);
    scale = 1;
    m.setView([a[1], a[2]], innerWidth < 700 ? 4 : 4.75, { animate: false });
  }
  if (marker) marker.remove();
  marker = L.circleMarker([a[1], a[2]], {
    pane: "pinPane",
    color: "white",
    weight: 3,
    fillColor: "#ff008a",
    fillOpacity: 1,
    radius: 7,
    interactive: false,
  }).addTo(m);
  $("info").textContent =
    a[1].toFixed(3) +
    "°, " +
    a[2].toFixed(3) +
    "° · " +
    a[3].replaceAll("_", " ");
  labels();
  draw();
}
m.on("click", (e) => {
  let { lat, lng } = e.latlng;
  let q = places.find(
    (a) =>
      m.latLngToContainerPoint([a[1], a[2]]).distanceTo(e.containerPoint) < 24,
  );
  choose(q || ["Map point", lat, lng, "UTC"], false);
});
function search(q) {
  q = q.trim().toLowerCase();
  if (!q) return;
  let i = cities.findIndex(
    (n, k) => n.toLowerCase() === q || places[k][0].toLowerCase() === q,
  );
  let j = countries.findIndex((n) => n.toLowerCase() === q);
  if (i < 0 && j < 0)
    i = cities.findIndex((n) => n.toLowerCase().startsWith(q));
  if (i >= 0) choose(places[i]);
  else if (j >= 0) {
    let a = L.geoJSON(land.features[j]).getBounds();
    let b = a.getCenter();
    choose([countries[j], b.lat, b.lng, "UTC"], false);
    m.fitBounds(a, { maxZoom: 6 });
  } else {
    $("info").textContent = "Choose a match from the city and country list.";
    return;
  }
  $("place").value = "";
}
$("find").onsubmit = (e) => {
  e.preventDefault();
  search($("place").value);
};
["Chicago", "Manila", "London"].forEach(
  (n, i) => ($(["local", "asia", "uk"][i]).onclick = () => search(n)),
);
$("world").onclick = () => {
  detail(false);
  m.fitBounds([
    [-58, -180],
    [77, 180],
  ]);
};
Array.from($("zoom").children).forEach(
  (b, i) =>
    (b.onclick = () => (i === 2 ? choose(loc) : i ? m.zoomOut() : m.zoomIn())),
);
let modes = ["Radar", "Rain", "Snow", "Severe", "Wind", "Clear"],
  units = ["dBZ", "mm/h", "cm/h", "risk", "mph", ""],
  colors = [
    ["#008aff", "#00fbff", "#37ff57", "#ffef00", "#ff5028", "#ff0ca3"],
    ["#2463f6", "#00baff", "#03f6e4", "#13ffaa", "#adff5f", "#ffe84a"],
    ["#4521c6", "#7224ff", "#a137ff", "#cf66ff", "#f6b1ff", "#ffffff"],
    ["#ffd34a", "#ff9a21", "#ff6028", "#ed2828", "#a90e25", "#fff0bc"],
    ["#2849bb", "#437bff", "#62baff", "#9edcff", "#c7d9ef", "#f5faff"],
  ];
modes.forEach((n, i) => {
  let b = document.createElement("button");
  b.style.setProperty(
    "--c",
    ["#ff55cf", "#38edff", "#b794ff", "#ff6b85", "#60ffb3", "#fff"][i],
  );
  b.textContent = n;
  b.onclick = () => {
    layer = i;
    paint();
  };
  $("layers").append(b);
});
function spectralDoor() {
  const names = ["RAINBOW RADAR · CHROMATIC STORM SYSTEM", "TURQUOISE RAIN · AQUATIC OVERDRIVE", "ULTRAVIOLET SNOW · FROZEN SPECTRUM", "SEVERE WEATHER · TEMPEST REIGN", "WIND · COBALT STREAM"];
  const active = layer >= 0 && layer <= 4;
  document.body.dataset.spectral = active ? String(layer) : "";
  $("spectralDoorTitle").hidden = !active;
  $("spectralDoorTitle").textContent = active ? names[layer] : "";
  $("doorNewsNote").hidden = active;
}
function paint() {
  spectralDoor();
  if (radar) radar.remove();
  [...$("layers").children].forEach(
    (b, i) => (b.className = layer === i ? "on" : ""),
  );
  $("key").hidden = layer === 5;
  if (layer === 5) return;
  let palette = colors[layer];
  $("key").innerHTML =
    "DEMO · " +
    modes[layer] +
    " " +
    units[layer] +
    '<i id=band style="background:linear-gradient(90deg,' +
    palette.join(",") +
    ')"></i>' +
    [
      "5 · 15 · 25 · 35 · 45 · 55",
      "1 · 3 · 6 · 12 · 20 · 30",
      "0.1 · 0.5 · 1 · 2 · 3 · 5",
      "Low ───────── High",
      "5 · 15 · 25 · 35 · 45 · 55",
    ][layer];
  radar = renderLayer(m, loc, layer, palette, street, layer <= 2);
}
function wind018(customHues) {
  return new (L.Layer.extend({
    onAdd(map) {
      const el = (this.el = document.createElement("canvas")),
        ctx = el.getContext("2d");
      el.style.cssText =
        "position:absolute;pointer-events:none;mix-blend-mode:screen";
      map.getPane("weatherPane").append(el);
      let paths = [],
        last = 0,
        w,
        h,
        active = true,
        visible = true,
        phase = 0;
      const reduce = matchMedia("(prefers-reduced-motion: reduce)");
      const render = () => {
        ctx.clearRect(0, 0, w, h);
        ctx.lineCap = "round";
        for (let [p, c, s] of paths) {
          ctx.strokeStyle = c;
          ctx.setLineDash([]);
          ctx.globalAlpha = 0.037;
          ctx.lineWidth = 8;
          ctx.stroke(p);
          ctx.globalAlpha = 0.17;
          ctx.lineWidth = 1.1;
          ctx.stroke(p);
          ctx.setLineDash([3, 2, 10, 86]);
          ctx.lineDashOffset = -phase * s;
          ctx.globalAlpha = 0.86;
          ctx.lineWidth = 1.25;
          ctx.stroke(p);
        }
      };
      const tick = (now) => {
        if (!active || !visible || reduce.matches) return;
        if (now - last > 39) {
          phase += Math.min(70, now - last) * 0.034;
          last = now;
          render();
        }
        this.id = requestAnimationFrame(tick);
      };
      const rebuild = (this.rebuild = () => {
        cancelAnimationFrame(this.id);
        const size = map.getSize();
        if (!size.x || !size.y) return;
        const margin = 70,
          dpr = Math.min(1.6, devicePixelRatio || 1);
        w = size.x + margin * 2;
        h = size.y + margin * 2;
        el.width = w * dpr;
        el.height = h * dpr;
        el.style.width = w + "px";
        el.style.height = h + "px";
        ctx.scale(dpr, dpr);
        L.DomUtil.setPosition(
          el,
          map.containerPointToLayerPoint([-margin, -margin]),
        );
        const origin = map.project(map.getCenter()),
          k = 2 ** ((4 - map.getZoom()) * 0.38);
        const offsetX = origin.x * k - w / 2,
          offsetY = origin.y * k - h / 2;
        const hues = customHues || [
          "#539cff",
          "#46ebff",
          "#46ffc4",
          "#c5ff64",
          "#ffad55",
          "#ff459a",
        ];
        let seed = 7843;
        const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
        paths = [];
        for (let i = 0; i < Math.min(1300, (w * h) / 580); i++) {
          let x = rnd() * w,
            y = rnd() * h,
            p = new Path2D(),
            speed = 0;
          p.moveTo(x, y);
          for (let j = 0; j < 44; j++) {
            const a = (x + offsetX) / 115 + day * 0.19,
              b = (y + offsetY) / 86 + hr * 0.035;
            const u =
              0.59 +
              1.17 * Math.sin(b + 0.35 * Math.cos(a)) +
              0.32 * Math.cos(a * 0.7 + b * 1.4);
            const v =
              0.94 * Math.cos(a + 0.5 * Math.sin(b)) -
              0.41 * Math.sin(a * 1.4 - b * 0.6);
            const mag = Math.hypot(u, v);
            speed += mag;
            x += (u * 3.3) / (0.48 + mag);
            y += (v * 3.3) / (0.48 + mag);
            p.lineTo(x, y);
          }
          speed /= 44;
          paths.push([
            p,
            hues[Math.min(5, Math.floor(speed * 2.5))],
            0.32 + speed * 0.71,
          ]);
        }
        render();
        if (visible && !reduce.matches) this.id = requestAnimationFrame(tick);
      });
      map.on("moveend resize", rebuild);
      if (window.IntersectionObserver) {
        this.observer = new IntersectionObserver((entries) => {
          visible = entries[0].isIntersecting;
          if (active && visible) rebuild();
        });
        this.observer.observe(map.getContainer());
      }
      this.stop = () => {
        active = false;
        cancelAnimationFrame(this.id);
      };
      rebuild();
    },
    onRemove(map) {
      this.stop();
      map.off("moveend resize", this.rebuild);
      this.observer?.disconnect();
      this.el.remove();
    },
  }))();
}
function renderLayer(m, loc, layer, palette, street, trinity = false) {
  if (layer === 4) return wind018(palette).addTo(m);

  let cn = document.createElement("canvas");
  cn.width = 920;
  cn.height = 660;
  let g = cn.getContext("2d"),
    r = 1234 + day,
    rand = () => (r = (r * 16807) % 2147483647) / 2147483647,
    t = (hr - 15) * 9;
  let grid = Float32Array.from({ length: 65536 }, () => rand() - 0.5);
  function noise(x, y) {
    let i = Math.floor(x),
      j = Math.floor(y),
      a = x - i,
      b = y - j,
      k = (i + j * 256) & 65535;
    return (
      (grid[k] * (1 - a) + grid[(k + 1) & 65535] * a) * (1 - b) +
      (grid[(k + 256) & 65535] * (1 - a) + grid[(k + 257) & 65535] * a) * b
    );
  }
  let im = g.createImageData(920, 660),
    data = im.data,
    cols = palette.map((v) =>
      v
        .slice(1)
        .match(/../g)
        .map((n) => parseInt(n, 16)),
    );
  for (let y = 0; y < 660; y++)
    for (let x = 0; x < 920; x++) {
      let u = x - 460 - t,
        v = y - 330,
        w =
          u +
          0.68 * v +
          31 * Math.sin(v * 0.023 + day * 0.7) -
          65 * Math.sin(v * 0.009) +
          17;
      let n =
        noise(u / 55, v / 45) * 0.53 +
        noise(u / 22, v / 17) * 0.47 +
        noise(u / 8, v / 7) * 0.32 +
        noise(u / 3, v / 3) * 0.23 +
        rand() * 0.12;
      let p =
        Math.max(
          0.92 -
            Math.abs(w) / 102 +
            0.14 * Math.sin(v * 0.066) -
            Math.abs(v) / 860,
          0.57 - Math.abs(w - 190 - 45 * Math.cos(v * 0.013)) / 84,
          0.67 - Math.abs(w + 255 + 90 * Math.sin(v * 0.01)) / 114,
          0.58 - Math.hypot(u + 44, v + 175) / 170,
        ) + n;
      if (layer === 3) p = (p - 0.58) * 2.1;
      if (layer === 2) p -= v / 450;
      if (layer === 4 || p < 0.08) continue;
      let i = (y * 920 + x) * 4,
        col = cols[Math.min(5, Math.floor(p * 5.5))];
      data[i] = col[0];
      data[i + 1] = col[1];
      data[i + 2] = col[2];
      data[i + 3] =
        Math.min(255, 520 * (p - 0.065)) *
        Math.min(1, x / 60, y / 60, (920 - x) / 60, (660 - y) / 60);
    }
  g.putImageData(im, 0, 0);
  g.globalCompositeOperation = "screen";
  for (let i = 0; i < (layer === 4 ? 3200 : 1650); i++) {
    let x = rand() * 920,
      y = rand() * 660;
    if (trinity && (layer === 1 || layer === 2)) {
      if (data[(Math.floor(y)*920+Math.floor(x))*4+3] < 70) continue;
      g.globalAlpha = .35 + rand()*.45;
      g.strokeStyle = layer === 2 ? "#f5d9ff" : "#75fff2";
      g.lineWidth = .7 + rand();
      g.beginPath();
      if (layer === 2) {
        for (let a=0;a<3;a++) { const q=a*Math.PI/3; g.moveTo(x-3*Math.cos(q),y-3*Math.sin(q)); g.lineTo(x+3*Math.cos(q),y+3*Math.sin(q)); }
      } else { g.moveTo(x,y); g.lineTo(x-3,y+12); }
      g.stroke(); continue;
    }
    g.beginPath();
    g.moveTo(x, y);
    let c =
      layer === 4
        ? palette[i % 6]
        : ["#ec27ff", "#ffc7fc", "#5adbff", "#a772ff"][i % 4];
    g.strokeStyle = c;
    g.globalAlpha = rand() * (layer === 4 ? 0.84 : 0.44);
    g.lineWidth = rand() * 1.2 + 0.3;
    for (let j = 0; j < 26; j++) {
      let a =
        -0.59 +
        0.66 * Math.sin(y * 0.018 + x * 0.007 + day) +
        0.42 * Math.cos(x * 0.023 + t * 0.01);
      x += 2 * Math.cos(a);
      y += 2 * Math.sin(a);
      g.lineTo(x, y);
    }
    g.stroke();
  }
  if (layer === 0 || layer === 3) {
    g.globalAlpha = 0.96;
    g.shadowColor = layer === 3 ? "#ff6428" : "#ff26df";
    g.shadowBlur = 9;
    g.lineWidth = 2;
    g.strokeStyle = layer === 3 ? "#fff0bc" : "#ffe6ff";
    for (let i = 0; i < 12; i++) {
      let v = i * 42 - 230,
        x =
          460 +
          t -
          0.68 * v -
          31 * Math.sin(v * 0.023 + day * 0.7) +
          65 * Math.sin(v * 0.009) -
          17,
        y = 330 + v;
      g.beginPath();
      g.moveTo(x, y);
      for (let j = 0; j < 13; j++) {
        x += rand() * 11 - 7;
        y += rand() * 4;
        g.lineTo(x, y);
      }
      g.stroke();
    }
  }
  let pt = m.project([loc[1], loc[2]], 4),
    d = street ? Math.min(1, 2 ** (4 - m.getZoom())) : 1;
  return L.imageOverlay(
    cn.toDataURL(),
    [
      m.unproject(pt.subtract([460 * d, 330 * d]), 4),
      m.unproject(pt.add([460 * d, 330 * d]), 4),
    ],
    { opacity: street ? 0.46 : 0.8, pane: "weatherPane", zIndex: 2 },
  ).addTo(m);
}
function date(i) {
  let parts = new Intl.DateTimeFormat("en-CA", {
      timeZone: loc[3],
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
    }).formatToParts(new Date()),
    o = Object.fromEntries(parts.map((p) => [p.type, p.value]));
  return new Date(+o.year, o.month - 1, +o.day + i, 12);
}
function iso(i) {
  let d = date(i);
  return [
    d.getFullYear(),
    String(d.getMonth() + 1).padStart(2, "0"),
    String(d.getDate()).padStart(2, "0"),
  ].join("-");
}
let dt = $("date");
dt.onchange = () => {
  day = Math.max(
    0,
    Array.from({ length: 14 }, (_, i) => iso(i)).indexOf(dt.value),
  );
  draw();
};
function time(i) {
  return (i % 12 || 12) + ":00 " + (i < 12 ? "AM" : "PM");
}
function temp(i, j) {
  return Math.round(
    84 -
      Math.abs(loc[1]) * 0.95 +
      6 * Math.cos(((j - 15) * Math.PI) / 12) +
      4 * Math.sin(i * 2 + loc[2]),
  );
}
function chance(i, j) {
  return Math.round(55 + 38 * Math.sin(i + loc[2] + j * 0.24));
}
function cards(id, n, selected, fn, act) {
  let a = $(id);
  a.innerHTML = "";
  for (let i = 0; i < n; i++) {
    let b = document.createElement("button");
    b.innerHTML = fn(i);
    if (id === "hours" || id === "days") {
      const probability = id === "hours" ? chance(day, i) : chance(i, 15);
      const meter = document.createElement("span");
      meter.className = "prismMeter";
      meter.setAttribute("aria-hidden", "true");
      meter.style.setProperty("--rain", Math.max(0, Math.min(100, probability)) + "%");
      b.append(meter);
      b.setAttribute("aria-pressed", String(i === selected));
    }
    b.className = i === selected ? "on" : "";
    b.onclick = () => {
      act(i);
      draw();
    };
    a.append(b);
  }
  let el = a.children[selected];
  a.scrollLeft =
    el.offsetLeft - a.offsetLeft - a.clientWidth / 2 + el.offsetWidth / 2;
}
function draw() {
  dt.min = iso(0);
  dt.max = iso(13);
  dt.value = iso(day);
  $("slider").value = hr;
  $("stamp").textContent =
    date(day).toLocaleDateString("en-US", {
      weekday: "short",
      month: "short",
      day: "numeric",
      year: "numeric",
    }) +
    " · " +
    time(hr) +
    (loc[3] === "UTC" ? " UTC" : " local");
  $("city").textContent = loc[0];
  $("temp").textContent = temp(day, hr) + "°F";
  $("mode").textContent = "SAMPLE FORECAST";
  $("stats").textContent =
    chance(day, hr) + "% precip · " + (10 + ((hr + day) % 18)) + " mph wind";
  paint();
  cards(
    "hours",
    24,
    hr,
    (i) =>
      time(i) +
      "<b>" +
      temp(day, i) +
      "°</b><span>" +
      chance(day, i) +
      "%</span>",
    (i) => (hr = i),
  );
  cards(
    "days",
    14,
    day,
    (i) =>
      date(i).toLocaleDateString("en-US", {
        weekday: "short",
        day: "numeric",
        month: "short",
      }) +
      "<b>" +
      temp(i, 15) +
      "° / " +
      temp(i, 3) +
      "°</b><span>" +
      chance(i, 15) +
      "%</span>",
    (i) => (day = i),
  );
}
$("slider").oninput = (e) => {
  hr = +e.target.value;
  draw();
};
$("play").onclick = () => {
  if (timer) {
    clearInterval(timer);
    timer = null;
    $("play").textContent = "▶ Play";
  } else {
    $("play").textContent = "Ⅱ Pause";
    timer = setInterval(() => {
      hr = (hr + 1) % 24;
      if (!hr) day = (day + 1) % 14;
      draw();
    }, 1100);
  }
};
$("topper").onclick = () => scrollTo(0, 0);
function aurora() {
  let canvas = $("storm"),
    w = (canvas.width = innerWidth),
    h = (canvas.height = innerHeight),
    g = canvas.getContext("2d");
  g.globalCompositeOperation = "lighter";
  for (let i = 0; i < 100; i++) {
    let side = i % 2;
    g.beginPath();
    g.strokeStyle = ["#fb159f20", "#a933ff26", "#00eaff19"][i % 3];
    g.shadowBlur = 8;
    g.shadowColor = "#c100ff";
    for (let y = 0; y < h; y += 4) {
      let x =
        24 +
        46 * Math.sin(y * 0.019 + i * 0.006) +
        38 * Math.cos(y * 0.011 + i * 0.013) +
        i * 0.58;
      g.lineTo(side ? w - x : x, y);
    }
    g.stroke();
  }
}

let cv = $("spark"),
  ctx = cv.getContext("2d"),
  on = !matchMedia("(prefers-reduced-motion: reduce)").matches;
function size() {
  cv.width = innerWidth;
  cv.height = innerHeight;
  aurora();
}
size();
addEventListener("resize", size);
let dots = Array.from({ length: 560 }, () => [
  Math.random(),
  Math.random(),
  Math.random() * 6,
]);
function fx(t) {
  let w = cv.width,
    h = cv.height;
  ctx.clearRect(0, 0, w, h);
  if (!on) return;
  for (let side of [0, 1]) {
    for (let k = 0; k < 7; k++) {
      ctx.strokeStyle = k % 2 ? "#ff29ca66" : "#963bff66";
      ctx.beginPath();
      for (let y = 0; y < h; y += 6) {
        let u = y * 0.014 + t * 0.0007 + k * 0.13;
        ctx.lineTo(
          side * w +
            (side ? -1 : 1) * (5 + 6 * Math.sin(u) + 4 * Math.cos(u * 2.3)),
          y,
        );
      }
      ctx.stroke();
    }
  }
  for (let [a, b, r] of dots) {
    let y = (b * h + t * 0.018) % h,
      x = a * w;
    if (x > 40 && x < w - 40 && y > 105 && y < h - 40 && r < 5.85) continue;
    let l = Math.abs(Math.sin(r + t * 0.001)) * 2.3;
    ctx.fillStyle = r > 3 ? "#ff75dd" : "#dcc2ff";
    ctx.fillRect(x - l, y, l * 2, 1);
    ctx.fillRect(x, y - l, 1, l * 2);
  }
  requestAnimationFrame(fx);
}
$("fx").onclick = () => {
  on = !on;
  $("fx").textContent = on ? "Glitter on" : "Glitter off";
  if (on) requestAnimationFrame(fx);
};
$("fx").textContent = on ? "Glitter on" : "Glitter off";
requestAnimationFrame(fx);
choose(loc);
const presets = [
  ["Chicago", 25, 37],
  ["London", 48, 32],
  ["Manila", 78, 52],
  ["Tokyo", 84, 41],
  ["Cape Town", 54, 73],
  ["Sydney", 89, 72],
  ["Vancouver", 15, 34],
  ["Santiago", 27, 72],
  ["Dubai", 61, 46],
  ["Nairobi", 57, 57],
];
const panels = [];
function showMaps(black) {
  document.body.classList.toggle("black", black);
  $("atlas").hidden = !black;
  $("weatherPage").hidden = black;
  const worldSearch = $("world30");
  if (black) $("atlas").insertBefore(worldSearch, $("spectrumPanel"));
  else $("weatherPage").before(worldSearch);
  $("forecastTab").classList.toggle("on", !black);
  $("atlasTab").classList.toggle("on", black);
  if (black && timer) $("play").click();
  if (!black) {
    m.invalidateSize();
    labels();
  } else panels.forEach((a) => a.map.invalidateSize());
  window.scrollTo(0, 0);
}
$("forecastTab").onclick = () => showMaps(false);
$("atlasTab").onclick = () => showMaps(true);
showMaps(true);
for (let [k, title, accent, fill] of [
  [4, "Atmospheric currents · simulation", "#7aeeca", "#051b2b"],
  [0, "Rainbow radar", "#ff65cb", "#121327"],
  [2, "Ultraviolet snow", "#ce90ff", "#3b0872"],
  [1, "Turquoise rain", "#53ffef", "#032232"],
]) {
  let card = document.createElement("div");
  card.className = "view" + (k === 4 ? " panorama" : "");
  card.style.setProperty("--a", accent);
  if (k !== 4) card.classList.add("trinity", "trinity-" + k);
  card.innerHTML =
    '<div class="row"><b>' +
    title +
    '</b><button aria-label="Open ' +
    title +
    '">Explore ↗</button></div><div class="mini" id="mini' +
    k +
    '"></div>';
  if (k !== 4) {
    const names = {0:"CHROMATIC STORM SYSTEM",2:"FROZEN SPECTRUM",1:"AQUATIC OVERDRIVE"};
    const legend = document.createElement("div");
    legend.className = "trinityLegend";
    legend.innerHTML = '<small>'+names[k]+' · SIMULATION</small><div class="trinityScale"></div><div class="trinityEnds"><span>Light intensity</span><span>Heavy intensity</span></div>';
    card.append(legend);
  }
  $("views").append(card);
  let map = L.map("mini" + k, {
    preferCanvas: true,
    minZoom: 1,
    maxZoom: 8,
    zoomSnap: 0.25,
    scrollWheelZoom: false,
    maxBounds: [
      [-85, -182],
      [85, 182],
    ],
  });
  map.attributionControl.setPrefix("Leaflet");
  map.attributionControl.addAttribution("Natural Earth");
  map.createPane("weatherPane").style.zIndex = 430;
  map.getPane("weatherPane").style.pointerEvents = "none";
  let obj = { map, k, group: L.layerGroup().addTo(map) };
  panels.push(obj);
  card.querySelector("button").onclick = () => {
    let center = map.getCenter(),
      zoom = map.getZoom();
    showMaps(false);
    if (regional) detail(false);
    layer = k;
    spectralDoor();
    choose(obj.place, false);
    m.setView(center, zoom, { animate: false });
    $("frame").scrollIntoView({ block: "center" });
  };
}
function setRegion(i) {
  let [n] = presets[i],
    a = places.find((p) => p[0] === n);
  $("region").textContent = n;
  [...$("regions").children].forEach((b, j) =>
    b.classList.toggle("on", i === j),
  );
  document
    .querySelectorAll(".beacon")
    .forEach((b, j) => b.setAttribute("aria-pressed", i === j));
  for (let o of panels) {
    let { map, k, group } = o;
    o.place = a;
    group.clearLayers();
    map.setView([a[1], a[2]], k === 2 ? 4.25 : k === 4 ? 4 : 3.75, {
      animate: false,
    });
    let color =
        k === 2
          ? "#de93ff"
          : k === 1
            ? "#4fffe9"
            : k === 4
              ? "#61dcd4"
              : "#87c7ff",
      fill =
        k === 2
          ? "#360e68"
          : k === 1
            ? "#032232"
            : k === 4
              ? "#092333"
              : "#14102f";

    if (!o.base) {
      o.base = L.geoJSON(land, {
        interactive: false,
        style: { color, fillColor: fill, weight: 1, fillOpacity: 0.91 },
      }).addTo(map);
      L.geoJSON(states, {
        interactive: false,
        style: { color, opacity: 0.55, weight: 0.7, fill: false },
      }).addTo(map);
    }
    let palette =
      k === 2
        ? ["#4521c6", "#7224ff", "#a137ff", "#cf66ff", "#f6b1ff", "#ffffff"]
        : colors[k];
    group.addLayer(renderLayer(map, a, k, palette, false, true));
    let used = [];
    for (let [city, y, x] of [a, ...places]) {
      if (!map.getBounds().contains([y, x])) continue;
      let pt = map.latLngToContainerPoint([y, x]);
      if (
        pt.x < 40 ||
        pt.x > map.getSize().x - 40 ||
        pt.y < 12 ||
        pt.y > map.getSize().y - 42 ||
        used.some(
          (q) => Math.abs(pt.x - q.x) < 100 && Math.abs(pt.y - q.y) < 52,
        )
      )
        continue;
      used.push(pt);
      group.addLayer(
        L.marker([y, x], {
          interactive: false,
          icon: L.divIcon({
            className: "label",
            iconSize: [110, 20],
            iconAnchor: [55, 10],
            html: city,
          }),
        }),
      );
    }
  }
}
presets.forEach(([name, x, y], i) => {
  let b = document.createElement("button");
  b.textContent = name;
  b.onclick = () => setRegion(i);
  $("regions").append(b);
  let dot = document.createElement("button");
  dot.className = "beacon";
  dot.style.left = x + "%";
  dot.style.top = y + "%";
  dot.setAttribute("aria-label", name);
  dot.onclick = b.onclick;
  $("earth").append(dot);
});
setRegion(0);

// STRATOSICK 005 — session-only model data.
const liveToken = document.querySelector(
  'meta[name="stratosick-session"]',
).content;
const liveAvailable =
  Boolean(liveToken) && location.origin === "http://127.0.0.1:8770";
let liveEpoch = 0,
  presentation = "demo",
  modelData = null,
  pointStatus = "Select a point and retrieve.",
  conditionMarker = null;
function weatherSymbol(code, day) {
  const clear = day === 0 ? "🌙" : day === 1 ? "☀️" : "◇";
  const part = day === 0 ? "☁️🌙" : day === 1 ? "🌤️" : "☁️";
  if (code === 0)
    return { icon: clear, label: day === 0 ? "Clear night" : "Clear sky" };
  if (code === 1)
    return {
      icon: clear,
      label: day === 0 ? "Mainly clear night" : "Mainly clear",
    };
  if (code === 2) return { icon: part, label: "Partly cloudy" };
  if (code === 3) return { icon: "☁️", label: "Overcast" };
  if ([45, 48].includes(code)) return { icon: "🌫️", label: "Fog" };
  if ([51, 53, 55].includes(code)) return { icon: "🌦️", label: "Drizzle" };
  if ([56, 57, 66, 67].includes(code))
    return { icon: "🌧️❄️", label: "Freezing precipitation" };
  if ([61, 63, 65, 80, 81, 82].includes(code))
    return {
      icon: "🌧️",
      label: code === 65 || code === 82 ? "Heavy rain" : "Rain",
    };
  if ([71, 73, 75, 77, 85, 86].includes(code))
    return {
      icon: "🌨️",
      label: code === 75 || code === 86 ? "Heavy snow" : "Snow",
    };
  if ([95, 96, 97, 99].includes(code))
    return { icon: "⛈️", label: "Model thunderstorm / hail conditions" };
  return { icon: "—", label: "Condition unavailable" };
}
function conditionElements(code, day) {
  const w = weatherSymbol(code, day),
    glyph = document.createElement("span"),
    label = document.createElement("span");
  glyph.className = "wxGlyph";
  glyph.textContent = w.icon;
  glyph.setAttribute("aria-hidden", "true");
  label.className = "wxText";
  label.textContent = w.label;
  return [glyph, label];
}
function clearConditionMarker() {
  if (conditionMarker) {
    conditionMarker.remove();
    conditionMarker = null;
  }
}
function updateConditionMarker(c) {
  clearConditionMarker();
  const w = weatherSymbol(c?.weather_code, c?.is_day);
  if (w.icon === "—") return;
  conditionMarker = L.marker([loc[1], loc[2]], {
    pane: "pinPane",
    interactive: false,
    icon: L.divIcon({
      className: "mapWeatherIcon",
      iconSize: [40, 40],
      iconAnchor: [20, 20],
      html: w.icon,
    }),
  }).addTo(m);
}

const demoDraw = draw,
  demoPaint = paint;
function renderPoint() {
  const c = modelData?.current || {},
    u = modelData?.current_units || {};
  const value = (k) =>
    typeof c[k] === "number" && Number.isFinite(c[k])
      ? String(c[k]) + " " + (u[k] || "")
      : "—";
  const w = weatherSymbol(c.weather_code, c.is_day);
  station("pointIcon").textContent = w.icon;
  station("pointIcon").hidden = !modelData || w.icon === "—";
  station("pointCondition").textContent = w.label;
  station("pointCondition").hidden = !modelData;
  updateConditionMarker(modelData ? c : null);
  station("mode").textContent = "MODEL POINT · OPEN-METEO";
  station("city").textContent = loc[0];
  station("temp").textContent = value("temperature_2m");
  station("stats").textContent = modelData
    ? "Wind " +
      value("wind_speed_10m") +
      " · Humidity " +
      value("relative_humidity_2m")
    : pointStatus;
  station("pointTime").textContent = modelData
    ? (c.time || "Model time unavailable").replace("T", " ") +
      " · " +
      (modelData.timezone || "Timezone unavailable")
    : "No model values shown until retrieved.";
  station("pointTime").hidden = false;
}
function setPresentation(mode) {
  presentation = mode;
  station("sampleTimeline").hidden = mode === "model";
  station("demoReturn").hidden = mode !== "model";
  station("mode")
    .closest(".weather")
    .classList.toggle("modelPoint", mode === "model");
  if (mode === "model") {
    if (timer) station("play").click();
    if (radar) {
      radar.remove();
      radar = null;
    }
    station("key").hidden = true;
    [...station("layers").children].forEach((b) => b.classList.remove("on"));
    renderPoint();
  } else {
    clearConditionMarker();
    station("pointIcon").hidden = true;
    station("pointCondition").hidden = true;
    station("pointTime").hidden = true;
    demoDraw();
  }
}
draw = function () {
  if (presentation === "model") renderPoint();
  else demoDraw();
};
paint = function () {
  if (presentation === "model") {
    if (radar) {
      radar.remove();
      radar = null;
    }
    station("key").hidden = true;
    return;
  }
  demoPaint();
};
for (const b of stationOrLayers()) {
  const action = b.onclick;
  b.onclick = (e) => {
    if (presentation === "model") setPresentation("demo");
    action.call(b, e);
  };
}
function stationOrLayers() {
  return document.getElementById("layers").children;
}
const originalShowMaps = showMaps;
showMaps = function (black) {
  if (black && presentation === "model") setPresentation("demo");
  originalShowMaps(black);
};

const station = (id) => document.getElementById(id);
function liveSelect() {
  liveEpoch++;
  modelData = null;
  clearConditionMarker();
  station("liveCondition").hidden = true;
  pointStatus = "Select a point and retrieve.";
  if (presentation === "model") renderPoint();
  station("liveSelected").textContent =
    loc[0] + " · " + loc[1].toFixed(3) + ", " + loc[2].toFixed(3);
  station("liveValues").replaceChildren();
  station("liveForecast").replaceChildren();
  station("liveHourly").replaceChildren();
  station("liveHourTitle").hidden = true;
  station("liveDayTitle").hidden = true;
  station("liveMatches").replaceChildren();
  station("liveLookup").textContent = liveAvailable
    ? "Selected. Retrieve model conditions when ready."
    : "Start the local STRATOSICK viewer to connect live weather.";
  station("liveWeather").disabled = !liveAvailable;
  station("pointFetch").disabled = !liveAvailable;
}
const originalChoose = choose;
choose = function (a, go = true) {
  modelData = null;
  pointStatus = "Select a point and retrieve.";
  originalChoose(a, go);
  liveSelect();
};
async function queryLive(endpoint, payload) {
  const r = await fetch(endpoint, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-Stratosick-Session": liveToken,
    },
    body: JSON.stringify(payload),
  });
  const d = await r.json();
  if (!r.ok) throw Error(d.error || "Source unavailable.");
  return d;
}
if (liveAvailable) {
  station("find").onsubmit = async (e) => {
    e.preventDefault();
    const q = station("place").value.trim();
    if (q.length < 2) return;
    const generation = ++liveEpoch;
    modelData = null;
    pointStatus = "Select a matching location.";
    if (presentation === "model") renderPoint();
    station("liveWeather").disabled = false;
    station("pointFetch").disabled = false;
    station("liveMatches").replaceChildren();
    station("liveValues").replaceChildren();
    station("liveForecast").replaceChildren();
    station("liveHourly").replaceChildren();
    station("liveHourTitle").hidden = true;
    station("liveDayTitle").hidden = true;
    station("liveLookup").textContent = "Searching global place index…";
    try {
      const result = await queryLive("/api/geocode", { query: q });
      if (generation !== liveEpoch) return;
      if (!result.results.length) {
        station("liveLookup").textContent =
          "No place found. Try a city and country, or tap the map.";
        return;
      }
      station("liveLookup").textContent = "Select a matching location:";
      for (const place of result.results) {
        const b = document.createElement("button");
        b.type = "button";
        b.textContent = [place.name, place.region, place.country]
          .filter(Boolean)
          .join(" · ");
        b.onclick = () => {
          const safeName = place.name.replace(/[<>&"]/g, " ");
          choose([
            safeName,
            place.latitude,
            place.longitude,
            place.timezone || "UTC",
            place.country || "",
          ]);
          station("place").value = "";
        };
        station("liveMatches").append(b);
      }
      station("liveStation").scrollIntoView({ block: "nearest" });
    } catch (err) {
      if (generation === liveEpoch)
        station("liveLookup").textContent = err.message;
    }
  };
}
station("liveWeather").onclick = async () => {
  if (!liveAvailable) return;
  const generation = ++liveEpoch;
  const lat = loc[1],
    lon = loc[2];
  modelData = null;
  pointStatus = "Retrieving model weather…";
  setPresentation("model");
  station("liveCondition").hidden = true;
  station("liveWeather").disabled = true;
  station("pointFetch").disabled = true;
  station("liveLookup").textContent = "Retrieving model weather…";
  station("liveValues").replaceChildren();
  station("liveForecast").replaceChildren();
  station("liveHourly").replaceChildren();
  station("liveHourTitle").hidden = true;
  station("liveDayTitle").hidden = true;
  try {
    const data = await queryLive("/api/weather", {
      latitude: lat,
      longitude: lon,
    });
    if (generation !== liveEpoch) return;
    modelData = data;
    if (presentation === "model") renderPoint();
    const grid = station("liveValues");
    grid.replaceChildren();
    const c = data.current || {},
      u = data.current_units || {};
    const headline = station("liveCondition");
    headline.replaceChildren(...conditionElements(c.weather_code, c.is_day));
    headline.hidden = false;
    for (const [key, label] of [
      ["temperature_2m", "Temperature"],
      ["apparent_temperature", "Feels like"],
      ["relative_humidity_2m", "Humidity"],
      ["precipitation", "Precipitation"],
      ["rain", "Rain"],
      ["snowfall", "Snowfall"],
      ["cloud_cover", "Cloud cover"],
      ["wind_speed_10m", "Wind"],
      ["wind_direction_10m", "Wind from"],
      ["wind_gusts_10m", "Gusts"],
      ["pressure_msl", "Sea-level pressure"],
    ]) {
      const d = document.createElement("div"),
        v = document.createElement("b"),
        l = document.createElement("small");
      v.textContent =
        c[key] == null ? "Unavailable" : String(c[key]) + " " + (u[key] || "");
      l.textContent = label;
      d.append(v, l);
      grid.append(d);
    }
    const fmt = (v, unit) => (v == null ? "—" : String(v) + " " + (unit || ""));
    const hours = station("liveHourly"),
      hourly = data.hourly || {},
      hu = data.hourly_units || {};
    hours.replaceChildren();
    let first = (hourly.time || []).findIndex((t) => t >= (c.time || ""));
    if (first < 0) first = 0;
    if ((hourly.time || []).length)
      plotPulse(hours, hourly, first, data.timezone);
    station("liveHourTitle").hidden = !hours.children.length;
    const strip = station("liveForecast");
    strip.replaceChildren();
    const daily = data.daily || {},
      du = data.daily_units || {};
    for (let i = 0; i < (daily.time || []).length && i < 7; i++) {
      const d = document.createElement("div"),
        date = document.createElement("small"),
        temps = document.createElement("b"),
        precip = document.createElement("span");
      date.textContent = daily.time[i];
      temps.textContent =
        fmt(daily.temperature_2m_max?.[i], du.temperature_2m_max) +
        " / " +
        fmt(daily.temperature_2m_min?.[i], du.temperature_2m_min);
      precip.textContent =
        "Precip. " + fmt(daily.precipitation_sum?.[i], du.precipitation_sum);
      const sun = document.createElement("span");
      sun.className = "wxSunTime";
      const sunrise = daily.sunrise?.[i],
        sunset = daily.sunset?.[i];
      sun.textContent =
        "↑ " +
        (typeof sunrise === "string" ? sunrise.split("T")[1] || sunrise : "—") +
        " · ↓ " +
        (typeof sunset === "string" ? sunset.split("T")[1] || sunset : "—");
      d.append(
        date,
        ...conditionElements(daily.weather_code?.[i], 1),
        temps,
        precip,
        sun,
      );
      strip.append(d);
    }
    station("liveDayTitle").hidden = !strip.children.length;
    station("liveLookup").textContent =
      "MODEL ESTIMATE · " +
      (c.time || "Time unavailable") +
      " " +
      (data.timezone || "") +
      " · Retrieved " +
      data.retrieved_utc;
  } catch (err) {
    if (generation === liveEpoch) {
      modelData = null;
      pointStatus = "Model unavailable. No substitute values.";
      if (presentation === "model") renderPoint();
      station("liveLookup").textContent = err.message;
    }
  } finally {
    if (generation === liveEpoch) {
      station("liveWeather").disabled = false;
      station("pointFetch").disabled = false;
    }
  }
};
station("pointFetch").onclick = () => station("liveWeather").click();
station("demoReturn").onclick = () => setPresentation("demo");
liveSelect();
/* RainViewer personal-use recent observed mosaic. No automatic tile loading or polling. */
let observedGroup = null,
  observedEpoch = 0,
  radarManifest = null,
  radarManifestAt = 0,
  radarFrameText = "",
  radarBusy = false,
  radarTimes = [];
const radarButton = station("observedRadar"),
  radarSlider = station("radarTime"),
  radarLoad = station("radarLoadFrame");
function radarNotice(text) {
  station("observedStatus").hidden = false;
  station("radarMessage").textContent = text;
}
function removeObserved() {
  observedEpoch++;
  if (observedGroup) {
    observedGroup.remove();
    observedGroup = null;
  }
  station("observedStatus").hidden = true;
  station("radarTimeline").hidden = true;
  radarFrameText = "";
  radarBusy = false;
  radarButton.disabled = false;
  radarButton.textContent = "Observed radar";
  radarLoad.disabled = false;
}
const previousPresentation = setPresentation;
setPresentation = function (mode) {
  if (mode === "demo") removeObserved();
  previousPresentation(mode);
};
function radarTilePlan() {
  const bounds = m.getBounds(),
    nw = bounds.getNorthWest(),
    se = bounds.getSouthEast();
  for (let z = Math.max(0, Math.min(7, Math.floor(m.getZoom()))); z >= 0; z--) {
    const max = 2 ** z - 1,
      a = m.project(nw, z),
      b = m.project(se, z);
    const clamp = (v) => Math.max(0, Math.min(max, v));
    const x0 = clamp(Math.floor(a.x / 256)),
      y0 = clamp(Math.floor(a.y / 256)),
      x1 = clamp(Math.floor((b.x - 0.0001) / 256)),
      y1 = clamp(Math.floor((b.y - 0.0001) / 256));
    if (x1 < x0 || y1 < y0) continue;
    if ((x1 - x0 + 1) * (y1 - y0 + 1) > 16) continue;
    const tiles = [];
    for (let y = y0; y <= y1; y++)
      for (let x = x0; x <= x1; x++) {
        const sw = m.unproject(L.point(x * 256, (y + 1) * 256), z),
          ne = m.unproject(L.point((x + 1) * 256, y * 256), z);
        tiles.push({ x, y, z, bounds: [sw, ne] });
      }
    return tiles;
  }
  throw Error("Radar area could not be determined.");
}
function spendRadarRequests(n) {
  const now = performance.now();
  radarTimes = radarTimes.filter((t) => now - t < 60000);
  if (radarTimes.length + n > 72)
    throw Error(
      "Radar request budget reached. Wait " +
        Math.max(1, Math.ceil((60000 - (now - radarTimes[0])) / 1000)) +
        " seconds.",
    );
  for (let i = 0; i < n; i++) radarTimes.push(now);
}
async function getRadarManifest() {
  if (radarManifest && Date.now() - radarManifestAt < 60000)
    return radarManifest;
  spendRadarRequests(1);
  const controller = new AbortController(),
    timeout = setTimeout(() => controller.abort(), 12000);
  try {
    const response = await fetch(
      "https://api.rainviewer.com/public/weather-maps.json",
      {
        credentials: "omit",
        referrerPolicy: "no-referrer",
        signal: controller.signal,
      },
    );
    if (!response.ok)
      throw Error("Radar source unavailable (HTTP " + response.status + ").");
    const data = await response.json();
    if (
      data.host !== "https://tilecache.rainviewer.com" ||
      !Array.isArray(data.radar?.past)
    )
      throw Error("Radar source returned an unsupported format.");
    const frames = data.radar.past.filter(
      (f) =>
        Number.isSafeInteger(f?.time) &&
        f.time > 0 &&
        f.time <= 8640000000000 &&
        typeof f.path === "string" &&
        /^\/v2\/radar\/[A-Za-z0-9_-]{1,128}$/.test(f.path),
    );
    frames.sort((a, b) => a.time - b.time);
    const recent = frames
      .filter((f, i) => i === 0 || f.time !== frames[i - 1].time)
      .slice(-13);
    if (!recent.length)
      throw Error(
        "RainViewer returned no usable frames. Retry Latest radar shortly.",
      );
    radarManifest = { host: data.host, frames: recent };
    radarManifestAt = Date.now();
    return radarManifest;
  } finally {
    clearTimeout(timeout);
  }
}
function formatFrame(t) {
  return new Date(t * 1000)
    .toISOString()
    .replace("T", " ")
    .replace(".000Z", " UTC");
}
function renderRadarSelection() {
  const frames = radarManifest?.frames || [],
    frame = frames[Number(radarSlider.value)];
  station("radarTimeLabel").textContent = frame
    ? formatFrame(frame.time)
    : "Unavailable";
}
function setTimeline(manifest, frame) {
  radarSlider.max = String(manifest.frames.length - 1);
  radarSlider.value = String(
    Math.max(
      0,
      manifest.frames.findIndex((f) => f.time === frame.time),
    ),
  );
  station("radarTimeline").hidden = false;
  renderRadarSelection();
}
radarSlider.oninput = renderRadarSelection;
async function loadObservedFrame(latest) {
  if (radarBusy) return;
  const requested = latest
    ? null
    : radarManifest?.frames?.[Number(radarSlider.value)]?.time;
  if (!latest && !requested) {
    radarNotice("Choose an available frame first.");
    return;
  }
  setPresentation("model");
  radarBusy = true;
  radarButton.disabled = true;
  radarLoad.disabled = true;
  const generation = ++observedEpoch;
  radarNotice(
    "Loading observed radar…" +
      (radarFrameText ? " Previous display: " + radarFrameText : ""),
  );
  try {
    const plan = radarTilePlan(),
      manifest = latest ? await getRadarManifest() : radarManifest;
    if (generation !== observedEpoch || presentation !== "model") return;
    if (!manifest)
      throw Error("No radar history available. Load latest first.");
    const frame = latest
      ? manifest.frames[manifest.frames.length - 1]
      : manifest.frames.find((f) => f.time === requested);
    if (!frame)
      throw Error("Selected frame is unavailable. Load latest first.");
    setTimeline(manifest, frame);
    spendRadarRequests(plan.length);
    if (observedGroup) {
      observedGroup.remove();
      observedGroup = null;
    }
    radarFrameText =
      "Radar frame " + formatFrame(frame.time) + " · loaded area only";
    observedGroup = L.layerGroup().addTo(m);
    let ended = 0,
      ok = 0,
      failed = 0;
    const describe = () => {
      if (generation !== observedEpoch) return;
      if (!ok && ended === plan.length) {
        radarNotice(
          radarFrameText +
            " · radar tiles unavailable. No substitute layer displayed.",
        );
      } else
        radarNotice(
          radarFrameText +
            " · " +
            ok +
            "/" +
            plan.length +
            " tiles loaded" +
            (failed ? " · " + failed + " unavailable" : "") +
            (ended < plan.length ? " · loading…" : ""),
        );
      if (ended === plan.length) {
        radarBusy = false;
        radarButton.disabled = false;
        radarLoad.disabled = false;
      }
    };
    for (const tile of plan) {
      const url =
        manifest.host +
        frame.path +
        "/256/" +
        tile.z +
        "/" +
        tile.x +
        "/" +
        tile.y +
        "/2/0_1.png";
      const overlay = L.imageOverlay(url, tile.bounds, {
        opacity: 0.88,
        pane: "weatherPane",
        interactive: false,
        alt: "Recent observed weather radar",
      });
      let settled = false;
      const complete = (success) => {
        if (settled) return;
        settled = true;
        ended++;
        if (success) ok++;
        else failed++;
        describe();
      };
      overlay.once("load", () => complete(true));
      overlay.once("error", () => complete(false));
      overlay.addTo(observedGroup);
      setTimeout(() => complete(false), 15000);
    }
    describe();
    radarButton.textContent = "Latest radar";
  } catch (err) {
    if (generation === observedEpoch) {
      radarNotice(
        (err.name === "AbortError" ? "Radar request timed out." : err.message) +
          (radarFrameText
            ? " · Previous display: " + radarFrameText
            : " · No substitute displayed."),
      );
      radarBusy = false;
      radarButton.disabled = false;
      radarLoad.disabled = false;
      radarButton.textContent = "Latest radar";
    }
  }
}
radarButton.onclick = () => loadObservedFrame(true);
radarLoad.onclick = () => loadObservedFrame(false);
m.on("moveend", () => {
  if (observedGroup && radarFrameText)
    radarNotice(radarFrameText + " · map moved; refresh for the visible area.");
});
station("worldExplore").onclick = () => {
  showMaps(false);
  setPresentation("model");
  detail(false);
  m.fitBounds([
    [-58, -180],
    [77, 180],
  ]);
  station("frame").scrollIntoView({ block: "center" });
};
station("atlasLive").onclick = () => {
  const a = panels[0]?.place;
  showMaps(false);
  if (a) choose(a);
  setPresentation("model");
  station("frame").scrollIntoView({ block: "center" });
};
/* Global Spectrum: current model values only, sampled points, no interpolation. */
const spectralModes = [
  {
    name: "Thermal spectrum",
    key: "temperature_2m",
    unit: "°F",
    bounds: [32, 50, 70, 90],
    labels: ["<32", "32–49", "50–69", "70–89", "90+"],
    colors: ["#a88bff", "#55caf8", "#53e9bc", "#ffd366", "#ff5991"],
  },
  {
    name: "Wind currents",
    key: "wind_speed_10m",
    unit: "mph",
    bounds: [5, 15, 25, 40],
    labels: ["<5", "5–14", "15–24", "25–39", "40+"],
    colors: ["#8ba8dc", "#6ae9da", "#94ff75", "#ffe076", "#ff6c91"],
  },
  {
    name: "Rain pulse",
    key: "precipitation",
    unit: "in",
    bounds: [0.001, 0.03, 0.1, 0.25],
    labels: ["0", "<0.03", "0.03–0.09", "0.10–0.24", "0.25+"],
    colors: ["#77839e", "#8de4ff", "#53b9ff", "#9678ff", "#f56ed6"],
  },
  {
    name: "Pressure field",
    key: "pressure_msl",
    unit: "hPa",
    bounds: [990, 1000, 1015, 1030],
    labels: ["<990", "990–999", "1000–1014", "1015–1029", "1030+"],
    colors: ["#c27afc", "#728bff", "#54dfee", "#61e6a4", "#f3ce76"],
  },
  {
    name: "Cloud veil",
    key: "cloud_cover",
    unit: "%",
    bounds: [20, 40, 60, 80],
    labels: ["<20", "20–39", "40–59", "60–79", "80+"],
    colors: ["#7a65ff", "#5fa4f9", "#8bd2ed", "#b2e2ed", "#eeeeff"],
  },
  {
    name: "Sky conditions",
    key: "weather_code",
    unit: "",
    bounds: [],
    labels: [],
    colors: ["#8ceaf1"],
  },
];
let spectralMap = null,
  spectralGroup = null,
  spectralData = null,
  spectralMode = 0,
  spectralBusy = false,
  spectralLast = -Infinity;
const finiteValue = (v) => typeof v === "number" && Number.isFinite(v);
let stream018,
  storyId018 = 0;

function time23(raw) {
  if (!raw) return "";
  const dt = new Date(
    raw.replace(
      /^(\d{4})(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)Z$/,
      "$1-$2-$3T$4:$5:$6Z",
    ),
  );
  return isNaN(dt)
    ? raw
    : dt.toLocaleString("en-US", {
        month: "short",
        day: "numeric",
        hour: "numeric",
        minute: "2-digit",
        timeZoneName: "short",
      });
}
const pins24 = new Map();
function clear24(map) {
  const old = pins24.get(map);
  if (old) {
    old.remove();
    pins24.delete(map);
  }
}
function direct24(raw) {
  try {
    const u = new URL(raw);
    if (
      !["https:", "http:"].includes(u.protocol) ||
      u.username ||
      u.password ||
      /(^|\.)(google|googlenews|googleusercontent|goo\.gl|feedproxy|bing)(\.|$)/i.test(
        u.hostname,
      ) ||
      decodeURIComponent(u.href).toLowerCase().includes("news.google.")
    )
      return null;
    return u.href;
  } catch {
    return null;
  }
}
function element24(tag, value, cls) {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (value) el.textContent = value;
  return el;
}
function anchor24(a) {
  const href = direct24(a.url);
  if (!href) return null;
  const node = element24("a", a.title);
  node.href = href;
  node.target = "_blank";
  node.rel = "noopener noreferrer";
  return node;
}

const readers27 = new Map();
function setup27(id, hostId) {
  const panel = station(id),
    host = station(hostId),
    parent = panel.parentElement;
  const dialog = element24("dialog", "", "reader27");
  dialog.setAttribute("aria-label", "Underground Signal news reader");
  parent.append(dialog);
  const bar = element24("div", "", "readerBar27"),
    sizes = element24("div", "", "sizes27");
  const toggle = element24("button", "Read full screen ↗"),
    smaller = element24("button", "A−"),
    larger = element24("button", "A+");
  for (const b of [toggle, smaller, larger]) b.type = "button";
  smaller.setAttribute("aria-label", "Smaller headlines");
  larger.setAttribute("aria-label", "Larger headlines");
  sizes.append(smaller, larger);
  bar.append(element24("strong", "UNDERGROUND SIGNAL"), sizes, toggle);
  panel.prepend(bar);
  let size = 0,
    offset = 0,
    focus;
  function zoom(step) {
    size = Math.min(
      42,
      Math.max(
        18,
        (size ||
          parseFloat(
            getComputedStyle(host.querySelector(".signal24 a") || toggle)
              .fontSize,
          ) ||
          24) + step,
      ),
    );
    panel.style.setProperty("--size27", size + "px");
    panel.style.setProperty("--body27", Math.max(16, size - 5) + "px");
  }
  smaller.onclick = () => zoom(-2);
  larger.onclick = () => zoom(2);
  function restore() {
    if (panel.parentElement !== dialog) return;
    if (dialog.open) dialog.close();
    parent.insertBefore(panel, dialog);
    panel.scrollTop = 0;
    toggle.textContent = "Read full screen ↗";
    if (focus?.isConnected) focus.focus({ preventScroll: true });
  }
  function open() {
    if (dialog.open) return;
    offset = panel.scrollTop;
    focus = document.activeElement;
    toggle.textContent = "Back to map ×";
    dialog.append(panel);
    dialog.showModal();
    panel.scrollTop = 0;
    dialog.scrollTop = 0;
    toggle.focus({ preventScroll: true });
  }
  toggle.onclick = () => (dialog.open ? restore() : open());
  dialog.oncancel = (e) => {
    e.preventDefault();
    restore();
  };
  dialog.onclose = () => {
    if (!dialog.open) restore();
  };
  readers27.set(host, {
    open,
    restore,
    reset: () => {
      offset = 0;
      panel.scrollTop = 0;
      if (dialog.open) dialog.scrollTop = 0;
    },
  });
}
setup27("weatherNews", "weatherNewsList");
setup27("rail018", "stories018");
const feeds31 = new Map();
function key31(term, feed) {
  return feed + "|" + term.trim().replace(/\s+/g, " ").toLowerCase();
}
async function lookup31(term, feed) {
  const key = key31(term, feed);
  const t = performance.now();
  for (const [k, v] of feeds31) if (v.until <= t) feeds31.delete(k);
  let entry = feeds31.get(key);
  const cached = !!entry && Number.isFinite(entry.until);
  if (!entry) {
    entry = {
      until: Infinity,
      promise: queryLive("/api/weather-news", { location: term, feed }),
    };
    feeds31.set(key, entry);
    entry.promise.then(
      (data) => {
        if (feeds31.get(key) !== entry) return;
        if (
          !(data.articles || []).some(
            (a) => !a.expires && a.kind !== "NWS forecast" && direct24(a.url),
          )
        ) {
          feeds31.delete(key);
          return;
        }
        entry.until = performance.now() + 60000;
        while (feeds31.size > 12) feeds31.delete(feeds31.keys().next().value);
      },
      () => {
        if (feeds31.get(key) === entry) feeds31.delete(key);
      },
    );
  }
  const data = JSON.parse(JSON.stringify(await entry.promise));
  data.cached31 = cached;
  return data;
}
function controls31(data, status, host, feed) {
  const tools = element24("div", "", "tools31");
  const inspect = element24("button", "Sources ↗");
  const fresh = element24("button", "Refresh news");
  inspect.type = fresh.type = "button";
  const atlas = host.id === "stories018";
  const field = station(atlas ? "newsCity018" : "weatherNewsPlace");
  const term = field.value;
  const info = element24("small", data.cached31 ? "Reused · under 1 min" : "");
  tools.append(inspect, fresh, info);
  status.append(tools);
  fresh.onclick = () => {
    feeds31.delete(key31(term, feed));
    field.form.requestSubmit();
  };
  inspect.onclick = () => {
    const dialog = element24("dialog", "", "sources31");
    dialog.setAttribute("aria-label", "News sources");
    const close = element24("button", "Back to headlines ×");
    close.type = "button";
    close.onclick = () => dialog.close();
    dialog.append(close, element24("h2", data.location + " · Sources"));
    const count = data.articles.filter((a) => !a.expires).length;
    dialog.append(
      element24(
        "p",
        data.storyMatches +
          " matches before duplicates · " +
          data.uniqueStories +
          " unique · " +
          count +
          " shown. NWS bulletins are separate.",
      ),
    );
    const groups = [[], [], []];
    for (const line of data.sources || []) {
      const fault = /HTTP |timeout|unavailable|invalid response/.test(line);
      const match = /· [1-9]\d* (?:match|active bulletin)/.test(line);
      groups[fault ? 2 : match ? 0 : 1].push(line);
    }
    for (const [i, group] of groups.entries()) {
      if (!group.length) continue;
      dialog.append(
        element24(
          "h3",
          ["Results", "Responded without matches", "Could not retrieve"][i],
        ),
      );
      for (const line of group)
        dialog.append(element24("div", line, "provider31 p" + i));
    }
    const links = element24("details");
    links.append(element24("summary", "Publisher and agency links"));
    for (const row of data.links || []) {
      const a = anchor24(row);
      if (a) links.append(a);
    }
    if (links.children.length > 1) dialog.append(links);
    dialog.onclose = () => {
      dialog.remove();
      if (inspect.isConnected) inspect.focus({ preventScroll: true });
    };
    document.body.append(dialog);
    dialog.showModal();
  };
}

function render24(data, host, status, map, feed23 = "weather") {
  readers27.get(host)?.reset();
  clear24(map);
  const rows = (data.articles || []).filter(
    (a) =>
      direct24(a.url) && (!a.expires || Date.parse(a.expires) > Date.now()),
  );

  const active29 = () =>
    rows.filter((a) => a.expires && Date.parse(a.expires) > Date.now());
  const n29 = rows.filter((a) => !a.expires).length;
  function summary29() {
    return (
      (data.uniqueStories > n29
        ? n29 + " of " + data.uniqueStories + " stories"
        : n29 + (n29 === 1 ? " story" : " stories")) +
      (active29().length ? " · " + active29().length + " NWS alerts" : "")
    );
  }
  const group29 = element24("details", "", "desk24");
  const label29 = element24("summary", "");
  function update29() {
    const alerts = active29();
    if (!alerts.length && group29.parentElement) group29.remove();
    label29.textContent =
      "⚠ NWS · " +
      alerts.length +
      " · " +
      (alerts[0]?.title || "") +
      (alerts.length > 1 ? " · View all" : "");
  }
  group29.append(label29);
  update29();
  if (active29().length) {
    host.append(group29);
    group29.open = active29().length === 1;
  }
  status.textContent = [
    data.notice || data.location,
    summary29(),
    time23(data.retrieved_utc),
  ]
    .filter(Boolean)
    .join(" · ");
  if (data.conditions) {
    const c = data.conditions,
      wx = weatherSymbol(c.code, c.day);
    const block = element24("div", "", "model25");
    block.append(
      element24("b", wx.icon + " " + c.temp + "°F · " + wx.label),
      element24("div", "Wind " + c.wind + " mph"),
      element24("small", "Open-Meteo model · " + time23(c.time)),
    );
    host.append(block);
  }
  if (!n29) {
    const msg = data.noNews || "No matching stories in available sources.";
    host.append(element24("p", msg, "empty24"));

    if (feed23 === "weather") {
      const all = element24("button", "Show all local topics", "locate24");
      all.onclick = () =>
        station(map === m ? "point23" : "atlas23")
          .querySelector("[data-feed=local]")
          .click();
      host.append(all);
    }
  }
  for (const row of rows) {
    const item = element24("article", "", "newsItem signal24");
    const stamp =
      row.precision === "day" ? row.indexed.slice(0, 10) : time23(row.indexed);
    const meta = element24(
      "small",
      [
        row.kind,
        (row.precision === "indexed" ? "Indexed " : "") + stamp,
        row.expires ? "Expires " + time23(row.expires) : "",
      ]
        .filter(Boolean)
        .join(" · "),
    );
    item.append(element24("b", row.publisher), anchor24(row), meta);
    if (row.expires) {
      const bulletin = element24("details", "", "desk24");
      const body = element24("div", row.detail);
      body.style.whiteSpace = "pre-wrap";
      bulletin.append(element24("summary", "Read NWS bulletin"), body);
      item.append(bulletin);
      item.classList.add("alert24");
      setTimeout(
        () => {
          if (item.isConnected) {
            item.remove();
            update29();
            status.firstChild.textContent = [
              data.notice || data.location,
              summary29(),
              time23(data.retrieved_utc),
            ]
              .filter(Boolean)
              .join(" · ");
            clear24(map);
          }
        },
        Math.min(2147483647, Math.max(0, Date.parse(row.expires) - Date.now())),
      );
    }
    if (row.credit && direct24(row.credit)) {
      const link = anchor24({
        url: row.credit,
        title: "CheckNews coverage ↗",
      });
      if (link) {
        link.style.fontSize = "13px";
        item.append(link);
      }
    }
    if (row.expires) group29.append(item);
    else host.append(item);
  }
  if (data.notices?.length) {
    const notices = element24("details", "", "desk24");
    notices.append(
      element24("summary", "Public notices · publication date unverified"),
    );
    for (const row of data.notices) {
      const link = anchor24(row);
      if (link) notices.append(link);
    }
    host.append(notices);
  }

  if (data.related?.length) {
    host.append(element24("h3", "Local News · other topics"));
    for (const a of data.related) {
      const link = anchor24(a);
      if (!link) continue;
      const box = element24("article", "", "newsItem signal24");
      box.append(
        element24("b", a.publisher),
        link,
        element24("small", time23(a.indexed)),
      );
      const ref = anchor24({ url: a.credit, title: "CheckNews coverage ↗" });
      if (ref) {
        ref.style.fontSize = "13px";
        box.append(ref);
      }
      host.append(box);
    }
  }
  controls31(data, status, host, feed23);
  if (data.area && !data.point) {
    const feature = states.features.find(
      (f) => f.properties.name === data.location,
    );
    if (feature) {
      const center = L.geoJSON(feature).getBounds().getCenter();
      data.point =
        data.area === "AK"
          ? [64, -152]
          : data.area === "HI"
            ? [20.8, -157.5]
            : [center.lat, center.lng];
    }
  }
  if (
    !rows.length ||
    !map ||
    !Array.isArray(data.point) ||
    data.point.length !== 2 ||
    !data.point.every(Number.isFinite)
  )
    return;
  const popup = element24("div", "", "pop24");
  popup.append(element24("b", data.location + " · area coverage"));
  for (const row of [...rows.filter((a) => !a.expires), ...active29()].slice(
    0,
    4,
  ))
    popup.append(anchor24(row));
  const open = element24("button", "Read full screen ↗");
  open.onclick = () => {
    map.closePopup();
    readers27.get(host).open();
  };
  popup.append(open);
  const tag = element24("span", "✦ " + rows.length);
  const pin = L.marker(data.point, {
    title: data.location + " · news for this area",
    zIndexOffset: 1100,
    icon: L.divIcon({
      className: "pin24",
      html: tag,
      iconSize: [48, 26],
      iconAnchor: [24, 48],
    }),
  }).bindPopup(popup);
  pin.addTo(map);
  pins24.set(map, pin);
  const focus = element24("button", "Locate coverage ↗", "locate24");
  focus.onclick = () => {
    readers27.get(host).restore();
    map.setView(data.point, Math.max(5, map.getZoom()), { animate: false });
    pin.openPopup();
    map.getContainer().scrollIntoView({ block: "center" });
  };
  status.append(focus);
}

const searches28 = {};
function headlines018(city) {
  return searches28.atlas.run(city);
}
function bind23() {}

function setupSpectrum() {
  if (spectralMap) {
    spectralMap.invalidateSize();
    return;
  }
  spectralMap = L.map("spectrumMap", {
    zoomControl: true,
    zoomSnap: 0.25,
    minZoom: 0.5,
    maxZoom: 8,
    preferCanvas: true,
    maxBounds: [
      [-85, -182],
      [85, 182],
    ],
    scrollWheelZoom: false,
  });
  spectralMap.attributionControl.setPrefix("Leaflet");
  spectralMap.attributionControl.addAttribution("Natural Earth");
  L.geoJSON(land, {
    interactive: false,
    style: {
      color: "#5badbd",
      weight: 1,
      fillColor: "#0b1831",
      fillOpacity: 0.92,
    },
  }).addTo(spectralMap);
  L.geoJSON(states, {
    interactive: false,
    style: { color: "#8175ba", weight: 0.55, fill: false },
  }).addTo(spectralMap);
  spectralGroup = L.layerGroup().addTo(spectralMap);
  spectralMap.createPane("weatherPane").style.cssText =
    "z-index:430;pointer-events:none";
  stream018 = wind018();
  if (station("wind018toggle").checked) stream018.addTo(spectralMap);
  station("wind018toggle").onchange = (e) =>
    e.target.checked ? stream018.addTo(spectralMap) : stream018.remove();
  station("reset018").onclick = () =>
    spectralMap.fitBounds([
      [-59, -178],
      [78, 178],
    ]);
  station("filter018").oninput = station("merge018").onchange = renderSpectrum;
  spectralMap.on("zoomend", renderSpectrum);
  spectralMap.fitBounds(
    [
      [-59, -178],
      [78, 178],
    ],
    { animate: false },
  );
}
function spectrumColor(v, mode) {
  if (!finiteValue(v)) return "#7d8092";
  let i = mode.bounds.findIndex((b) => v < b);
  return mode.colors[i < 0 ? mode.colors.length - 1 : i];
}
function spectrumNumber(v) {
  return finiteValue(v) ? String(Math.round(v * 100) / 100) : "Unavailable";
}
function renderSpectrum() {
  const mode = spectralModes[spectralMode],
    legend = station("spectrumLegend");
  legend.replaceChildren();
  const label = document.createElement("strong");
  label.textContent = mode.name + " · " + mode.unit;
  legend.append(label);
  mode.labels.forEach((name, i) => {
    const span = document.createElement("span"),
      dot = document.createElement("i");
    dot.style.background = mode.colors[i];
    span.append(dot, document.createTextNode(name));
    legend.append(span);
  });
  const note = document.createElement("span");
  note.textContent =
    mode.key === "weather_code"
      ? "Day/night symbols from model weather codes"
      : spectralMode === 1
        ? "Arrows point downwind · gray = unavailable"
        : "Gray = unavailable";
  legend.append(note);
  [...station("spectrumModes").children].forEach((b, i) => {
    b.classList.toggle("on", i === spectralMode);
    b.setAttribute("aria-pressed", String(i === spectralMode));
  });
  if (!spectralGroup) return;
  spectralGroup.clearLayers();
  if (!spectralData) return;
  let count = 0;
  const feed = station("feed018");
  feed.replaceChildren();
  const selected = spectralData.points.filter((p) =>
    p.name
      .toLowerCase()
      .includes(station("filter018").value.trim().toLowerCase()),
  );
  station("count018").textContent = "CITY FEED · " + selected.length;
  const groups = [];
  for (const p of selected) {
    const c = p.current || {},
      v = c[mode.key],
      row = document.createElement("button"),
      line = document.createElement("span");
    row.textContent = p.name;
    line.style.color =
      mode.key === "weather_code" ? "#aef5fa" : spectrumColor(v, mode);
    line.textContent =
      (mode.key === "weather_code"
        ? weatherSymbol(v, c.is_day).label
        : finiteValue(v)
          ? spectrumNumber(v) + " " + mode.unit
          : "—") +
      " · " +
      (p.time?.slice(11, 16) || "—") +
      " UTC";
    row.append(line);
    row.onclick = () => {
      spectralMap.setView([p.latitude, p.longitude], 5, { animate: false });
      headlines018(p.name);
    };
    feed.append(row);
    const newsBtn = document.createElement("button");
    newsBtn.className = "link018";
    newsBtn.textContent = "News · " + p.name + " ↗";
    newsBtn.onclick = () => headlines018(p.name);
    feed.append(newsBtn);
    const pt = spectralMap.latLngToLayerPoint([p.latitude, p.longitude]);
    let g =
      station("merge018").checked &&
      spectralMap.getZoom() < 5 &&
      groups.find((group) => group.xy.distanceTo(pt) < 52);
    if (g) g.items.push(p);
    else groups.push({ xy: pt, items: [p] });
  }
  for (const g of groups) {
    if (g.items.length > 1) {
      const bounds = L.latLngBounds(
        g.items.map((p) => [p.latitude, p.longitude]),
      );
      const cluster = L.marker(bounds.getCenter(), {
        icon: L.divIcon({
          className: "cluster018",
          iconSize: [34, 34],
          html: String(g.items.length),
        }),
      });
      cluster
        .bindTooltip(g.items.map((p) => p.name).join(" · "))
        .on("click", () =>
          spectralMap.fitBounds(bounds, { padding: [50, 50], maxZoom: 5 }),
        )
        .addTo(spectralGroup);
      count += g.items.filter((p) => finiteValue(p.current?.[mode.key])).length;
      continue;
    }
    const point = g.items[0];
    const c = point.current || {},
      v = c[mode.key],
      valid = finiteValue(v),
      color = spectrumColor(v, mode);
    if (valid) count++;
    const wx = weatherSymbol(c.weather_code, c.is_day);
    const value =
      mode.key === "weather_code"
        ? wx.label
        : valid
          ? spectrumNumber(v) + " " + mode.unit
          : "—";
    const label = document.createElement("span");
    label.textContent = point.name + " · " + value;
    let marker;
    if (mode.key === "temperature_2m" && valid) {
      const badge = document.createElement("b");
      badge.style.color = color;
      badge.textContent = Math.round(v) + "°";
      marker = L.marker([point.latitude, point.longitude], {
        icon: L.divIcon({
          className: "pulseDot",
          iconSize: [34, 24],
          html: badge,
        }),
      });
    } else if (mode.key === "weather_code" && wx.icon !== "—") {
      marker = L.marker([point.latitude, point.longitude], {
        icon: L.divIcon({
          className: "mapWeatherIcon",
          iconSize: [36, 36],
          iconAnchor: [18, 18],
          html: wx.icon,
        }),
      });
    } else if (
      spectralMode === 1 &&
      valid &&
      finiteValue(c.wind_direction_10m)
    ) {
      const deg = (((c.wind_direction_10m + 180) % 360) + 360) % 360;
      const icon = L.divIcon({
        className: "spectrumArrow",
        iconSize: [25, 25],
        iconAnchor: [12, 12],
        html:
          '<span style="display:inline-block;transform:rotate(' +
          deg +
          "deg);color:" +
          color +
          '">↑</span>',
      });
      marker = L.marker([point.latitude, point.longitude], { icon });
    } else
      marker = L.circleMarker([point.latitude, point.longitude], {
        radius: valid ? 7 : 5,
        color: "#d4e5f7",
        weight: 1,
        fillColor: color,
        fillOpacity: valid ? 0.95 : 0.45,
      });
    marker.bindTooltip(label, {
      permanent: innerWidth >= 850,
      direction: "top",
      offset: [0, -12],
      className: "spectrumLabel",
    });
    const popup = document.createElement("div");
    popup.className = "spectrumPopup";
    const name = document.createElement("strong");
    name.textContent = point.name;
    popup.append(name);
    for (const sm of spectralModes) {
      const line = document.createElement("div");
      line.textContent =
        sm.name +
        ": " +
        (sm.key === "weather_code"
          ? wx.label
          : finiteValue(c[sm.key])
            ? spectrumNumber(c[sm.key]) + " " + sm.unit
            : "Unavailable");
      popup.append(line);
    }
    const dir = document.createElement("div");
    dir.textContent =
      "Wind from: " +
      (finiteValue(c.wind_direction_10m)
        ? spectrumNumber(c.wind_direction_10m) + "°"
        : "Unavailable");
    popup.append(dir);
    const ts = document.createElement("div");
    ts.textContent =
      "Model time: " +
      (point.time || "Unavailable") +
      (point.time ? " UTC" : "");
    popup.append(ts);
    if (point.interval) {
      const iv = document.createElement("div");
      iv.textContent = "Model interval: " + point.interval / 60 + " min";
      popup.append(iv);
    }
    const news = document.createElement("button");
    news.textContent = "Weather news · " + point.name;
    news.onclick = () => headlines018(point.name);
    popup.append(news);
    marker.bindPopup(popup);
    marker.addTo(spectralGroup);
  }
  station("spectrumStatus").textContent =
    count +
    "/" +
    selected.length +
    " readings available · retrieved " +
    spectralData.retrieved_utc +
    " · click a marker for local model time.";
}
async function refreshSpectrum() {
  if (spectralBusy) return;
  if (!liveAvailable) {
    station("spectrumStatus").textContent =
      "Start STRATOSICK via the local viewer to load model data.";
    return;
  }
  if (performance.now() - spectralLast < 120000) {
    station("spectrumStatus").textContent =
      "Please allow two minutes between global refreshes. Existing readings remain timestamped.";
    return;
  }
  spectralLast = performance.now();
  spectralBusy = true;
  station("spectrumRefresh").disabled = true;
  station("spectrumStatus").textContent =
    "Retrieving 18 model locations from Open-Meteo…";
  try {
    const data = await queryLive("/api/spectrum", {});
    if (!Array.isArray(data.points) || data.points.length !== 18)
      throw Error("Unexpected model response.");
    spectralData = data;
    renderSpectrum();
    window.refreshBlack20?.();
  } catch (err) {
    spectralData = null;
    if (spectralGroup) spectralGroup.clearLayers();
    station("spectrumStatus").textContent =
      "Global model unavailable: " + err.message + " · no substitute values.";
  } finally {
    spectralBusy = false;
    station("spectrumRefresh").disabled = false;
  }
}
spectralModes.forEach((mode, i) => {
  let b = document.createElement("button");
  b.type = "button";
  b.textContent = mode.name;
  b.onclick = () => {
    spectralMode = i;
    renderSpectrum();
  };
  station("spectrumModes").append(b);
});
station("spectrumOpen").onclick = () => {
  station("spectrumPanel").hidden = false;
  setupSpectrum();
  renderSpectrum();
  station("spectrumPanel").scrollIntoView({ block: "start" });
  if (!spectralData) refreshSpectrum();
};
station("spectrumRefresh").onclick = refreshSpectrum;
station("auto018").onchange = (e) => {
  clearInterval(window.pulseTimer018);
  if (e.target.checked) {
    refreshSpectrum();
    window.pulseTimer018 = setInterval(() => {
      if (!document.hidden && !station("atlas").hidden) refreshSpectrum();
    }, 300000);
  }
};
const preSpectrumShow = showMaps;
showMaps = function (black) {
  preSpectrumShow(black);
  if (black && spectralMap) {
    spectralMap.invalidateSize();
    renderSpectrum();
  }
};
renderSpectrum();
let newsEpoch = 0;
let syncing25 = false;
function resetNewsPlace() {
  if (syncing25) return;
  clear24(m);
  newsEpoch++;
  station("weatherNewsPlace").value = loc[0] === "Map point" ? "" : loc[0];
  station("weatherNewsList").replaceChildren();
  station("weatherNewsLoad").disabled = !liveAvailable;
  station("weatherNewsStatus").textContent = liveAvailable
    ? "Find headlines for this location."
    : "Start the local viewer to connect weather news.";
}
const chooseWithWeather = choose;
choose = function (a, go = true) {
  chooseWithWeather(a, go);
  resetNewsPlace();
};

resetNewsPlace();
station("spectrumPanel").hidden = false;
// Keep the BLACK ATLAS hero first; spectrum stays in its HTML position.
setupSpectrum();
renderSpectrum();

bind23();
(function blackAtlas20() {
  const q = (id) => document.getElementById(id),
    hero = document.querySelector(".atlasHero"),
    earth = q("earth");
  const dots = Array.from(earth.querySelectorAll(".beacon")),
    buttons = Array.from(q("regions").children);
  const nodes = presets.map(([name, x, y], i) => {
    const place = places.find((p) => p[0] === name),
      zone = place[3];
    const clock = new Intl.DateTimeFormat("en-US", {
      timeZone: zone,
      hour: "numeric",
      minute: "2-digit",
    });
    const calendar = new Intl.DateTimeFormat("en-US", {
      timeZone: zone,
      weekday: "short",
      month: "short",
      day: "numeric",
      timeZoneName: "short",
    });
    const tag = document.createElement("span"),
      small = document.createElement("small");
    tag.className = "tag20";
    tag.append(name, small);
    dots[i].append(tag);
    if ([2, 4, 5, 7, 9].includes(i)) dots[i].classList.add("lower20");
    if (x >= 80) dots[i].classList.add("edge20");
    return { name, x, y, place, clock, calendar, small };
  });
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 1024 559");
  svg.setAttribute("aria-hidden", "true");
  svg.setAttribute("class", "orbit20");
  earth.append(svg);
  // 038: decorative geographic labels aligned to the original illustration.
  const geoLayer38 = document.createElement("div");
  geoLayer38.className = "geoLayer38";
  geoLayer38.setAttribute("aria-label", "Illustrated geographic annotations");
  const geoLabels38 = [
    [20,22,"NORTH AMERICA","continent"],[32,65,"SOUTH AMERICA","continent"],
    [54,21,"EUROPE","continent"],[49,49,"AFRICA","continent"],
    [72,27,"ASIA","continent"],[83,66,"OCEANIA","continent"],
    [7,55,"PACIFIC OCEAN","ocean"],[37,46,"ATLANTIC OCEAN","ocean"],
    [68,67,"INDIAN OCEAN","ocean"],[52,10,"ARCTIC OCEAN","ocean"],
    [24,26,"Canada","country"],[20,43,"United States","country"],
    [32,60,"Brazil","country"],[69,19,"Russia","country"],
    [74,39,"China","country"],[66,49,"India","country"],
    [85,70,"Australia","country"],
    [23,48,"Mexico","country"],[34,73,"Argentina","country"],
    [39,15,"Greenland","country"],[54,37,"Türkiye","country"],
    [57,43,"Egypt","country"],[62,35,"Kazakhstan","country"],
    [76,46,"Vietnam","country"],[78,57,"Indonesia","country"],
    [52,59,"DR Congo","country"],[48,54,"Sahara","terrain","The world's largest hot desert."],
    [29,62,"Amazon Basin","terrain","A vast tropical river basin in South America."],
    [27,71,"Andes","terrain","Mountain range along western South America."],
    [68,42,"Himalayas","terrain","Mountain range containing Earth's highest peaks."],
    [17,34,"Rockies","terrain","Major mountain range of western North America."],
    [56,53,"Nile","river","River flowing north through northeastern Africa."],
    [89,49,"PACIFIC OCEAN","ocean"]
  ];
  for (const [x,y,label,kind,fact] of geoLabels38) {
    const el = document.createElement("span");
    el.className = "geoLabel38 " + kind;
    el.style.left = x + "%"; el.style.top = y + "%";
    el.textContent = label;
    if (fact) { el.title = fact; el.tabIndex = 0; el.setAttribute("aria-label", label + ": " + fact); el.dataset.fact = fact; }
    geoLayer38.append(el);
  }
  // 040: illustrative cartographic linework, toggled with Geography.
  const chart40 = document.createElementNS(svg.namespaceURI, "svg");
  chart40.setAttribute("viewBox", "0 0 100 100");
  chart40.setAttribute("preserveAspectRatio", "none");
  chart40.setAttribute("class", "chart40");
  chart40.setAttribute("aria-hidden", "true");
  const features40 = [
    ["M17 25 L18 29 19 32 20 36 21 40", "ridge"],
    ["M27 57 L27 63 28 68 28 74 29 81", "ridge"],
    ["M64 39 Q68 40 72 43", "ridge"],
    ["M28 59 Q32 57 36 60", "river"],
    ["M55 55 Q56 50 55 45", "river"],
    ["M24 34 Q25 39 24 43", "river"],
    ["M44 46 Q49 43 54 46 L55 50 Q49 52 44 49 Z", "desert"]
  ];
  for (const [d,kind] of features40) {
    const line = document.createElementNS(svg.namespaceURI,"path");
    line.setAttribute("d",d); line.setAttribute("class",kind); chart40.append(line);
  }
  geoLayer38.prepend(chart40);
  const legend40 = document.createElement("div");
  legend40.className = "legend40";
  legend40.textContent = "✦ CARTOGRAPHIC AURORA  /  Terrain · Rivers · Desert  /  Illustrative geography";
  geoLayer38.append(legend40);
  earth.append(geoLayer38);
  q("geo38").onclick = () => {
    const visible = !geoLayer38.classList.toggle("off38");
    q("geo38").setAttribute("aria-pressed", String(visible));
    earth.classList.toggle("geoOff38", !visible);
  };
  const detail38 = dots.map(dot => {
    const el = document.createElement("small");
    el.className = "detail38";
    dot.querySelector(".tag20").append(el);
    return el;
  });
  let index = 0;
  function trails() {
    svg.replaceChildren();
    const from = nodes[index],
      x = from.x * 10.24,
      y = from.y * 5.59;
    nodes.forEach((p, i) => {
      if (i === index) return;
      const u = p.x * 10.24,
        v = p.y * 5.59;
      const path = document.createElementNS(svg.namespaceURI, "path");
      path.setAttribute(
        "d",
        "M" +
          x +
          " " +
          y +
          " Q" +
          (x + u) / 2 +
          " " +
          Math.max(10, (y + v) / 2 - 35 - Math.abs(x - u) * 0.24) +
          " " +
          u +
          " " +
          v,
      );
      path.setAttribute("stroke", ["#fc65da", "#63f8ff", "#b58dff"][i % 3]);
      path.setAttribute("stroke-width", ".65");
      path.setAttribute("opacity", ".37");
      path.setAttribute("fill", "none");
      path.setAttribute("pathLength", "636");
      svg.append(path);
      const dash = path.cloneNode();
      dash.setAttribute("class", "trace20");
      dash.setAttribute("stroke-width", "1.6");
      dash.setAttribute("opacity", ".94");
      dash.style.animationDelay = -i * 0.87 + "s";
      svg.append(dash);
    });
  }
  function update() {
    celestial();
    const now = new Date(),
      points = spectralData?.points || [];
    q("utc20").textContent = now.toISOString().slice(11, 16) + " UTC";
    nodes.forEach(({ name, place, small, clock, calendar }, i) => {
      const row = points.find((r) => r.name === name),
        c = row?.current || {},
        time = clock.format(now);
      const temp = Number.isFinite(c.temperature_2m)
        ? Math.round(c.temperature_2m) + "°F"
        : "";
      small.textContent = time + (temp ? " · " + temp : "");
      dots[i].title = name + " · " + small.textContent;
      const cityWeather38 = row ? weatherSymbol(c.weather_code, c.is_day).label : "";
      detail38[i].textContent = [place[4], cityWeather38].filter(Boolean).join(" · ");
      if (i !== index) return;
      const coord = (v, a, b) => Math.abs(v).toFixed(2) + "°" + (v < 0 ? b : a);
      q("name20").textContent = name + " · " + place[4];
      q("geo20").textContent =
        coord(place[1], "N", "S") + "  " + coord(place[2], "E", "W");
      q("local20").textContent = time;
      q("date20").textContent = calendar.format(now);
      const wx = weatherSymbol(c.weather_code, c.is_day);
      q("sky20").textContent = row
        ? [wx.icon, temp, wx.label].filter(Boolean).join("  ")
        : "City weather";
      q("wind20").textContent = row
        ? [
            "Wind " +
              (Number.isFinite(c.wind_speed_10m)
                ? Math.round(c.wind_speed_10m) + " mph"
                : "—"),
            "Clouds " +
              (Number.isFinite(c.cloud_cover) ? c.cloud_cover + "%" : "—"),
          ].join(" · ")
        : "Refresh readings for model conditions";
      q("intelWeather37").textContent = q("sky20").textContent;
      q("intelWind37").textContent = q("wind20").textContent;
      q("status20").textContent =
        (row
          ? "Open-Meteo model · " +
            (row.time
              ? row.time.replace("T", " ") + " UTC"
              : "Time unavailable") +
            "  /  "
          : "") +
        "Select a city to switch regions. Approximate solar times and shading · Decorative city lights, trails and aurora.";
    });
  }
  function select(i) {
    index = i;
    setRegion(i);
    trails();
    update();
  }
  dots.forEach((dot, i) => {
    dot.onclick = buttons[i].onclick = () => select(i);
  });
  function expand(v) {
    hero.classList.toggle("wide20", v);
    document.body.classList.toggle("focus20", v);
    q("expand20").setAttribute("aria-pressed", String(v));
    q("expand20").textContent = v ? "Close ×" : "Expand ↗";
    if (v) hero.scrollTop = 0;
  }
  q("expand20").onclick = () => expand(!hero.classList.contains("wide20"));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && hero.classList.contains("wide20")) expand(false);
  });
  q("tags20").onclick = () =>
    q("tags20").setAttribute(
      "aria-pressed",
      String(!earth.classList.toggle("hide20")),
    );
  q("read20").onclick = async () => {
    const b = q("read20");
    b.disabled = true;
    b.textContent = "Checking…";
    try {
      await refreshSpectrum();
      update();
      q("status20").textContent = station("spectrumStatus").textContent;
    } finally {
      b.disabled = false;
      b.textContent = "Refresh readings";
    }
  };
  q("headlines20").onclick = () => {
    expand(false);
    station("spectrumPanel").scrollIntoView({ block: "start" });
    headlines018(nodes[index].name);
  };
  q("regional20").onclick = () => {
    expand(false);
    q("atitle").scrollIntoView({ block: "start" });
  };
  q("atlasActions").addEventListener("click", () => expand(false), true);

  const rad = Math.PI / 180,
    dayMs = 86400000;
  function solar(t) {
    const d = new Date(t),
      year = d.getUTCFullYear(),
      start = Date.UTC(year, 0, 1);
    const g =
      (2 * Math.PI * (t - start - dayMs / 2)) /
      (Date.UTC(year + 1, 0, 1) - start);
    const eq =
      229.18 *
      (0.000075 +
        0.001868 * Math.cos(g) -
        0.032077 * Math.sin(g) -
        0.014615 * Math.cos(2 * g) -
        0.040849 * Math.sin(2 * g));
    const dec =
      0.006918 -
      0.399912 * Math.cos(g) +
      0.070257 * Math.sin(g) -
      0.006758 * Math.cos(2 * g) +
      0.000907 * Math.sin(2 * g) -
      0.002697 * Math.cos(3 * g) +
      0.00148 * Math.sin(3 * g);
    return { dec, lon: 180 - 360 * ((t / dayMs) % 1) - eq / 4 };
  }
  function height(s, lat, lon) {
    return (
      Math.asin(
        Math.sin(lat * rad) * Math.sin(s.dec) +
          Math.cos(lat * rad) * Math.cos(s.dec) * Math.cos((lon - s.lon) * rad),
      ) / rad
    );
  }
  function events(t, lat, lon) {
    const above = (x) => height(solar(x), lat, lon) > -0.833;
    let prev = above(t),
      result = {};
    for (let i = 1; i <= 56; i++) {
      let hi = t + i * 1800000,
        lo = hi - 1800000,
        next = above(hi);
      if (next !== prev) {
        for (let k = 0; k < 17; k++) {
          const mid = (lo + hi) / 2;
          if (above(mid) === prev) lo = mid;
          else hi = mid;
        }
        result[next ? "rise" : "set"] = hi;
        prev = next;
        if (result.rise && result.set) break;
      }
    }
    return result;
  }
  function lunar(t) {
    const d = t / dayMs - 10957.5;
    const angle = (a, b) => (a + b * d) * rad,
      D = angle(297.8502, 12.19074912),
      M = angle(357.5291, 0.98560028),
      P = angle(134.9634, 13.06499295);
    const diff =
      D +
      rad *
        (6.289 * Math.sin(P) -
          1.914 * Math.sin(M) +
          1.274 * Math.sin(2 * D - P) +
          0.658 * Math.sin(2 * D) +
          0.214 * Math.sin(2 * P) -
          0.02 * Math.sin(2 * M));
    const f = (((diff / (2 * Math.PI)) % 1) + 1) % 1;
    return [Math.round(f * 8) % 8, Math.round(50 * (1 - Math.cos(diff)))];
  }
  const shade = document.createElement("canvas"),
    lights = document.createElement("canvas"),
    aurora = document.createElement("div");
  for (const c of [shade, lights]) {
    c.width = 1024;
    c.height = 559;
    c.className = "skyCanvas21";
    c.setAttribute("aria-hidden", "true");
    earth.insertBefore(c, svg);
  }
  aurora.className = "curtain21";
  aurora.hidden = true;
  earth.insertBefore(aurora, svg);
  for (const [key, el] of [
    ["veil21", shade],
    ["lights21", lights],
    ["aurora21", aurora],
  ])
    q(key).onclick = () => {
      el.hidden = !el.hidden;
      q(key).setAttribute("aria-pressed", String(!el.hidden));
    };
  let minute = -1;
  function paintSky(t) {
    const sun = solar(t),
      ctx = shade.getContext("2d"),
      g = lights.getContext("2d");
    if (!ctx || !g) return;
    const im = ctx.createImageData(1024, 559),
      data = im.data;
    const cosine = Array.from({ length: 1024 }, (_, x) =>
      Math.cos(((x * 360) / 1024 - 180 - sun.lon) * rad),
    );
    for (let y = 0; y < 559; y++) {
      const lat = (83 - y * 0.272) * rad,
        a = Math.sin(lat) * Math.sin(sun.dec),
        b = Math.cos(lat) * Math.cos(sun.dec);
      for (let x = 0; x < 1024; x++) {
        const dot = a + b * cosine[x],
          edge = Math.exp(-Math.abs(dot) * 20),
          night = Math.max(0, Math.min(1, 0.5 - dot * 3.6)),
          i = (y * 1024 + x) * 4;
        data[i] = 10 + edge * 238;
        data[i + 1] = 7 + edge * 91;
        data[i + 2] = 46 + edge * 122;
        data[i + 3] = night * 118 + edge * 54;
      }
    }
    ctx.putImageData(im, 0, 0);
    g.clearRect(0, 0, 1024, 559);
    let seed = 185;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    for (const { x, y, place } of nodes) {
      const alpha = Math.max(
        0,
        Math.min(1, -height(sun, place[1], place[2]) / 8),
      );
      const u = x * 10.24,
        v = y * 5.59;
      const halo = g.createRadialGradient(u, v, 0, u, v, 25);
      halo.addColorStop(0, "#ffe496cc");
      halo.addColorStop(1, "#ff982000");
      g.globalAlpha = alpha;
      g.fillStyle = halo;
      g.fillRect(u - 25, v - 25, 50, 50);
      for (let i = 0; i < 92; i++) {
        const a = rnd() * 6.283,
          r = 23 * rnd() ** 1.6;
        g.fillStyle = i % 3 ? "#ffda80" : "#fffde5";
        g.globalAlpha = alpha * (0.4 + rnd() * 0.6);
        g.fillRect(u + r * Math.cos(a), v + r * 0.62 * Math.sin(a), 1.35, 1.1);
      }
    }
  }
  const intelFacts37 = {
    Chicago: ["United States · North America", "Chicago sits on the southwestern shore of Lake Michigan, one of the five Great Lakes."],
    London: ["United Kingdom · Europe", "The River Thames runs through London, whose history reaches back to Roman Londinium."],
    Manila: ["Philippines · Asia", "Manila lies on Manila Bay at the mouth of the Pasig River."],
    Tokyo: ["Japan · Asia", "Tokyo lies on the Kanto Plain beside Tokyo Bay and was historically known as Edo."],
    "Cape Town": ["South Africa · Africa", "Table Mountain overlooks Cape Town and the Atlantic coastline."],
    Sydney: ["Australia · Oceania", "Sydney developed around a natural harbour on Australia's eastern coast."],
    Vancouver: ["Canada · North America", "Vancouver lies between the Pacific coast and the Coast Mountains."],
    Santiago: ["Chile · South America", "Santiago lies in a valley with the Andes to the east and coastal mountains to the west."],
    Dubai: ["United Arab Emirates · Asia", "Dubai lies on the Persian Gulf coast of the Arabian Peninsula."],
    Nairobi: ["Kenya · Africa", "Nairobi is situated in Kenya's highlands, near the eastern branch of the Great Rift Valley."]
  };
  function intelligence37(t, place, name, light, phase) {
    const [region, fact] = intelFacts37[name] || [place[4], ""];
    const lat = place[1], lon = place[2], zone = place[3];
    const month = Number(new Intl.DateTimeFormat("en-US", {timeZone:zone, month:"numeric"}).format(t));
    const season = (lat < 0 ? ["Summer","Autumn","Winter","Spring"] : ["Winter","Spring","Summer","Autumn"])[Math.floor((month % 12)/3)];
    const altitude = height(solar(t), lat, lon);
    const phi = lat * rad, dec = solar(t).dec;
    const h = (Math.sin(-0.833*rad)-Math.sin(phi)*Math.sin(dec))/(Math.cos(phi)*Math.cos(dec));
    const mins = Math.round(720*Math.acos(Math.max(-1,Math.min(1,h)))/Math.PI);
    q("intelName37").textContent = name;
    q("intelFact37").textContent = fact;
    q("intelRegion37").textContent = region;
    q("intelHem37").textContent = (lat < 0 ? "Southern" : "Northern") + " hemisphere · " + (lon < 0 ? "Western" : "Eastern") + " hemisphere";
    q("intelZone37").textContent = zone + " · " + new Intl.DateTimeFormat("en-US",{timeZone:zone,timeZoneName:"shortOffset"}).formatToParts(t).find(p=>p.type==="timeZoneName").value;
    q("intelSeason37").textContent = Math.abs(lat)<23.44 ? "Tropical latitude · local wet/dry seasons vary" : season + " · meteorological season";
    q("intelSun37").textContent = "Sun elevation " + altitude.toFixed(1) + "°";
    q("intelLength37").textContent = "Daylight ≈ " + Math.floor(mins/60) + "h " + mins%60 + "m";
    q("intelTwilight37").textContent = altitude>=-0.833 ? "Daylight" : altitude>=-6 ? "Civil twilight" : altitude>=-12 ? "Nautical twilight" : altitude>=-18 ? "Astronomical twilight" : "Night";
    q("intelMoon37").textContent = light + "% illuminated";
    q("intelLight37").style.width = light + "%";
    q("intelPhase37").textContent = phase;
  }
  function celestial() {
    const t = Date.now(),
      { place, name, clock } = nodes[index];
    if (minute !== Math.floor(t / 60000)) {
      minute = Math.floor(t / 60000);
      paintSky(t);
    }
    const times = events(t, place[1], place[2]);
    q("day21").textContent =
      name + " · " + (times.set < times.rise ? "Daylight" : "Night");
    for (const [key, label, id] of [
      ["rise", "Sunrise", "untilR21"],
      ["set", "Sunset", "untilS21"],
    ]) {
      const event = times[key],
        n = Math.ceil((event - t) / 60000);
      q(key + "21").textContent =
        label + " " + (event ? clock.format(new Date(event)) : "—");
      q(id).textContent = event
        ? "In " + Math.floor(n / 60) + "h " + (n % 60) + "m"
        : "Outside forecast window";
    }
    const [p, light] = lunar(t);
    q("moon21").textContent = [
      "🌑 New moon",
      "🌒 Waxing crescent",
      "🌓 First quarter",
      "🌔 Waxing gibbous",
      "🌕 Full moon",
      "🌖 Waning gibbous",
      "🌗 Last quarter",
      "🌘 Waning crescent",
    ][p];
    q("lit21").textContent = "≈ " + light + "% illuminated";
    intelligence37(t, place, name, light, q("moon21").textContent);
  }
  window.refreshBlack20 = update;
  trails();
  update();
  setInterval(() => {
    if (!document.hidden && !q("atlas").hidden) update();
  }, 15000);
})();

(function stateSearch21() {
  const rows = `AL|Alabama|Montgomery|32.38|-86.3|Chicago
AK|Alaska|Juneau|58.3|-134.42|Juneau
AZ|Arizona|Phoenix|33.45|-112.07|Phoenix
AR|Arkansas|Little Rock|34.75|-92.29|Chicago
CA|California|Sacramento|38.58|-121.49|Los_Angeles
CO|Colorado|Denver|39.74|-104.99|Denver
CT|Connecticut|Hartford|41.77|-72.68|New_York
DE|Delaware|Dover|39.16|-75.52|New_York
FL|Florida|Tallahassee|30.44|-84.28|New_York
GA|Georgia|Atlanta|33.75|-84.39|New_York
HI|Hawaii|Honolulu|21.31|-157.86|Honolulu
ID|Idaho|Boise|43.62|-116.2|Boise
IL|Illinois|Springfield|39.8|-89.65|Chicago
IN|Indiana|Indianapolis|39.77|-86.16|Indiana/Indianapolis
IA|Iowa|Des Moines|41.59|-93.62|Chicago
KS|Kansas|Topeka|39.05|-95.68|Chicago
KY|Kentucky|Frankfort|38.2|-84.87|New_York
LA|Louisiana|Baton Rouge|30.45|-91.19|Chicago
ME|Maine|Augusta|44.31|-69.78|New_York
MD|Maryland|Annapolis|38.98|-76.49|New_York
MA|Massachusetts|Boston|42.36|-71.06|New_York
MI|Michigan|Lansing|42.73|-84.56|Detroit
MN|Minnesota|Saint Paul|44.95|-93.09|Chicago
MS|Mississippi|Jackson|32.3|-90.18|Chicago
MO|Missouri|Jefferson City|38.58|-92.17|Chicago
MT|Montana|Helena|46.59|-112.04|Denver
NE|Nebraska|Lincoln|40.81|-96.7|Chicago
NV|Nevada|Carson City|39.16|-119.77|Los_Angeles
NH|New Hampshire|Concord|43.21|-71.54|New_York
NJ|New Jersey|Trenton|40.22|-74.76|New_York
NM|New Mexico|Santa Fe|35.69|-105.94|Denver
NY|New York|Albany|42.65|-73.76|New_York
NC|North Carolina|Raleigh|35.78|-78.64|New_York
ND|North Dakota|Bismarck|46.81|-100.78|Chicago
OH|Ohio|Columbus|39.96|-83|New_York
OK|Oklahoma|Oklahoma City|35.47|-97.52|Chicago
OR|Oregon|Salem|44.94|-123.04|Los_Angeles
PA|Pennsylvania|Harrisburg|40.27|-76.89|New_York
RI|Rhode Island|Providence|41.82|-71.41|New_York
SC|South Carolina|Columbia|34|-81.03|New_York
SD|South Dakota|Pierre|44.37|-100.35|Chicago
TN|Tennessee|Nashville|36.16|-86.78|Chicago
TX|Texas|Austin|30.27|-97.74|Chicago
UT|Utah|Salt Lake City|40.76|-111.89|Denver
VT|Vermont|Montpelier|44.26|-72.58|New_York
VA|Virginia|Richmond|37.54|-77.44|New_York
WA|Washington|Olympia|47.04|-122.9|Los_Angeles
WV|West Virginia|Charleston|38.35|-81.63|New_York
WI|Wisconsin|Madison|43.07|-89.38|Chicago
WY|Wyoming|Cheyenne|41.14|-104.82|Denver
DC|District of Columbia|Washington|38.9|-77.04|New_York`
    .split("\n")
    .map((x) => x.split("|"));
  function state(q) {
    const key = q
      .trim()
      .toLowerCase()
      .replace(/\./g, "")
      .replace(/^washington,? +dc$/, "dc")
      .replace(/\s+/g, " ")
      .replace(/[, ]+usa?$/, "")
      .replace(/ state$/, "");
    return rows.find(([code, n]) =>
      [code.toLowerCase(), n.toLowerCase()].includes(key),
    );
  }
  for (const [code, name] of rows)
    station("opts").append(new Option(code + " · US state", name + " State"));
  const previous28 = choose;
  let outline28 = null;
  choose = function (...args) {
    if (outline28) {
      outline28.remove();
      outline28 = null;
    }
    return previous28(...args);
  };
  function normalize28(value) {
    const raw = value.trim().replace(/\s+/g, " ");
    const local = places.find(
      (p, i) => cities[i].toLowerCase() === raw.toLowerCase(),
    );
    if (local) return local[0] === "New York" ? "New York City" : local[0];
    if (/^(nyc|new york city)$/i.test(raw)) return "New York City";
    const st = state(raw);
    return st ? (st[0] === "NY" ? "New York State" : st[1]) : raw;
  }
  function wire28(atlas) {
    const side = atlas ? "atlas" : "point",
      map = atlas ? spectralMap : m;
    const panel = station(atlas ? "rail018" : "weatherNews"),
      host = station(atlas ? "stories018" : "weatherNewsList");
    const top = station(atlas ? "where21" : "place"),
      field = station(atlas ? "newsCity018" : "weatherNewsPlace");
    const topForm = station(atlas ? "seek21" : "find"),
      form = station(atlas ? "newsForm018" : "weatherNewsForm");
    const bar = panel.querySelector(".readerBar27"),
      tabs = station(side + "23");
    const controls = element24("div", "", "controls28");
    panel.prepend(controls);
    controls.append(bar, atlas ? tabs : tabs.parentElement, form);
    const back = element24("button", "↑ Headlines", "back28");
    back.type = "button";
    bar.append(back);
    const status = atlas
      ? element24("p", "", "summary28")
      : station("weatherNewsStatus");
    status.setAttribute("role", "status");
    if (atlas) panel.insertBefore(status, host);
    let feed = "weather",
      pin = null,
      outline = null,
      last = "",
      running = false;
    const epoch = () => (atlas ? storyId018 : newsEpoch);
    const bump = () => (atlas ? ++storyId018 : ++newsEpoch);
    function reset() {
      for (const el of host.querySelectorAll("details[open]")) el.open = false;
      readers27.get(host).reset();
    }
    back.onclick = reset;
    function clearPin() {
      if (pin) pin.remove();
      if (outline) outline.remove();
      pin = outline = null;
      clear24(map);
    }
    function cancel() {
      bump();
      running = false;
      last = "";
      clearPin();
      host.replaceChildren();
      status.textContent = "";
      reset();
    }
    function move(data, term) {
      const st = data.area ? rows.find((a) => a[0] === data.area) : null;
      let center = data.point;
      let city = places.find((p) => p[0].toLowerCase() === term.toLowerCase());
      if (!center && !st && city) center = [city[1], city[2]];
      if (st) center = [+st[3], +st[4]];
      if (
        !Array.isArray(center) ||
        center.length !== 2 ||
        !center.every(Number.isFinite)
      )
        return false;
      let [lat, lon] = center;
      const feature =
        st && states.features.find((f) => f.properties.name === st[1]);
      const name = (st ? st[2] + ", " + st[0] : data.location || term).replace(
        /[<>&"]/g,
        " ",
      );
      if (!atlas) {
        const source =
          city ||
          places.find(
            (a) => Math.abs(a[1] - lat) < 0.3 && Math.abs(a[2] - lon) < 0.3,
          );
        const zone = st
          ? (st[0] === "HI" ? "Pacific/" : "America/") + st[5]
          : data.tz || source?.[3] || "UTC";
        syncing25 = true;
        try {
          setPresentation("model");
          detail(false);
          choose([name, lat, lon, zone, ""], false);
        } finally {
          syncing25 = false;
        }
        if (st)
          station("info").textContent = st[1] + " · Weather point: " + name;
        if (liveAvailable) station("liveWeather").click();
      }
      if (feature) {
        const shape = L.geoJSON(feature, {
          interactive: false,
          style: {
            color: "#ff66d0",
            weight: 2,
            fillColor: "#aa45ff",
            fillOpacity: 0.16,
          },
        }).addTo(map);
        if (atlas) outline = shape;
        else outline28 = shape;
        const box =
          st[0] === "AK"
            ? [
                [51, -179],
                [72, -129],
              ]
            : st[0] === "HI"
              ? [
                  [18.8, -160.5],
                  [22.4, -154.6],
                ]
              : shape.getBounds();
        map.fitBounds(box, { animate: false, padding: [22, 22], maxZoom: 8 });
      } else map.setView(center, 7, { animate: false });
      if (atlas)
        pin = L.circleMarker(center, {
          color: "#fff",
          weight: 2,
          radius: 7,
          fillOpacity: 0.92,
          fillColor: "#ff48cb",
        })
          .bindTooltip(name, {
            direction: "bottom",
            permanent: true,
            offset: [0, 9],
          })
          .addTo(map);
      if (!data.point && !st) data.point = center;
      return true;
    }
    async function run(value) {
      const term = normalize28(value);
      if (term.length < 2) {
        status.textContent = "Enter a city, state or ZIP code.";
        reset();
        field.focus();
        return;
      }
      if (running && last === term + "|" + feed) {
        reset();
        return;
      }
      const token = bump();
      running = true;
      last = term + "|" + feed;
      top.value = field.value = term;
      map.closePopup();
      clearPin();
      host.replaceChildren();
      reset();
      status.textContent =
        "Finding " +
        term +
        " · " +
        (feed === "local" ? "Local News" : "Weather") +
        "…";
      if (!panel.closest("dialog") && innerWidth <= 1050)
        panel.scrollIntoView({ block: "start" });
      try {
        const localState = state(term);
        const known = places.find(
          (p) => p[0].toLowerCase() === term.toLowerCase(),
        );
        const instant = localState
          ? { area: localState[0] }
          : /^6370[12](-\d{4})?$/.test(term)
            ? {
                point: [37.306, -89.518],
                location: "Cape Girardeau, MO",
                tz: "America/Chicago",
              }
            : known
              ? {
                  point: [known[1], known[2]],
                  location: known[0],
                  tz: known[3],
                }
              : null;
        let positioned = false;
        try {
          if (instant) positioned = move(instant, term);
        } catch {}
        if (!liveAvailable)
          throw Error("Start the local viewer with V and reopen this page.");
        let data;
        try {
          data = await lookup31(term, feed);
        } catch (err) {
          if (token !== epoch()) return;
          if (!/wait|refreshing this feed/i.test(err.message)) throw err;
          await new Promise((done) => setTimeout(done, 1100));
          if (token !== epoch()) return;
          data = await lookup31(term, feed);
        }
        if (token !== epoch()) return;
        if (
          !positioned &&
          !data.point &&
          !data.area &&
          !places.some((p) => p[0].toLowerCase() === term.toLowerCase())
        ) {
          try {
            const hits = await queryLive("/api/geocode", { query: term });
            if (token !== epoch()) return;
            const hit = hits.results?.find(
              (p) =>
                p.name.toLowerCase() === term.toLowerCase() ||
                (/^\d{5}$/.test(term) && p.country === "United States"),
            );
            if (hit) {
              data.point = [hit.latitude, hit.longitude];
              data.tz = hit.timezone;
            }
          } catch {}
        }
        if (token !== epoch()) return;
        let found = positioned;
        if (
          !found ||
          (!localState &&
            data.point &&
            String(data.point) !== String(instant?.point))
        ) {
          try {
            clearPin();
            found = move(data, term);
          } catch {
            found = false;
          }
        }
        if (!data.point && instant?.point) data.point = instant.point;
        render24(data, host, status, map, feed);
        if (!found)
          status.append(
            element24(
              "span",
              " · Location not resolved. Try a city and state.",
            ),
          );
        if (atlas) {
          const close = element24("button", "Back to city readings ×");
          close.type = "button";
          close.onclick = () => {
            cancel();
            readers27.get(host).restore();
            reset();
          };
          status.append(close);
        }
        reset();
      } catch (err) {
        if (token === epoch()) {
          status.textContent = term + " · " + err.message;
          reset();
        }
      } finally {
        if (token === epoch()) running = false;
      }
    }
    for (const [f, el] of [
      [topForm, top],
      [form, field],
    ]) {
      el.required = true;
      el.minLength = 2;
      f.onsubmit = (e) => {
        e.preventDefault();
        return run(el.value);
      };
      el.oninput = () => {
        cancel();
        (el === top ? field : top).value = el.value;
      };
    }
    for (const b of tabs.children)
      b.onclick = () => {
        feed = b.dataset.feed;
        for (const el of tabs.children)
          el.setAttribute("aria-pressed", String(el === b));
        if (field.value.trim().length >= 2) return run(field.value);
        reset();
        field.focus();
      };
    searches28[side] = { run };
  }
  wire28(true);
  wire28(false);
  station("filter018").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && e.target.value.trim().length >= 2) {
      e.preventDefault();
      const value = e.target.value;
      e.target.value = "";
      renderSpectrum();
      searches28.atlas.run(value);
    }
  });
})();
function plotPulse(host, h, start, zone) {
  const panel = document.createElement("section");
  panel.id = "pulse018";
  host.append(panel);
  panel.innerHTML =
    '<strong>ATMOSPHERIC PULSE // 018</strong><output aria-live="polite"></output><svg role="img" aria-label="Hourly temperature in Fahrenheit with precipitation chance and wind speed"></svg><input type="range" min="0" value="0" aria-label="Forecast hour"><small></small>';
  const [out, svg, slider, note] = panel.querySelectorAll(
    "output,svg,input,small",
  );
  const n = Math.min(24, h.time.length - start),
    W = Math.max(270, host.clientWidth - 12),
    X = (i) => 26 + ((W - 52) * i) / Math.max(1, n - 1);
  slider.max = n - 1;
  note.textContent =
    (zone || "Local time") +
    "  ·  Temperature °F  /  Blue bars = precipitation chance  /  Wind dots show speed by color. Drag to explore.";
  const series = (k) => Array.from({ length: n }, (_, i) => h[k]?.[start + i]),
    t = series("temperature_2m"),
    r = series("precipitation_probability"),
    w = series("wind_speed_10m"),
    ok = Number.isFinite;
  const valid = t.filter(ok),
    lo = Math.min(...valid),
    hi = Math.max(...valid),
    Y = (v) => (hi === lo ? 66 : 104 - (76 * (v - lo)) / (hi - lo));
  svg.setAttribute("viewBox", "0 0 " + W + " 202");
  function node(tag, attrs, str) {
    const el = document.createElementNS(svg.namespaceURI, tag);
    for (const k in attrs) el.setAttribute(k, attrs[k]);
    if (str != null) el.textContent = str;
    svg.append(el);
    return el;
  }
  const wind = (v) => spectrumColor(v, spectralModes[1]),
    rain = (v) =>
      !ok(v)
        ? "#9690ac"
        : v >= 70
          ? "#59adff"
          : v >= 35
            ? "#51e2ff"
            : "#92b8cf";
  for (let y of [30, 66, 104, 148])
    node("path", {
      d: "M20 " + y + " H" + (W - 20),
      stroke: "#453461",
      "stroke-dasharray": "3 5",
    });
  let path = "";
  for (let i = 0; i < n; i++) {
    const x = X(i);
    if (ok(t[i])) path += (ok(t[i - 1]) ? " L" : " M") + x + " " + Y(t[i]);
    if (ok(r[i]))
      node("rect", {
        x: x - 3,
        y: 148 - r[i] * 0.32,
        width: 6,
        height: r[i] * 0.32,
        rx: 2,
        fill: rain(r[i]),
      });
    node("circle", { cx: x, cy: 160, r: 3, fill: wind(w[i]) });
    if (i % Math.ceil(n / Math.max(2, Math.floor(W / 60))) === 0) {
      const label = (y, v, color) =>
        node(
          "text",
          { x, y, fill: color, "font-size": 12, "text-anchor": "middle" },
          v,
        );
      label(184, h.time[start + i].slice(11, 16), "#cfcaee");
      if (ok(t[i])) label(Y(t[i]) - 11, Math.round(t[i]) + "°", "#fff");
    }
  }
  node("path", {
    d: path,
    stroke: "#ff53be",
    "stroke-width": 3,
    "stroke-linejoin": "round",
    fill: "none",
  });
  t.forEach((v, i) => {
    if (ok(v)) node("circle", { cx: X(i), cy: Y(v), r: 2.6, fill: "#ffcaf6" });
  });
  const cursor = node("line", {
    y1: 4,
    y2: 168,
    stroke: "#8afffa",
    "stroke-width": 1.5,
  });
  function select(i) {
    slider.value = i;
    cursor.setAttribute("x1", X(i));
    cursor.setAttribute("x2", X(i));
    out.replaceChildren();
    const add = (text, color) => {
        let a = document.createElement("span");
        a.textContent = text;
        a.style.color = color;
        out.append(a);
      },
      fmt = (v, u) => (ok(v) ? v + u : "—");
    const wx = weatherSymbol(
      h.weather_code?.[start + i],
      h.is_day?.[start + i],
    );
    add(
      h.time[start + i].replace("T", " ") + " " + wx.icon + " " + wx.label,
      "white",
    );
    add(fmt(t[i], "°F"), "#ff88ce");
    add("Precip. " + fmt(r[i], "%"), rain(r[i]));
    add("Wind " + fmt(w[i], " mph"), wind(w[i]));
  }
  slider.oninput = () => select(+slider.value);
  svg.onpointerdown = svg.onpointermove = (e) => {
    const box = svg.getBoundingClientRect();
    select(
      Math.max(
        0,
        Math.min(
          n - 1,
          Math.round(
            ((((e.clientX - box.left) * W) / box.width - 26) * (n - 1)) /
              (W - 52),
          ),
        ),
      ),
    );
  };
  select(0);
}

(() => {
  const get = (id) => document.getElementById(id + "30");
  const form = get("search"),
    input = get("topic"),
    panel = get("reader"),
    list = get("items"),
    status = get("status"),
    order = get("order"),
    more = get("more"),
    sources = get("providers");
  let generation = 0,
    rows = [],
    limit = 10;
  function close() {
    generation++;
    panel.hidden = true;
    list.replaceChildren();
    rows = [];
    sources.textContent = "";
  }
  function paint() {
    list.replaceChildren();
    const sorted = rows.slice();
    if (order.value === "time")
      sorted.sort((a, b) => Date.parse(b.indexed) - Date.parse(a.indexed));
    for (const row of sorted.slice(0, limit)) {
      const a = anchor24(row);
      if (!a) continue;
      const story = element24("article");
      story.append(
        element24("small", row.via + " · " + row.publisher + (row.indexed ? " · " + row.indexed.slice(0, 4) + " · " + time23(row.indexed) : " · date unavailable")),
        a,
      );
      if (row.snippet) story.append(element24("p", row.snippet));
      if (row.credit) {
        const ref = anchor24({
          title: "CheckNews coverage ↗",
          url: row.credit,
        });
        if (ref) {
          ref.className = "credit30";
          story.append(ref);
        }
      }
      list.append(story);
    }
    more.hidden = limit >= rows.length;
  }
  form.onsubmit = async (e) => {
    e.preventDefault();
    const q = input.value.trim();
    if (!q) {
      input.focus();
      return;
    }
    close();
    const token = generation;
    panel.hidden = false;
    order.hidden = more.hidden = true;
    limit = 10;
    status.textContent = "Searching worldwide…";
    try {
      if (!liveAvailable) throw Error("Start the local viewer to search news.");
      const data = await queryLive("/api/weather-news", {
        feed: "topic",
        query: q,
      });
      if (token !== generation) return;
      rows = data.articles.filter((a) => direct24(a.url));
      sources.textContent =
        "Search terms · " + data.terms + " — " + data.sources.join(" / ");
      status.textContent = rows.length
        ? rows.length + (rows.length === 1 ? " result" : " results") + " · " + q
        : !data.available
          ? "News sources unavailable. Please try again."
          : "No results returned by available sources.";
      order.hidden = rows.length < 2;
      paint();
    } catch (err) {
      if (token === generation) status.textContent = err.message;
    }
  };
  for (const button of get("examples").querySelectorAll("button"))
    button.onclick = () => {
      input.value = button.textContent;
      form.requestSubmit();
    };
  more.onclick = () => {
    limit += 10;
    paint();
  };
  order.onchange = () => {
    limit = 10;
    paint();
  };
  input.addEventListener("input", close);
  get("back").onclick = () => {
    close();
    input.focus({ preventScroll: true });
    form.scrollIntoView({ block: "nearest" });
  };
  get("world").addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !panel.hidden) {
      e.preventDefault();
      get("back").click();
    }
  });
})();
