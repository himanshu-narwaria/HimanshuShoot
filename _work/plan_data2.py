# -*- coding: utf-8 -*-
"""Batch 2 (videos 11-20) + plan-wide improvements: hooks, shoot time, location index, merged schedule."""
from plan_data import CONCEPTS as C1, NEEDS as N1, SETTINGS as S1, SCHEDULE as SCH1, WEATHER_RULE, ORDER as O1

HOOK_TIME = {
 1: ("A strobe of 90 Gwalior details under a fixed ग्वालियर title: the eye can't settle, so it stays.", "≈3 h spread over all days"),
 2: ("The golden-ratio spiral drawing itself on black under 'The power of composition'.", "2.5 h"),
 3: ("Two photographers shooting the same spot, then two SD cards hit the stone floor.", "4 h (one evening)"),
 4: ("A boring road and the caption 'POV: Bro thinks he can make transitions out of this 🤣'.", "2 h spread"),
 5: ("You walk through three different places inside the first second.", "2 min × 25 spots"),
 6: ("A tiny figure climbing rocks, with a fort ten times his size behind him.", "1.5 h + scout"),
 7: ("A 'SHOT 1' counter over an empty road seen from above: viewers wait to see why.", "1.5 h"),
 8: ("One dark coat in a white world, plus one line of poetry.", "2 h (fog morning)"),
 9: ("Orange fog under a single lamp, one tiny figure with arms open.", "2 h (night)"),
 10: ("Laces pulled tight in close-up, then 'COME BACK AS A…' flashes.", "2.5 h"),
}
for c in C1:
    c["batch"] = 1; c["hook"], c["time"] = HOOK_TIME[c["n"]]

C2 = [
 dict(
  n=11, key="editor", title="POV: you hire me as your editor", tag="Desk POV · editing showcase · brand",
  ref=79, support=[], when="Evening, after the footage is offloaded", where="Your desk, dark room",
  diff="Easy", you="Your hands and screen; the Gwalior footage is the star",
  hook="'POV: you hire me as your editor' over a laptop timeline already playing the Gwalior fort.", time="1 h",
  why="664K likes and 13.9M plays. It turns this shoot into a showcase of your editing work for Himanshu Design. It costs one hour at your desk and uses footage you will already have.",
  measured=[
   "14.1 s, 6 shots: one 8.8 s locked over-the-shoulder shot of a laptop in a dark room, the playhead running through different clips, then 4 quick cuts of 0.2–0.5 s and a 3.6 s close.",
   "A fixed caption sits on top: 'POV: you hire me as your editor'.",
   "Everything is locked off; the only motion is on the screen.",
   "Dark room (luma 27), so the screen is the light source. Music ≈161 BPM."],
  adapt="Your laptop timeline plays the best Gwalior clips from this shoot: fort, fog, orange night. The viewer sees the work happening.",
  shots=[
   ("1", "Over-the-shoulder: the laptop timeline playing the best Gwalior clips, playhead moving", "Desk, lights off", "Vertical 1×, screen fills the upper half", "Tripod, locked", "4K30", "60 s ×2"),
   ("2", "Hand on the trackpad and keys, cutting", "Same", "Vertical 2×", "Locked", "4K30", "10 s ×2"),
   ("3", "Colour page: the grade going from flat to finished", "Same", "Vertical 2× on screen", "Locked", "4K30", "15 s"),
   ("4", "Backup: a clean screen recording of the same timeline (OBS or the built-in recorder)", "Laptop", "—", "—", "—", "60 s")],
  need=["Laptop with your editor (DaVinci Resolve or Premiere) and the Gwalior footage loaded", "Screen brightness at 100%, room lights off", "Tripod behind your shoulder"],
  edit=["Length = ref (14.1 s), ref music.", "If the screen flickers or shows moiré, the clean screen recording is placed onto the laptop screen.", "Your own caption wording at the top."],
  risk="Screen flicker: keep the phone at 30 fps and lock the exposure on the screen."),

 dict(
  n=12, key="biz", title="Cinematic film for a Gwalior local business", tag="Mini commercial · portfolio · local reach",
  ref=111, support=[], when="Opening and prep hours (06:30–09:30) + dusk exterior", where="One local shop: a kachori, chai or sweet shop, or a craft workshop",
  diff="Medium (permission + people)", you="Behind the camera; the owner is the hero",
  hook="'Wait for result' over an ordinary first frame: a shutter rolling up at dawn.", time="3 h",
  why="537K likes and 9.4M plays for a film about a small water-bottle plant. Proof that ordinary local work looks premium on camera. For you it doubles as a client sample, and the owner will repost it to their customers.",
  measured=[
   "35.5 s, 9 shots of 1–10 s (average 3.9 s).",
   "A red 'Wait for result' caption opens it.",
   "Shots: owner at the machine, sunrise exterior with the signboard, machine details, loaded vehicle, worker filling bottles, marigold garland at the door, auto-rickshaw outside, stacked stock, sunset exterior.",
   "Handheld slow push-ins and gentle rolls; bright, natural grade (luma 59, saturation 29). Slow music ≈65 BPM."],
  adapt="Choose a Gwalior business with a visual process: kachori frying, chai being poured (winter steam), sweets being made, a potter or tailor. Film from shutter-up to dusk lights.",
  shots=[
   ("1", "Shutter rolling up and the first light inside", "Shop front, dawn", "Vertical 1×", "Locked", "4K30", "10 s ×2"),
   ("2", "Signboard and exterior at sunrise", "Outside", "Vertical 1× / 2×", "Slow push", "4K30", "8 s"),
   ("3", "Owner's hands at work: dough, frying, pouring (steam)", "Counter", "Vertical 2× close", "Slow push / handheld", "4K60", "10 s ×4"),
   ("4", "Product hero: the finished item on a plate or in a box", "Counter", "Vertical 2× macro", "Locked", "4K60", "8 s ×2"),
   ("5", "Owner portrait, looking up from work", "Counter", "Vertical 2×", "Locked", "4K30", "6 s ×2"),
   ("6", "Details: garland or puja corner, stacked stock, price board, cart", "Shop", "Vertical 1× / 2×", "Locked", "4K30", "5 s ×6"),
   ("7", "Customers being served (with consent)", "Counter", "Vertical 1×", "Handheld", "4K30", "10 s ×3"),
   ("8", "Exterior at dusk with the lights on", "Outside", "Vertical 1×", "Locked", "4K30", "10 s")],
  need=["Owner's permission; offer them the finished film", "Arrive before opening for the prep shots", "Small LED for dark corners (optional)"],
  edit=["Length = ref (35.5 s), ref music.", "Same structure: hook caption, process, product, people, dusk.", "Bright natural grade; the shop's name only if the owner wants it."],
  risk="Busy hours: stay out of the way and ask before filming customers' faces."),

 dict(
  n=13, key="tips", title="Don't shoot like this ❌ / Shoot like this ✅", tag="Phone-filmmaking tips · Indian creator format",
  ref=97, support=[], when="Fort day + Tighra, golden hour for the last pair", where="Fort ramparts, fields, Tighra",
  diff="Easy", you="Sometimes the subject, sometimes the hand holding the phone",
  hook="A big ❌ 'Don't shoot like this' label on a dull, flat frame.", time="1.5 h",
  why="574K likes and 10.4M plays from an Indian creator. 'Send this to your cameraman' content gets shared and saved. It sits naturally next to video 2 in your design-educator lane, but in a quicker, punchier format.",
  measured=[
   "32.9 s, 11 shots of 1.6–4 s, each a 16:9 picture boxed in 9:16.",
   "Each pair is a ❌ wrong version (white label) then a ✅ right version; the right version sometimes shows the phone screen with the camera UI.",
   "Mostly locked; dark, cool grade (luma 16, warm −4); ≈96 BPM."],
  adapt="Five Gwalior pairs, each teaching one fix.",
  shots=[
   ("1", "❌ Fort at eye level from the road → ✅ low angle with grass in the foreground", "Below the fort", "Landscape 1× / 0.5×", "Locked", "4K30", "5 s each"),
   ("2", "❌ Horizon dead centre → ✅ horizon on the lower third with the sky", "Rampart", "Landscape 1×", "Locked", "4K30", "5 s each"),
   ("3", "❌ 10× digital zoom on a temple → ✅ walk closer and use 2×", "Saas-Bahu", "Landscape", "Locked", "4K30", "5 s each"),
   ("4", "❌ Face in harsh noon backlight → ✅ face turned 45° to golden light", "Rampart", "Landscape 1×", "Locked", "4K30", "5 s each"),
   ("5", "❌ Shaky walking shot → ✅ slow heel-to-toe walk (or Action mode)", "Fort path", "Landscape 0.5×", "Handheld", "4K30", "8 s each"),
   ("6", "Over-the-shoulder of the phone screen while framing a ✅ shot", "Any", "Landscape 1×", "Locked", "4K30", "6 s ×3")],
  need=["A second camera or a friend's phone for the over-the-shoulder screen shots", "Small white label cards made in the edit (nothing needed on set)"],
  edit=["Length = ref (32.9 s), ref music.", "❌/✅ white label boxes, 16:9 picture boxed in 9:16, exactly as in the ref."],
  risk="Keep the ❌ shots honest but not ugly: viewers should see the difference instantly."),

 dict(
  n=14, key="zoom", title="iPhone 17 zoom test from Gwalior Fort", tag="Tech reveal · scale of the city",
  ref=104, support=[], when="Clear morning, 09:00–11:00, when the air is cleanest", where="Fort ramparts looking over the city",
  diff="Easy", you="Your hand holding the phone up to the view",
  hook="Your iPhone held up against a city that stretches to the horizon, with '10× zoom' on the screen.", time="45 min",
  why="559K likes and 7.1M plays. Phone-zoom tests are searched and shared. Gwalior Fort, sitting about 100 m above a whole city, is the perfect stage. Note: your iPhone 17 zooms up to 10× (2× optical-quality, the rest digital), so the video says 10×, not 25×.",
  measured=[
   "13.7 s, 2 parts: 6.9 s of a phone held up in front of a misty hill view (camera pulls back slightly), then 6.8 s of the zoomed results.",
   "Cool, soft grade (luma 58, saturation 17); ≈112 BPM."],
  adapt="From the rampart: 0.5× (the whole city), 1×, 2×, then 10× into a landmark you can name. Pick the targets on the scout (for example a temple spire, a clock tower or a train at the station).",
  shots=[
   ("1", "Phone held up in your hand against the city view, screen showing the zoom", "Rampart", "Filmed by a 2nd camera, vertical 1×", "Slow pull back", "4K30", "10 s ×3"),
   ("2", "The zoom run recorded on your iPhone: 0.5× → 1× → 2× → 10×", "Same", "Vertical", "Tripod or braced on the wall", "4K30", "20 s ×3"),
   ("3", "10× holds on 3 different landmarks", "Same", "Vertical 10×", "Braced, locked", "4K30", "8 s each")],
  need=["A second camera (the Sony or a friend's phone) to film the phone in your hand", "Brace on the rampart wall at 10×"],
  edit=["Length = ref (13.7 s), ref music.", "Zoom steps cut on the beat; on-screen zoom numbers are the phone's own, not invented."],
  risk="Haze softens 10× shots: go on the clearest morning after wind or rain."),

 dict(
  n=15, key="sky", title="Sky full of dreams", tag="Golden clouds · birds · fort silhouette",
  ref=88, support=[], when="Any evening with broken clouds, 16:50–17:45", where="Rampart / Tighra / any open roof",
  diff="Easy (weather-dependent)", you="Not in it (optional silhouette)",
  hook="A cloud on fire with a flock of birds crossing it.", time="1 h, whenever the sky is good",
  why="619K likes and 10.2M plays from one 12-second shot of sky. It is the calmest post in the plan and a breather between the busy edits; Gwalior winter sunsets with birds over Tighra give the same feel.",
  measured=[
   "12.0 s, ONE slow pan to the right at 24 fps.",
   "Golden clouds lit from below, a flock of birds crossing.",
   "Warm grade (b* +22, luma 48, saturation 41); ≈136 BPM."],
  adapt="Shoot it whenever the sky turns dramatic during the other sessions; add a version with the fort's silhouette along the bottom edge.",
  shots=[
   ("1", "Slow pan across the brightest clouds", "Open roof / rampart", "Vertical 2×", "Tripod pan, very slow", "4K30", "20 s ×3"),
   ("2", "Bird flock crossing the golden sky", "Tighra / Phool Bagh at dusk", "Vertical 2×", "Locked", "4K60", "20 s ×3"),
   ("3", "Time-lapse: clouds over the fort silhouette", "Facing the fort at sunset", "Vertical 1×, iPhone Time-lapse mode", "Tripod", "Time-lapse", "10 min")],
  need=["Tripod", "Expose for the bright clouds (exposure −0.7 to −1.0)"],
  edit=["Length = ref (12.0 s), ref music, one shot (or the time-lapse version).", "Warm golden grade; no text or one small line."],
  risk="Clear skies are dull: check the clouds every evening and shoot when it happens."),

 dict(
  n=16, key="pain", title="Pain level 1 / 2 / 3", tag="Face acting · three text beats",
  ref=20, support=[], when="Any afternoon at home", where="Home: dark wall and one window or LED",
  diff="Medium (acting)", you="Close-up face performance, three states",
  hook="Hands over your face in tears under 'Pain level 1'.", time="1.5 h incl. rehearsal",
  why="2.3M likes. It runs on performance, not location, so it is the only video that shows your face and emotion up close. It's also the cheapest to shoot.",
  measured=[
   "13.4 s, 3 shots (3.8 s, 4.2 s, 5.4 s), each a tight face close-up on a dark blue-purple background.",
   "Text at the top changes per level.",
   "States: crying with hands over the face, then calm and eyes closed, then a quiet smile of acceptance.",
   "Cool grade (warm −9, luma 22, saturation 52); ≈136 BPM."],
  adapt="Same three beats; you write your own three lines. Light: one soft light at 45°, a dim blue light on the wall behind.",
  shots=[
   ("1", "Level 1: breaking down, hands over the face", "Home wall", "Vertical 1×, face fills the frame", "Locked", "4K30", "15 s ×4"),
   ("2", "Level 2: calm, eyes closed, slow breath", "Same", "Same", "Locked", "4K30", "15 s ×4"),
   ("3", "Level 3: small smile, looking up", "Same", "Same", "Locked", "4K30", "15 s ×4")],
  need=["A dark wall, a lamp or LED for the key light, a blue bulb or LED for the background", "Your three lines of text", "Rehearse each state before recording"],
  edit=["Length = ref (13.4 s), ref music.", "Text at the top as in the ref; cool grade."],
  risk="Over-acting reads fake: keep it small and real, and pick the take that feels truest."),

 dict(
  n=17, key="split", title="The shot vs how it was shot", tag="Split screen · result above, BTS below",
  ref=47, support=[], when="Evening at home, or night at a heritage spot", where="Home (bed/floor) or a lit monument",
  diff="Medium (2 cameras in sync)", you="In the cinematic shot; the rig is visible below",
  hook="A beautiful slow shot on top and the scrappy real setup underneath, at the same moment.", time="1.5 h",
  why="1.05M likes and 13.7M plays. Behind-the-scenes is the most trusted proof of skill, and it fits your filmmaking brand; it needs only two cameras running together.",
  measured=[
   "20.7 s, ONE continuous split screen.",
   "Top: the cinematic result (lying with earphones → hand → the phone on the floor playing a song).",
   "Bottom: a wide shot of the gimbal rig doing that move in the same room, synced.",
   "Dark, warm grade (luma 16); ≈74 BPM."],
  adapt="One slow cinematic move filmed on the iPhone (for example from your face along your arm to a chai cup or the phone playing music), while the Sony on a tripod records the wide BTS at the same time.",
  shots=[
   ("A", "Cinematic move (iPhone, slow, smooth): one move, 20 s", "Home / monument", "Vertical 1×", "Gimbal or slow hand slide", "4K30", "20 s ×5"),
   ("B", "BTS wide of the same takes (Sony on tripod), started before the clap", "Same", "Landscape wide", "Locked", "4K25", "Same takes"),
   ("—", "Clap at the start of every take for sync", "", "", "", "", "")],
  need=["Two cameras recording at once (iPhone + Sony or a friend's phone)", "A helper to run the BTS camera", "Warm practical light (lamp)"],
  edit=["Length = ref (20.7 s), ref music.", "Stacked split screen synced on the clap, as in the ref."],
  risk="Keep the BTS honest: a little mess is the charm."),

 dict(
  n=18, key="routine", title="NO LOVE · discipline routine", tag="Fast routine montage · fixed title",
  ref=13, support=[], when="Fog morning 05:30–08:00 (same day as video 8)", where="Home → fort road / Tighra embankment → rampart",
  diff="Easy", you="Every shot: alarm, run, push-ups, study",
  hook="An alarm reading 5:29 under the giant word 'NO LOVE'.", time="2.5 h (same morning as video 8)",
  why="3.4M likes and 38.4M plays in 11 seconds. The fixed title and fast cuts make it endlessly rewatchable, and Gwalior's foggy winter dawn gives it a look the ref doesn't have.",
  measured=[
   "11.1 s, 19 shots of 0.4–1.0 s (average 0.58 s), cut at 152 BPM.",
   "A huge white condensed title, 'NO LOVE', fixed in the centre, with a small line under it.",
   "Shots: alarm clock 5:29, pen writing, running at dawn in the rain, road run, sunset road, treadmill hand, outdoor push-ups, gym.",
   "Cool, saturated, dark grade (luma 18, saturation 66)."],
  adapt="Your real winter routine: 5:29 alarm, cold-water splash, laces, a run into the fog, push-ups on the rampart, the desk, chai at dawn. Title words are yours (the ref uses 'NO LOVE / NO STRESS').",
  shots=[
   ("1", "Phone alarm 5:29 in the dark", "Home", "Vertical 2× close", "Locked", "4K30", "5 s"),
   ("2", "Cold-water splash, laces tied, door opening into fog", "Home", "Vertical 1×/2×", "Locked", "4K60", "5 s ×3"),
   ("3", "Running into the fog, from behind and from the side", "Fort road / embankment", "Vertical 1×", "Locked / handheld", "4K60", "10 s ×4"),
   ("4", "Push-ups on the rampart or a field at sunrise", "Rampart", "Vertical 1× low", "Locked", "4K60", "8 s ×2"),
   ("5", "Pen writing at the desk, books", "Home", "Vertical 2×", "Locked", "4K30", "5 s ×3"),
   ("6", "Sunrise silhouette run", "Embankment", "Vertical 2×", "Locked", "4K60", "10 s ×2")],
  need=["Running kit (dark), shoes", "Same fog morning as video 8: start at 05:30"],
  edit=["Length = ref (11.1 s), ref music.", "19 cuts on the ref's exact times; your title words fixed in the centre."],
  risk="Running on roads in fog: stay on footpaths and embankments, and wear something reflective."),

 dict(
  n=19, key="shrine", title="Roadside shrine at night (one shot)", tag="Devotional · single locked shot",
  ref=32, support=[], when="Any night session, 19:00–21:00", where="A small lit roadside shrine under a tree",
  diff="Easy", you="Walking past and pausing to bow once (optional)",
  hook="A glowing red shrine in the dark, with life walking past it.", time="30 min",
  why="1.6M likes and 24.7M plays from a single 10-second shot. Devotional posts travel fast in India, and Gwalior has a shrine like this on almost every road. It takes half an hour inside a night session.",
  measured=[
   "10.1 s, ONE locked shot at 16 fps (a slightly stepped, dreamy motion).",
   "A small red roadside Hanuman shrine glowing under a big tree, people walking past in both directions.",
   "One Hindi line at the top. Dark grade with the red glow (luma 16)."],
  adapt="Find a lit shrine with a tree and a little foot traffic; record a long locked take. Your line of text is your own (for example a short prayer).",
  shots=[
   ("1", "Locked wide: shrine centred, tree canopy above, people passing", "Roadside shrine", "Vertical 1×", "LOCKED", "4K30", "60 s ×2"),
   ("2", "Same framing: you walk past and bow once", "Same", "Same", "LOCKED", "4K30", "30 s ×2")],
  need=["Respect: don't block the way, ask the caretaker, shoes off if stepping up", "Exposure lock on the shrine glow (−0.7)"],
  edit=["Length = ref (10.1 s), ref music.", "Frame-rate stepped to 16 fps like the ref; one line of Devanagari text."],
  risk="Don't film people's faces up close; a wide shot keeps passers-by anonymous."),

 dict(
  n=20, key="memories", title="Those were the best times", tag="Candid memory montage · series wrap",
  ref=0, support=[], when="Captured throughout every shoot day (BTS)", where="Everywhere: the crew, chai breaks, rides, sunsets",
  diff="Easy (habit)", you="Candid, never posed",
  hook="The warmest candid moment first: real laughter, not a pose.", time="10 s clips through every day",
  why="17.8M likes and 147.9M plays: the biggest reference in your whole library. It needs no extra shoot day, only the habit of filming real moments, and it makes the perfect wrap post for the whole Gwalior series.",
  measured=[
   "13.5 s, 11 shots of 0.7–2.7 s, in a 4:3 frame.",
   "Moments: airport, a car window, friends laughing, a mountain hut, a selfie, a dog, sunsets with arms open.",
   "Tiny centred text: 'Those were the best times'.",
   "Warm, golden grade (b* +18, luma 50); ≈162 BPM."],
  adapt="Film the crew: the helper laughing, chai at a stall, the scooter ride through the old city, a selfie on the rampart, a street dog, the photographer friend, and your arms open at the last sunset.",
  shots=[
   ("Habit", "10-second candid clips whenever something real happens: laughter, chai, rides, selfies, animals, sunsets", "All days", "Vertical or landscape (keep 4:3-safe)", "Handheld", "4K30", "30+ clips"),
   ("End", "Your arms open at the final sunset (can reuse video 6's day)", "Rampart", "Vertical 1×", "Locked", "4K30", "10 s")],
  need=["Permission from the crew to film them candidly", "Keep the phone handy between setups"],
  edit=["Length = ref (13.5 s), ref music.", "11 moments on the ref's cut times, a 4:3 frame, tiny centred text, warm grade.", "Post last, as the wrap of the series."],
  risk="Posed moments kill it: only keep what was really happening."),
]
for c in C2:
    c["batch"] = 2

CONCEPTS = C1 + C2

BACKUPS = [
 (90, "Life is not the same for everyone", "592K likes, an Indian creator. A desk opener, then street workers of the city. Uses video 1's detail bank."),
 (64, "Ready for the next chapter? Yes / No", "772K likes. A warm desk-lamp POV with a phone; home, 30 minutes."),
 (65, "The art of being alone", "767K likes. An empty station or underpass at night, very dark; fits the Day 4 station visit."),
 (94, "Photo-in-hand transitions", "577K likes, an Indian creator. Printed photos and eye-reflection transitions at home."),
 (31, "Bike 360 POV", "1.6M likes. Only if you have a bike and an Insta360 camera."),
 (3, "Night one-take dance", "6.4M likes. Only if you dance: one locked shot on a promenade at night."),
]

NEEDS = dict(N1)
NEEDS["People"] = N1["People"] + ["A local business owner who agrees to be filmed (video 12)"]
NEEDS["Gear"] = N1["Gear"] + ["Second camera for videos 13, 14 and 17 (the Sony or a friend's phone)", "Laptop with your editor and the footage loaded (video 11)", "A lamp or LED plus a blue bulb for the face shots (video 16)"]
NEEDS["Wardrobe"] = N1["Wardrobe"] + ["Dark running kit and shoes (video 18)"]

SETTINGS = S1 + [("Slate", "Say 'video 12, shot 3, take 2' at the start of every clip; it makes sorting 1,000+ clips fast"),
                 ("Candid habit", "Between setups, film 10-second real moments for video 20")]

SCHEDULE = [
 SCH1[0],
 ("Day 1 · Fort", [
   ("Opening", "Gwalior Fort", "Video 2 composition setups 1–8 while the light is soft; walk cards ×5 (video 5)"),
   ("09:00–11:00", "Ramparts (clearest air)", "Video 14 zoom test; video 13 tips pairs 1, 2, 3 and 5"),
   ("11:00", "Man Mandir, Saas-Bahu, Teli ka Mandir", "Video 4 POV ×3; video 1 detail bank (40+ clips)"),
   ("12:30", "Break", "Offload cards, charge"),
   ("14:30", "Gujari Mahal, Jain statues, Urwai side", "Video 2 negative space and V-shape; walk cards ×3; details"),
   ("16:55–17:45", "Ramparts, golden hour", "Video 1 B2 city view; video 4 sunset POV; video 2 end shot; video 13 pair 4; video 15 sky if there are clouds; walk card in gold"),
   ("All day", "Everywhere", "Video 20 candid 10-second clips between setups")]),
 SCH1[2],
 ("Day 3 · Fog + Tighra + night", [("05:30–06:30", "Home → fort road", "Video 18 routine: alarm, splash, run into the fog")] + SCH1[3][1] + [
   ("20:00–21:00", "A roadside shrine", "Video 19 one shot (2 long takes)")]),
 SCH1[4],
 ("Day 5 · Business + home", [
   ("06:30–09:30", "The chosen local shop", "Video 12: shutter-up, prep, hands, product, owner portrait"),
   ("11:00–13:00", "Home, dark wall", "Video 16 pain levels (3 states × 4 takes)"),
   ("14:00–15:30", "Home", "Video 17 split screen (iPhone + Sony together)"),
   ("17:30", "The shop again", "Video 12 dusk exterior with the lights on"),
   ("20:00–21:00", "Desk", "Video 11 editor POV, using footage from Days 1–4")]),
]

LOCATIONS = [
 ("Gwalior Fort: Man Mandir, Saas-Bahu, Teli ka Mandir, ramparts", "1 (details, B2, B3) · 2 (shots 1–3, 7, 9) · 4 (POV) · 5 (walk) · 13 (pairs) · 14 (zoom) · 15 (sky) · 20"),
 ("Urwai side · Jain rock-cut statues · Gujari Mahal", "2 (8 negative space, 5 V-shape) · 5 · 1 (details)"),
 ("Maharaj Bada · Sarafa · old-city lanes", "1 (B4, B6, people) · 3 (opening + photos) · 5 · 7 (rooftop nearby) · 20"),
 ("Tansen tomb · Chhatris · Sun Temple", "1 (B7) · 2 (3, 4, 6) · 4 · 5"),
 ("Jai Vilas · colonnades · railway station", "2 (4 tunnel, 6 symmetry) · 3 (photos) · 10 (walks W1–W4)"),
 ("Tighra dam · fields at the city edge", "1 (B8) · 4 · 5 · 8 (fog) · 15 (birds) · 18 (run)"),
 ("Lamp-lit roads · trade fair · roadside shrines", "3 (night photos) · 4 (Ferris-wheel finale) · 9 · 19"),
 ("Rooftops (with permission)", "6 (telephoto vantage) · 7 (clone crowd) · 15"),
 ("Home / desk", "10 (details D1–D8) · 11 · 16 · 17 · 18 (alarm, desk)"),
 ("A local business", "12"),
]

ORDER = [
 (8, "New Year's Eve (31 Dec): the fog New Year cut"), (3, "the strongest story, post first after New Year"), (6, "the single-shot wow"),
 (12, "client-facing; the owner reposts it to local customers"), (2, "saves magnet"), (4, "humour hook"), (18, "fast, rewatchable"),
 (1, "city pride; ask locals to share"), (16, "shows your face and range"), (7, "VFX curiosity"), (13, "shares and saves"), (9, "mood"),
 (14, "tech curiosity"), (19, "devotional reach"), (10, "attitude"), (17, "proof of skill"), (11, "a showcase that sells your editing"),
 (15, "a calm breather"), (5, "everything you shot, in one walk"), (20, "the wrap of the whole series: post last")]
