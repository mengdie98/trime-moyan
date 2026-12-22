package com.osfans.trime.handwriting;
import java.util.*;
import kotlin.Pair;
public class Check {
 public static void main(String[] arg) {
  List<InkStroke> strokes=new ArrayList<>();
  for(int i=0;i<48;i++){
   List<Pair> pts=new ArrayList<>();
   for(int j=0;j<38;j++)pts.add(new Pair(i*10f,j*10f));
   strokes.add(new InkStroke(pts));
  }
  List<InkStroke> b=StrokeSegmenter.compact(strokes);int n=0;
  for(InkStroke s:b){n+=s.getPoints().size();assert s.getPoints().get(s.getPoints().size()-1).second.equals(370f);}
  assert b.size()==48 && n==200;
  float[] im=StrokeSegmenter.raster(strokes);Collections.reverse(strokes);assert Arrays.equals(im,StrokeSegmenter.raster(strokes));
  InkRecognizer r=new InkRecognizer(){
   public void close(){}
   public boolean isReady(){return true;}
   public List<InkCandidate> recognize(List<InkStroke> x,int count){assert x.size()==48;return Arrays.asList(new InkCandidate("A",1),new InkCandidate("。",.9f),new InkCandidate("懂",.7f));}
  };
  List<InkCandidate> result=new StrokeSegmenter(r).recognize(strokes,20);
  assert result.size()==1&&result.get(0).getText().equals("懂");
  assert Reading.hint(Collections.emptyList(),"懂","").equals("dǒng");
  assert Reading.hint(result,"懂","").equals("");
  System.out.println("48 strokes, 200 points, order invariance, Han filter, first reading OK");
 }
}
