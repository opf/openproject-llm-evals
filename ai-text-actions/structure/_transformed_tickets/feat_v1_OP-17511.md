In the group management UI, the wording right now is pretty confusing for admins. Seeing "new project" and "new user" makes it sound like you're actually creating brand new projects or users, instead of just adding them to the group.

To make things clearer, we should change the titles in the group management tabs:
- "New project" -> "Add group to project"
- "New user" -> "Add user to group"

Looking at the current UI, there are a few flaws here:

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/732290/content">

- "New Project" makes you think you're creating a new project, when really you're only adding the group to a project.
- Also, the blankslate says "there are currently no projects part of this group", which is off semantically—the group is added to the project, not the other way around (no one would say "hey has the UI refactoring project already been added to the developers group?").

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/732293/content">

- "New user" implies that a new user would be created.

Still need to look into translation considerations (TODO).