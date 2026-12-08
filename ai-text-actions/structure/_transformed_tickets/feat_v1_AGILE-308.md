We need to rework the existing burndown graph so agile users have something easy to understand and can quickly grasp sprint progress.

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/923223/content">

Here is what needs to go into it:
- **Axes & dates:**
  - Y-axis: sum of story points (keep in mind this unit needs to be flexible later — see <mention class="mention" data-id="74098" data-type="work_package" data-text="###AGILE-198" data-display-id="AGILE-198">###AGILE-198</mention>).
  - X-axis: the days between the sprint start and finish date. Open question: what date format should we use to stay consistent with the Dashboard charts?
  - Start and finish dates of the graph are determined as specified in <mention class="mention" data-id="78631" data-type="work_package" data-text="###AGILE-399" data-display-id="AGILE-399">###AGILE-399</mention>.
- **Three data series:**
  1. **"Remaining story points"** (actual reduction of work):
     - Sum of story points per hour for work packages in the project associated with the sprint that aren't closed (according to the project's backlogs settings).
     - The story point value used for a work package is whatever its value is at the end of each hour (in the user's local time), or the current time, whichever is earlier.
     - Stops at the current date if that's earlier than the sprint's finish date.
  2. **"Guideline"** (ideal reduction of work):
     - Starts at the sum of story points on the sprint's start date and finishes at 0 on the planned finish date, declining at a constant rate. No reduction on non-working days since no work is expected then.
     - Adding/removing work packages or changing their story points after the sprint start date shouldn't change the Guideline dataset.
     - If the sprint runs longer than anticipated (e.g., complete button isn't pressed after the finish date), Guideline still points to the planned date because that's what was planned.
  3. **"Remaining story points (projection)"**:
     - Works like Guideline, except it starts where "Remaining story points" ends and drops in a straight line to 0 (only pausing reduction on non-working days).
     - Only show this if the sprint is ongoing (started, not finished) and the current time hasn't passed the planned end of the sprint.
- **Visuals & interactions:**
  - Display non-working days as a gray bar with lower opacity (need to check if it's implementable this way).
  - Chart.js can display specific data points on hover so users see the number whenever the value changes. Open question: what should we include here—just the number, or also links and IDs to the WPs?
- **Blankslate:**
  - Show a blankslate instead of the graph [(mockup link)](https://www.figma.com/design/owpxg3fdqZONIGL6SBSG8M/Agile--Sprint-reports?node-id=2454-19983&t=mOl1xRIFT1sxRayJ-1) when:
    - The sprint doesn't have a start and end date (if the user has the "create sprint" permission, include the ability to set the date right in the blankslate).
    - The current date is before the sprint's start date.
    - No work package has had any story points set at any point during the sprint's interval.
- **Visibility / Permissions:**
  - Anyone who can see the sprint and enter the report can see the graph.
- **Out of scope:**
  - A change in the backlogs setting for the statuses considered closed affecting the whole graph.

Reminder: set the **To be informed/consulted teams** field to include all teams that need to be informed about these changes.