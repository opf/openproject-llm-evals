We need to bring back sequential numbers on every activity/comment entry in the Activity tab (like #1, #2, #3). Right now it's a pain for project team members to reference specific comments in discussions—people want to be able to just say "See comment #12" and actually find it easily.

Here's what needs to happen:
- Every activity entry in the Activity tab should show a visible, sequential number starting at #1, incrementing sequentially per work package (not tied to internal journal or version IDs).
- The number itself needs to work as a clickable permalink/anchor link (e.g. #activity-12) that people can copy and share. Clicking that permalink should scroll the page to the referenced activity and highlight it.
- Numbering has to stay consistent no matter what filter is selected (show everything / show changes only / show comments only).
- Also, existing references to old comment numbers from before v15.0 need to resolve properly again.

Some technical context and things to keep in mind:
Looking back at the original spec in <mention class="mention" data-id="54733" data-type="work_package" data-text="#54733">#54733</mention>, #id was actually listed as a required meta element ("Current elements must be present"). Then we got bugs <mention class="mention" data-id="58513" data-type="work_package" data-text="#58513">#58513</mention> (where numbers were random) and #59157 (where the number wasn't a proper link), which showed the previous implementation was relying on internal journal.version instead of a sequential counter. Using a simple sequential counter per work package should avoid those bugs.
Also, the mobile app (<mention class="mention" data-id="61447" data-type="work_package" data-text="#61447">#61447</mention>) explicitly removed enumeration, so we need to restore this feature on both web and mobile.
One question to keep in mind: whether numbering should count all journal entries (changes + comments) or only comments—for context, the old behavior counted all entries.

Permissions / visibility shouldn't change anything from how things work now:
- Visible to all users who can view the work package's Activity tab (same visibility as the activity entries themselves).
- Not visible if a user doesn't have permission to view the work package or its activity.
- Internal/private comments should still get numbered, just only visible to users who already have access to see internal comments (existing behavior).

For translations, the # notation itself is language-agnostic and doesn't need translating, though we'll need the key terms/phrases in English, German, and French:

<figure class="table op-uc-figure_align-center op-uc-figure"><table class="op-uc-table"><tbody><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">English</p></td><td class="op-uc-table--cell"><p class="op-uc-p">German</p></td><td class="op-uc-table--cell"><p class="op-uc-p">French</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Activity #12</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Aktivität #12</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Activité #12</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Comment #5</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Kommentar #5</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Commentaire #5</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Copy link to activity</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Link zur Aktivität kopieren</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Copier le lien vers l'activité</p></td></tr></tbody></table></figure>

Stuff that is definitely out of scope here:
- Threading or reply-to-specific-comment functionality (<mention class="mention" data-id="54709" data-type="work_package" data-text="#54709">#54709</mention>)
- Inline mentioning/referencing of a specific activity number in the text editor (like typing #activity-5 to generate a link)
- Any changes to the Activity tab layout or the Primer timeline design