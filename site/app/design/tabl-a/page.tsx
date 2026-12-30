// Chain 985 (session 33053): Data, direction A, "Find the table.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import tables from "@/data/design985/tables.json";
import type { Table } from "../_lib/final";
import { Character } from "../_lib/parts";
import { Find } from "./Find";

export const metadata: Metadata = { title: { absolute: "Data, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="tabl-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Find the table.</h1>
            <p className="m-0 max-w-[58ch] text-base">For an analyst or a student: every table you may read, in one search.</p>
          </header>
          <Find tables={tables.tables as unknown as Table[]} rows={tables.rows} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>It is in here somewhere.</strong> Type a word.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Methods, licenses, faults and every download: <Link href="/data">the full data page</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
