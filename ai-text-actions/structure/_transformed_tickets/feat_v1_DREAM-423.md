Here's the rough braindump version of what we need here:

First, for visual context, here's how things look in **16.3** vs **16.4 RC (2025-08-29)**, plus a couple of reference examples:

**16.3**
<img class="image_resized op-uc-image op-uc-image_inline" style="width:685px;" src="/api/v3/attachments/778261/content">

**16.4 RC (2025-08-29)**
<img class="image_resized op-uc-image op-uc-image_inline" style="width:649px;" src="/api/v3/attachments/778262/content">

**Examples**
<img class="image_resized op-uc-image op-uc-image_inline" style="width:626px;" src="/api/v3/attachments/778263/content">

<img class="image_resized op-uc-image op-uc-image_inline" style="width:603px;" src="/api/v3/attachments/778264/content">

Okay, so main thing to keep in mind technically: we're **not Primerising quite yet** — still using the current thing underneath, just restyling it.

**Current thinking / updated direction (revisited AC):**
- **Project overview:**
  - Make the background white in Light mode (`bgColor-default`)
  - Widget header font color should be `--fgColor-default`
  - Style the existing widgets to look as close to GitHub home as possible (while sticking with the current underlying thing):
    - rounded corners
    - keep the current inline editing functionality
    - the more button (three dots) needs to always show, not just on hover
  - Style the "add widgets" placeholder so it acts like a click zone — ideally always visible in blank spaces, not only on hover
- **Home:**
  - Widgets here should look like the ones on the project overview

*(For reference, the earlier/old acceptance criteria were aiming close to Primer border boxes with those same tweaks—`bgColor-default` white background in Light mode, rounded corners, inline editing kept, three dots always visible, always-visible "add widgets" click zone—plus using the Border Box-style header background colour so the header adapts properly to Dark mode.)*

**Stuff that's out of scope for now:**
- Adding a '+ Widget' subheader — that's tracked separately in <mention class="mention" data-id="66426" data-type="work_package" data-text="##66426">##66426</mention>
- The Home headings changes:
  - Step 1: static headings that aren't linked
  - Step 2: making the headings blue and linking them
  - Specifically, linked headings similar to GitHub organization home:
    - Projekte (/projects)
    - Aktuellste Neuigkeiten -> Neuigkeiten (/news)
    - Kontoeinstellungen (my/account)
    - Benutzer: remove widget
    - OpenProject Community (openproject.org/docs)
    - Administration (/admin)

Permissions and visibility considerations: none.
Translation considerations: none.