# frozen_string_literal: true

require "fileutils"

# Derive the native Scholar bibliography from the same records used by paper pages.
Jekyll::Hooks.register :site, :post_read do |site|
  source = site.in_source_dir(site.config.fetch("scholar").fetch("source"))
  path = File.join(source, "papers.bib")
  payload = site.site_payload
  template = <<~LIQUID
    {% assign papers = site.papers | sort: 'published_on' | reverse %}
    {% for paper in papers %}
      {% include paper-bibtex.liquid paper=paper for_scholar=true %}
    {% endfor %}
  LIQUID
  bibliography = site.liquid_renderer.file(path).parse(template).render!(
    payload, registers: { site: site }
  )
  FileUtils.mkdir_p(source)
  File.write(path, bibliography, encoding: "UTF-8") unless File.file?(path) && File.read(path, encoding: "UTF-8") == bibliography
end