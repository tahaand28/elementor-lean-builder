# Native controls (classic v3 editor)

Common keys as a starting point. Keys vary by version and addon: the live schema wins.
Add `_tablet` / `_mobile` to responsive keys.

## Value shapes
- size: `{"unit":"px","size":24}`
- box: `{"unit":"px","top":"16","right":"24","bottom":"16","left":"24","isLinked":false}`
- gap: `{"unit":"px","column":"24","row":"24","isLinked":true}`
- global: `"__globals__": {"title_color":"globals/colors?id=primary","typography_typography":"globals/typography?id=primary"}`

## Container
- Layout: `container_type` (flex|grid), `content_width` (boxed|full), `boxed_width`, `width`, `min_height`
- Flex: `flex_direction`, `flex_justify_content`, `flex_align_items`, `flex_gap`, `flex_wrap`
- Grid: `grid_columns_grid` (`{"unit":"fr","size":3}`), `grid_gaps`
- Box: `padding`, `margin`, `background_background`, `background_color`, `border_border`, `border_width`, `border_color`, `border_radius`, `box_shadow_box_shadow_type` ("yes"), `box_shadow_box_shadow`
- Other: `overflow`, `position`, `z_index`, `html_tag`, `link`, `sticky`

## Every widget (Advanced tab, note the leading underscore)
`_margin`, `_padding`, `_element_width`, `_element_custom_width`, `_flex_size`, `_flex_align_self`, `_background_background`, `_background_color`, `_border_border`, `_border_width`, `_border_color`, `_border_radius`, `_box_shadow_box_shadow_type`, `_box_shadow_box_shadow`, `_position`, `_z_index`

## Widgets
- heading: `title`, `header_size`, `align`, `title_color`, `typography_*`
- text-editor: `editor`, `align`, `text_color`, `typography_*`, `paragraph_spacing`
- button: `text`, `link`, `align`, `typography_*`, `button_text_color`, `background_color`, `hover_color`, `button_background_hover_color`, `border_*`, `border_radius`, `text_padding`, `selected_icon`, `icon_align`, `icon_indent`
- image: `image`, `image_size`, `align`, `width`, `space` (max width), `height`, `object-fit`, `image_border_radius`
- icon-box / image-box: `title_text`, `description_text`, `position`, `title_color`, `description_color`, `title_typography_*`, `description_typography_*`, plus spacing and size controls from the schema
- icon-list: `icon_list`, `view`, `space_between`, `icon_color`, `icon_size`, `text_color`, `icon_typography_*`

## Typography group
`typography_typography: "custom"`, `typography_font_family`, `typography_font_size`, `typography_font_weight`, `typography_line_height`, `typography_letter_spacing`
