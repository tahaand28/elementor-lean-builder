# Connecting tools: Easy MCP AI and Novamira

First list the tools the connected server really has. Do not assume names.

## Easy MCP AI (ability-style tools)
If tools such as `elementor/get-widget-schema` or `list widget schemas` exist, use them for every widget before writing its settings.

## Novamira (PHP execution, no Elementor API assumed)
Read the schema from Elementor itself:

```php
$type = 'button'; // widget name, or 'container'
$p = \Elementor\Plugin::$instance;
$el = $type === 'container'
    ? $p->elements_manager->get_element_types('container')
    : $p->widgets_manager->get_widget_types($type);
$out = [];
foreach ($el->get_controls() as $id => $c) {
    if (in_array($c['type'], ['section', 'tab', 'tabs'], true)) continue;
    $out[$id] = ['type' => $c['type'], 'label' => $c['label'] ?? '', 'options' => array_keys($c['options'] ?? [])];
}
echo wp_json_encode($out);
```

Filter the output by keyword (color, typography, border, padding) to keep it short.

Save through Elementor, not by writing post meta, so CSS and caches are rebuilt:

```php
$doc = \Elementor\Plugin::$instance->documents->get($post_id);
$doc->save(['elements' => $elements]);
\Elementor\Plugin::$instance->files_manager->clear_cache();
```

Back up `_elementor_data` (duplicate the page or template) before saving.
