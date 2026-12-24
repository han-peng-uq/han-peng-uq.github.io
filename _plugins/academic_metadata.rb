# frozen_string_literal: true

# Keep academic metadata independent of the al-folio layout and styles.
Jekyll::Hooks.register [:pages, :documents], :post_render do |entry|
  next unless entry.output&.include?("</head>")

  site = entry.site
  path = site.in_source_dir(site.config.fetch("includes_dir"), "academic-metadata.liquid")
  payload = site.site_payload
  payload["page"] = entry.to_liquid
  metadata = site.liquid_renderer.file(path).parse(File.read(path, encoding: "UTF-8")).render!(
    payload,
    registers: { site: site, page: payload["page"] }
  )
  entry.output = entry.output.sub("</head>") { "#{metadata.strip}\n</head>" }
end