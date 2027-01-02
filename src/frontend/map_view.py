import json
import webbrowser
from pathlib import Path

DUMMY = "<br>PLACEHOLDER location: drag to the real spot."

# [emoji, name, latitude, longitude, note]
PLACES = [
    ["🚪", "Main gate", 23.07799, 76.85172, DUMMY],
    ["🏫", "Academic Block 1", 23.07752, 76.85139, "Entrance, ramp, lift: not surveyed"],
    ["🏛️", "Academic Block 2", 23.07361, 76.85584, "Entrance, ramp, lift: not surveyed"],
    ["📚", "Library", 23.07375, 76.85600, "Listed on AB2 ground floor: confirm on site"],
    ["🍜", "Food court", 23.07245, 76.85772, "Accessibility: not surveyed"],
    ["🌸", "Girls' hostel", 23.07640, 76.85800, "Accessibility: not surveyed" + DUMMY],
    ["🏐", "Volleyball court", 23.07525, 76.86095, "Near Blocks 4 and 5" + DUMMY],
    ["🏀", "Basketball court", 23.07590, 76.85960, "In front of Boys' Block 2" + DUMMY],
    ["🏢", "Central hostel office", 23.07525, 76.85920, DUMMY],
    ["🌳", "Garden", 23.07535, 76.85940, "Near central hostel office" + DUMMY],
    ["🍛", "Mayuri mess", 23.07515, 76.85945, "Veg: ground floor<br>Non-veg: first floor" + DUMMY],
    ["⚓", "Anchor mess", 23.07450, 76.85920, DUMMY],
    ["🍽️", "Safal mess", 23.07450, 76.86040, DUMMY],
]

# Boys' Blocks 1-8, each with Wings A and B
for n in range(1, 9):
    lat = 23.07560 if n <= 4 else 23.07490
    lng = 76.85890 + 0.00060 * (n - 1 if n <= 4 else 8 - n)
    for i, wing in enumerate("AB"):
        note = ("🛗 Lift at room near stairs<br>🥤 Vending machine<br>"
                f"🔗 Connected to Wing {'B' if wing == 'A' else 'A'} on 2nd and 5th floors")
        if n == 6:
            note += "<br>🏓 Block 6 has table tennis and foosball"
        PLACES.append([f"{n}{wing}", f"Boys' Block {n} - Wing {wing}",
                       lat, round(lng + i * 0.00025, 5), note + DUMMY])

PAGE = r"""<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Silent Signal: VIT Bhopal</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;800&display=swap">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
body{margin:0;padding:14px;font-family:Nunito,sans-serif;background:linear-gradient(135deg,#d6f7e4,#d4ecff);color:#0d3b4c;min-height:100vh}
header{background:linear-gradient(90deg,#12a36d,#1583d8);color:#fff;border-radius:22px;padding:14px 20px}
h1{margin:0;font-size:24px}
.row{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}
.card{flex:1 1 150px;background:#fff;border-radius:18px;padding:12px;box-shadow:0 4px 12px #1583d82a}
.big{font-size:22px;font-weight:800;color:#12865c}
#map{height:60vh;border-radius:22px;border:4px solid #fff}
button,select{font:inherit;border:0;border-radius:20px;padding:8px 14px;background:#dff3ff;color:#0d3b4c;cursor:pointer}
button:hover{background:#b9f0d2}
.pin{font-size:18px;width:36px!important;height:36px!important;line-height:36px;text-align:center;background:#fff;border:3px solid #12a36d;border-radius:50%}
textarea{width:100%;height:110px;border-radius:14px;border:1px solid #9bd}
</style>
<header><h1>🌿 Silent Signal 💙</h1>VIT Bhopal campus • make the invisible barriers visible</header>
<div class="row">
  <div class="card">📍 Stops<div class="big" id="count"></div></div>
  <div class="card">📝 Accessibility surveyed<div class="big">0</div>update after your campus walk</div>
  <div class="card">📏 Estimated distance<br><select id="a"></select> → <select id="b"></select><div class="big" id="dist"></div></div>
</div>
<div class="row">
  <div class="card"><b>⚠️ Problem</b><br>You often find out that a lift, ramp or entrance doesn't work for you only after you get there. This affects wheelchair users, people with injuries, visitors and new students.</div>
  <div class="card"><b>💡 Our idea</b><br>A campus map built to show accessibility details before you set out. Today it's a prototype with campus places and hostel details.</div>
  <div class="card"><b>🚀 Next steps</b><br>Survey ramps, entrances and lifts. Fix placeholder pins. Add step-free routes. Let students report broken lifts.</div>
</div>
<div class="row" id="chips"></div>
<div id="map"></div>
<div class="card" style="margin-top:12px">🧭 Drag a pin to its correct spot, then <button onclick="show()">get coordinates</button><textarea id="out"></textarea></div>
<script>
const places = __PLACES__;

const $ = id => document.getElementById(id);
const map = L.map('map');
L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
  {attribution:'Imagery © Esri and contributors',maxNativeZoom:17,maxZoom:19}).addTo(map);
const markers = places.map(([icon,name,lat,lng,note]) =>
  L.marker([lat,lng],{draggable:true,title:name,icon:L.divIcon({className:'pin',html:icon})})
    .addTo(map).bindPopup('<b>'+icon+' '+name+'</b><br>'+note));
map.fitBounds(L.featureGroup(markers).getBounds().pad(0.2));

// Yellow lines joining Wing A and Wing B
places.forEach(([icon,name],i) => {
  if (!name.endsWith("Wing A")) return;
  const ends = () => [markers[i].getLatLng(), markers[i+1].getLatLng()];
  const link = L.polyline(ends(),{color:'#ffd43b',weight:5}).addTo(map)
    .bindTooltip('Wings A ↔ B: 2nd and 5th floors');
  [markers[i],markers[i+1]].forEach(m => m.on('drag',() => link.setLatLngs(ends())));
});

// Scale: AB1 to Boys' Block 7 (Wing A) = 2.5 km (estimate, not surveyed)
const find = name => markers[places.findIndex(p => p[1] === name)].getLatLng();
const scale = 2500 / map.distance(find("Academic Block 1"), find("Boys' Block 7 - Wing A"));
const line = L.polyline([],{color:'#4de3ff',weight:5,dashArray:'2 10'}).addTo(map);
function update(){
  const p = markers[$('a').value].getLatLng(), q = markers[$('b').value].getLatLng();
  line.setLatLngs([p,q]);
  const m = map.distance(p,q) * scale;
  $('dist').textContent = m < 1000 ? Math.round(m) + ' m' : (m / 1000).toFixed(2) + ' km';
}
places.forEach(([icon,name],i) => {
  $('a').add(new Option(name,i)); $('b').add(new Option(name,i));
  const c = document.createElement('button');
  c.textContent = icon+' '+name;
  c.onclick = () => { map.flyTo(markers[i].getLatLng(),19); markers[i].openPopup(); };
  $('chips').append(c);
});
$('count').textContent = places.length;
$('a').value = 0; $('b').value = 2;
$('a').onchange = $('b').onchange = update;
markers.forEach(m => m.on('drag',update));
update();
function show(){
  $('out').value = markers.map((m,i) => {
    const p = m.getLatLng();
    return places[i][1]+', '+p.lat.toFixed(6)+', '+p.lng.toFixed(6);
  }).join('\n');
}
</script>
"""


def main():
    out = Path(__file__).with_name("map_view.html")
    out.write_text(PAGE.replace("__PLACES__", json.dumps(PLACES)), encoding="utf-8")
    webbrowser.open(out.resolve().as_uri())


if __name__ == "__main__":
    main()
