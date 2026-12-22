from pathlib import Path
def stub(ns,name,s):
 f=Path('work/stubs',ns.replace('.','/'),name+'.java');f.parent.mkdir(parents=True,exist_ok=True)
 f.write_text('package '+ns+'; public '+s)
k='com.osfans.trime.handwriting'
stub(k,'InkRecognizer','interface InkRecognizer{boolean isReady();void close();java.util.List<InkCandidate> recognize(java.util.List<InkStroke> a,int n);}')
stub(k,'InkCandidate','class InkCandidate {String c;float p;public InkCandidate(String t,float s){c=t;p=s;}public String getText(){return c;} public float getScore(){return p;}}')
stub(k,'InkStroke','class InkStroke {java.util.List<kotlin.Pair> a;public InkStroke(java.util.List<kotlin.Pair> b){a=b;} public java.util.List<kotlin.Pair> getPoints(){return a;}}')
stub('kotlin','Pair','class Pair {public Object first,second;public Pair(Object a,Object b){first=a;second=b;}}')
stub('android.content','Context','abstract class Context {public abstract Context getApplicationContext();public abstract android.content.res.AssetManager getAssets();public abstract java.io.File getCacheDir();}')
stub('android.content.res','AssetManager','abstract class AssetManager {public abstract java.io.InputStream open(String name)throws java.io.IOException;}')
stub('android.util','Log','class Log {public static int w(String a,String b,Throwable t){return 0;} public static int i(String a,String b){return 0;}}')
k='ai.onnxruntime'
stub(k,'OrtEnvironment','class OrtEnvironment {public static OrtEnvironment getEnvironment(){return null;}public OrtSession createSession(String p,OrtSession.SessionOptions o){return null;}}')
stub(k,'OnnxValue','interface OnnxValue{}')
stub(k,'OnnxTensor','class OnnxTensor implements AutoCloseable,OnnxValue {public void close(){}public static OnnxTensor createTensor(OrtEnvironment e,java.nio.FloatBuffer b,long[] d){return null;}public java.nio.FloatBuffer getFloatBuffer(){return null;}}')
stub(k,'OrtSession','class OrtSession {public static class SessionOptions implements AutoCloseable {public void setIntraOpNumThreads(int i){}public void close(){}} public static class Result implements AutoCloseable{public OnnxValue get(int i){return null;}public void close(){}} public void close(){} public Result run(java.util.Map a){return null;}}')
