We need to make view filters way more flexible so users can create much more versatile views.

Right now, filtering is pretty restrictive: you only get one instance of each filter type, all linked together with _AND_ logic—for example, `Filter = "type=TASK _AND_ status=TODO _AND_ Assignee=(empty)"`. Value lists do already support _OR_ logic like `type=(TASK OR STORY)`, which helps, but users really need to be able to build flexible filter formulas like `Filter = "type=TASK _AND_ ( (status=TODO _AND_ Assignee=empty) _OR_ (status=DOING _AND_ End-date=past) )"`.

Key things that need to be possible:
- Using both _AND_ and _OR_ logical operators between filter terms.
- Using any filter type multiple times (e.g., status, assignee, etc.).
- Creating hierarchical conditions—meaning `A and (B or C)` instead of `(A and B) or (A and C)`. If full hierarchy turns out to be too complex or heavy to implement, a single sub-level of logical groups might be enough (like `(sub-group) or (sub-group) or (sub-group)...`).

On the technical/UI side, since the current setup is just a single logical group connected by _AND_, a simple and user-friendly approach would be adding an `Add filter group` button to spin up new groups. By default, the filter view would look basically like what we already have, just with this new button. When you create a new filter group, it would just add a new sub-division with the exact same layout as the existing one.

Here's an example of how single sub-level logical groups could look:&nbsp;

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/358434/content">

And an example for multiple sub-level logical groups (by putting `+ Add filter group` inside the groups):

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/358443/content">

For permissions and visibility, this should be available to anyone who has modification rights for views.