// Energy Research Warehouse (ERW) site, chain 1010 (item AST-13): the battery units held at the energy EIA lists
// where their owner describes far more, as the build-out's fold names them. The site's own small file
// (data/storage_mwh_as_published.json, written by warehouse/derived/storage_mwh_as_published.py from the table
// storage_capacity, with the owner's figure typed there beside its address) read once, through the pure helper of
// lib/storagefleet.ts. It is no figure of the build-out's table: the page's numbers are still the live table's rows.
// The fault itself is in the register (/data/faults).
import file from "@/data/storage_mwh_as_published.json";
import { mwhAsPublished, type MwhAsPublished } from "@/lib/storagefleet";

export const HELD_MWH = mwhAsPublished(file as unknown as MwhAsPublished);
