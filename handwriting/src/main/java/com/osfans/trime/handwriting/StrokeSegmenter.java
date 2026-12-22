package com.osfans.trime.handwriting;
import java.util.*;
import java.io.*;
import java.nio.*;
import ai.onnxruntime.*;
import android.content.Context;
import kotlin.Pair;

/** Whole character recognition. Both classifiers see a single complete glyph. */
public final class StrokeSegmenter {
 private final InkRecognizer ink;
 private static Context app;
 private OrtSession shape;
 private boolean attempted;
 private final List<String> labels=new ArrayList<>();
 public static void init(Context context){app=context.getApplicationContext();}
 public StrokeSegmenter(InkRecognizer engine){ink=engine;}
 public void close(){ink.close();if(shape!=null)try{shape.close();}catch(Exception ignored){}}
 private static boolean han(String s){return s!=null&&s.length()==1&&s.charAt(0)>=0x3400&&s.charAt(0)<=0x9fff;}
 private static float x(Pair p){return ((Number)p.first).floatValue();}
 private static float y(Pair p){return ((Number)p.second).floatValue();}
 // Reserve the first and last point of each stroke before distributing remaining samples.
 static List<InkStroke> compact(List<InkStroke> a){
  int n=a.size(),left=200;int[] counts=new int[n];
  for(int pass=0;pass<12&&left>0;pass++)for(int i=0;i<n&&left>0;i++)
    if(counts[i]<a.get(i).getPoints().size()){counts[i]++;left--;}
  List<InkStroke> out=new ArrayList<>();
  for(int i=0;i<n;i++){
   List<? extends Pair> p=a.get(i).getPoints();int k=counts[i];
   if(k==0)continue;
   List<kotlin.Pair<Float,Float>> q=new ArrayList<>();
   for(int j=0;j<k;j++)q.add((Pair<Float,Float>)p.get(Math.round(j*(p.size()-1f)/Math.max(1,k-1))));
   out.add(new InkStroke(q));
  }
  return out;
 }
 static float[] raster(List<InkStroke> a){
  float loX=Float.MAX_VALUE,loY=loX,hiX=-loX,hiY=-loX;
  for(InkStroke s:a)for(Pair p:s.getPoints()){
   loX=Math.min(loX,x(p));loY=Math.min(loY,y(p));hiX=Math.max(hiX,x(p));hiY=Math.max(hiY,y(p));
  }
  float[] image=new float[43200];Arrays.fill(image,255);
  for(InkStroke s:a){
   float ax=0,ay=0;boolean first=true;
   for(Pair p:s.getPoints()){
    float bx=4+112*(x(p)-loX)/Math.max(hiX-loX,1),by=4+112*(y(p)-loY)/Math.max(hiY-loY,1);
    if(first){ax=bx;ay=by;first=false;}
    int steps=1+(int)Math.max(Math.abs(bx-ax),Math.abs(by-ay));
    for(int j=0;j<=steps;j++){
     int u=Math.round(ax+(bx-ax)*j/steps),v=Math.round(ay+(by-ay)*j/steps);
     for(int dy=-3;dy<=3;dy++)for(int dx=-3;dx<=3;dx++)
      if(dx*dx+dy*dy<=9)image[(v+dy)*120+u+dx]=0;
    }
    ax=bx;ay=by;
   }
  }
  System.arraycopy(image,0,image,14400,14400);System.arraycopy(image,0,image,28800,14400);return image;
 }
 private float[] classify(List<InkStroke> a)throws Exception{
  if(attempted&&shape==null)return null;
  OrtEnvironment env=OrtEnvironment.getEnvironment();
  if(shape==null){
   attempted=true;
   try(BufferedReader r=new BufferedReader(new InputStreamReader(app.getAssets().open("single/labels.txt"),"UTF-8"))){
    String s;while((s=r.readLine())!=null)labels.add(s);
   }
   if(labels.size()!=7354)throw new IOException("label count");
   File file=new File(app.getCacheDir(),"shape-v1.onnx");
   if(file.length()!=40583818){
    try(InputStream in=app.getAssets().open("single/model.onnx");OutputStream out=new FileOutputStream(file)){
     byte[] buf=new byte[65536];int n;while((n=in.read(buf))!=-1)out.write(buf,0,n);
    }
   }
   try(OrtSession.SessionOptions options=new OrtSession.SessionOptions()){
    options.setIntraOpNumThreads(2);
    shape=env.createSession(file.getAbsolutePath(),options);
   }
  }
  FloatBuffer fb=ByteBuffer.allocateDirect(43200*4).order(ByteOrder.nativeOrder()).asFloatBuffer();
  fb.put(raster(a));fb.rewind();
  try(OnnxTensor t=OnnxTensor.createTensor(env,fb,new long[]{1,3,120,120});
      OrtSession.Result result=shape.run(Collections.singletonMap("data",t))){
   float[] scores=new float[labels.size()];((OnnxTensor)result.get(0)).getFloatBuffer().get(scores);return scores;
  }
 }
 public synchronized List<InkCandidate> recognize(List<InkStroke> input,int topK){
  List<InkStroke> a=new ArrayList<>();
  for(InkStroke s:input)if(!s.getPoints().isEmpty())a.add(s);
  if(a.isEmpty()||topK<1)return Collections.emptyList();
  Map<String,Float> votes=new LinkedHashMap<>();
  if(ink.isReady())for(InkCandidate item:ink.recognize(compact(a),Math.max(48,topK+8)))
   if(han(item.getText()))votes.put(item.getText(),item.getScore());
  try{
   float[] p=classify(a);
   if(p!=null){
    float factor=a.size()<3?.35f:1.12f;
    for(int i=0;i<p.length;i++)if(p[i]>.0001f&&han(labels.get(i))){
     String c=labels.get(i);Float old=votes.get(c);votes.put(c,(old==null?0:old)+factor*p[i]);
    }
    android.util.Log.i("SingleHan","shape + ink completed");
   }
  }catch(Exception|LinkageError e){android.util.Log.w("SingleHan","shape unavailable; using ink",e);}
  List<InkCandidate> out=new ArrayList<>();
  for(Map.Entry<String,Float> e:votes.entrySet())out.add(new InkCandidate(e.getKey(),e.getValue()/2.12f));
  Collections.sort(out,new Comparator<InkCandidate>(){public int compare(InkCandidate a,InkCandidate b){return Float.compare(b.getScore(),a.getScore());}});
  return new ArrayList<>(out.subList(0,Math.min(topK,out.size())));
 }
}
