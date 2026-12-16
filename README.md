# ALT Radar Japan — portable web frontend
Static HTML + JSON, no paid runtime, database, dependency or AI agent required. Serve the directory over HTTPS or a static web server. On GitHub Pages use the repository root as the publishing source. The public dataset contains recruitment records only; saved jobs and compare selections remain in local browser storage. Do not commit private notes or credentials.

`jobs.json` is the replaceable data file. Each record has a stable employer/role/cycle ID, bilingual employer name, prefecture, status, dates, compensation, compatibility, source links and provenance notes. `asOf` is the research index date, not a claim of a fresh source crawl. Automated research must update the JSON by stable ID, retain sources and history, validate the result, then publish the changed file. A daily refresh has not been connected; this site never claims it has run. Direct source links are real URLs imported from the research index; remote availability is not guaranteed.

Independent reconstruction based on the existing ALT Radar index and Replit requirements, not an export of Replit source. No private user data included.

Run merge_updates.py to merge reviewed updates, retain sources and store changed record history. This is an import/update helper, not an automatic crawler. Browser UI tests used a simulated data fetch and storage because this environment blocks web-server navigation. Live hosting and actual remote link accessibility remain unverified.
