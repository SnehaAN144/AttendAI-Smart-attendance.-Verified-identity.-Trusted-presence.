# AttendAI deployment and verification

## Supabase administrator

1. Back up the database and test on a staging project first. In Authentication > Users create a dedicated confirmed email/password user. Use a random private password and a mailbox you control. Copy its user UUID. Never register this identity through the teacher form. Keep email/password sign-in enabled and the JWT lifetime at least one hour. The backend caches its client for 45 minutes.
2. In SQL Editor inspect pg_policies for the five tables. Replace REPLACE_WITH_BACKEND_USER_UUID in attendai_rls.sql with that UUID and run the complete file once as postgres. It removes the named anonymous student registration policy. Any other existing policy stops installation for review. On error roll back the transaction before retrying. Do not expose attendai_private through the Data API.
3. Replace the UUID in verify_attendai.sql and run it separately. Check the policies and exceptions. Repeat with records for two teachers. These simulated SQL contexts supplement actual Data API tests. They do not verify gateway header forwarding, token expiry or live inserts.
4. Supply the five settings below to the trusted Streamlit server only. Use the project URL and publishable key from that same project. A publishable key alone cannot access application data. Never distribute backend credentials to student or teacher computers. Users should visit the HTTPS site in a browser.
5. On staging, register two teachers, reject a duplicate, try incorrect and correct passwords, create a subject per teacher and check each can see only their own. Check the aggregate below in SQL Editor without returning passwords.

```sql
select count(*) as teacher_count,
       count(*) filter (where password ~ '^\$2[aby]\$[0-9]{2}\$.{53}$') as bcrypt_format_count
from public.teachers;
```

6. Register a consenting test student with camera and optional voice. Reopen the app and sign in. Join by code and by link, review the photo and audio attendance reports, save one, check both history screens, verify teacher isolation and unenroll. Use HTTPS for remote camera/microphone access. Set ATTENDAI_PUBLIC_URL to the public HTTPS base URL when behind a proxy.

## Windows PowerShell on a trusted host

Install Python 3.13 x64 and Git for Windows. Copy source without virtual environments, caches or secrets. The repository already tracks .streamlit/secrets.toml. Keep it out of any distribution and remove it from tracking in a separately reviewed change. Rotate any private credentials that entered Git history. Use a secret manager for persistent deployment.

```powershell
Set-Location "$HOME\Downloads\AttendAI"
py -3.13 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt "streamlit==1.67.0" "supabase==2.34.1" "postgrest==2.34.1" "bcrypt==5.0.0"
.\venv\Scripts\python.exe -m pip check
.\venv\Scripts\python.exe -B -m unittest -v test_attendai
$env:SUPABASE_URL = Read-Host 'Project URL'
$env:SUPABASE_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'Publishable key' -AsSecureString)).Password
$env:ATTENDAI_BACKEND_UID = Read-Host 'Backend Auth user UUID'
$env:ATTENDAI_BACKEND_EMAIL = Read-Host 'Backend email'
$env:ATTENDAI_BACKEND_PASSWORD = [System.Net.NetworkCredential]::new('', (Read-Host 'Backend password' -AsSecureString)).Password
.\venv\Scripts\python.exe -B -m streamlit run app.py --server.address=127.0.0.1 --server.port=8501
```

Open http://localhost:8501. Each new shell needs the environment settings again. Restart Streamlit after configuration changes. Avoid conflicting settings in Streamlit secrets, which can also populate environment variables.

## Trust boundary

Supabase Auth identifies the trusted server. The custom bcrypt and face sign-ins identify individual users in Streamlit session state. PostgreSQL checks the dedicated backend UUID before using per-request role and ID headers. Other Auth users cannot grant themselves these permissions by sending headers. The backend can access credentials and biometric vectors for matching. A stolen backend token would allow impersonation. Do not proxy arbitrary user requests through this client.

Before public rollout add abuse protection, teacher approval if required, and stronger student identity verification. Face matching alone has no liveness check. Restrict logs and review biometric consent, retention and deletion. Keep debug HTTP body logging disabled. Test multi-worker model refresh before scaling beyond one Streamlit process.
