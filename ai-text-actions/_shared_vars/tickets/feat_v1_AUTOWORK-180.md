#### Acceptance criteria

Update the Project selector dialog such that:

*   Use the &#x27;XLarge&#x27; variant.

    *   _\[open\] Possibly thee side-sheet, to be explored in Figma._

*   Extend the FilterableTreeView component such that there is a Filter slot to the right of the search filter input

    *   This behaves the same as as the Backlogs selector in the Backlogs module:

        *   On click, it shows a SelectPanel component similar to the backlog select as implemented in&nbsp;<mention class="mention" data-id="73611" data-type="work_package" data-text="##AGILE-176" data-display-id="AGILE-176">##AGILE-176</mention>

            *   When nothing is selected, it filters to show all variants and the label says &quot;All variants&quot;

            *   When items are selected, it filters to show only those and the label says &quot;Variants&quot; with a counter with the number of variants selected

    *   This is an optional slot

*   Show the &quot;Include sub-items&quot; checkbox

    *   _Note: This will select all sub-items, even if they are filtered out. This is correct behaviour._

*   Outside of the FilterableTreeView, in the footer of the modal:

    *   These use the component [Check All with custom buttons](https://qa.openproject-edge.com/lookbook/inspect/OpenProject/Common/check_all/with_custom_buttons?_display=%257B%257D).

    *   Option labels: &quot;Select all&quot; | &quot;Unselect All&quot;

    *   These only act upon the filtered options

*   The primary button on the dialog &quot;Add&quot; has a counter that shows how many _new_ projects are selected to be added; projects that were already on the list (and are therefore disabled) will not go towards the count.

    *   _Note to devs: Pavel implemented something like this already for the Jira Migrator. Please consult him so we use the same approach._


#### Places the component can be used

Once ready, this component can be used to replace project selection in a number of other places:

*   Administration → Custom fields → {A custom field} → Projects tab

*   Administration → Projects → Project attributes → {A project attributes} → Projects tab

*   Administration → Files → External file storages → {A file storage} → Projects tab

*   ...


#### Mockups

**Clicking on &quot;All variants&quot; to filter to show just two variants, but I haven&#x27;t clicked on &#x27;Apply&#x27; yet:**

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/924097/content">

**Once I click on &#x27;Apply&#x27;, it only shows projects with the variants I selected:**

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/924099/content">