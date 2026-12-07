**As** a project initiation requester
**I want to** export the values of the wizard for my initiation form
**so that** it helps me submit my project idea to the portfolio mangers and archives the request.

**Acceptance criteria**

*   The labels and values of the project initiation request wizard are exported for all project attributes and sections

    *   which are enabled for the project

    *   which are enabled for the project creation wizard at least`/projects/<project name>/settings/creation_wizard?tab=attributes`

*   Section header is in color teal (#008080)

*   Page title: project name

*   Page subtitle (above title): PIR name n color teal (#008080)

*   A status badge is added behind the subtitle. Either

    *   the work package linked in `project_creation_wizard_artifact_work_package_id` project internal settings

    *   or the status from `project_creation_wizard_status_when_submitted_id` project internal settings, if the work package does not exist

    *   or not if both values are unset

*   A menu button in the project overview to export it at any time&nbsp;
    if the project creation wizard `/projects/<project name>/settings/creation_wizard` is activated for the project
    and the feature flag &quot;Project initiation&quot; `/admin/settings/experimental/` is enabled

*   Use the user-selected name for the artifact

*   cover page

    *   Wizard name with a full width border top and bottom (with status badge if available)

    *   Project name in color teal (#008080)

    *   At the bottom in bold: App name, Date+Time

    *   <img class="image_resized op-uc-image op-uc-image_inline" style="width:233px;" src="/api/v3/attachments/916684/content">

*   Page footer:

    *   Left: PIR name

    *   Center: Project name

    *   Right: Page number (x/y)


**Permissions and visibility considerations**

*   Exporting user needs to have the `export_projects` permission


**Out of scope**

*   Design refinement will be done in follow-up <mention class="mention" data-id="69137" data-type="work_package" data-text="###69137">###69137</mention>

*   Filename pattern is defined in <mention class="mention" data-id="69426" data-type="work_package" data-text="###69426">###69426</mention>