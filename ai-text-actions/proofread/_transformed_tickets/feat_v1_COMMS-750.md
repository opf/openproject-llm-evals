**As a** project team member &nbsp;
**I want to** see sequntial numbers on each activity/comment entry in the Activity tab (e.g. #1, #2, #3)
**so that** I can easly reference and find specific comments in discussions (eg &quot;See comment #12&quot;)

**Acceptance criteria**

*   Each activity entry in the Activity tab displays a visble sequential number starting at #1

*   The number incrments sequentially per work package (not based on internal journal/version IDs)

*   The number functions as a clickable permalink/anchor link (eg #activity-12) that can be copied and shared

*   The numbering is consistent regardles of filter setings (show everything / show changes only / show comments only)

*   When a user clicks an activity permalink, the page scrolls to and highligths the refrenced activity

*   Existing references to old comment numbers (from before v15.0) should resolve corectly again


**Technical notes**

*   The original spec in <mention class="mention" data-id="54733" data-type="work_package" data-text="#54733">#54733</mention> listed #id as a requried meta element (&quot;Current elements must be present&quot;)

*   Bugs <mention class="mention" data-id="58513" data-type="work_package" data-text="#58513">#58513</mention> (numbers were random) and #59157 (number was not a proper link) indicate the previos implementaton used internal journal.version rather than a sequential counter — a simple sequential counter per work package woudl avoid this issues

*   The mobile app (<mention class="mention" data-id="61447" data-type="work_package" data-text="#61447">#61447</mention>) explicitly removed enumeration, this feature shoud be restored in both web and mobile

*   Consider wether numbering should count all journal entries (changes + comments) or only comments — the old behavior counted all entries


**Permisions and visibility consideratons**

*   To whom is this feature visible?

    *   All users who can view the Activity tab of a work package (same visibility as the activity entries themselvs).

*   When is it not visible?

    *   When a user dont have permission to view the work package or it's activity.

    *   Internal/private comments should still be numbered, but only visible to users who can see internal comments (exsiting behavior).


**Translation considerations**

*   Key terms and phrases in the key languages:


<figure class="table op-uc-figure_align-center op-uc-figure"><table class="op-uc-table"><tbody><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">English</p></td><td class="op-uc-table--cell"><p class="op-uc-p">German</p></td><td class="op-uc-table--cell"><p class="op-uc-p">French</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Activity #12</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Aktivität #12</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Activité #12</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Comment #5</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Kommentar #5</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Commentaire #5</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><p class="op-uc-p">Copy link to activity</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Link zur Aktivität kopieren</p></td><td class="op-uc-table--cell"><p class="op-uc-p">Copier le lien vers l'activité</p></td></tr></tbody></table></figure>

(The # notation is language agnostic and doesnt require translation)

**Out of scope**

*   Threading / reply-to-specific-comment funcionality (<mention class="mention" data-id="54709" data-type="work_package" data-text="#54709">#54709</mention>)

*   Ability to mention/reference a specific activity number inline in the text editor (eg typing #activity-5 to create a link)

*   Changes to the Activity tab layout or Primer timline desing