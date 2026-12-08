Need to make sure users can include long text custom fields in their work package descriptions and actually have that info show up when exporting.

Here are some examples of the long text field / description macros we're dealing with:

```text
workPackageValue:description
projectValue:description
projectValue:"Name of long text custom attribute"
workPackageValue:"Name of long text custom field"
```

Right now, this is what happens:

<figure class="table op-uc-figure_align-center op-uc-figure"><table class="op-uc-table"><tbody><tr class="op-uc-table--row"><td class="op-uc-table--cell"><figure class="image image_resized op-uc-figure" style="width:368px;"><div class="op-uc-figure--content"><img class="op-uc-image" src="/api/v3/attachments/798612/content"></div><figcaption class="op-uc-figure--description">Input</figcaption></figure><p class="op-uc-p">Where "RichText" is the name of a long text custom field/long text project attribute</p></td></tr><tr class="op-uc-table--row"><td class="op-uc-table--cell"><figure class="image image_resized op-uc-figure" style="width:586px;"><div class="op-uc-figure--content"><img class="op-uc-image" src="/api/v3/attachments/798613/content"></div><figcaption class="op-uc-figure--description">PDF</figcaption></figure></td></tr></tbody></table></figure>

What needs to happen:
- When custom long text fields and descriptions are referenced by a value macro, they should be included in exports — specifically Meetings, Single Work package exports / Work package list "report", and Project list.
- Placing the macro at the start of a line (like in the screenshot above) should be fully supported.
- If someone puts the macro in the middle of a line and what it expands to has Markdown structures like lists, the PDF should put the replacement on its own line. E.g., `This is a macro:projectValue:RichtText` should render in the PDF as:
  `This is a macro:`
  `* List item`
  `* List item`
- For nested positions (like inside **table cells**), macros only work if the long text just has basic text formatting — NO images, tables, lists, etc. If it does have those, just output `"Nested rich text embedding currently not supported in export"` instead.

Some technical context on the nesting limitation: "Non-nested" just means macros like `workPackageValue:richtextfield` or `projectValue:richtextfield` aren't placed inside other formatting like tables, quotes, lists, etc. Since _long text fields_ can contain all of those formatting structures themselves (and even other rich text macros), the PDF ruby gem doesn't fully support it. So nested long text field macros with tables, images, etc. are out of scope here.

Permissions and visibility don't need any changes — just handle it the same way as other custom fields.

Also note for docs: [Documentation is updated](https://community.openproject.org/projects/openproject/work_packages/68540/activity#comment-1478928).