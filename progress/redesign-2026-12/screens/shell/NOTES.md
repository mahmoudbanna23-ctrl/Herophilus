# S4 batch 3 — source-only round 1

20 pages: the brief enumerated 19 filenames; `manage-profiles-laptop.html` supplies the explicitly requested manageProfiles screen as number 20. All output is data awaiting human review. No rendering or visual inspection was performed. No app, theory sibling, git, network, deletion or process-kill operation was used.

Run `python build_shell.py` then `python check_shell.py` from this directory. The builder executes only extracted presentation functions from ref in a stubbed, isolated Node context. It never starts the application. The checker compares page templates against those source-function outputs, and checks tokens, colour pairs, geometry declarations and local references. Pixel fit and actual font fallback remain for a later render review.

## Decisions

Entrance uses the existing home harbour painting, referenced in place, with completely opaque reading panels and the home system palette. No new image, icon lettering, face or figure is drawn. Lists have warm tokens and no painted strip. Case and overlays have marble tokens. The answer pop-ups reference the approved unanswered page via an inert iframe; modal dialogs alone have a solid dim layer with no blur. No modal close cross is added: showModal supplies none. Toast has no dim layer, matching the real toast and superseding the first brief; it has no added dismiss control.

Normal online sign-in is the default: Sign in with Google, then Use a profile on this device →. With no profiles the latter is Continue without an account →. The file: variant reverses emphasis/order: Choose your profile → (or Create your profile → when empty), then disabled Sign in with Google and the exact offline explanation. The embedded-browser warning is retained as a source state. No OAuth or storage is wired in these review pages.

The original eight portrait choices remain. All eight supplied ref/av portraits appear in the profile editor. No face is synthesized or substituted. The eight colour choices are preserved but mapped to muted non-purple palette roles. Frame controls retain plain/mount/moulding/walnut structure. Profile names and PIN are specimen. Google and app image marks are omitted rather than redrawn as letter-like art.

Case keeps the previous-question arrow and removes the duplicate lower subject-back arrow as requested in Round 2. Redundant controls retained: schedule individual done/missed controls and Edit schedule; jump number field/Go and grid plus Next unanswered/First wrong; report Copy it instead alongside Send. The profile image upload input remains hidden behind Upload a photo. State templates preserve mutually exclusive branches without putting incompatible controls on the same screen. Open a listed #state URL to inspect that source state; no extra state-picker feature is added.

## Round 2

Source checks only; all output awaits human review. Layout and cropping still need render review.

1. `build_shell.py` converts every source inline style to a deterministic class in `source-styles.css`, with legacy colours mapped to loaded tokens. `shell.css` sizes jump/schedule swatches and flagged row dots. Schedule done/missed buttons retain distinct check/cross icons and now use correct/wrong colours, including selected borders, on laptop, iPad and light pages.
2. Profile Delete receives wrong-state fill, border and text through its replacement class; Cancel keeps neutral styling.
3. All eight `ref/av/*.jpg` portraits are referenced in profile-edit, including the five newly supplied files. The checker rejects missing portraits.
4. `shell.css` anchors the profile preview beside the heading, gives Upload its source bottom spacing, and makes all four frame tiles 80 by 88 pixels.
5. `.entrance.ipad-port` positions the harbour background at the right edge to retain the lighthouse in the portrait crop.
6. `source_states.js` uses 1st/2nd semester specimen names, matching `ref/theory.js` termChips; termName returns that supplied name.
7. `build_shell.py` adapts all case states into reading content, a right action card and footer. `shell.css` follows the approved question layout's 224px action column and 48px gap; portrait stacks the card. The duplicate lower back control is removed; previous-question remains.
8. Session empty cards now fill the same available width as setup cards in `shell.css`.
9. Moved states use lining, tabular numerals in `shell.css`.
10. `toast-laptop.html` keeps the approved backdrop without an overlay or scrim. The first brief's dimming request is superseded.

`check_shell.py` checks inline-style replacement classes and declarations for every captured state, all eight portrait references, no toast scrim, case structure and one back arrow, and semantic keys/marks. No rendering performed.

## motion / figure, decided at build

No Clepsydra at any corner, session heading, minutes statistics, or empty-session illustration. No other ico() figures are drawn. Gate video, orb field, stagger animation and splash artwork are omitted. The source Clepsydra wording stays verbatim. Session timing is a frozen specimen, with its simple progress ring retained. Layer roles: figure 150, gate 200, confetti 250, modal 300, toast 400; omitted figure/confetti roles remain reserved tokens. No animation, transition or timeout runs in delivered pages.

## Specimen values

Nour, Omar, Salma; profile IDs and PIN 1234; Year 1–6 option range (TERMS is not supplied), Year 4 / semester 2 selection; 38 due; four flags chosen from sample-data resultsWrong; schedule dates 1–4 Jan 2027, two study items on 1 Jan and the catch-up allocation, marks and counts; timer 18:00, 12 answers, 7 focus minutes; log date/time and 50 minutes, 2 blocks, 40 questions, 75% accuracy; jump 20 questions with current 8, example correctness and flags; saved-paper running and expired deadlines. Module names and flagged stems come unchanged from ../exam/ref/sample-data.json. Otalgia and Maculopapular exanthems are supplied reference names. All other plan text is labelled specimen text.

sample-question.json has no free-text case: case stem, answer and rubric are the literal neutral “specimen text”; chapter is Specimen case. No clinical facts are invented. Previous-attempt scores, all verdict states and confidence controls are specimens. Empty-term page uses an unpublished specimen semester. Toast “Flagged” is the real toggleFlag message, frozen without its usual 2500 ms expiry.

## Contrast and source-check limits

<!-- CONTRAST -->

| Family / theme | Pair | Ratio | Minimum |
|---|---|---:|---:|
| home / dark | --tx-primary / --bg | 14.35:1 | 4.5:1 |
| home / dark | --tx-muted / --bg | 7.15:1 | 4.5:1 |
| home / dark | --tx-primary / --fill-surface | 12.77:1 | 4.5:1 |
| home / dark | --tx-muted / --fill-surface | 6.36:1 | 4.5:1 |
| home / dark | --tx-primary / --fill-hover | 11.10:1 | 4.5:1 |
| home / dark | --tx-muted / --fill-hover | 5.53:1 | 4.5:1 |
| home / dark | --tx-primary / --fill-selected | 10.39:1 | 4.5:1 |
| home / dark | --tx-muted / --fill-selected | 5.18:1 | 4.5:1 |
| home / dark | --tx-accent / --bg | 8.00:1 | 4.5:1 |
| home / dark | --tx-accent / --fill-surface | 7.12:1 | 4.5:1 |
| home / dark | --tx-on-brand / --gold | 8.00:1 | 4.5:1 |
| home / dark | --line-control / --bg | 5.42:1 | 3:1 |
| home / dark | --line-focus / --bg | 7.92:1 | 3:1 |
| home / dark | --line-control / --fill-surface | 4.82:1 | 3:1 |
| home / dark | --line-focus / --fill-surface | 7.05:1 | 3:1 |
| home / dark | --line-control / --fill-hover | 4.19:1 | 3:1 |
| home / dark | --line-focus / --fill-hover | 6.13:1 | 3:1 |
| home / dark | --line-control / --fill-selected | 3.92:1 | 3:1 |
| home / dark | --line-focus / --fill-selected | 5.74:1 | 3:1 |
| home / dark | --state-correct / --bg | 7.38:1 | 4.5:1 |
| home / dark | --state-wrong / --bg | 6.07:1 | 4.5:1 |
| home / dark | --state-correct / --fill-surface | 6.57:1 | 4.5:1 |
| home / dark | --state-wrong / --fill-surface | 5.40:1 | 4.5:1 |
| home / dark | --state-wrong / --fill-wrong | 4.69:1 | 4.5:1 |
| home / dark | --state-correct / --fill-correct | 5.51:1 | 4.5:1 |
| home / light | --tx-primary / --bg | 15.73:1 | 4.5:1 |
| home / light | --tx-muted / --bg | 6.76:1 | 4.5:1 |
| home / light | --tx-primary / --fill-surface | 16.99:1 | 4.5:1 |
| home / light | --tx-muted / --fill-surface | 7.31:1 | 4.5:1 |
| home / light | --tx-primary / --fill-hover | 15.25:1 | 4.5:1 |
| home / light | --tx-muted / --fill-hover | 6.56:1 | 4.5:1 |
| home / light | --tx-primary / --fill-selected | 15.16:1 | 4.5:1 |
| home / light | --tx-muted / --fill-selected | 6.52:1 | 4.5:1 |
| home / light | --tx-accent / --bg | 6.82:1 | 4.5:1 |
| home / light | --tx-accent / --fill-surface | 7.36:1 | 4.5:1 |
| home / light | --tx-on-brand / --gold | 8.00:1 | 4.5:1 |
| home / light | --line-control / --bg | 3.66:1 | 3:1 |
| home / light | --line-focus / --bg | 7.08:1 | 3:1 |
| home / light | --line-control / --fill-surface | 3.95:1 | 3:1 |
| home / light | --line-focus / --fill-surface | 7.65:1 | 3:1 |
| home / light | --line-control / --fill-hover | 3.55:1 | 3:1 |
| home / light | --line-focus / --fill-hover | 6.87:1 | 3:1 |
| home / light | --line-control / --fill-selected | 3.53:1 | 3:1 |
| home / light | --line-focus / --fill-selected | 6.83:1 | 3:1 |
| home / light | --state-correct / --bg | 6.77:1 | 4.5:1 |
| home / light | --state-wrong / --bg | 6.79:1 | 4.5:1 |
| home / light | --state-correct / --fill-surface | 7.31:1 | 4.5:1 |
| home / light | --state-wrong / --fill-surface | 7.34:1 | 4.5:1 |
| home / light | --state-wrong / --fill-wrong | 6.66:1 | 4.5:1 |
| home / light | --state-correct / --fill-correct | 6.77:1 | 4.5:1 |
| warm / dark | --tx-primary / --bg | 15.04:1 | 4.5:1 |
| warm / dark | --tx-muted / --bg | 10.58:1 | 4.5:1 |
| warm / dark | --tx-primary / --fill-surface | 13.64:1 | 4.5:1 |
| warm / dark | --tx-muted / --fill-surface | 9.59:1 | 4.5:1 |
| warm / dark | --tx-primary / --fill-hover | 11.37:1 | 4.5:1 |
| warm / dark | --tx-muted / --fill-hover | 8.00:1 | 4.5:1 |
| warm / dark | --tx-primary / --fill-selected | 11.11:1 | 4.5:1 |
| warm / dark | --tx-muted / --fill-selected | 7.81:1 | 4.5:1 |
| warm / dark | --tx-accent / --bg | 10.06:1 | 4.5:1 |
| warm / dark | --tx-accent / --fill-surface | 9.12:1 | 4.5:1 |
| warm / dark | --tx-on-brand / --gold | 8.42:1 | 4.5:1 |
| warm / dark | --line-control / --bg | 6.79:1 | 3:1 |
| warm / dark | --line-focus / --bg | 7.57:1 | 3:1 |
| warm / dark | --line-control / --fill-surface | 6.16:1 | 3:1 |
| warm / dark | --line-focus / --fill-surface | 6.87:1 | 3:1 |
| warm / dark | --line-control / --fill-hover | 5.13:1 | 3:1 |
| warm / dark | --line-focus / --fill-hover | 5.73:1 | 3:1 |
| warm / dark | --line-control / --fill-selected | 5.02:1 | 3:1 |
| warm / dark | --line-focus / --fill-selected | 5.59:1 | 3:1 |
| warm / dark | --state-correct / --bg | 7.46:1 | 4.5:1 |
| warm / dark | --state-wrong / --bg | 6.14:1 | 4.5:1 |
| warm / dark | --state-correct / --fill-surface | 6.77:1 | 4.5:1 |
| warm / dark | --state-wrong / --fill-surface | 5.57:1 | 4.5:1 |
| warm / dark | --state-wrong / --fill-wrong | 4.69:1 | 4.5:1 |
| warm / dark | --state-correct / --fill-correct | 5.51:1 | 4.5:1 |
| warm / light | --tx-primary / --bg | 12.45:1 | 4.5:1 |
| warm / light | --tx-muted / --bg | 7.44:1 | 4.5:1 |
| warm / light | --tx-primary / --fill-surface | 13.61:1 | 4.5:1 |
| warm / light | --tx-muted / --fill-surface | 8.13:1 | 4.5:1 |
| warm / light | --tx-primary / --fill-hover | 11.48:1 | 4.5:1 |
| warm / light | --tx-muted / --fill-hover | 6.86:1 | 4.5:1 |
| warm / light | --tx-primary / --fill-selected | 11.58:1 | 4.5:1 |
| warm / light | --tx-muted / --fill-selected | 6.92:1 | 4.5:1 |
| warm / light | --tx-accent / --bg | 5.91:1 | 4.5:1 |
| warm / light | --tx-accent / --fill-surface | 6.46:1 | 4.5:1 |
| warm / light | --tx-on-brand / --gold | 8.42:1 | 4.5:1 |
| warm / light | --line-control / --bg | 4.63:1 | 3:1 |
| warm / light | --line-focus / --bg | 5.56:1 | 3:1 |
| warm / light | --line-control / --fill-surface | 5.06:1 | 3:1 |
| warm / light | --line-focus / --fill-surface | 6.08:1 | 3:1 |
| warm / light | --line-control / --fill-hover | 4.27:1 | 3:1 |
| warm / light | --line-focus / --fill-hover | 5.13:1 | 3:1 |
| warm / light | --line-control / --fill-selected | 4.30:1 | 3:1 |
| warm / light | --line-focus / --fill-selected | 5.17:1 | 3:1 |
| warm / light | --state-correct / --bg | 6.22:1 | 4.5:1 |
| warm / light | --state-wrong / --bg | 6.24:1 | 4.5:1 |
| warm / light | --state-correct / --fill-surface | 6.80:1 | 4.5:1 |
| warm / light | --state-wrong / --fill-surface | 6.83:1 | 4.5:1 |
| warm / light | --state-wrong / --fill-wrong | 6.66:1 | 4.5:1 |
| warm / light | --state-correct / --fill-correct | 6.77:1 | 4.5:1 |
| marble / dark | --tx-primary / --bg | 14.78:1 | 4.5:1 |
| marble / dark | --tx-muted / --bg | 10.02:1 | 4.5:1 |
| marble / dark | --tx-primary / --fill-surface | 13.12:1 | 4.5:1 |
| marble / dark | --tx-muted / --fill-surface | 8.90:1 | 4.5:1 |
| marble / dark | --tx-primary / --fill-hover | 10.93:1 | 4.5:1 |
| marble / dark | --tx-muted / --fill-hover | 7.42:1 | 4.5:1 |
| marble / dark | --tx-primary / --fill-selected | 9.46:1 | 4.5:1 |
| marble / dark | --tx-muted / --fill-selected | 6.42:1 | 4.5:1 |
| marble / dark | --tx-accent / --bg | 7.89:1 | 4.5:1 |
| marble / dark | --tx-accent / --fill-surface | 7.01:1 | 4.5:1 |
| marble / dark | --tx-on-brand / --blue | 4.55:1 | 4.5:1 |
| marble / dark | --line-control / --bg | 6.47:1 | 3:1 |
| marble / dark | --line-focus / --bg | 6.41:1 | 3:1 |
| marble / dark | --line-control / --fill-surface | 5.75:1 | 3:1 |
| marble / dark | --line-focus / --fill-surface | 5.69:1 | 3:1 |
| marble / dark | --line-control / --fill-hover | 4.79:1 | 3:1 |
| marble / dark | --line-focus / --fill-hover | 4.74:1 | 3:1 |
| marble / dark | --line-control / --fill-selected | 4.14:1 | 3:1 |
| marble / dark | --line-focus / --fill-selected | 4.11:1 | 3:1 |
| marble / dark | --state-correct / --bg | 8.83:1 | 4.5:1 |
| marble / dark | --state-wrong / --bg | 8.26:1 | 4.5:1 |
| marble / dark | --state-correct / --fill-surface | 7.84:1 | 4.5:1 |
| marble / dark | --state-wrong / --fill-surface | 7.33:1 | 4.5:1 |
| marble / dark | --state-wrong / --fill-wrong | 5.78:1 | 4.5:1 |
| marble / dark | --state-correct / --fill-correct | 5.89:1 | 4.5:1 |
| marble / dark | --tx-primary / --fill-correct | 9.86:1 | 4.5:1 |
| marble / dark | --tx-primary / --fill-wrong | 10.34:1 | 4.5:1 |
| marble / dark | --gold / --fill-surface | 7.01:1 | 3:1 |
| marble / dark | --state-correct / --fill-surface | 7.84:1 | 3:1 |
| marble / dark | --state-wrong / --fill-surface | 7.33:1 | 3:1 |
| marble / dark | --line-focus / --fill-surface | 5.69:1 | 3:1 |
| marble / light | --tx-primary / --bg | 12.04:1 | 4.5:1 |
| marble / light | --tx-muted / --bg | 6.78:1 | 4.5:1 |
| marble / light | --tx-primary / --fill-surface | 12.96:1 | 4.5:1 |
| marble / light | --tx-muted / --fill-surface | 7.30:1 | 4.5:1 |
| marble / light | --tx-primary / --fill-hover | 11.26:1 | 4.5:1 |
| marble / light | --tx-muted / --fill-hover | 6.35:1 | 4.5:1 |
| marble / light | --tx-primary / --fill-selected | 10.97:1 | 4.5:1 |
| marble / light | --tx-muted / --fill-selected | 6.18:1 | 4.5:1 |
| marble / light | --tx-accent / --bg | 5.66:1 | 4.5:1 |
| marble / light | --tx-accent / --fill-surface | 6.09:1 | 4.5:1 |
| marble / light | --tx-on-brand / --blue | 6.55:1 | 4.5:1 |
| marble / light | --line-control / --bg | 4.01:1 | 3:1 |
| marble / light | --line-focus / --bg | 5.97:1 | 3:1 |
| marble / light | --line-control / --fill-surface | 4.32:1 | 3:1 |
| marble / light | --line-focus / --fill-surface | 6.42:1 | 3:1 |
| marble / light | --line-control / --fill-hover | 3.75:1 | 3:1 |
| marble / light | --line-focus / --fill-hover | 5.58:1 | 3:1 |
| marble / light | --line-control / --fill-selected | 3.65:1 | 3:1 |
| marble / light | --line-focus / --fill-selected | 5.44:1 | 3:1 |
| marble / light | --state-correct / --bg | 5.47:1 | 4.5:1 |
| marble / light | --state-wrong / --bg | 5.53:1 | 4.5:1 |
| marble / light | --state-correct / --fill-surface | 5.89:1 | 4.5:1 |
| marble / light | --state-wrong / --fill-surface | 5.95:1 | 4.5:1 |
| marble / light | --state-wrong / --fill-wrong | 4.95:1 | 4.5:1 |
| marble / light | --state-correct / --fill-correct | 5.16:1 | 4.5:1 |
| marble / light | --tx-primary / --fill-correct | 11.37:1 | 4.5:1 |
| marble / light | --tx-primary / --fill-wrong | 10.80:1 | 4.5:1 |
| marble / light | --gold / --fill-surface | 6.09:1 | 3:1 |
| marble / light | --state-correct / --fill-surface | 5.89:1 | 3:1 |
| marble / light | --state-wrong / --fill-surface | 5.95:1 | 3:1 |
| marble / light | --line-focus / --fill-surface | 6.42:1 | 3:1 |

<!-- END CONTRAST -->

All controls have a 48px minimum height and width (including iPad), nowrap labels, and wrapping control groups. Long report choices use a full-width 14px row. Long flagged stems use 14px in a full-width laptop row. Checker measures button text with local Arial where available and uses conservative per-layout width budgets; this is source evidence, not a rendered-layout assertion. Neutral control boundaries, action fills, focus outlines and selected borders are checked separately. Decorative separators are not control boundaries. Portrait artwork is not UI text and is excluded from contrast pairs. The approved iframe is referenced unchanged and is outside this round's stylesheet changes.

## Page and source-state inventory

The default state appears first; alternatives live in template elements and are reachable by the stated URL fragment. All text below is extracted from the source-function output after icon/art omission, not independently rewritten copy.

### gate-signin-laptop.html

Default: `signin`. Alternatives: `#signin-new`, `#signin-embedded`, `#signin-file`, `#signin-file-new`.

**signin**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-new**

Controls: button: Sign in with Google; button: Continue without an account →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Continue without an account → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-embedded**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Open this in your own browser first. | You have arrived here from inside another app, and Google will not let anyone sign in from there. Use the menu in the corner and choose | Open in browser | — or carry on below and keep your progress on this device.

**signin-file**

Controls: button: Choose your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Choose your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

**signin-file-new**

Controls: button: Create your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Create your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

### gate-signin-ipad-port.html

Default: `signin`. Alternatives: `#signin-new`, `#signin-embedded`, `#signin-file`, `#signin-file-new`.

**signin**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-new**

Controls: button: Sign in with Google; button: Continue without an account →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Continue without an account → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-embedded**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Open this in your own browser first. | You have arrived here from inside another app, and Google will not let anyone sign in from there. Use the menu in the corner and choose | Open in browser | — or carry on below and keep your progress on this device.

**signin-file**

Controls: button: Choose your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Choose your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

**signin-file-new**

Controls: button: Create your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Create your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

### gate-profiles-laptop.html

Default: `profiles`. Alternatives: `#profiles-signed`, `#profiles-offline`, `#profiles-loading`, `#profiles-empty`.

**profiles**

Controls: button: •••• Nour; button: Omar; button: Salma; button: +Add profile; button: ← Back; button: Manage profiles.

Wording: Herophilus | Who's studying? | •••• | Nour | Omar | Salma | + | Add profile | ← Back | Manage profiles

**profiles-signed**

Controls: button: •••• Nour; button: Omar; button: Salma; button: +Add profile; button: Manage profiles.

Wording: Herophilus | ✓ Signed in as | Nour | Who's studying? | •••• | Nour | Omar | Salma | + | Add profile | Manage profiles

**profiles-offline**

Controls: button: •••• Nour; button: Omar; button: Salma; button: +Add profile; button: Manage profiles.

Wording: Herophilus | Who's studying? | •••• | Nour | Omar | Salma | + | Add profile | Manage profiles | Running from a file, so this copy is yours alone — your progress is saved on this device and does not travel. Open the app at its web address to sign in and carry it between devices.

**profiles-loading**

Controls: none.

Wording: Loading your profile...

**profiles-empty**

Controls: button: +Add profile; button: ← Back.

Wording: Herophilus | Create your profile | + | Add profile | ← Back

### profile-edit-laptop.html

Default: `profile-edit`. Alternatives: `#profile-upload`, `#profile-new`.

**profile-edit**

Controls: input: Name; button: Herophilus of Alexandria; button: Hippocrates of Kos; button: Erasistratus of Ceos; button: Asclepius, god of medicine; button: Hypatia of Alexandria; button: Hygieia, goddess of health; button: Panacea, goddess of remedies; button: Athena, goddess of wisdom; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Upload a photo; input: file; input: 4 digits — leave blank for none; button: Cancel; button: Delete; button: Save.

Wording: Edit profile | Picture | Frame | Upload a photo | PIN (optional) | Keeps other people from clicking into your profile by accident. It is not real security — anyone determined can get past it. | Cancel | Delete | Save

**profile-upload**

Controls: input: Name; button: Herophilus of Alexandria; button: Hippocrates of Kos; button: Erasistratus of Ceos; button: Asclepius, god of medicine; button: Hypatia of Alexandria; button: Hygieia, goddess of health; button: Panacea, goddess of remedies; button: Athena, goddess of wisdom; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Upload a photo; button: Use a portrait instead; input: file; input: 4 digits — leave blank for none; button: Cancel; button: Delete; button: Save.

Wording: Edit profile | Picture | Frame | Upload a photo | Use a portrait instead | PIN (optional) | Keeps other people from clicking into your profile by accident. It is not real security — anyone determined can get past it. | Cancel | Delete | Save

**profile-new**

Controls: input: Name; button: Herophilus of Alexandria; button: Hippocrates of Kos; button: Erasistratus of Ceos; button: Asclepius, god of medicine; button: Hypatia of Alexandria; button: Hygieia, goddess of health; button: Panacea, goddess of remedies; button: Athena, goddess of wisdom; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Profile colour; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Portrait frame; button: Upload a photo; button: Use a portrait instead; input: file; input: 4 digits — leave blank for none; button: Cancel; button: Save.

Wording: New profile | Picture | Frame | Upload a photo | Use a portrait instead | PIN (optional) | Keeps other people from clicking into your profile by accident. It is not real security — anyone determined can get past it. | Cancel | Save

### manage-profiles-laptop.html

Default: `manage-profiles`. Alternatives: none.

**manage-profiles**

Controls: button: Nour PIN set; button: Omar no PIN; button: Salma no PIN; button: Back; button: Add profile.

Wording: Manage profiles | Pick one to rename, change its picture or PIN, or delete it. | Nour | PIN set | Omar | no PIN | Salma | no PIN | Back | Add profile

### term-picker-laptop.html

Default: `term-picker`. Alternatives: `#term-settings`, `#term-unpublished`.

**term-picker**

Controls: button: Year 1; button: Year 2; button: Year 3; button: Year 4; button: Year 5; button: Year 6; button: 1st semester; button: 2nd semester; button: Back to profiles; button: Continue.

Wording: Choose your year and semester | For Nour. Only
      content from the semester you pick will appear anywhere in the app. | Year | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Semester | 1st semester | 2nd semester | ENT · Ophthalmology · Neuropsychiatry · Pediatrics — 4 subjects published here. | Back to profiles | Continue

**term-settings**

Controls: button: Year 1; button: Year 2; button: Year 3; button: Year 4; button: Year 5; button: Year 6; button: 1st semester; button: 2nd semester; button: Cancel; button: Use this semester.

Wording: Year and semester | Year | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Semester | 1st semester | 2nd semester | ENT · Ophthalmology · Neuropsychiatry · Pediatrics — 4 subjects published here. | Changing semester closes the current quiz. Unsubmitted study selections
      are discarded; saved answers and chapter positions remain.
      A saved mock paper and its deadline remain in its original semester.
      A study timer keeps its clock in its original semester. | Cancel | Use this semester

**term-unpublished**

Controls: button: Year 1; button: Year 2; button: Year 3; button: Year 4; button: Year 5; button: Year 6; button: 1st semester; button: 2nd semester.

Wording: Year | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Year 6 | Semester | 1st semester | 2nd semester | Nothing published in this semester yet. You can still pick it and come back.

### flagged-laptop.html

Default: `flagged`. Alternatives: `#flagged-empty`.

**flagged**

Controls: button: Practise 4; button: Harry, aged 21 months, presents with a 3 day history of cough and fever and is very miserable and fe… Maculopapular exanthems; button: Maryam, a 10-month-old infant, is brought to her general practitioner. She has had an intermittent f… Maculopapular exanthems; button: Jennifer, aged 12 years, developed a severe sore throat and lethargy. Amoxicillin was prescribed. Th… Maculopapular exanthems; button: Katie is 6 years old. She missed a few days of school as she had a fever and was generally lethargic… Maculopapular exanthems.

Wording: Marked by you | Flagged | Anything you wanted to come back to, right or wrong. | Pediatrics — 4 | Practise 4 | Harry, aged 21 months, presents with a 3 day history of cough and fever and is very miserable and fe… | Maculopapular exanthems | Maryam, a 10-month-old infant, is brought to her general practitioner. She has had an intermittent f… | Maculopapular exanthems | Jennifer, aged 12 years, developed a severe sore throat and lethargy. Amoxicillin was prescribed. Th… | Maculopapular exanthems | Katie is 6 years old. She missed a few days of school as she had a fever and was generally lethargic… | Maculopapular exanthems

**flagged-empty**

Controls: none.

Wording: Marked by you | Flagged | Anything you wanted to come back to, right or wrong. | No flags yet | Hit the flag button on any question — or press | F | — to park it here.

### session-laptop.html

Default: `session`. Alternatives: `#session-running`, `#session-paused`, `#session-log`.

**session**

Controls: button: 15 min; button: 25 min; button: 45 min; button: 60 min; button: 3 min; button: 5 min; button: 10 min; button: 15 min; button: 1; button: 2; button: 3; button: 4; button: 6; button: Decide later; button: Review due 38; button: ENT; button: Ophthalmology; button: Neuropsychiatry; button: Pediatrics; button: Begin.

Wording: Focus | Study session | Pick a block length and I will keep the time. The Clepsydra follows you through the app while it runs, so the clock is always in the corner wherever you are studying. | 1 · Focus block | 15 min | 25 min | 45 min | 60 min | 2 · Break | 3 min | 5 min | 10 min | 15 min | 3 · How many blocks | 1 | 2 | 3 | 4 | 6 | 4 · What are you working on | Decide later | Review due | 38 | ENT | Ophthalmology | Neuropsychiatry | Pediatrics | 4 × 25 min focus with 5 min breaks — | 100 minutes of work | , about
        1.9 hours end to end. | Begin | No sessions yet | Finish one and it lands here, with the minutes you actually focused and how you scored inside them.

**session-running**

Controls: button: Pause; button: Take the break now; button: End session; button: Back to the questions.

Wording: Focus | Study session | The Clepsydra carries this clock into every other screen — you never have to come back here to see it. | 18:00 | Focus · block 1 of 4 | 12 | Answered now | 7 | Minutes focused | Pause | Take the break now | End session | Back to the questions

**session-paused**

Controls: button: Resume; button: Skip the break; button: End session; button: Back to the questions.

Wording: Focus | Study session | The Clepsydra carries this clock into every other screen — you never have to come back here to see it. | 18:00 | Paused | 12 | Answered now | 7 | Minutes focused | Resume | Skip the break | End session | Back to the questions

**session-log**

Controls: button: Resume; button: Skip the break; button: End session; button: Back to the questions.

Wording: Focus | Study session | The Clepsydra carries this clock into every other screen — you never have to come back here to see it. | 18:00 | Paused | 12 | Answered now | 7 | Minutes focused | Resume | Skip the break | End session | Back to the questions | Last seven days | 50 | Minutes focused | 1 | Sessions | 40 | Questions | 75% | Accuracy | Every session | 1 Jan ·
          12:00 | 50 min · 2 blocks | 40 q · 75%

### schedule-laptop.html

Default: `schedule`. Alternatives: `#schedule-edit`, `#schedule-empty`.

**schedule**

Controls: button: Edit schedule; button: 1 missed item to catch up All of it has a new date →; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | Edit schedule | Today | Missed | Done | Free · catch-up slot | 1 missed item to catch up | All of it has a new date → | 1 Jan | Fri · today · missed | Pediatrics | Maculopapular exanthems | ✓ | ✗ | ENT | Otalgia | ✓ | ✗ | 2 Jan | Sat | Free day — catch-up slot | ENT | Otalgia | ↳ caught up from 1 Jan | 3 Jan | Sun | Ophthalmology | specimen text | ✓ | ✗ | 4 Jan | Mon | Free day — catch-up slot

**schedule-edit**

Controls: button: ✓ Done editing; button: Clear the whole plan; button: Change colour; input: Label; input: What to study; button: Remove; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; input: Date; button: Add.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | ✓ Done editing | Clear the whole plan | 1 Jan | Fri | × | × | + Add a subject | Delete day | 2 Jan | Sat | + Add a subject | Delete day | 3 Jan | Sun | × | + Add a subject | Delete day | 4 Jan | Mon | + Add a subject | Delete day | Add a day: | Add | A day with no subjects becomes a catch-up slot.

**schedule-empty**

Controls: button: Start your plan.

Wording: Your plan | Study schedule | This is yours to write. Add the days you are studying and what each one is for; the plan is stored with your profile and nobody else sees it. | No days yet | Build the plan a day at a time — a date, then what you mean to study on it. A day you leave without a subject becomes a catch-up slot for anything you miss. | Start your plan

### schedule-ipad-port.html

Default: `schedule`. Alternatives: `#schedule-edit`, `#schedule-empty`.

**schedule**

Controls: button: Edit schedule; button: 1 missed item to catch up All of it has a new date →; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | Edit schedule | Today | Missed | Done | Free · catch-up slot | 1 missed item to catch up | All of it has a new date → | 1 Jan | Fri · today · missed | Pediatrics | Maculopapular exanthems | ✓ | ✗ | ENT | Otalgia | ✓ | ✗ | 2 Jan | Sat | Free day — catch-up slot | ENT | Otalgia | ↳ caught up from 1 Jan | 3 Jan | Sun | Ophthalmology | specimen text | ✓ | ✗ | 4 Jan | Mon | Free day — catch-up slot

**schedule-edit**

Controls: button: ✓ Done editing; button: Clear the whole plan; button: Change colour; input: Label; input: What to study; button: Remove; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; input: Date; button: Add.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | ✓ Done editing | Clear the whole plan | 1 Jan | Fri | × | × | + Add a subject | Delete day | 2 Jan | Sat | + Add a subject | Delete day | 3 Jan | Sun | × | + Add a subject | Delete day | 4 Jan | Mon | + Add a subject | Delete day | Add a day: | Add | A day with no subjects becomes a catch-up slot.

**schedule-empty**

Controls: button: Start your plan.

Wording: Your plan | Study schedule | This is yours to write. Add the days you are studying and what each one is for; the plan is stored with your profile and nobody else sees it. | No days yet | Build the plan a day at a time — a date, then what you mean to study on it. A day you leave without a subject becomes a catch-up slot for anything you miss. | Start your plan

### moved-laptop.html

Default: `moved`. Alternatives: `#moved-empty`, `#moved-overflow`.

**moved**

Controls: none.

Wording: Catch-up plan | Rescheduled | Only the subjects you marked missed, and the day each one has been moved to. Nothing else in the schedule was touched. | 1 | Given a new date | 0 | No slot left | 4 | Catch-up capacity | → 2 Jan · rest day | ENT | Otalgia | missed 1 Jan  → | 2 Jan

**moved-empty**

Controls: button: Open schedule.

Wording: Catch-up plan | Rescheduled | Only the subjects you marked missed, and the day each one has been moved to. Nothing else in the schedule was touched. | Nothing missed | Nothing is behind. Mark a subject missed on the schedule and it appears here with a new date. | Open schedule

**moved-overflow**

Controls: none.

Wording: Catch-up plan | Rescheduled | Only the subjects you marked missed, and the day each one has been moved to. Nothing else in the schedule was touched. | 0 | Given a new date | 1 | No slot left | 0 | Catch-up capacity | 1 item have nowhere to go. | Rest days and buffer days are full. Double up on a catch-up day, or drop something from the plan. | No catch-up slot available | ENT | Otalgia | missed 1 Jan — nowhere left to put it

### empty-term-laptop.html

Default: `empty-term`. Alternatives: none.

**empty-term**

Controls: button: Change semester.

Wording: Year 1 · 1st semester | No content published yet | This semester is available to choose, but its subjects,
      questions and notes have not been published yet. Your saved progress
      remains available in its original semester. | Change semester

### case-laptop.html

Default: `case`. Alternatives: `#case-previous`, `#case-answered`, `#case-revealed`, `#case-correct`, `#case-last`.

**case**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Check my answer; button: Reveal; button: Flag; button: ←; button: Skip →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Pick a colour to start | What is your diagnosis? | Check my answer | Reveal | Flag | ← | Skip → | Specimen case | Case

**case-previous**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Check my answer; button: Reveal; button: Flag; button: ←; button: Skip →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | You answered this before — 1 of 2 key points. Have another go. | Check my answer | Reveal | Flag | ← | Skip → | Specimen case | Case

**case-answered**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Partly right — 1 of 2 key points | The source's diagnosis | specimen text | What was being looked for | ✓ | specimen text | × | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-revealed**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Revealed — not scored | The source's diagnosis | specimen text | What was being looked for | • | specimen text | • | specimen text | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-correct**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Spot on | The source's diagnosis | specimen text | What was being looked for | ✓ | specimen text | ✓ | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-last**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flagged; button: ←; button: Finish.

Wording: Specimen case | 20 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Not quite | The source's diagnosis | specimen text | What was being looked for | × | specimen text | × | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flagged | ← | Finish | Specimen case | Case

### case-ipad-port.html

Default: `case`. Alternatives: `#case-previous`, `#case-answered`, `#case-revealed`, `#case-correct`, `#case-last`.

**case**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Check my answer; button: Reveal; button: Flag; button: ←; button: Skip →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Pick a colour to start | What is your diagnosis? | Check my answer | Reveal | Flag | ← | Skip → | Specimen case | Case

**case-previous**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Check my answer; button: Reveal; button: Flag; button: ←; button: Skip →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | You answered this before — 1 of 2 key points. Have another go. | Check my answer | Reveal | Flag | ← | Skip → | Specimen case | Case

**case-answered**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Partly right — 1 of 2 key points | The source's diagnosis | specimen text | What was being looked for | ✓ | specimen text | × | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-revealed**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Revealed — not scored | The source's diagnosis | specimen text | What was being looked for | • | specimen text | • | specimen text | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-correct**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flag; button: ←; button: Next →.

Wording: Specimen case | 8 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Spot on | The source's diagnosis | specimen text | What was being looked for | ✓ | specimen text | ✓ | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flag | ← | Next → | Specimen case | Case

**case-last**

Controls: button: Jump to a question (J); button: Yellow highlighter; button: Green highlighter; button: Pink highlighter; button: Blue highlighter; button: Eraser; button: Clear all; textarea: Type the diagnosis in your own words — wording is not marked, the concepts are.; button: Guessed; button: Unsure; button: Confident; button: Explain this case▾; button: Flagged; button: ←; button: Finish.

Wording: Specimen case | 20 / 20 | specimen text | Marker | ⌫ | Clear all | Pick a colour to start | What is your diagnosis? | Not quite | The source's diagnosis | specimen text | What was being looked for | × | specimen text | × | specimen text | How sure were you? This sets when it comes back. | Guessed | Unsure | Confident | Explain this case | ▾ | No explanation came with this case. | Flagged | ← | Finish | Specimen case | Case

### jump-laptop.html

Default: `jump`. Alternatives: `#jump-exam`.

**jump**

Controls: input: e.g. 20; button: Go; button: Next unanswered; button: First wrong; button: 1; button: 2; button: 3; button: 4; button: 5; button: 6; button: 7; button: 8; button: 9; button: 10; button: 11; button: 12; button: 13; button: 14; button: 15; button: 16; button: 17; button: 18; button: 19; button: 20; button: Close.

Wording: Go to question | 20 questions in this set. Type a number or pick one from the grid. | Go | Next unanswered | First wrong | Current | Correct | Wrong | Not answered | Flagged | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | Close

**jump-exam**

Controls: input: e.g. 20; button: Go; button: Next unanswered; button: 1; button: 2; button: 3; button: 4; button: 5; button: 6; button: 7; button: 8; button: 9; button: 10; button: 11; button: 12; button: 13; button: 14; button: 15; button: 16; button: 17; button: 18; button: 19; button: 20; button: Close.

Wording: Go to question | 20 questions in this set. Type a number or pick one from the grid. | Go | Next unanswered | Current | Answered | Not answered | Flagged | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | Close

### report-laptop.html

Default: `report`. Alternatives: none.

**report**

Controls: button: The marked answer looks wrong; button: A typo, or an option that makes no sense; button: The explanation is wrong or contradicts itself; button: The picture is missing, cut off, or gives the answer away; button: Something else; textarea: Anything that helps us find it — which option, which line.; button: Cancel; button: Copy it instead; button: Send.

Wording: Something wrong with this question | Tell us what you saw and we will check it against the book. Nothing you write here changes your score. | The marked answer looks wrong | A typo, or an option that makes no sense | The explanation is wrong or contradicts itself | The picture is missing, cut off, or gives the answer away | Something else | Cancel | Copy it instead | Send

### mock-resume-laptop.html

Default: `mock-resume`. Alternatives: `#mock-expired`.

**mock-resume**

Controls: button: Keep for later; button: Download a copy; button: Discard paper; button: Resume timed paper.

Wording: Saved mock exam | Your question order, choices and place are saved. The clock has kept running. Resuming continues the original time limit and hands in automatically when it ends. | Keep for later | Download a copy | Discard paper | Resume timed paper

**mock-expired**

Controls: button: Keep for later; button: Download a copy; button: Discard paper; button: Hand in saved answers.

Wording: Saved mock exam | The time limit passed while you were away. Nothing has been handed in. You can hand in the saved answers now, keep the paper for later, or discard it. | Keep for later | Download a copy | Discard paper | Hand in saved answers

### toast-laptop.html

Default: `toast`. Alternatives: none.

**toast**

Controls: none.

Wording: Flagged

### light-gate-signin-laptop.html

Default: `signin`. Alternatives: `#signin-new`, `#signin-embedded`, `#signin-file`, `#signin-file-new`.

**signin**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-new**

Controls: button: Sign in with Google; button: Continue without an account →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Continue without an account → | Signing in keeps your progress the same on your phone and your laptop. Without it everything still works — it just stays on this device.

**signin-embedded**

Controls: button: Sign in with Google; button: Use a profile on this device →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Sign in with Google | Use a profile on this device → | Open this in your own browser first. | You have arrived here from inside another app, and Google will not let anyone sign in from there. Use the menu in the corner and choose | Open in browser | — or carry on below and keep your progress on this device.

**signin-file**

Controls: button: Choose your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Choose your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

**signin-file-new**

Controls: button: Create your profile →.

Wording: Herophilus | Choose your profile, year and semester. | Question banks appear for your selected semester. | Create your profile → | Sign in with Google | Google sign-in needs the app to be online. | Opened directly from the file on this computer it cannot run — so your progress saves here instead, which works fully and offline.

### light-schedule-laptop.html

Default: `schedule`. Alternatives: `#schedule-edit`, `#schedule-empty`.

**schedule**

Controls: button: Edit schedule; button: 1 missed item to catch up All of it has a new date →; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed; button: Mark done; button: Mark missed.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | Edit schedule | Today | Missed | Done | Free · catch-up slot | 1 missed item to catch up | All of it has a new date → | 1 Jan | Fri · today · missed | Pediatrics | Maculopapular exanthems | ✓ | ✗ | ENT | Otalgia | ✓ | ✗ | 2 Jan | Sat | Free day — catch-up slot | ENT | Otalgia | ↳ caught up from 1 Jan | 3 Jan | Sun | Ophthalmology | specimen text | ✓ | ✗ | 4 Jan | Mon | Free day — catch-up slot

**schedule-edit**

Controls: button: ✓ Done editing; button: Clear the whole plan; button: Change colour; input: Label; input: What to study; button: Remove; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; button: Change colour; input: Label; input: What to study; button: Remove; button: + Add a subject; button: Delete day; button: + Add a subject; button: Delete day; input: Date; button: Add.

Wording: Your plan | Study schedule | Every subject has its own | ✓ done | and | ✗ missed | buttons. Missed work moves to a catch-up slot on a free day; nothing else shifts. | ✓ Done editing | Clear the whole plan | 1 Jan | Fri | × | × | + Add a subject | Delete day | 2 Jan | Sat | + Add a subject | Delete day | 3 Jan | Sun | × | + Add a subject | Delete day | 4 Jan | Mon | + Add a subject | Delete day | Add a day: | Add | A day with no subjects becomes a catch-up slot.

**schedule-empty**

Controls: button: Start your plan.

Wording: Your plan | Study schedule | This is yours to write. Add the days you are studying and what each one is for; the plan is stored with your profile and nobody else sees it. | No days yet | Build the plan a day at a time — a date, then what you mean to study on it. A day you leave without a subject becomes a catch-up slot for anything you miss. | Start your plan
