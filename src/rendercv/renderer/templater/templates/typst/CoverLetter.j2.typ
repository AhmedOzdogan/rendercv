#set document(author: "{{ cv._plain_name }}", title: "{{ cv._plain_name }} - Cover Letter")
#set page(
  paper: "{{ design.page.size }}",
  margin: (
    top: {{ design.page.top_margin }},
    bottom: {{ design.page.bottom_margin }},
    left: {{ design.page.left_margin }},
    right: {{ design.page.right_margin }},
  ),
)
#set text(
  font: "{{ design.typography.font_family.body }}",
  size: {{ design.typography.font_size.body }},
  fill: {{ design.colors.body.as_rgb() }},
  lang: "{{ locale.language_iso_639_1 }}",
)
#set par(
  leading: {{ design.typography.line_spacing }},
  spacing: {{ design.typography.line_spacing }} + 1em,
  justify: {{ (design.typography.alignment != "left")|lower }},
)
#show link: set text(fill: {{ design.colors.connections.as_rgb() }})

#grid(
  columns: (1fr, auto),
  align: (left + top, right + top),
  stack(
    spacing: 0.6em,
    text(
      font: "{{ design.typography.font_family.name }}",
      size: {{ design.typography.font_size.name }},
      fill: {{ design.colors.name.as_rgb() }},
    )[{{ cv.name }}],
{% if cover_letter.headline %}
    text(
      font: "{{ design.typography.font_family.headline }}",
      size: {{ design.typography.font_size.headline }},
      fill: {{ design.colors.headline.as_rgb() }},
    )[{{ cover_letter.headline }}],
{% endif %}
  ),
  text(
    font: "{{ design.typography.font_family.connections }}",
    size: {{ design.typography.font_size.connections }},
    fill: {{ design.colors.connections.as_rgb() }},
  )[
{% for connection in cover_letter_connections %}
    {{ connection }} \
{% endfor %}
  ],
)

#v(0.4em)
#line(length: 100%, stroke: 0.8pt + {{ design.colors.name.as_rgb() }})
#align(right)[*{{ cover_letter_date }}*]
#v(0.6em)

{{ cover_letter.salutation }}

{% for paragraph in cover_letter.body %}
{{ paragraph }}

{% endfor %}
{{ cover_letter.closing }}

{{ cover_letter.signature }}
