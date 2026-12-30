# Motion & Video

## Purpose
Plan fictional-adult sensual video and dance prompts for current image-to-video and text-to-video surfaces, especially Grok Imagine Video 1.5 (generally available June 2026; notes current as of 2026-10).

Still-image rules still apply to the first frame. Video adds one primary motion, fabric response, and anti-jitter constraints.

## Model Facts (use as planning hypotheses)
Grok Imagine Video 1.5, from public docs and prompting guides checked 2026-10:
- text-to-video, image-to-video, reference-to-video;
- about 1–15 seconds; 480p / 720p / 1080p;
- text-to-video often builds a first frame, then animates it — the prompt must work as both a still and a motion brief;
- atmospheric words (windswept, fabric catching light, soft side light) are read as motion targets;
- synchronized audio can be requested with a short `Audio:` line; omit speech unless asked;
- one dominant motion per clip. Two competing motions (fast dance + orbiting camera) degrade both;
- fast motion raises jitter. Prefer 2–4 second bursts, or slow-to-medium with internal accents.

Do not treat vendor "better physics" claims as validated until a session result confirms them.

## Seductive vs Energetic
User review (2026-08-25): fast hot-dance prompts were average. The requested target is seductive dance, not club energy.

Research-backed motion priorities for perceived dance quality (Scientific Reports, female dance ratings): greater hip swing, asymmetric thigh motion, moderate asymmetric arm motion. Tempo alone did not predict attractiveness.

Tease dynamics that outperform pure speed:
- proximity near/far;
- level change (stand, lower, rise);
- peekaboo via hair, arm, or dry sheer fabric;
- rhythm breathing: slow build, pause, controlled release;
- dancer keeps control of distance and reveal.

## Prompt Skeleton
1. fictional adult subject + identity anchors that must survive motion;
2. one scene anchor;
3. one dance intention (hip swing / body roll / proximity) — not a move list of five;
4. wardrobe physics: dry sheer drapes, flares, gathers; do not default wet;
5. expression that can survive motion (half-lidded, gaze down or aside);
6. one camera relation (locked, slow push, or follow — pick one);
7. light direction;
8. motion quality stack: continuous motion, fluid transitions, stable frame transitions, no motion jitter;
9. optional `Audio:` ambience only.

Keep anatomy language short. Repeating a long still-image boilerplate crowds out motion.

## Dance Routes
- Controlled hip-led: greater hip swing, asymmetric thigh shift, brief pause, dry sheer responding.
- Proximity tease: step closer, lower, rise, look aside.
- Fabric peekaboo: organza crosses the torso then falls open with a turn. One turn only.
- Short heat accent: one rapid hip isolation burst inside an otherwise controlled phrase. Do not make the whole clip fast unless the user insists.

## Failure Modes
| Symptom | First change |
| --- | --- |
| Generic club dance | remove fast/energetic; add hip swing + pause + private atmosphere |
| Jitter / limb warp | shorten implied duration; one motion; add stable-frame language |
| Fabric frozen | name fabric reaction to the specific move |
| Face empty | lock expression in the first-frame half of the prompt |
| Wet look unwanted | ban droplet language; say dry sheer, light transmitting through |
| Identity drift on turn | prefer image-to-video from a locked still over pure text-to-video |
