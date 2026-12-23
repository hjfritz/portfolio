"""Makes docs/Hans-Fritz-Resume.pdf from resume.html. Needs Chrome and the CONTACT_EMAIL environment variable."""
import os,subprocess,sys,tempfile,pathlib
here=pathlib.Path(__file__).resolve().parent
email=os.environ.get('CONTACT_EMAIL') or sys.exit('CONTACT_EMAIL is not set')
chrome=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
out=here.parent/'docs'/'Hans-Fritz-Resume.pdf'
page=here/'_filled.html'
page.write_text((here/'resume.html').read_text(encoding='utf8').replace('{{EMAIL}}',email),encoding='utf8')
try:
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([chrome,'--headless=new','--disable-gpu',f'--user-data-dir={profile}','--no-pdf-header-footer',f'--print-to-pdf={out}',page.as_uri()],check=True,timeout=45,capture_output=True)
finally: page.unlink()
print('made',out.name,out.stat().st_size,'bytes')
