Okay, so we need to update the Project selector dialog. First off, it should use the 'XLarge' variant — though there's still an open question on whether we might want to use the side-sheet instead, which needs to be explored in Figma.

For the FilterableTreeView component, we need to extend it so there's an optional Filter slot to the right of the search filter input. It should behave just like the Backlogs selector in the Backlogs module: when you click it, it opens a SelectPanel component similar to the backlog select implemented in <mention class="mention" data-id="73611" data-type="work_package" data-text="##AGILE-176" data-display-id="AGILE-176">##AGILE-176</mention>. When nothing is selected, it filters to show all variants and the label reads "All variants". When items are selected, it filters down to only those and the label switches to "Variants" with a counter showing the number of selected variants.

We also need to show the "Include sub-items" checkbox. Just a note here: checking this will select all sub-items, even if they're currently filtered out, and that's the expected/correct behavior.

Down in the modal footer (outside of FilterableTreeView), we should add "Select all" | "Unselect All" option labels using the [Check All with custom buttons](https://qa.openproject-edge.com/lookbook/inspect/OpenProject/Common/check_all/with_custom_buttons?_display=%257B%257D) component, and those should only act on the filtered options.

Oh, and the primary "Add" button on the dialog needs a counter showing how many *new* projects are selected to be added — any projects already on the list (which are disabled) shouldn't count toward that number. Note to devs: Pavel already built something like this for the Jira Migrator, so please check in with him so we follow the same approach.

Once this component is ready, we can reuse it to replace project selection in a bunch of other spots too:
- Administration → Custom fields → {A custom field} → Projects tab
- Administration → Projects → Project attributes → {A project attributes} → Projects tab
- Administration → Files → External file storages → {A file storage} → Projects tab
- ...and so on.

Here are the mockups for how the filtering should look:

Clicking on "All variants" to filter to show just two variants, before clicking 'Apply':

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/924097/content">

And then once I click 'Apply', it only shows projects with the variants I selected:

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/924099/content">