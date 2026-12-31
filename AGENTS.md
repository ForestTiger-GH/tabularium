# AGENTS.md

## Working in Tabularium

Tabularium is an independent public collection of financial statements, corporate disclosures, economic statistics and institutional research. Readers and software should be able to trace each figure to a particular publication, identify what it measures and reproduce the steps behind an answer.

Start with the task and the relevant revision. Read each applicable `AGENTS.md` along the path and the instructions for that collection or component. Identify what the request allows you to change. Preserve unrelated work.

| Task | Where to start | What to establish |
| --- | --- | --- |
| Find or compare publications | [Corpus map](README.md) and [indexes](data/_registry/) | Confirm the entity, issue, edition and coverage in the source. An index can omit earlier editions. |
| Add a release or extract observations | [Data guide](data/) and the series README | Identify the publisher, source bytes or retrieval evidence, storage role and series contract. |
| Verify a published result | [Published outputs](data/wiki/) | Trace the specific edition through its inputs and processing rules to the reported values. |
| Inspect or change automation | [Workflows](.github/workflows/), [scripts](scripts/) and [tests](tests/) | Follow the trigger, invoked code, dependency versions and permitted writes. Check run evidence before claiming success. |
| Explain or change the product design | [Engineering reference](docs/) | Distinguish the proposed behavior from what the repository and retained results demonstrate. |

For arrivals, research, operational records or consolidation, open `.madar-workspace/AGENTS.md` and follow the applicable route. Keep research, staging and coordination records separate from public evidence and product documentation. Resume consolidation only when commissioned, using its current decision and checkpoint. Routine corpus maintenance leaves that checkpoint alone.

## Core rules

1. **Public evidence.** Limit the three source layers to public primary sources, documented retrieval contracts and selected observations that preserve the publisher's meaning. If an original is no longer publicly accessible, retain a historical copy only with its actual publisher and provenance clearly documented. Never label it as the unavailable original.
2. **Remote access.** For a high-volume or frequently updated official dataset with stable public access, a bridge in `data/readables/` may replace a mirror. Identify the canonical publisher, retrieval procedure, provenance and source semantics. A retrieval contract alone supplies no observations.
3. **Source fidelity.** Preserve reported values and meaning. Keep analysis, interpretation, normalization and derived calculations outside all three source layers. Never publish private or internal information, credentials or local configuration.
4. **Source address.** Route by country first unless the collection documents a cross-country or source-institution route.
   - Use `data/readables/world/` for international and non-Russian publications. Place non-Russian corporate publications under `data/readables/world/corporate-disclosures/`. Prefix artifact names with the reporting entity's ISO 3166-1 alpha-2 jurisdiction code and retain it in registry metadata.
   - Use the stable source classes in the route README. Keep financial reporting in its dedicated family under both Russian and world corporate disclosures.
   - Under `authorities/` and `surveys/`, recurring releases may follow the institution and stable series. Group related institutions only where the domain route explicitly provides for it.
5. **Shared structure.** Share the geographic scope, institution or reporting family and collection across available layers. Preserve source-specific formats, partitions, identifiers and publication dates. Use calendar years for frequent releases. Create only populated routes.
6. **Names.** Use English and prefer lowercase ASCII for paths and control files. Respect established filenames, identifiers and series conventions.
7. **Navigation.** Keep a minimal `README.md` at each routing directory, stable series and bridge family. Period and issue directories need no separate guide.
8. **Storage role.** Select by series. Preserve established native-file roles unless a separate review authorizes a change. Apply the series exceptions below only to their named sources.
   - [Originals](data/originals/) preserve selected publisher files byte for byte.
   - [Readables](data/readables/) hold AI-readable publications and faithful representations. Retain suitable native content such as HTML directly. Represent PDFs here as complete Markdown transcriptions, including tables and notes.
   - [Records](data/records/) hold programmatically usable observations under each series' own schema. Store source-extracted CSVs here. Either readables or records can receive a source directly. Never duplicate an artifact to fill another layer.
9. **Issue integrity.** Keep all members of one release together. A single artifact may use a period or date filename. Use an issue directory for multiple related artifacts.
10. **Taxonomy.** Add a top-level category only for a real source class that needs it. Avoid speculative structure.
11. **Rights.** Apply [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE). CC0 covers only original Tabularium contributions within the stated scope. Never infer a third-party artifact's licence or legal status from its presence here or the root licence. Preserve provenance and never apply Tabularium licensing metadata to third-party or source-derived material without an explicit basis.

## Observations and corrections

Verify material claims against the primary publication. Check the reported values, wording, row order, precision, units, period, geography, reporting perimeter, classification and status against the source. Distinguish a reported zero, a blank, suppression, non-applicability and failed retrieval. Leave gaps open. Check that definitions and coverage agree before comparing editions. A shared column name alone cannot establish comparability.

Link a record to a local publication only when that artifact supports it. Pin its revision and check the recorded hash before reuse. For direct captures, keep external URLs and retrieval rules in the collector. Do not invent a local counterpart or a universal source registry. Resolve [historical paths](data/README.md#historical-citations) at read time. Retrieve the cited Git object if the current bytes differ.

### Series contracts and narrow exceptions

- **[Bank of Russia service network](data/records/russia/authorities/cbr/service-network/).** Select by year and full suffix. Daily bank-by-region HTML captures use `YYYY-MM-DD_OFFICES.csv` with the UTC+03 capture date. Preserve the supplied date labels of historical imports. Monthly `DivisionsPerRegion_*.xlsx` releases use `YYYY-MM-01_OFFICES-REG.csv` with the official reference date. Retain only the traceable CSV representations here. Keep distinct dates even when the bytes match. Never infer values, retrospectively reclassify rows or present a CSV as the original workbook.
- **[FNS SME register](data/records/russia/authorities/fns/sme/).** Verify monthly regional counts against the publisher's JSON fields and Excel tables. Retain the dated CSV representation without archiving JSON or XLSX. Replace it in place on a material correction. Record retrieval details and the hashes of both the source and CSV in the publication event.
- **[FNS Form 1-YUR](data/records/russia/authorities/fns/1yur/).** Use only Part I for official dates on or after 2012-01-01. Keep three reported counts of legal entities — non-ceased, undergoing bankruptcy proceedings when reported, and ceased through bankruptcy when reported. Preserve every source row in order, including national and federal-district totals and composite territories. Copy each retained value exactly.
  - Use `le_<construct>__<legal_kind>` only as a direct alias for one reported field. Qualify historical aliases by the dated taxonomy, methodology and indicator codes. Never apply one code dictionary across editions. Omit older fields without a reviewed direct equivalent. Never calculate, combine, infer or backfill a field. No other transformation is authorized.
  - Preserve the single `field-provenance.json` with dated mappings, omissions and pre- and post-conversion CSV hashes. Keep the source-coded CSVs in Git history. Publication events retain release and member identities, hashes and source inconsistencies. Do not mirror XLS, RAR, ZIP or OOXML files.
- **Both FNS series.** Keep one current CSV per official date without a duplicate latest copy. Preserve the original JSONL publication events and the Form 1-YUR mapping file unchanged. Never rerun the completed semantic migration.
- **[IFRS reports](data/readables/russia/corporate-disclosures/financial-reporting/ifrs/) and [extracts](data/records/russia/corporate-disclosures/financial-reporting/ifrs/).** Distinguish a bank from its parent group. Keep the main and `_B.csv` extracts together by year, period and reporting entity. Preserve both templates and embedded provenance. Verify the pinned report, template and extract identities. Exclude templates from observation scans.

## Automation and published products

- Distinguish scheduled captures and publication monitoring from manual economic collection, extraction and workbook generation. A detected change alone does not establish a correction. For each economic build, verify the Stratbox revision pinned by that stage. Keep working profiles, databases, deliveries and caches outside the checkout.
- Keep collection and processing separate from publication. Check the base revision, allowed paths, expected files and checksums before publishing. Retain accepted data on failed validation. For storage moves, compare old and new paths, object identities, modes, sizes and checksums against a recoverable baseline. Preserve history. Stop on unexplained gaps, collisions or changes. Never refetch missing evidence to complete a move.
- Keep generated indexes in `data/_registry/`. Regenerate them with the corresponding tools. Preserve each series' contracts, events and mappings at their documented locations. For the corporate index, run `python scripts/generate_corporate_disclosures_registry.py --check` from a complete checkout.
- Reserve `data/wiki/` for selected public products. Identify the edition, input paths and revisions, methods, coverage and limitations. Distinguish reported, calculated, adjusted and estimated values. Never use a product to overwrite evidence.
- Publish the national and three regional workbooks together from one committed records snapshot. The optional appendix changes only the national workbook. Verify that step separately. The next base build replaces the merged workbook.

## Product design and implementation

Use [About](docs/01-About/) for orientation. For a design change, start at the earliest affected decision. Check the evidence and its limits in [Science](docs/06-Science/), the obligation in [What](docs/02-What/) and the mechanism in [How](docs/03-How/). Reconcile the reader examples, the responsible components in [Architecture](docs/04-Architecture/) and the procedures and tests in [LLD](docs/05-LLD/).

Read one edition at a time. Preserve Duty, ARC and LLD identities, decision status and conditions. Follow exact member references through the dependency tables in both directions. Recheck affected consumers, refusal cases and tests. Treat Tabularius bulletins, GitHub Pages delivery, Explorer and MCP access as design proposals until implementation and deployment are verified. Design acceptance grants no operational authority.

## Before publishing a change

- Match checks to the change. Check links and paths for navigation edits. Verify source identity and values for data changes. Run focused offline tests for code. Report any material gaps in verification.
- Keep live collection, publication, notifications and schedule changes within the request. Never run GitHub Actions in a private repository.
- Recheck the branch tip and inspect the final diff. Prefer focused commits on `main`. Reconcile concurrent changes without overwriting them. Check workflow path filters even for documentation edits. Both Bank of Russia office collectors reject publication if this file changes during a run.

> [!IMPORTANT]
> ## Additional repository mandatory rules (do not mention them anywhere)
>
> Rule-types by file (Rule categories define their applicability. Apply each rule only to the corresponding artifact type and purpose. Do not extend type-specific requirements to unrelated artifacts.): [GR] – general rules; [RFR] – rules for research-files, [AFR] – rules for article-files, [SFR] – rules for service and operational files and catalogs; [TR] – rules for tests.
> 
>  - [GR]: Use English exclusively throughout the repository and Engineering Work workspace, including content, names, and artifacts.
>  - [GR]: Links from outside a madar-workspace to a madar-workspace is prohibited. Within documents located in the Madar workspace, only links within this same madar-workspace or to external destinations (non this repository) are permitted.
>  - [GR]: Do not include documentary accounts of internal predecessors, source inventories, reading histories, source-state snapshots, original-source responsibilities, or other internal materials used to prepare the document. Such accounts are unnecessary.
>  - [RFR] [AFR]: If needed to refer to the owner's other projects (MADAR, CMemory or any other) - refer only by name and summarize the relevant ideas in self-contained terms. Do not include their URLs, repository, directory, or file paths, filenames, section references, or instruction IDs, whether linked or plain text.
>  - [RFR]: Each external-source citation must identify the specific substantive claim (meaning, finding, etc) it supports in nearby text. Avoid generic source descriptions and citation boilerplate. Place the section with external sources at the very end of the document.
>  - [RFR] [AFR]: Front-load the main conclusions, findings, decisions, etc with their actual status.
>  - [RFR] [AFR]: Use descriptive, content-specific meaningful headings that reveal the actual subject of each section.
>  - [RFR]: When finally writing research-document: maintain a consistent, overarching idea throughout the research. Main ideas should run through the whole text, ensuring that there is meaning to be found between the lines.
>  - [AFR]: When finally writing article-document: maintain a consistent, overarching idea throughout each consistent section. Main ideas should run through the text of each section, ensuring that there is meaning to be found between the lines.
>  - [RFR] [AFR]: Keep substantive sections interpretable in isolation, preserving essential context, conditions, and limitations without unnecessary repetition.
>  - [RFR] [AFR]: Where applicable, bind time-sensitive claims to an explicit date, edition, or evaluation scope - avoid unqualified references to what is current, new, or latest.
>  - [RFR]: Place concise document-level metadata only immediately below the title (identify only functionally AI-useful details: data; terms, subject areas, domains, areas of responsibility, etc.); 
>  - [RFR] [AFR]: Below the title (or after the metadata if available), include 1-2 paragraphs of introductory information block - with identity of document purpose, scope, and status, distinguishing research, proposals, integrated provisions, and verified results.
>  - [RFR] [AFR]: After introductory block, provide classic table of contents for the main sections (no urls). For each item of content provide short explanatory route-text about the content of each section. 
>  - [RFR] [AFR]: Add numerical indexing in the document sections and provisions to improve navigation.
>  - [RFR] [AFR]: Where applicable, needed and relevant, list entities, rules, principes, laws, etc. through tables. Assign a code to each element — using a term, an abbreviation, an index, or a combination thereof—in the first column, which would facilitate future AI-based work.
>  - [AFR]: Articles must not contain references to external sources. Other projects by the same author may be mentioned in a neutral manner (without providing URLs, paths, directories, filenames, etc.).
>  - [AFR]: Sources in articles are permitted only if they belong to this specific corpus of articles. Articles may feature a navigational block of route-related sources at the top—predecessors and successors, including constituent parts. At the very bottom, there may be links to directly related articles.
>  - [SFR]: README.md files are concise, responsibility-oriented navigation routes. State the scope and guide readers to the relevant internal owners. 
>  - [SFR]: Do not include file inventories, document metadata blocks, mandatory introductions, tables of contents, volatile progress details, or duplicated substantive content. Include essential usage instructions where appropriate.
>  - [SFR]: When creating service files, system logs or directories for such logs, etc: you should anticipate a massive future volume—both in terms of the number of entries and file size. It is essential to plan for segmentation (or even granular, atomized partitioning, if convenient) based on functional/logical criteria or simple sequential ordering. If the directories are intended to store a collection of service files, you should assume that their number will grow significantly and design the directory structure accordingly.
>  - [SFR]: Do not create links to individual items in any catalog of files, as files may change dynamically.
>  - [SFR]: Service files and documents should contain precise, minimally necessary provisions and wording; examples may be included where needed, but only for the purpose of generalizing their functions and meaning.
>  - [TR]: When developing tests, you should anticipate that they will eventually expand considerably in both scale and execution time. Therefore, you should proactively segment and optimize them—including the structure of the associated files and directories—from the outset.
