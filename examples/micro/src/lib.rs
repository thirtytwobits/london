//! A to-do list a person and a model both edit, on Clerkenwell and Clapham.
//!
//! `list` serves the document from a Clerkenwell store over application-supplied storage.
//! `operations` assembles the Clapham CLI from the document and generated operations.

pub mod list;
/// The Rust bindings `clerkenwell-codegen` generates from `todo.projections.json`.
pub mod model;
pub mod operations;
