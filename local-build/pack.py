def rename_app(b):
 for old,new in [('同文·单字手写','墨言输入法'),('同文·單字手寫','墨言輸入法'),('Trime Single Han','Moyan IME')]:
  def entry(s):return bytes([len(s),len(s.encode())])+s.encode()+b'\0'
  assert b.count(entry(old))==1
  b=b.replace(entry(old),entry(new).ljust(len(entry(old)),b'\0'))
 return b

from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
import glob
with ZipFile(glob.glob('work/Trime*.apk')[0]) as z,ZipFile('work/core.apk') as core,ZipFile('work/new.apk','w',ZIP_DEFLATED,compresslevel=6) as out:
 for i in z.infolist():
  if i.filename=='assets/handwriting/ochwpro.onnx':continue
  if i.filename.upper().startswith('META-INF/') and i.filename.upper().endswith(('.RSA','.SF','.MF','.DSA','.EC')):continue
  if i.filename=="resources.arsc":out.writestr(i,rename_app(core.read(i.filename)));continue
  out.writestr(i,core.read(i.filename) if i.filename in ('resources.arsc','AndroidManifest.xml','classes.dex') else z.read(i))
 for n,f in [('classes2.dex','dex/classes.dex'),('assets/single/model.onnx','model.onnx'),('assets/single/labels.txt','labels.txt'),('assets/handwriting/ochwpro.onnx','both.onnx'),('assets/single/pypinyin-license.txt','lib/pypinyin-0.56.0.dist-info/licenses/LICENSE.txt')]:
  out.write('work/'+f,n)

