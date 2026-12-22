// Chain 985 (session 33053): Data, direction B, "What is one row?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import tables from "@/data/design985/tables.json";
import type { Table } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Row } from "./Row";

export const metadata: Metadata = { title: { absolute: "Data, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="tabl-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">What is one row?</h1>
            <p className="m-0 max-w-[58ch] text-base">For an analyst or a student: the tables on their shelves, each with one row of it in plain words.</p>
          </header>
          <Row tables={tables.tables as unknown as Table[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>Know the row</strong> and you know the table.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Methods, licenses, faults and every download: <Link href="/data">the full data page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
