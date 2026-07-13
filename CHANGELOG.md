# Changelog

## 2.3.1 (2026-07-13)

- Fix settlement-calendar off-by-one for Corsica holidays

## 2.3.0 (2026-06-08)

- FX forward support (`settlement_ccy`, `settlement_date`)
- Crash diagnostics: `[diag]` log level + crash-report helper
- Config redaction helper (`mdnorm.config.redact_secrets`)

## 2.2.4 (2026-06-02)

- Apex: handle pagination header change

## 2.2.3 (2026-05-27)

- Loosen pyyaml pin

## 2.2.2 (2026-05-19)

- Reject empty batches early

## 2.2.1 (2026-05-11)

- Parse comma-decimal quantities (Meridian EU exports)

## 2.2.0 (2026-04-06)

- Default `venue_mic` to the vendor's primary venue on Apex thin rows

## 2.1.0 (2026-02-23)

- Post-normalization field validation
- Apex and Meridian feed clients
- CLI entry point

## 2.0.0 (2026-01-12)

- src-layout rewrite of the internal 1.x tool
