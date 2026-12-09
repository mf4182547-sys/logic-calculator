# Changelog

## 0.1.0 - 2026-12-09

- Refactored the latest submitted application into a reusable Python logic-engine package and WSGI web application.
- Added strict token validation, explicit operator precedence, and right-associative implication parsing.
- Fixed intermediate-column evaluation by evaluating AST nodes directly instead of reparsing reconstructed expression strings.
- Fully parenthesized AST serialization to preserve grouping when expressions are displayed or round-tripped.
- Normalized all supported operators to AND/OR/NOT for relay-style circuit rendering.
- Replaced HTML-string table construction with DOM text nodes.
- Added request-size/content-type checks, JSON API tests, core logic tests, and circuit equivalence tests.
- Added GitHub Actions CI and a sample WSGI deployment configuration.
