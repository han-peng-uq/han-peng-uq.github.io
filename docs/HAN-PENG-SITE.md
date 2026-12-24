# Han Peng academic website

This site uses the official [al-folio v1.x starter](https://github.com/alshedivat/al-folio) and its pinned Jekyll gems. The home page introduces Han Peng, Research explains the four research areas, and Publications links to individual journal articles.

## Local preview

Use Ruby 3.4 with its development tools, Bundler 4.0.6, Node.js, and Git. On Windows, RubyInstaller with Devkit supplies the native compiler required by the bundle. Run from the project directory.

```shell
gem install bundler -v 4.0.6
bundle install
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

Open [http://127.0.0.1:4000/al-folio/](http://127.0.0.1:4000/al-folio/). The pathname comes from `baseurl` in `_config.yml`. Use `bundle exec jekyll build` to regenerate the static output. For formatting and starter checks, run `npm ci`, `npm run lint:prettier`, and `npm run lint:style-contract`.

## Updating publications and research

- Add one Markdown record to `_papers/` for each published article. Copy an existing record and verify the exact title, author order, venue, issue date, DOI, and volume or page data against the publisher. Set a permanent, descriptive permalink under `/publications/`.
- Write a readable paper summary covering the problem, method, and evidence. Add the abstract only when it is licensed for reuse or supplied with permission. The current entries are original summaries based on the published records.
- Set `featured: true` to list a paper on the home page. Use IDs from `_data/research.yml` in the paper's `topics` array to link it to the appropriate research areas. A build hook derives the bibliography used by al-folio’s native publication list from these records. Individual pages, citation tags, scholarly structured data, and the BibTeX export use the same source.
- When a version can be shared, save a searchable PDF under `assets/pdf/` and set `pdf: /assets/pdf/your-file.pdf`. The associated paper page adds a visible full-text link and an absolute `citation_pdf_url`. Verify that the title and authors are easily recognizable in the PDF. Link to the DOI and repository records for other versions when appropriate.
- Edit the home copy in `_pages/about.md` and the topic descriptions in `_data/research.yml`. Update the public affiliation and any identity links against the lab or other first-party profile. Add a confirmed ORCID or Scholar profile only when its identity has been established.

The home page uses al-folio’s native `about` layout. Research, publications, and individual papers use the gem’s native `page` layout. To add a personal photo, place it in `assets/img/` and set `align: right` and `image: your-photo.jpg` under `profile` in the home page front matter. The site’s `_plugins/academic_metadata.rb` adds the citation tags and structured data using `_academic_includes/academic-metadata.liquid`.

## Search setup after Han Peng approves publication

1. Set `url` to the final HTTPS origin and `baseurl` to the actual path, or `""` at a domain root. Set `academic_indexing: true` for the approved public build. Rebuild and verify that canonical URLs, Open Graph URLs, JSON-LD IDs, and the XML sitemap use that origin.
2. Verify that the host serves `robots.txt` at the domain root. For a subpath deployment, configure the host-level file to list the actual sitemap URL. Ensure Googlebot and OAI-SearchBot can reach the intended pages. Review training-crawler policy independently.
3. Inspect the live homepage and article pages with Google Search Console and submit the sitemap. Use [Google Scholar's inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html) for the approved full-text or author-manuscript workflow and verify crawler-accessible PDFs where available.
4. Check that answers can cite the exact paper title and DOI from the visible page. Track organic discovery through Search Console and periodically check whether ChatGPT Search and other research agents cite the correct DOI or canonical landing page. Discovery depends on those services' indexing and retrieval.

The local preview disallows crawling and emits `noindex, nofollow` via the shared academic layout. The site's SEO and GEO design follows [Google's generative search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots). The baseline prioritizes ordinary HTML links, visible research descriptions, and machine-readable citations.

## Source records

- [HKUST AIR Laboratory team](https://cejize.people.ust.hk/team/)
- [Structural Safety 121, article 102709](https://doi.org/10.1016/j.strusafe.2026.102709)
- [Earthquake Engineering & Structural Dynamics 55(3), 721–742](https://doi.org/10.1002/eqe.70112)
- [Reliability Engineering & System Safety 257, article 110806](https://doi.org/10.1016/j.ress.2025.110806)
- [ASCE-ASME journal, volume 11, issue 2](https://doi.org/10.1061/AJRUA6.RUENG-1497)
