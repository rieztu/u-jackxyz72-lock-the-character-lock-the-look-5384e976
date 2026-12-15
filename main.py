#!/usr/bin/env python3
"""Emit the Lock-the-Character formula: one reusable AI-video system.

The entry is assembled from ordered blocks so a creator can lift any
block (bible, sheet prompt, shot formula, voice lock, QC) on its own.
"""

import os
from pathlib import Path

TITLE = "LOCK THE CHARACTER, LOCK THE LOOK"
SUBTITLE = "One reusable formula for a short animated story where the same character survives every scene, shot, expression, pose — and keeps one voice."

# (heading, body) — order is the workflow: lock first, generate last.
BLOCKS = [
    (
        "0. THE ONE RULE",
        """Consistency is not a prompt trick; it is refusing to re-invent the
character. Decide the character ONCE, freeze that decision in three
artifacts — a Character Bible (words), a Reference Sheet (images), and
a Voice Card (audio) — then paste/attach those exact artifacts into
every generation. Never paraphrase the character from memory, never
let a new scene re-describe her. If a detail is not in the Bible, it
does not exist; if it is in the Bible, it appears verbatim everywhere.""",
    ),
    (
        "1. THE CHARACTER BIBLE (fill once, freeze, version it v1)",
        """Write 7 identity anchors. Specific beats pretty: numbers, hex
codes and shapes survive generation; adjectives drift.

  NAME/AGE/ROLE:  Mira, 9, lighthouse keeper's daughter. Curious, brave.
  1 FACE:    round face, wide-set amber eyes, thick straight brows,
             small upturned nose, gap between front teeth, 3 freckles
             in a triangle on the LEFT cheek. No makeup, no earrings.
  2 HAIR:    chin-length black bob, blunt fringe, one teal streak on
             the right side, always tucked behind the left ear.
  3 OUTFIT (her uniform — same in every scene): mustard-yellow
             raincoat, unbuttoned, over a white-and-navy striped tee;
             navy shorts; red rain boots; brass key on a cord.
  4 PALETTE: mustard #E8A812, navy #1E2A4A, boot-red #C93B2E,
             teal #1F8A8C, skin #F2C49B, hair #191919. Nothing else.
  5 PROPORTIONS: 4 heads tall; head 1/4 of height; short legs, big
             boots; hands slightly oversized. State age + head-count
             in every prompt — that is what stops her ageing up.
  6 SIGNATURE: the brass key + left-cheek freckle triangle. One mark
             a viewer can spot in a thumbnail, in silhouette, in fog.
  7 RENDER STYLE: flat 2D storybook animation, clean ink outlines,
             cel shading, soft paper texture, no photorealism, no 3D.

Swap Mira for your character, keep the 7 slots. A second character
gets a second Bible, designed to contrast in silhouette, palette and
height — if two characters share hair shape and palette, they will
merge on screen no matter what the prompt says.""",
    ),
    (
        "2. THE REFERENCE SHEET (generate before any scene)",
        """One sheet, plain off-white background, even lighting, no scenery.
Generate it, pick the best, and treat it as law. Prompt:

  "Character reference sheet, [paste Bible anchors 1-7 verbatim]:
   front view, side profile, back view, three-quarter view in a row,
   same height, T-pose arms slightly out; below, expression row:
   neutral, joy, fear, anger, surprise, determination; below, pose
   row: running, crouching, pointing, holding the brass key up;
   mouth shapes for A-E-I-O-U; color swatches of the palette;
   flat 2D storybook animation, clean ink outlines, cel shading."

Then make three crops and keep them as separate files: FACE crop
(close-up), FULL-BODY crop, OUTFIT crop. Most tools accept one
reference image well and three badly, so: close-ups get the FACE
crop, wide shots get FULL-BODY, costume-detail shots get OUTFIT.
Label expressions E1-E6 and poses P1-P4 on the sheet; from now on
you direct by code ("E3 fear, P2 crouch") instead of re-describing
a face the model will reinterpret.

Reject the sheet if: the freckles/key/streak move between views,
boots change color, or proportions differ front vs. side. Regenerate
the sheet, not the scenes — every later fix is cheaper here.""",
    ),
    (
        "3. THE LOCK STACK (use every layer your tool offers)",
        """Stack locks; no single one is enough.
  a) TEXT LOCK: paste the Bible anchors verbatim into every prompt,
     in the same order, before the scene description. Same words,
     same order, every time.
  b) IMAGE LOCK: attach the reference crop (character-reference /
     image-prompt / subject-reference) at high weight. If the tool
     has a character ID or trains a LoRA/element, train it on the
     sheet + 8-12 approved stills, then reuse that ID everywhere.
  c) SEED + SETTINGS LOCK: fix seed family, aspect ratio (e.g. 16:9),
     resolution, model version and style preset for the whole film.
     Changing model mid-story is a recast.
  d) FRAME CHAINING: end each shot on a clean, readable frame; use
     that frame as the start frame (image-to-video) of the next
     shot in the same scene. Continuity then comes from pixels,
     not from hope. New scene = new start still, generated from
     the sheet, approved before animating.
  e) NEGATIVE LOCK (paste always): "different character, changed
     outfit, changed hairstyle, extra fingers, aged up, photoreal,
     3D render, new accessories, text, watermark."
  f) STRENGTH: image-to-video / img2img denoise low-to-mid
     (roughly 0.35-0.55). Higher = more motion, more drift. If a
     shot needs wild motion, split it into two calmer shots.""",
    ),
    (
        "4. THE VOICE LOCK (one voice, cast once)",
        """  VOICE CARD: Mira — girl, ~9, bright, slightly breathy, brave
  not squeaky; pace 150 wpm; pitch/speed/stability settings written
  down; pronunciation list (names, places) spelled phonetically.
  - Cast ONE voice (one TTS voice ID, one clone, or one actor) and
    record/generate a 30-60s reference clip: neutral, happy, scared,
    whispering. That clip is the sheet for the ears.
  - Generate ALL dialogue for the film in one session/batch with
    identical settings, even lines you may cut. Voice models drift
    between sessions the way image models drift between prompts.
  - Direct emotion with tags/directions per line ("[whispering,
    scared]"), never by switching voice or cranking pitch.
  - Keep a catchphrase delivery identical every time ("Key first,
    questions later!") — audio signature, like the freckles.
  - Mix once at the end: dialogue loudness matched across scenes
    (about -14 LUFS integrated for online), same room tone/reverb
    per location, music ducked under speech. A voice that changes
    volume and echo every cut reads as a different character.
  - Lip-sync last, from the final mixed dialogue, using the sheet's
    A-E-I-O-U mouth row as the shape reference; if sync tools warp
    the face, keep lines in medium shots and put close-ups on
    reactions instead — a locked face beats perfect lip flap.""",
    ),
    (
        "5. SCENE STRUCTURE (write the story as shots, not prose)",
        """A 60-90 second short = 5 beats, 8-12 shots, one action per shot.
  BEAT 1 HOOK (0-10s): character + signature + want, in one image.
  BEAT 2 PROBLEM (10-30s): the obstacle; first clear expression change.
  BEAT 3 TRY / FAIL (30-55s): two attempts, escalating poses.
  BEAT 4 TURN (55-75s): signature prop/skill solves it, not luck.
  BEAT 5 BUTTON (75-90s): payoff + catchphrase, echo the hook frame.

Shot list before generating anything — one row per shot:
  # | beat | size/angle | action (one verb) | expr/pose | line | secs
  1 | hook | wide, low   | Mira runs up lighthouse steps | E6/P1 | — | 4
  2 | hook | close-up    | key glints, she grins         | E2    | "Key first!" | 3
  3 | prob | medium      | fog swallows the lamp         | E3/P2 | whisper | 5
Rules: change ONE thing per shot (camera OR action OR expression);
hold the same screen direction and eyeline across cuts; establish
every new location in a wide shot before close-ups; keep the outfit
identical — a costume change means a new sheet, a new Bible version,
and an on-screen reason.""",
    ),
    (
        "6. THE SHOT FORMULA (copy-paste for every shot)",
        """  [TEXT LOCK: Bible anchors 1-7 verbatim]
  + [SHOT: size, angle, lens feel, camera move — one move only]
  + [ACTION: one verb, present tense, physically possible]
  + [EXPRESSION/POSE: code from the sheet, e.g. E3 fear, P2 crouch]
  + [PLACE + LIGHT: location, time, one light source, palette]
  + [NEGATIVE LOCK]   Attach: reference crop + start frame.

Worked example, shot 3:
  "Mira, 9, round face, wide-set amber eyes, thick straight brows,
   gap front teeth, 3 freckles triangle left cheek; chin-length
   black bob, blunt fringe, teal streak right side; mustard-yellow
   raincoat unbuttoned over white-and-navy striped tee, navy shorts,
   red rain boots, brass key on cord; 4 heads tall; flat 2D
   storybook animation, clean ink outlines, cel shading.
   Medium shot, eye level, slow push-in. She crouches and shields
   the lamp flame with both hands. Expression E3 fear, pose P2.
   Lighthouse gallery at dusk, thick fog, one warm lamp glow,
   palette mustard/navy/red/teal. Negative: different character,
   changed outfit, changed hairstyle, aged up, photoreal, 3D."
Generate the still first, approve it against the sheet, THEN animate
that still. Animating an unapproved still just adds motion to drift.""",
    ),
    (
        "7. END-TO-END WORKFLOW",
        """1 Bible -> 2 Sheet (+crops, E/P codes) -> 3 Voice Card + reference
clip -> 4 Beat sheet + shot list -> 5 One approved still per shot
-> 6 Animate stills (frame-chain within scenes) -> 7 Generate all
dialogue in one batch -> 8 Edit: cuts on action, J/L audio bridges,
same grade/LUT on every shot -> 9 QC pass (below) -> 10 Export.
Name files by shot and version (s03_v2.mp4); never overwrite the
locked Bible/sheet/voice files — a change is v2, applied to ALL
shots or to none. Keep a one-page production folder: bible.txt,
sheet.png, face.png, body.png, voice_ref.wav, shotlist, prompts.txt
(the exact prompt that made each approved shot). That folder is the
formula: hand it to another creator and they can continue your film.""",
    ),
    (
        "8. QC + REPAIR LADDER (check every shot against the sheet)",
        """Score each shot: face? hair/streak? outfit colors? proportions/
age? signature key+freckles? style? voice same person, same level?
Any "no" = repair, cheapest first:
  1 Regenerate with same lock, new seed (most drift dies here).
  2 Lower motion/denoise; shorten the shot; cut on the best frames.
  3 Inpaint/replace only the broken region (face, boots, key) using
     the sheet crop as reference.
  4 Rebuild the start still from the sheet and re-animate.
  5 Cheat like an editor: cutaway to the key/hands/lamp, reaction
     close-up from an approved shot, or voice-over over a wide.
Never fix drift by adding more adjectives — fix it by re-attaching
the lock. And test recognizability cold: show three frames from
three scenes to someone who has never seen Mira. If they say "same
kid, yellow coat, key" without prompting, the character is locked.
That — not any single beautiful frame — is the finished film.""",
    ),
]


def render() -> str:
    lines = [TITLE, SUBTITLE, ""]
    for heading, body in BLOCKS:
        lines += [heading, body, ""]
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    path = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
