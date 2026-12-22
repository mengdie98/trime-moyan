$ErrorActionPreference='Stop'
& "$jdk\javac.exe" -encoding UTF-8 -d work/api @(Get-ChildItem work/stubs -Recurse -Filter *.java|ForEach-Object FullName)
& "$jdk\javac.exe" -encoding UTF-8 -cp work/api -d work/classes @(Get-ChildItem work/custom -Filter *.java |ForEach-Object FullName)
& $java -cp work/tools/android-15/lib/d8.jar com.android.tools.r8.D8 --min-api 23 --classpath work/api --lib "$jdk\..\jre\lib\rt.jar" --output work/dex @(Get-ChildItem work/classes -Recurse -Filter *.class |ForEach-Object FullName)
