# Walthamstow

Clerkenwell’s optional Walthamstow crates provide a file-backed workspace and an engine daemon.

## What it owns

- `walthamstow-kernel`: errors and reason codes, the event bus and daemon lifecycle, clocks,
  durable writes, journals, collaboration storage and the workspace lock.
- `walthamstow-workspace`: a file-backed workspace of typed collaborative documents:
  directories, document loading, schemas, mounts and publications.
- `walthamstow-logs`: ordered log documents, blobs and storage adapter conformance.
- `walthamstow-upgrades`: explicit, journaled and recoverable upgrades of a workspace's
  documents.
- `walthamstow-ops`: the workspace's status, documents, upgrades and recovery, and the engine's
  journals, as operations contributed to Clapham, and the daemon's endpoint record.

## What the application supplies

- Its entities, validators and events, registered into the kernel.
- Its own error type, which converts from `KernelError`.
- Each entity's document format and the upgrades it registers, which `walthamstow-ops` runs.

## Release

Take each `walthamstow-*` crate from the same Clerkenwell Git tag as the collaboration crates.
The filesystem contract covers the workspace lock, durable writes, upgrades and recovery.
[Filesystem contract](https://github.com/thirtytwobits/clerkenwell/blob/main/docs/filesystem-contract.md) · [Using a release](https://github.com/thirtytwobits/clerkenwell/blob/main/docs/using-a-release.md)
