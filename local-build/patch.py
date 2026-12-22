from pathlib import Path
import shutil
w=Path('work'); d=w/'decoded';base=d/'smali/com/osfans/trime'
def edit(f,old,new):
 s=f.read_text(encoding='utf8')
 assert s.count(old)==1,(f,old)
 f.write_bytes(s.replace(old,new).encode())
for p in (base/'handwriting').glob('StrokeSegmenter*.smali'):
 shutil.move(str(p),str(w/p.name))
f=base/'ime/handwriting/HandwritingInferenceService.smali'
a='.method private final declared-synchronized ensureSegmenter()Lcom/osfans/trime/handwriting/StrokeSegmenter;\n    .locals 10'
edit(f,a,a+'\n    invoke-static {p0}, Lcom/osfans/trime/handwriting/StrokeSegmenter;->init(Landroid/content/Context;)V')
f=base/'util/ToastKt$toast$2.smali'
a='invoke-direct {v7, v8, v5, v2}, Lcom/osfans/trime/core/CandidateProto;-><init>'
edit(f,a,'invoke-static {v0, v8, v5}, Lcom/osfans/trime/handwriting/Reading;->hint(Ljava/util/List;Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;\n    move-result-object v5\n    '+a)
f=d/'smali/androidx/room/RoomDatabase$$ExternalSyntheticLambda1.smali'
a='array-length v10, v9\n\n    .line 759'
edit(f,a,'const/4 v10, 0x0\n\n    .line 759')
for f in [d/'AndroidManifest.xml',d/'resources.arsc']:
 b=f.read_bytes()
 for x,y in [('com.osfans.trime.localvoice','com.osfans.trime.singlehan1'),('同文·本地语音','同文·单字手写'),('同文·本地語音','同文·單字手寫'),('Trime LocalVoice','Trime Single Han')]:
  for enc in ['utf-16le','utf8']:
   assert len(x.encode(enc))==len(y.encode(enc))
   b=b.replace(x.encode(enc),y.encode(enc))
 f.write_bytes(b)
for f in (d/'smali').rglob('*.smali'):
 b=f.read_bytes()
 if b'com.osfans.trime.localvoice' in b:f.write_bytes(b.replace(b'com.osfans.trime.localvoice',b'com.osfans.trime.singlehan1'))


import re
f=base/'ime/handwriting/HandwritingWindow.smali'
s=f.read_text(encoding='utf8')
s,n=re.subn(r'invoke-virtual \{v\d+, v13\}, Landroid/view/View;->setBackgroundColor\(I\)V','nop',s)
assert n==6
line='invoke-virtual {v4, v5}, Landroid/graphics/drawable/GradientDrawable;->setColor(I)V'
assert s.count(line)==1
s=s.replace(line,'nop')
line='invoke-static {v5}, Lcom/osfans/trime/ime/handwriting/HandwritingWindow;->luminance(I)D'
assert s.count(line)==2
f.write_bytes(s.replace(line,line.replace('{v5}','{v13}')).encode())
