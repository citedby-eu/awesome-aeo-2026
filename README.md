# awesome-aeo-2026

Free, checked resources for making a website readable by AI answers (ChatGPT, Claude, Perplexity, Gemini, Google AI features) and by classic search. English first, with sections in **Español, Français, Deutsch and Nederlands**.

Every link was checked on **8 December 2026** with `scripts/check_links.py`. W3C and EUR-Lex refuse some scripted clients (HTTP 403 or a bot check) but open in a browser; the W3C pages returned 200 to `curl`. Nothing here promises a mention or a ranking: nobody controls what an assistant shows. These are the sources that tell you what the crawlers do and how to stay readable.

Maintained by [CitedBy](https://citedby.eu/?utm_source=github&utm_medium=referral&utm_campaign=citedbycheck_202612&utm_content=awesome_01). Our own entries are marked *(CitedBy)*. Add yours: see [CONTRIBUTING.md](CONTRIBUTING.md).

**Contents:** [Start here](#start-here-60-seconds) · [Crawler documentation](#crawler-documentation-from-the-vendors) · [Standards](#standards-and-protocols) · [Structured data](#structured-data) · [Open-source tools](#open-source-tools) · [Data and research](#data-and-research) · [Accessibility and the EAA](#accessibility-and-the-european-accessibility-act) · [Español](#español) · [Français](#français) · [Deutsch](#deutsch) · [Nederlands](#nederlands)

## Start here (60 seconds)
1. Open `yoursite.com/robots.txt`. Look for the search bots: `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, `Googlebot`, `Bingbot`. A `Disallow: /` for any of them means that engine cannot fetch your page when someone asks about you.
2. View source on your home page. If your text is not in it, a crawler that does not run JavaScript may not see it.
3. Run a free check on your own site: `npx github:citedby-eu/citedby-check yoursite.com` ([citedby-check](https://github.com/citedby-eu/citedby-check), a CLI and GitHub Action), or give the [ai-search-skills](https://github.com/citedby-eu/ai-search-skills) to your coding agent (`npx skills add citedby-eu/ai-search-skills`). Both MIT, no account.

## Crawler documentation (from the vendors)
- [Overview of OpenAI crawlers](https://platform.openai.com/docs/bots): `OAI-SearchBot`, `GPTBot` and `ChatGPT-User` do different jobs.
- [OpenAI search bot IP ranges](https://openai.com/searchbot.json) and [GPTBot IP ranges](https://openai.com/gptbot.json): to verify a hit in your server log is real.
- [Does Anthropic crawl data from the web, and how can site owners block the crawler](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler): `ClaudeBot`, `Claude-User`, `Claude-SearchBot`.
- [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers): `PerplexityBot` and `Perplexity-User`.
- [Google crawler (user agent) overview](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers): including `Google-Extended`.
- [Google's guide to optimizing for generative AI features on Google](https://developers.google.com/search/docs/appearance/ai-features): the official word on AI Overviews and AI Mode.
- [Bing Webmaster Tools](https://www.bing.com/webmasters/about): Bing feeds several assistants' search.

## Standards and protocols
- [RFC 9309, Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309): why a bot with its own group ignores the `*` group.
- [llms.txt, v2.1](https://llmstxt.org/): the proposal. Optional.
- [Does llms.txt work? What the data says](https://citedby.eu/blog/does-llms-txt-work) *(CitedBy)*: our read of the evidence, with the date.
- [robots.txt for AI bots: allow or block ChatGPT, Claude](https://citedby.eu/bots) *(CitedBy)*: a one-page guide with copy-paste groups.

## Structured data
- [Intro to how structured data markup works](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) (Google).
- [Structured data that Google Search supports](https://developers.google.com/search/docs/appearance/structured-data/search-gallery): check the gallery before you promise a rich result; some types have been retired.
- [Getting started with schema.org](https://schema.org/docs/gs.html).

## Open-source tools
- [OpenAEO](https://github.com/wespreadjam/openaeo) by Jam (MIT): an agent skill that finds what buyers ask AI, which competitors get recommended and what AI gets wrong. Method credit to them.
- [ai-search-skills](https://github.com/citedby-eu/ai-search-skills) *(CitedBy, MIT)*: eight agent skills with stdlib scripts: crawler access with a verdict per bot, llms.txt, JSON-LD, citation probe and gap, brand-answer audit, and an EAA quick scan.
- [citedby-check](https://github.com/citedby-eu/citedby-check) *(CitedBy, MIT)*: one command or GitHub Action that reads your site the way a crawler without JavaScript does.
- [axe-core](https://github.com/dequelabs/axe-core): the accessibility rules engine behind most automated WCAG tools.
- [Akii: SEO & AI Search Optimizer](https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer): MIT-licensed Claude Code plugin for site audits, structured data and AI-search readiness checks (Akii Technologies, vendor).

## Data and research
- [EU AI-Access Index: AI crawler permissions in Europe](https://citedby.eu/data/ai-access-index) *(CitedBy)*: how European sites set robots.txt for AI bots, with the method on the page.
- [GEO vs AEO vs SEO: what differs, what you need](https://citedby.eu/blog/geo-vs-aeo-vs-seo) *(CitedBy)*.

## Accessibility and the European Accessibility Act
Since 28 June 2025 the EAA applies to online shops that sell to consumers in the EU.
- [Directive (EU) 2019/882, European Accessibility Act](https://eur-lex.europa.eu/eli/dir/2019/882/oj): the law (EUR-Lex shows a bot check to scripts; it opens in a browser).
- [European Accessibility Act, European Commission](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en).
- [WCAG 2.1](https://www.w3.org/TR/WCAG21/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (W3C).
- [EN 301 549 (ETSI)](https://www.etsi.org/deliver/etsi_en/301500_301599/301549/03.02.01_60/en_301549v030201p.pdf): the European standard the EAA points to.
- [EAA accessibility audit for online shops](https://citedby.eu/eaa?utm_source=github&utm_medium=referral&utm_campaign=citedbycheck_202612&utm_content=awesome_02) *(CitedBy)*: every finding with its fix.

---

## Español
- [Guía de Google sobre la optimización para las funciones de IA generativa](https://developers.google.com/search/docs/appearance/ai-features?hl=es) (Google).
- [Introducción a los archivos robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro?hl=es) (Google).
- [Introducción al marcado de datos estructurados](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data?hl=es) (Google).
- [Directiva (UE) 2019/882, Ley Europea de Accesibilidad](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32019L0882) (EUR-Lex, español).
- [WCAG 2.1 y sus traducciones](https://www.w3.org/WAI/standards-guidelines/wcag/translations/) (W3C): la lista oficial de traducciones.
- [Accesibilidad en el sector público, PAe](https://administracionelectronica.gob.es/pae_Home/pae_Estrategias/pae_Accesibilidad.html).
- [robots.txt para rastreadores de IA: permitir o bloquear](https://citedby.eu/es/bots) *(CitedBy)*.
- [CitedBy en español](https://citedby.eu/es) *(CitedBy)*.

## Français
- [Guide Google pour optimiser les fonctionnalités d'IA générative](https://developers.google.com/search/docs/appearance/ai-features?hl=fr) (Google).
- [Présentation du fichier robots.txt et guide](https://developers.google.com/search/docs/crawling-indexing/robots/intro?hl=fr) (Google).
- [Présentation du balisage de données structurées](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data?hl=fr) (Google).
- [Directive (UE) 2019/882, Acte européen sur l'accessibilité](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32019L0882) (EUR-Lex, français).
- [RGAA, Référentiel général d'amélioration de l'accessibilité](https://accessibilite.numerique.gouv.fr/).
- [WCAG 2.1 en français](https://www.w3.org/Translations/WCAG21-fr/) (traduction W3C).
- [CitedBy en français](https://citedby.eu/fr) *(CitedBy)*.

## Deutsch
- [Leitfaden von Google zur Optimierung für generative KI-Funktionen](https://developers.google.com/search/docs/appearance/ai-features?hl=de) (Google).
- [Einführung und Leitfaden zu robots.txt-Dateien](https://developers.google.com/search/docs/crawling-indexing/robots/intro?hl=de) (Google).
- [Einführung in Markup für strukturierte Daten](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data?hl=de) (Google).
- [Richtlinie (EU) 2019/882, Europäischer Rechtsakt zur Barrierefreiheit](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32019L0882) (EUR-Lex, Deutsch).
- [Barrierefreiheitsstärkungsgesetz (BFSG)](https://www.gesetze-im-internet.de/bfsg/): das deutsche Umsetzungsgesetz.
- [Bundesfachstelle Barrierefreiheit: BFSG](https://www.bundesfachstelle-barrierefreiheit.de/DE/Fachwissen/Produkte-und-Dienstleistungen/Barrierefreiheitsstaerkungsgesetz/barrierefreiheitsstaerkungsgesetz_node.html).
- [CitedBy auf Deutsch](https://citedby.eu/de) *(CitedBy)*.

## Nederlands
- [Richtlijn (EU) 2019/882, Europese toegankelijkheidswet](https://eur-lex.europa.eu/legal-content/NL/TXT/?uri=CELEX:32019L0882) (EUR-Lex, Nederlands).
- [WCAG 2.1 in het Nederlands](https://www.w3.org/Translations/WCAG21-nl/) (vertaling W3C).
- [Digitoegankelijk](https://www.digitoegankelijk.nl/): digitale toegankelijkheid in Nederland.
- [CitedBy in het Nederlands](https://citedby.eu/nl) *(CitedBy)*.
- Google's robots.txt- en AI-gidsen zijn niet in het Nederlands beschikbaar; gebruik de [Engelse versie](https://developers.google.com/search/docs/appearance/ai-features).

---

## How an entry gets in
Official vendor documentation, a standard, a law, or an open-source tool with a licence file. Opinion posts only with a dated, checkable source. No paid placements. Details in [CONTRIBUTING.md](CONTRIBUTING.md).

Licence: [CC0 1.0](LICENSE).
