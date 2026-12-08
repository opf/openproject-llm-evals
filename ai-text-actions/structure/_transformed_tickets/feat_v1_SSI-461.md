Right now whiteboards in the Files tab just show up with a blank document icon, which makes it annoying when you're scanning for them—as a product manager I want to see the proper whiteboard icon (`op-whiteboards`) there so I can recognize them faster. This should apply to all users using the Files tab.

Here's what it looks like currently (blank document):
<img class="image_resized op-uc-image op-uc-image_inline" style="width:378px;" src="/api/v3/attachments/920482/content" alt="">

Technical stuff / pointers:
- The mimetype is `application/vnd.excalidraw`
- Mappings are in `frontend/src/app/shared/components/storages/icons.mapping.ts`
- Icon in Nextcloud: https://nextcloud.openproject.org/apps/theming/img/core/filetypes/whiteboard.svg
<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/920484/content" alt="">