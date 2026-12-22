# 墨言输入法
包名 com.osfans.trime.singlehan1。基于 mrjay4377/Trime-LocalVoice v136，遵循项目 LICENSE。原有说明中关于叠写的内容不适用于此版本。
整幅笔迹只作为一个字处理。轨迹分支按每笔最多 12 点、总计最多 200 点压缩，字形分支使用完整笔迹。候选仅限基本汉字与扩展 A。读音来自 pypinyin 0.56.0，最多展示两项，无词境消歧。
模型来源为 https://github.com/AZNixl/Oime/releases/tag/models-hw 的 DeepHCCR 转换版与 https://modelscope.cn/models/bikeand/ochwpro 的 INT8 权重。手写推理在手机本地完成。
## 构建记录
当前 APK 复用上游 v136 arm64 已编译组件。local-build 为本次实际打包的 Java 源码、接口桩生成器、衔接脚本和测试。主目录为同步的 Gradle 源码，未进行完整 Gradle 构建。上游 Git 子模块需另按 .gitmodules 获取。发布 APK 未包含个人主题和用户词库，手机上的迁移数据独立存放。
复现本地打包时使用工作目录 work，放入上游 Trime-LocalVoice-v136-arm64-v8a.apk、Android build-tools 35 (tools/android-15)、Apktool 3.0.3、local-build 下的文件和 custom 子目录、模型 model.onnx 与 labels.txt、assets/handwriting/ochwpro.onnx（命名为 both.onnx）、pypinyin 0.56.0（置于 lib）。以 work 的父目录作为当前目录。设置 PowerShell 变量 $jdk 为 JDK 8 的 bin 目录，$java 为 Java 17 路径。创建 work/api、classes、dex 三个子目录，运行 python work/stubs.py 和 work/compile.ps1。用 apktool d -r 原包 -o work/decoded，执行 python work/patch.py，再用 apktool b work/decoded -o work/core.apk。运行 python work/pack.py 后用 zipalign -P 16 对齐 work/new.apk，以自己的密钥用 apksigner 签名。不要在大小写不敏感的文件系统上用解压后的 res 代替原包资源。签名密钥和手机数据不包含在源码中。
