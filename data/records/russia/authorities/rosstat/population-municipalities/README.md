# Population by municipality

Rebuild this collection with the population family of [Build economic records](../../../../../../.github/workflows/build-economic-records.yml).
Keep the [original publications](../../../../../originals/russia/authorities/rosstat/population-municipalities/) separate by channel.
Each CSV uses the published population in persons. Read total, urban and rural independently.
Empty values remain unpublished or missing. Counts may disagree in the original material.

| Marker | Scope |
|---|---|
| POPULATION | Regional perimeters on 1 January |
| POPULATION-MUN | Municipal detail |
| POPULATION-LOC | Localities where published |
| POPULATION-AVG | Published regional annual means for the year in the filename |
| Final -OP | Operational release, preserved separately from the bulletin |

For a regional edition select a single January source for each year with priority to the bulletin.
For the 2012 bulletin and operational releases, the subject rows come from the municipal sheet.
For the 2013–2017 bulletins, the source is the closing stock in table 4. Annual means begin with
the 2018 bulletin. Municipal rows carry their parent names where needed. Identical repeated
territorial blocks are counted in the controls and represented once. The repeated Adygea name
in 2013 retains both publication rows with their row numbers. The 2021 Inkerman entries retain
both publisher codes. Overlapping perimeters and parent territories are not additive.
The [records index](../../../../../_registry/economic-records.json) contains the source digests, controls and findings.
