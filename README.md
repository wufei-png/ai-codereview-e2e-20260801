# AI Code Review E2E Fixture

This repository is a disposable cross-platform fixture for validating the
external Agent review path from a pull/merge request webhook through native
review-note delivery.

The feature branch intentionally contains a permission regression in
`can_delete`; the existing test suite must continue to reject viewer deletes.
