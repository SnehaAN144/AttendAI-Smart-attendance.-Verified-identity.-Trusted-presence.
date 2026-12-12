-- Run AFTER attendai_rls.sql. This script reads metadata and tests visibility.
-- Replace the UUID below with the same backend Auth user ID. No rows are written.
begin;
select tablename, policyname, roles, cmd from pg_policies
where schemaname = 'public' and tablename in
 ('teachers','students','subjects','subject_students','attendance_logs')
order by tablename, cmd;

do $$
declare t text;
begin
  foreach t in array array['teachers','students','subjects','subject_students','attendance_logs'] loop
    if has_table_privilege('anon', 'public.' || t, 'SELECT,INSERT,UPDATE,DELETE')
       or not (select relrowsecurity from pg_class where oid = ('public.' || t)::regclass)
    then raise exception 'Unexpected access on %', t; end if;
  end loop;
end $$;

set local role authenticated;
set local request.jwt.claims = '{"sub":"00000000-0000-0000-0000-000000000000","role":"authenticated"}';
set local request.headers = '{"x-attend-role":"credentials"}';
do $$
begin
  if attendai_private.actor('credentials') is not null or exists(select from public.teachers)
  then raise exception 'Untrusted identity admitted'; end if;
end $$;

set local request.jwt.claims = '{"sub":"REPLACE_WITH_BACKEND_USER_UUID","role":"authenticated"}';
do $$
declare tid bigint;
begin
  if attendai_private.actor('credentials') is distinct from 1 then
    raise exception 'Backend UID mismatch';
  end if;
  select teacher_id into tid from public.teachers order by teacher_id limit 1;
  if tid is null then
    raise notice 'No teacher available. Repeat after registration.';
    return;
  end if;
  perform set_config('request.headers', json_build_object('x-attend-role','teacher','x-attend-id',tid)::text,true);
  if exists(select from public.teachers)
    or exists(select from public.subjects where teacher_id is distinct from tid)
    or exists(select from public.attendance_logs a where not exists(
      select from public.subjects s where s.subject_id=a.subject_id and s.teacher_id=tid))
  then raise exception 'Teacher isolation failed'; end if;
end $$;
rollback;
