So here's the thought behind this: for new OpenProject users starting an installation or trial, we want the demo projects configured optimally so they can actually experience the main features and capabilities right away. Specifically, when someone opens an Epic or a User story, they should see its children directly on the work package page—saves them from having to click into the relations tab just to list children or add new ones, and also shows them right away that embedded tables inside a work package page are even a thing.

Main idea: after installation/trial start, "Epic" and "User story" work package types should get a related/embedded table showing their children right at the top of their form configuration.

About Enterprise plan gating (adding related WP tables is an Enterprise feature starting from the Basic plan)—nothing actually needs to change here compared to existing 17.5 behavior:
- With an active Enterprise plan: users can edit the related WP table and add new ones (already 17.5 behavior).
- Without an active Enterprise plan: users can't edit the related WP table or add new tables, *but* the table is still visible on the work package page (already 17.5 behavior). That's totally fine and actually works as a nice teaser for the related work package tables capability.

How the two tables should be configured:

**For Epic:**
- Relation filter: Children
- Name: `User stories and bugs`
- Filters:
  - Type: "User story" or "Bug"
  - ~~Sprint: open or started (current and future sprints)~~ -> scratch that, that filter operator isn't supported for sprints anyway, plus it would cause stories/bugs to disappear over time and give a false impression
  - No status filter (so closed items stay visible)
- Columns: ID, Subject, Status, Assignee, Story points, Sprint
- Sort by:
  1. Status descending (WIP first)
  2. Sprint ascending (current sprint on top for WIP items, then next sprint, next x2 sprint, ..., then no sprint)
  3. Position ascending (keeps the same order as defined in the sprint for non-WIP WPs)
  - (makes sense?)

**For User story:**
- Relation filter: Children
- Name: `Tasks`
- Filters: none
- Columns: ID, Subject, Type, Status, Assignee, Sprint
- Sort by:
  1. status desc (WIP first)
  2. ID asc (older first)
  - (any better suggestion?)

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/921891/content">

Implementation / technical bits to keep in mind:
- Always seed these related WP tables whenever the Scrum demo project is created (during seeding of demo projects).
- Do **not** retroactively add them to already seeded demo projects.
- Table names have to be translatable—use the `t_` prefix in `standard.yml`.
- Group attributes live in `app/models/type/attribute_groups.rb`, and in the DB it's the `attribute_groups` serialized array column on the `types` table.

Out of scope for this:
- Setting the proper Sprint value on items in the Scrum demo project (it still uses the Version field as if Version holds Sprint info).