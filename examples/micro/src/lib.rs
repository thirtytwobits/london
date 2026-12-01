//! A to-do list a person and a model both edit, on Clerkenwell and Clapham.
//!
//! `list` serves the list from a Clerkenwell store in a file-backed workspace.
//! `operations` assembles the Clapham CLI from the document and workspace operations.

pub mod list;
/// The Rust bindings `clerkenwell-codegen` generates from `todo.projections.json`.
pub mod model;
pub mod operations;
