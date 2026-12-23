# Corpus indexes

The [corporate disclosures index](corporate-disclosures.md) provides latest reporting links and strategy inventories. Consult [readable publications](../readables/) for complete series, earlier periods and publication variants.

Generate the index from the repository root with `python scripts/generate_corporate_disclosures_registry.py`. Use `--check` to verify it without changes. Series-specific field mappings stay with their records. Keep runtime catalogs and operational checkpoints outside this directory.

The [economic records index](economic-records.json) binds retained source bytes to their CSV tables, schemas and row counts.
