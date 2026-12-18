-- Energy Research Warehouse (ERW), migration 043 (chain 900, session 21037; row AF2 of docs/state/after_freeze.md, made on
-- Samuel's word of 18 December 2026 that ended the freeze): the Thesis Builder's table of runs counts the companies of
-- the report's own Companies tab.
--
-- thesis_list (migration 024) counted report -> landscape -> companies, a list a report written since 9 October 2026
-- leaves empty: on 18 December 55 of the 63 finished runs read "Companies 0" while 62 of them held a Companies tab
-- (report -> incumbents -> players). The count is now that tab's length; a report with no such tab keeps the old count,
-- and neither list being an array counts 0 (jsonb_array_length of anything else would raise). Nothing else changes:
-- the token check, the fields, the order, the 200 rows, the pitchbook field (the page no longer draws it).
-- Applied by a person or window 1 (warehouse/supabase/apply.py --only 043, or the SQL editor); safe to run twice.
-- Its rollback, rollbacks/043_thesis_list_companies.sql, puts migration 024's count back.

create or replace function public.thesis_list(p_token text)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.thesis_token_ok(p_token) then
    raise exception 'not authorized' using errcode = '42501';
  end if;
  return coalesce((
    select jsonb_agg(r order by r.requested_at desc)
    from (
      select run_id, niche, stage, geography, status, note, requested_at, started_at, finished_at,
             case when jsonb_typeof(report -> 'incumbents' -> 'players') = 'array' then jsonb_array_length(report -> 'incumbents' -> 'players')
                  when jsonb_typeof(report -> 'landscape' -> 'companies') = 'array' then jsonb_array_length(report -> 'landscape' -> 'companies')
                  else 0 end as companies,
             case when pitchbook is not null then 'received' when pitchbook_request is not null then 'pending' else 'none' end as pitchbook
      from public.thesis_runs order by requested_at desc limit 200
    ) r), '[]'::jsonb);
end;
$$;
revoke all on function public.thesis_list(text) from public;
grant execute on function public.thesis_list(text) to anon, authenticated;
