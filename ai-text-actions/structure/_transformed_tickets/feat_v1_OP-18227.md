We need to let a project initiation requester export the values from their initiation form wizard. That way they can submit their project idea to portfolio managers and archive the request.

How to trigger & permissions:
- Add a menu button in the project overview so it can be exported at any time—only show/allow this if the project creation wizard (`/projects/<project name>/settings/creation_wizard`) is activated for the project and the "Project initiation" feature flag (`/admin/settings/experimental/`) is enabled.
- Exporting user has to have the `export_projects` permission.

What actually gets exported:
- Export the labels and values from the project initiation request wizard for all project attributes and sections that are enabled for the project AND enabled for the project creation wizard (at least `/projects/<project name>/settings/creation_wizard?tab=attributes`).
- Use the user-selected name for the artifact.

Layout & formatting thoughts:
- Cover page:
  - Wizard name with a full-width border top and bottom (plus the status badge if available)
  - Project name in teal (`#008080`)
  - At the bottom in bold: App name, Date+Time
  - <img class="image_resized op-uc-image op-uc-image_inline" style="width:233px;" src="/api/v3/attachments/916684/content">
- Pages:
  - Subtitle (above the title): PIR name in teal (`#008080`)
  - Status badge goes behind the subtitle—pull it from the work package linked in the `project_creation_wizard_artifact_work_package_id` project internal settings, or fall back to the status from `project_creation_wizard_status_when_submitted_id` project internal settings if that work package doesn't exist. If both are unset, leave it out.
  - Page title: project name
  - Section headers: teal (`#008080`)
  - Page footer: Left = PIR name, Center = Project name, Right = Page number (x/y)

Out of scope for now:
- Design refinement will be handled in a follow-up: <mention class="mention" data-id="69137" data-type="work_package" data-text="###69137">###69137</mention>
- Filename pattern is defined separately in <mention class="mention" data-id="69426" data-type="work_package" data-text="###69426">###69426</mention>