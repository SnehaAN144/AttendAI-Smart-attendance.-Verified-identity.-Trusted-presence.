-- Run once as postgres in the Supabase SQL Editor. Replace the placeholder
-- with the UUID of the dedicated, confirmed backend Auth user, never a key.
begin;
create schema if not exists attendai_private;
revoke all on schema attendai_private from public, anon, authenticated;
grant usage on schema attendai_private to authenticated;

create or replace function attendai_private.actor(expected text)
returns bigint language sql stable security invoker set search_path = ''
as $$
  select case when auth.uid() = 'REPLACE_WITH_BACKEND_USER_UUID'::uuid
    and current_setting('request.headers', true)::jsonb ->> 'x-attend-role' = expected
  then case when expected in ('recognition','credentials') then 1
    else (current_setting('request.headers', true)::jsonb ->> 'x-attend-id')::bigint end
  end
$$;
revoke all on function attendai_private.actor(text) from public, anon;
grant execute on function attendai_private.actor(text) to authenticated;

drop policy if exists "Allow student registration" on public.students;
do $$
declare t text;
begin
  foreach t in array array['teachers','students','subjects','subject_students','attendance_logs'] loop
    if exists (select 1 from pg_policies where schemaname='public' and tablename=t) then
      raise exception 'Review existing policies on % before installing AttendAI', t;
    end if;
    execute format('alter table public.%I enable row level security', t);
    execute format('revoke all on public.%I from public, anon, authenticated', t);
    execute format('grant select, insert on public.%I to authenticated', t);
  end loop;
end $$;
grant delete on public.subject_students to authenticated;

create policy teacher_auth_read on public.teachers for select to authenticated
  using ((select attendai_private.actor('credentials')) = 1);
create policy teacher_register on public.teachers for insert to authenticated
  with check ((select attendai_private.actor('credentials')) = 1
              and btrim(username) <> '' and password ~ '^\$2[aby]\$[0-9]{2}\$.{53}$');

create policy subject_read on public.subjects for select to authenticated
  using (teacher_id = (select attendai_private.actor('teacher'))
         or (select attendai_private.actor('student')) is not null);
create policy subject_create on public.subjects for insert to authenticated
  with check (teacher_id = (select attendai_private.actor('teacher')));

create policy roster_read on public.subject_students for select to authenticated
  using (student_id = (select attendai_private.actor('student'))
    or exists (select 1 from public.subjects s where s.subject_id = subject_students.subject_id
               and s.teacher_id = (select attendai_private.actor('teacher'))));
create policy enroll_self on public.subject_students for insert to authenticated
  with check (student_id = (select attendai_private.actor('student')));
create policy leave_self on public.subject_students for delete to authenticated
  using (student_id = (select attendai_private.actor('student')));

create policy student_register on public.students for insert to authenticated
  with check ((select attendai_private.actor('recognition')) = 1 and btrim(name) <> '');
create policy recognition_and_roster on public.students for select to authenticated
  using ((select attendai_private.actor('recognition')) = 1 or
    ((select attendai_private.actor('teacher')) is not null and exists (
      select 1 from public.subject_students ss where ss.student_id = students.student_id
    )));

create policy attendance_read on public.attendance_logs for select to authenticated
  using (student_id = (select attendai_private.actor('student')) or exists (
    select 1 from public.subjects s where s.subject_id = attendance_logs.subject_id
      and s.teacher_id = (select attendai_private.actor('teacher'))));
create policy mark_enrolled on public.attendance_logs for insert to authenticated
  with check ((select attendai_private.actor('teacher')) is not null and exists (
    select 1 from public.subject_students ss where ss.subject_id = attendance_logs.subject_id
      and ss.student_id = attendance_logs.student_id));
commit;
