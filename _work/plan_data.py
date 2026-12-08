# -*- coding: utf-8 -*-
"""Content of the Next-10 Gwalior shoot plan (rendered by build_plan.py)."""

CONCEPTS = [
 dict(
  n=1, key="city", title="ग्वालियर — the city title film", tag="City documentary · heritage · culture",
  ref=70, support=[], when="All sessions (detail bank) + dusk aarti", where="Fort, Maharaj Bada, Sarafa, Tansen tomb, Chhatris, Tighra",
  diff="Medium (volume of clips)", you="Appear in 2–3 shots only (shawl silhouette, not posing)",
  why="715K likes / 7.9M plays from an Indian creator, so the format is proven with an Indian audience. A city-pride film is the most shareable thing Gwalior can give you: locals repost it, and it carries no 'edit look' that resembles the last 15 reels.",
  measured=[
   "21.2 s at 24 fps. 0–11.6 s is a <b>strobe montage</b>: a new image every 1–3 frames (≈90 micro-shots of murals, doors, idols, lanes, kettles).",
   "11.6–21.2 s: 14 hero shots of 0.3–1.0 s each (median 0.7 s). Aarti, sunrise boat, monk by fire, ghats, lane with scooter, Nandi.",
   "Camera: 9 of 14 hero shots locked, 3 slow push-ins. No fast moves.",
   "Grade: warm (b* +17.5), mid-low luma 39, saturation 50, lifted blacks (9.7). A beige, sepia film look.",
   "Text: ONE Devanagari title (बनारस) fixed at the top for the whole video, plus a tiny handle. Nothing else.",
   "Music ≈86 BPM; the strobe section rides the hi-hats."],
  adapt="Title becomes <b>ग्वालियर</b>. Banaras ghats become Gwalior's own signatures: Man Mandir's blue-yellow tiles, Hathi Pol, the Saas-Bahu carvings, Teli ka Mandir, the Jain rock-cut statues, the Tansen tomb jaali, the Scindia chhatris, the Maharaj Bada town hall and pigeons, Sarafa lanes, a chai kettle steaming in winter, an <i>alaav</i> (bonfire) with men in shawls, temple diyas at dusk, and Tighra boats. The ref's aerial shots become rampart views looking down on the city: the fort sits roughly 100 m above it, and you can't fly a drone here.",
  shots=[
   ("A", "DETAIL BANK: 100+ clips of 3 s each. Textures, doors, idols, tiles, hands, kettles, bells, signage, pigeons, rickshaw wheels", "Everywhere, every session", "1× and 2×, vertical, very close, fill the frame", "Locked handheld (elbows in)", "4K30", "3 s each"),
   ("B1", "Aarti: priest with a lamp, flame filling the frame", "Achaleshwar Mahadev / any temple at dusk (ask first)", "2×, waist-up", "Slow push-in", "4K60", "10 s ×3"),
   ("B2", "City from the rampart, roofs to horizon, smoke and haze", "Fort ramparts", "1×", "Locked", "4K30", "8 s"),
   ("B3", "Man Mandir facade, tiles in side light", "Fort", "2×", "Slow push-in", "4K30", "8 s"),
   ("B4", "Narrow lane, scooter parked, door at the end", "Sarafa / old city", "1×, centred", "Locked", "4K30", "6 s"),
   ("B5", "YOU: shawl silhouette in front of an alaav fire (monk-by-fire equivalent)", "Any street bonfire at night", "2×, profile", "Locked", "4K60", "10 s ×3"),
   ("B6", "Pigeons lifting off at Maharaj Bada", "Maharaj Bada, morning", "1×", "Locked", "4K60", "15 s"),
   ("B7", "Chhatri marble domes through an arch", "Chhatri Bazaar cenotaphs", "1×", "Locked", "4K30", "6 s"),
   ("B8", "Tighra boat on still water at sunrise or sunset", "Tighra dam", "2×", "Locked", "4K30", "10 s"),
   ("B9", "Diyas or marigold detail, close", "Temple", "2× macro", "Locked", "4K60", "6 s")],
  need=["One shawl (earthy colour)", "Patience: shoot a detail every few steps on every shoot day", "Ask before filming priests or people up close"],
  edit=["Length = ref (21.2 s), ref music.", "0–11.6 s: 2-frame strobe montage from the detail bank (~90 picks), cut on the ref's hi-hat grid.", "11.6 s on: 14 hero shots, each lasting exactly as long as its ref shot.", "Grade target: warm b* ≈ +17, luma ≈ 39, soft lifted blacks, light grain.", "Title ग्वालियर fixed top-centre (calligraphic Devanagari, thin, white)."],
  risk="Temples and people: ask permission. Video fees at ASI sites: check at the counter."),

 dict(
  n=2, key="comp", title="The Power of Composition — Gwalior edition", tag="Educational · design · brand fit",
  ref=27, support=[30], when="Fort day 08:30–11:00 + heritage afternoon", where="Man Mandir, Saas-Bahu, Jai Vilas, Chhatris, Sun Temple, Tansen tomb",
  diff="Easy (tripod + patience)", you="You are the subject in every example shot",
  why="1.8M and 1.7M likes, with 24.9M and 17.3M plays. People save it and share it, and the algorithm rewards saves above everything. It also fits 'Himanshu Design' better than any other format, and Gwalior's symmetrical heritage architecture is made for it.",
  measured=[
   "19.7 s at 24 fps, 15 shots, average shot 1.3 s.",
   "The pattern alternates: a diagram (thin white line art on charcoal: golden ratio, rule of thirds, frame-in-frame, tunnel, V-shape, symmetry, diagonal), then a real example shot.",
   "Every picture is 16:9, centred in a black 9:16 frame.",
   "14 of 15 shots are locked off. The calm is the point.",
   "A fixed serif header, 'The power of composition', sits on top throughout.",
   "Music ≈81 BPM (ref #27); #30 runs the same idea on a 152 BPM track."],
  adapt="Each technique gets its best Gwalior match, with you as the subject. The diagrams and line animation are drawn in the edit, so nothing extra is needed on set.",
  shots=[
   ("1", "Golden ratio: you placed at the spiral's eye, e.g. on a curved stair or arch", "Fort / Saas-Bahu", "Landscape 1×", "Tripod, locked", "4K30", "6 s ×2"),
   ("2", "Rule of thirds: you on the left third of the rampart, city fills the rest", "Fort ramparts", "Landscape 1×", "Locked", "4K30", "6 s ×2"),
   ("3", "Frame in frame: you seen through an arch or jaali window", "Man Mandir arch / Tansen tomb jaali", "Landscape 1×", "Locked", "4K30", "6 s ×2"),
   ("4", "Tunnel / leading lines: you walking down a colonnade", "Jai Vilas colonnade / Chhatri pillars / station platform", "Landscape 1× from the centre line", "Locked", "4K30", "8 s ×2"),
   ("5", "V-shape: the ramp road between high walls, you small at the V", "Hathi Pol / Gwalior Gate ramp", "Landscape 1×, low", "Locked", "4K30", "6 s ×2"),
   ("6", "Symmetry: you dead centre in front of a symmetric facade", "Sun Temple / Chhatri / Gwalior station facade", "Landscape 1×, exactly centred", "Locked", "4K30", "6 s ×2"),
   ("7", "Diagonal: you climbing a staircase that cuts the frame corner to corner", "Fort stairs / Gopachal steps", "Landscape 1×", "Locked", "4K30", "6 s ×2"),
   ("8", "Negative space: you tiny at the bottom under a huge fort wall or sky", "Fort wall from below (Urwai side)", "Landscape 0.5×", "Locked", "4K30", "6 s ×2"),
   ("9", "End: 'Save it for later' on a hilltop at golden hour", "Rampart, golden hour", "Landscape 1×", "Locked", "4K30", "6 s")],
  need=["Tripod (phone clamp), with the grid turned ON", "Plain dark outfit so the shape reads in silhouette", "Sony 24–70 if available (landscape 4K), otherwise iPhone landscape"],
  edit=["Length = ref (19.7 s), ref music.", "Line diagrams drawn and animated in the edit (0.4 s line draw), alternating with the example shots, one per ref shot length.", "16:9 picture boxed in 9:16, serif header fixed.", "Natural grade, slightly warm. No effects."],
  risk="Tripods at ASI sites may need permission. If refused, brace the phone on a wall, bag or railing: every shot is static."),

 dict(
  n=3, key="sd", title="Same SD cards, different perspective", tag="Photography story · city at night",
  ref=2, support=[], when="Old city evening → night (17:00–21:00)", where="Maharaj Bada, Sarafa, fort from the city, trade fair, station",
  diff="Medium (needs a photographer friend)", you="On camera in the opening scene, and you shoot half the photos",
  why="The biggest ref in the whole library that is shootable here: 7.4M likes and 70.2M plays. It is a story (two photographers swap cards) rather than an effect, and it ends in a gallery of photos, which our photo engine already handles best.",
  measured=[
   "35.9 s at 60 fps, 35 shots.",
   "0–10 s story: two photographers shoot the same spot (3.5 s) → SD cards on the ground (0.6 s) → the swap (1.4 s) → one checks his camera screen (4.9 s).",
   "10–20 s: photographer A's 14 photos, 0.6–0.7 s each, exactly 2 beats at 184 BPM.",
   "20–26 s: photographer B is revealed (6 s), then 16 more photos at 0.7 s.",
   "Photos are moody night and blue-hour city: wet reflections, low angles, leading lines, light trails, neon. Grade dark (luma 28), cool-neutral, high contrast."],
  adapt="You and a photographer friend each shoot Gwalior for one evening with a different eye: A shoots heritage and architecture (wide), B shoots street and people (tight). The opening swap happens at Maharaj Bada with the town hall behind. A third person films the opening, or a phone on a tripod does.",
  shots=[
   ("1", "Both of you shooting the same building side by side (wide)", "Maharaj Bada", "Vertical 1×", "Locked", "4K60", "6 s ×3"),
   ("2", "Two SD cards placed on the paving stones, close", "Maharaj Bada", "Vertical 2×, top-down", "Locked", "4K60", "4 s ×3"),
   ("3", "Hands swapping the cards (close)", "Same", "Vertical 2×", "Locked", "4K60", "4 s ×3"),
   ("4", "You checking the camera screen, smiling", "Same", "Vertical 1×, waist-up", "Handheld", "4K60", "6 s ×2"),
   ("5", "PHOTOS (A): 15 vertical stills, heritage. Lit Maharaj Bada, fort walls lit at night, Chhatri at blue hour, station facade, light trails", "City", "Vertical stills, RAW/HEIF", "Tripod for long exposures", "Stills", "15 keepers"),
   ("6", "PHOTOS (B): 15 vertical stills, street. Sarafa crowd, chai steam, vendor portraits, trade-fair rides, rickshaw lights", "City", "Vertical stills", "Handheld", "Stills", "15 keepers"),
   ("7", "Friend reveal: him lifting the camera to his eye, turning to the lens", "Same", "Vertical 1×", "Locked", "4K60", "6 s ×2")],
  need=["A friend who shoots photos (their own camera)", "Two cameras that take SD cards. If the friend only has a phone, swap PHONES and change the caption to 'Same phone…'", "Tripod for light trails", "Your 'photographer look': beanie or cap, camera strap"],
  edit=["Length = ref (35.9 s), ref music.", "Story beats on the ref's cut times, then photos at 2 beats each (≈0.65 s).", "Photo grade per set: A cooler and more architectural, B warmer street. Text only as the caption."],
  risk="Night crowds: keep the camera strap on. Shoot the trade fair only if it is open (it usually starts late Dec; confirm the dates)."),

 dict(
  n=4, key="pov", title="POV: Bro thinks he can make transitions out of this", tag="POV hand transitions · humour hook",
  ref=5, support=[], when="Spread over the fort day, the fog morning, Tighra and the night", where="9 hero spots across Gwalior",
  diff="Easy to shoot, needs discipline", you="On camera in the opener; your arm and hand in every other shot",
  why="5.1M likes and 57.5M plays in 13.7 s. The hook is a joke (POV caption plus a 'boring' road), and the payoff is a run of stunning places. Gwalior's scale and variety give a better payoff than a single valley.",
  measured=[
   "13.7 s at 60 fps, 13 shots, average 1.05 s.",
   "0–3.4 s: third-person, him on a plain wet road pointing at the camera, with a white-box caption: 'POV: Bro thinks he can make transitions out of this 🤣'.",
   "3.4–13.7 s: 9 POV shots. His own arm enters bottom-right; each cut happens mid-gesture (grab, snap, reach, wave).",
   "4 shots carry a small push-in; the rest are near-locked.",
   "Cool, green, moist look (b* −3, tint −6), ≈89 BPM."],
  adapt="The opener is a dull Gwalior road or service lane. The 9 payoffs: fort wall from below, Man Mandir facade, Saas-Bahu temple, Tighra water, a fog field, the Chhatri domes, Sun Temple, sunset over the city from the rampart, and the trade-fair Ferris wheel at night as the finale.",
  shots=[
   ("0", "Opener: you on a plain road pointing at the lens, then a 'watch this' snap", "Any empty side road", "Vertical 1×, full body", "Locked (helper)", "4K60", "5 s ×3"),
   ("1–9", "POV: phone in your RIGHT hand at chest height, LEFT arm reaches into frame from bottom-right and grabs or snaps toward the landmark", "9 spots", "Vertical 0.5× ultra-wide", "Gentle push forward with the reach", "4K60", "4 s ×3 each"),
   ("+", "Extra versions of each with the arm entering at the same place and the same sleeve, so the cuts can match", "Same", "Same", "Same", "4K60", "—")],
  need=["The SAME jacket and sleeve in every POV shot (the arm is the continuity)", "Watch or bracelet: on or off, but the same every day", "Helper for the opener only"],
  edit=["Length = ref (13.7 s), ref music.", "Cut on the frame where the hand motion blurs most; shot lengths copied from the ref.", "White-box caption exactly like the ref, with our own wording."],
  risk="Fog and wind make arm shots shaky: brace your elbow on your body. Clean the ultra-wide lens before every shot."),

 dict(
  n=5, key="walk", title="One walk, 25 places", tag="Match-cut walking montage",
  ref=108, support=[], when="Every session (a 2-minute 'walk card' at each location)", where="25+ locations: everything in this plan",
  diff="Easy per spot, hard on discipline", you="Walking through every shot",
  why="549K likes and 3.8M plays, and it is the purest use of a multi-day shoot: 32 places in 12.8 s. Shooting it costs about 2 minutes per location, and it shows off Gwalior's range in one go.",
  measured=[
   "12.8 s, 32 shots: 3.0 s opener then 0.3–0.4 s per place, cut on every half-beat (63 BPM, felt at 126).",
   "Every shot is side-on and full-body, the subject walking left → right, camera locked at waist height.",
   "The stride is matched across cuts, so it reads as ONE continuous walk through 32 worlds.",
   "Bright, soft, airy grade: luma 56, saturation 26, warm +8."],
  adapt="Shoot vertical so you stay big in a 9:16 frame. Wear the same outfit at all 25+ spots so the walk reads as continuous.",
  shots=[
   ("Card", "At each location: phone locked at ~1 m height, 4–6 m from your path. You start outside the frame and walk through left → right at a steady pace. Count '1-2-3-4' so the speed matches; your LEFT foot lands at frame centre.", "25+ locations", "Vertical 1×, full body ≈45% of frame height", "Locked (tripod, wall or bag)", "4K30", "2 passes")],
  need=["ONE walk outfit for every location (suggestion: cream or white knit and dark trousers, which read on stone, grass and night)", "A small tripod or clamp that sets up in 30 s", "A tick list of locations, so none is missed"],
  edit=["Length = ref (12.8 s), ref music.", "3 s opener (best location), then 0.4 s cuts on half-beats, stride-phase aligned automatically by frame matching.", "Grade unified bright and soft across day, fog and dusk shots."],
  risk="Crowds behind you: do it in the first 10 minutes at each site, before people arrive."),

 dict(
  n=6, key="tele", title="The Telephoto Summit (one take)", tag="One-shot · telephoto compression · golden hour",
  ref=55, support=[], when="Golden hour (sunrise 06:45–07:30 or sunset 16:55–17:45)", where="Rooftop or rock 200–600 m from the fort, with the fort filling the background",
  diff="Hard (scouting + distance)", you="The whole performance (climb, stand, arms up)",
  why="907K likes and 8.2M plays from a single continuous shot. Nothing in our library looks like it: no cuts, no text tricks. A huge fort towering behind you is the image Gwalior owns.",
  measured=[
   "13.7 s, ONE shot at 25 fps.",
   "Telephoto compression makes the background tower look enormous behind the person on the rocks.",
   "The camera slowly re-frames upward as he climbs (0–3 s), walks to the edge (3–5 s), puts hands on hips (5–8 s), hands on head (8–10 s), then raises both arms (10–13 s).",
   "Golden-hour grade: warm +16, saturation 45, deep blacks, high contrast (27)."],
  adapt="The tower becomes Gwalior Fort or Man Mandir. You stand on a rooftop parapet or rocks; the camera is far away with the longest lens available. <b>No true telephoto is available</b> (the iPhone 17 has 0.5×/1×/2×; the Sony lens tops out at 70 mm). The trick: shoot LANDSCAPE 4K at 70 mm (or iPhone 2×) and crop the vertical 9:16 slice in the edit. That gives the field of view of roughly a 200 mm lens.",
  shots=[
   ("1", "Climb up into frame → walk to the edge → hands on hips → hands on head → arms up. One continuous action of 15–20 s", "Scouted rooftop or rock", "LANDSCAPE 4K, 70 mm (Sony) or 2× (iPhone), you in the centre third", "Tripod or rest, slow tilt up following you", "4K25 or 4K30", "6–8 takes"),
   ("2", "Safety cover: the same action, closer (100 m)", "Same", "Same", "Same", "4K30", "2 takes")],
  need=["A helper on the camera, plus a phone call (earbuds) to cue the action", "An outfit that separates from sandstone: white or black, not beige", "Scouting: a line from the fort to candidate rooftops (use a sun-path app such as PhotoPills or Sun Seeker)", "Owner's permission for the rooftop"],
  edit=["Length = ref (13.7 s), ref music, no cuts.", "Vertical crop slice follows you; slow 1.0 → 1.12 push added in post.", "Warm golden grade (b* ≈ +16), deep blacks."],
  risk="Morning fog in late December may kill the sunrise option, so keep the sunset option ready. Never stand on an unsafe parapet: a safe rock or a terrace with a wall works just as well on a long lens."),

 dict(
  n=7, key="clone", title="Shot 1 … Shot 12 → Results (the clone crowd)", tag="Locked-off multi-pass composite · fashion",
  ref=105, support=[], when="Morning 07:30–09:30 (empty road, flat light)", where="Rooftop or terrace above a quiet old-city lane / Maharaj Bada side street",
  diff="Medium (strict rules, easy acting)", you="All 12–20 passes, in two outfits",
  why="552K likes and 7.7M plays in 8.9 s. The 'SHOT 1, SHOT 2…' counter is a built-in hook that makes people wait for the result. It is the one VFX-style idea here that needs no special gear, only a locked camera.",
  measured=[
   "8.9 s. 0–7.1 s: one locked top-down view from ~3 floors up; a 'SHOT 1… SHOT 12' counter while each single pass plays.",
   "≈5.1 s 'RESULTS': all the passes composited, about 25–30 copies of him walking (black suit and sunglasses, or white shirt).",
   "Then three 0.3 s street-portrait cuts.",
   "Warm olive film grade (warm +13, saturation 46), soft contrast."],
  adapt="The same idea from a Gwalior rooftop above an old-city lane (stone paving and a painted wall read beautifully from above). The compositing is done in the edit with mattes plus a clean plate.",
  shots=[
   ("0", "Clean plate: the empty road, nobody in frame", "Rooftop", "Vertical 1× pointing straight down", "LOCKED tripod, never touched", "4K30", "15 s"),
   ("1–20", "One pass each: you walk a different path each time (diagonal, stop and look up, phone call, walk with chai, stand still centre). Alternate the outfits.", "Same", "Same, AE/AF locked", "LOCKED", "4K30", "10–12 s each"),
   ("P1–3", "Street portraits in the black suit: leaning on a lamp-post, profile, looking up", "Same lane, ground level", "Vertical 2×", "Handheld", "4K60", "4 s ×3")],
  need=["Tripod + phone clamp + Bluetooth remote or Apple Watch shutter (never touch the phone)", "Outfits: black suit with sunglasses, and white shirt with black trousers", "A helper on the road to time the passes and keep people out", "Rooftop permission (ask a shop or house owner)"],
  edit=["Length = ref (8.9 s), ref music.", "Counter text: big grey bold, centred, exactly as in the ref.", "Composite with rembg mattes over the clean plate; walking order staggered so nobody overlaps."],
  risk="The light changes: finish all passes within 20 minutes. If clouds come and go, restart the plate."),

 dict(
  n=8, key="fog", title="Winter fog, black & white", tag="Cinematic B&W · poetry subtitles · New Year bonus",
  ref=56, support=[85, 33], when="Fog mornings 06:30–08:30 (late Dec–Jan)", where="Fields at the city edge, Tighra embankment, Phool Bagh benches",
  diff="Easy (needs a foggy day)", you="Lone figure in a dark coat",
  why="904K likes and 7.8M plays. Gwalior's December fog is free production value that no studio can fake. It is the opposite of our previous warm, text-heavy edits: quiet, black-and-white, poetic. Ref #33 (1.6M likes) shows the same fog with a '2026 → 2027' counter, a ready-made New Year's Eve post.",
  measured=[
   "12.9 s, 5 shots of 2.0–4.9 s, all locked off.",
   "2.39:1 letterbox inside 16:9; black and white, low contrast, luma 25.",
   "Small yellow subtitle lines (a poem), one line per shot.",
   "Shots: back of a man in a coat against misty bushes, a hand brushing wild flowers, a tiny figure walking into fog on a field path, a man on a bench facing the water, a flower close-up.",
   "#85 (634K likes): a hooded figure in fog, then a white-void silhouette. #33: fog forest with the year counter rolling from 2026 to 2027."],
  adapt="The same 5 beats in Gwalior fog. Wear a dark coat or shawl so you are the darkest thing in a white world. Shoot one extra wide 'empty fog field' plate for the New Year version.",
  shots=[
   ("1", "Back of head and shoulders against misty bushes or trees", "Field edge", "Landscape 2×", "Locked", "4K30", "8 s ×2"),
   ("2", "Your hand brushing wild grass or flowers", "Same", "Landscape 2× close", "Locked", "4K60", "6 s ×3"),
   ("3", "Tiny you walking away down a path into the fog (30–60 m)", "Field path / embankment", "Landscape 1×", "Locked", "4K30", "15 s ×2"),
   ("4", "You on a bench facing water or the fog, seen from behind", "Phool Bagh / Tighra", "Landscape 1×", "Locked", "4K30", "10 s"),
   ("5", "Flower or grass foreground, you soft in the background", "Same", "Landscape 2×", "Locked", "4K30", "8 s"),
   ("6", "#85 style: walking out of the fog toward the camera, hood up", "Field path", "Landscape 1×", "Locked", "4K60", "12 s ×2"),
   ("7", "NEW YEAR plate: a wide fog field or tree line with no one in it", "Field", "Vertical 1×", "Locked", "4K30", "20 s")],
  need=["Dark long coat or shawl, and a hoodie", "A fog forecast check the night before (Windy / IMD)", "Lens cloth: fog condenses on the lens"],
  edit=["Length = ref (12.9 s), ref music. Also a New Year cut on #33's timing, to post on 31 Dec.", "Converted to B&W in the edit (shot in colour), 2.39 letterbox.", "Small yellow serif subtitles: you choose the lines (no invented lyrics)."],
  risk="No fog means no shoot: keep this as a swap-in day and check the forecast each night."),

 dict(
  n=9, key="night", title="Orange fog night", tag="Night · sodium light · lone figure",
  ref=12, support=[98, 7], when="Foggy or hazy night, 19:00–22:00", where="Tree-lined road with warm yellow lamps (scout 2–3: cantonment / stadium roads)",
  diff="Easy shots, hard conditions", you="Small figure, arms open, walking into the light",
  why="3.4M likes and 67.7M plays from a single 7-second locked shot. On winter nights Gwalior's fog lights up under the street lamps the same way the ref's rain does. #7 (4.5M likes) and #98 (574K) supply the moving shots to build a longer piece around it.",
  measured=[
   "#12: one locked 7.1 s shot. A lamp in the top third, a tree branch framing the right side, the road vanishing, a tiny figure with arms open at the far end. Very warm (b* +35, saturation 74).",
   "#98: 6 shots (average 1.9 s). One pool of lamp light in an empty lot, walking into the light, profile close-ups. Very dark (luma 8).",
   "#7: one 13 s handheld follow from behind on a night street, lamps passing, lyrics appearing word by word."],
  adapt="Fog replaces the rain: the lamp beams become visible volumes. Your breath steaming in the cold adds a December detail the refs don't have.",
  shots=[
   ("1", "HERO (copy of #12): camera low at the roadside, lamp in the top third, branch frame, you 40–80 m away with arms open", "Scouted road", "Vertical 1×", "LOCKED", "4K30", "20 s ×3"),
   ("2", "Walking into a single pool of lamp light", "Same / empty lot", "Vertical 1× wide", "Locked", "4K30", "12 s ×2"),
   ("3", "Profile close under the lamp, breath steaming", "Same", "Vertical 2×", "Locked", "4K60", "8 s ×3"),
   ("4", "Follow from behind, lamps passing overhead (copy of #7)", "Same road", "Vertical 0.5×", "Handheld or gimbal walk", "4K30", "20 s ×3"),
   ("5", "Hands in pockets, looking up at the lamp", "Same", "Vertical 1×", "Locked", "4K30", "8 s")],
  need=["Dark jacket (a light outfit also works as the 'glowing' variant)", "A helper as traffic lookout, wearing something reflective", "Exposure lock at about −0.7 EV on the lamp glow"],
  edit=["Two cuts are possible: a pure 7.1 s single shot (ref #12 timing), or a 13 s piece on #7's music.", "Grade: sodium orange (b* ≈ +30), blacks crushed, haze kept."],
  risk="Shoot only on an empty road with a lookout. If there is no fog, the 'empty lot + single lamp' (#98) version still works."),

 dict(
  n=10, key="villain", title="Come back as a villain", tag="Get-ready details · slow-motion power walk",
  ref=118, support=[89, 38], when="Details at home (window light); walk at 07:00–08:30", where="Home + a long symmetric path (station platform / colonnade / Hathi Pol ramp)",
  diff="Easy", you="Hands, shoes, then the full walk",
  why="Attitude edits are your series' core, but this one is built on real motion, not photos. #118 (511K likes) gives the get-ready hook, #89 (603K likes, 7.9M plays) the iconic slow walk to camera, and #38 (1.35M likes) the shoe-level tracking shots.",
  measured=[
   "#118: a 9.6 s get-ready detail sequence (laces, watch, cuffs) in bright, desaturated light (luma 64, saturation 12), then 4 flash cuts of 0.3 s with a big red 'VILLAIN' and a small 'COME BACK AS A'.",
   "#89: one locked 6 s symmetric shot of a man in a coat and cap walking slowly toward the lens, under-exposed teal (luma 17), then a title card.",
   "#38: 16 shots (average 0.8 s) of shoe-level walking with push-ins, and a coloured cast."],
  adapt="Details shot at home by a window, then a power walk on an empty symmetric path in Gwalior: an early-morning railway platform, the Jai Vilas or Chhatri colonnade, or the fort ramp.",
  shots=[
   ("D1–8", "Details: laces pulled, boots stepping down, belt, cuff button, watch clasp, ring, coat swung on, sunglasses on", "Home, side window light", "Vertical 1× / 2× macro", "Locked or slow slide", "4K60", "5 s ×2 each"),
   ("W1", "Symmetric wide: you walk from 30 m toward the lens until chest-close (#89)", "Platform / colonnade", "Vertical 1×, centred, low", "Locked", "4K60", "15 s ×4"),
   ("W2", "Shoe-level tracking walk (helper walks backward with the phone 20 cm off the ground)", "Same", "Vertical 0.5×", "Tracking", "4K60", "10 s ×3"),
   ("W3", "Profile tracking past columns", "Same", "Vertical 1×", "Tracking", "4K60", "10 s ×2"),
   ("W4", "Stop, slow look into the lens", "Same", "Vertical 2×", "Locked", "4K60", "6 s ×3")],
  need=["Black overcoat or blazer, black trousers, boots, watch, sunglasses (a flat cap is optional)", "A helper for the tracking shots", "Platform: buy a platform ticket and stay out of the way of trains and staff; avoid peak trains"],
  edit=["Length = ref #118 (11.2 s), ref music; or a 2-part cut with #89's walk.", "Details at their real speed, walk at 50% (60 fps → slow).", "Cold, desaturated teal grade; red VILLAIN title flashes."],
  risk="Railway premises can restrict filming: keep it phone-only, handheld and quick, or use the colonnade instead."),
]

BACKUPS = [
 (20, "Pain level 1 / 2 / 3", "2.3M likes. Face acting, three text levels; shot at home with a dark wall. Needs real acting."),
 (47, "Split screen: the shot vs how it was shot", "1.1M likes. Top half the cinematic result, bottom half the BTS setup. Home or night; one gimbal."),
 (90, "Life is not the same for everyone", "592K likes, an Indian creator. A desk opener ('why don't you give up?') then street workers. Uses the city-film detail bank."),
 (0, "Those were the best times", "17.8M likes. A memory montage with tiny text. Can be built entirely from this shoot's leftovers, so no extra shoot is needed."),
 (31, "Bike 360 POV", "1.6M likes. Only if you have a bike and an Insta360 camera."),
 (3, "Night one-take dance", "6.4M likes. Only if you dance: one locked shot on a wet promenade at night."),
]

NEEDS = {
 "People": [
   "1 helper for every session (camera operator and lookout); the same person all days is best",
   "1 photographer friend with their own camera (video 3, one evening)",
   "Optional 2nd helper for video 7 (keeps passers-by out of frame)"],
 "Gear": [
   "iPhone 17 (your clips show 4K HEVC SDR, so keep HDR Video OFF)",
   "Sony + FE 24–70mm F2.8 GM II (from the last shoot), if available again: for videos 2, 6 and 8 in landscape",
   "Tripod with phone clamp; a mini tripod or clamp for the walk cards",
   "Bluetooth shutter remote or Apple Watch camera remote (video 7)",
   "2 power banks + cables; lens cloth (fog); 2 SD cards (video 3)",
   "Phone storage: 4K30 ≈ 170 MB/min and 4K60 ≈ 400 MB/min. Keep 80 GB free and offload every night.",
   "Optional: small gimbal (videos 9 and 10 tracking), a small LED for the detail shots"],
 "Wardrobe": [
   "WALK OUTFIT, the same at every location (video 5): cream or white knit with dark trousers",
   "POV jacket, the same sleeve in every POV shot (video 4); can be the walk outfit",
   "Black overcoat or blazer, black trousers, boots, sunglasses, watch (videos 7, 8, 10)",
   "White shirt with black trousers (second clone outfit, video 7)",
   "Earthy shawl (video 1), hoodie (video 8), beanie or cap with a camera strap (video 3)"],
 "Permissions & checks": [
   "Gwalior Fort / ASI monuments: buy the video-camera ticket at the counter and ask about tripod rules before setting up",
   "Jai Vilas Palace museum: camera and video rules at the gate",
   "Rooftop owners (videos 6 and 7); a temple priest for aarti (video 1)",
   "NO DRONE: Gwalior has an Air Force station and ASI sites, so flying needs DGCA permission. Plan without one.",
   "Trade fair dates (usually from late December), to confirm before the night session"],
 "Apps": [
   "A sun-path app (PhotoPills / Sun Seeker) to line up the fort with the sun for video 6",
   "Windy or the IMD forecast for fog (videos 8 and 9)",
   "The iPhone Camera app is enough: grid ON, AE/AF lock by long-press"],
}

SETTINGS = [
 ("Default video", "4K 30 fps, HDR Video OFF, 1× lens, grid ON, AE/AF lock (long-press) then exposure −0.3 to −0.7"),
 ("Slow motion moments", "4K 60 fps (aarti, pigeons, villain walk, hand details, breath steam)"),
 ("Orientation", "VERTICAL unless the plan says LANDSCAPE (composition, tele summit and fog are landscape)"),
 ("Each take", "Start recording 2 s before the action and stop 2 s after. 3 takes minimum; say the shot number aloud at the start."),
 ("Locked shots", "Tripod or braced on a wall. No zoom while recording. Don't touch the phone (use a remote)."),
 ("Night", "1× main lens only (best sensor), lock exposure on the light source, never 0.5× at night"),
 ("Fog", "Expose +0.3 to +0.7 so the fog stays white, not grey. Wipe the lens every few minutes."),
 ("Sony", "4K 25p, 1/50 s, f/2.8–5.6, ISO auto ≤6400, picture profile standard (not S-Log, which keeps the grade simple)"),
 ("Delivery", "Send ORIGINAL files by cable or AirDrop (not WhatsApp or Google Photos). Folder per day: Photo Shoots/Gwalior Shoot/Day N/"),
]

SCHEDULE = [
 ("Day 0 · Scout (3 h, afternoon)", [
   ("15:00", "Fort ticket counter", "Ask about the video fee and tripod rules; walk the rampart spots for videos 2 and 4; check Man Mandir light"),
   ("16:30", "Rooftops east and west of the fort", "Find the video 6 vantage (line up the fort with PhotoPills) and the video 7 rooftop; ask owners"),
   ("18:30", "Cantonment / stadium roads", "Find the video 9 road: warm lamps, trees, little traffic"),
   ("19:30", "Trade fair / Maharaj Bada", "Check dates and the night look for video 3")]),
 ("Day 1 · Fort", [
   ("Opening", "Gwalior Fort", "Video 2 composition setups 1–8 while the light is soft; walk cards ×5 (video 5)"),
   ("10:00", "Man Mandir, Saas-Bahu, Teli ka Mandir", "Video 4 POV ×3; video 1 detail bank (40+ clips)"),
   ("12:30", "Break", "Offload cards, charge"),
   ("14:30", "Gujari Mahal, Jain statues, Urwai side", "Video 2 negative space and V-shape; walk cards ×3; details"),
   ("16:55–17:45", "Ramparts, golden hour", "Video 1 B2 city view; video 4 sunset POV; video 2 end shot; walk card in gold")]),
 ("Day 2 · Old city & heritage", [
   ("07:30–09:30", "Rooftop above an old-city lane", "Video 7 clone: plate, 12–20 passes, portraits"),
   ("09:30–12:00", "Maharaj Bada, Sarafa", "Video 1 people and pigeons; video 3 opening swap scene; walk cards ×4"),
   ("14:00–16:30", "Tansen tomb, Chhatris, Sun Temple", "Video 2 frame-in-frame and symmetry; video 4 ×2; walk cards ×4"),
   ("16:55–17:45", "Video 6 vantage", "Telephoto summit, 6–8 takes (sunset option)"),
   ("17:45–21:00", "Old city at night, fair", "Video 3 photo night (both photographers); video 1 bonfire and diyas")]),
 ("Day 3 · Fog + Tighra + night", [
   ("06:30–08:30", "Fields / Tighra embankment", "Video 8 fog B&W (all shots, plus the New Year plate); video 4 fog POV; walk card in fog"),
   ("09:00–11:00", "Tighra dam", "Video 1 boats; video 4 water POV; walk cards ×2"),
   ("19:00–22:00", "Scouted lamp road", "Video 9 hero plus moving shots; video 4 finale (Ferris wheel) if the fair is open")]),
 ("Day 4 · Villain + pick-ups", [
   ("07:00–08:30", "Station platform / colonnade", "Video 10 walks W1–W4"),
   ("10:00–11:00", "Home, by a window", "Video 10 details D1–D8"),
   ("Afternoon", "Wherever is missing", "Pick-ups: walk cards to reach 25+, detail bank to reach 100+, any failed shots")]),
]
WEATHER_RULE = "Weather rule: if the forecast says dense fog, swap that morning to Day 3 (video 8). If it is clear, do the fort or the sunrise telephoto. Foggy mornings usually follow calm, cold nights, and that same night is the video 9 night."

ORDER = [(8, "New Year's Eve (31 Dec) as the fog New Year cut"), (3, "the strongest story, post first after New Year"), (6, "the single-shot wow"),
         (2, "saves magnet"), (4, "humour hook"), (1, "city pride, ask locals to share"), (7, "VFX curiosity"), (9, "mood"), (10, "attitude"), (5, "the finale: everything you shot")]
