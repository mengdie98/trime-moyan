# 墨言输入法 · Moyan IME

墨言是一款支持拼音和手写的 Android 输入法。遇到会写却不知道怎么读的字，可以直接在键盘上写出来，看拼音、选字，接着打字。手写识别和拼音查询都能离线使用。

[下载 Android 安装包（ARM64）](https://github.com/mengdie98/trime-moyan/releases/latest/download/Moyan-IME.apk) · [查看所有版本](https://github.com/mengdie98/trime-moyan/releases)

<p align="center"><img src="doc/dong.png" width="480" alt="手写「懂」后，候选栏在「懂」字旁标出读音 dǒng"></p>

## 第一次使用

1. 安装并打开墨言，按向导选择存储位置。初次使用推荐「使用应用专属存储空间」。
2. 按提示进入系统设置，启用「墨言输入法」，再将它选为当前输入法。
3. 打开任意输入框，就可以用拼音打字了。

## 手写查音

点键盘工具栏的 **「更多」→「手写输入」**，在手写框里写一个字。记不清笔顺也可以照着字形写。停笔后，候选栏会列出汉字，并在第一个字旁标出读音。

比如上图中的「懂」，旁边的 **dǒng** 是读音提示。点一下「懂」，输入框里就只会出现这个字。遇到多音字，墨言最多列出两种读音，具体读法要结合词语判断。

写错一笔可以点「撤销」，想重写就点「清空」。如果还没写完就出现了候选字，可以在墨言的「手写输入」设置里调长「停顿时长」。

## 项目与致谢

墨言基于 [Trime-LocalVoice](https://github.com/mrjay4377/Trime-LocalVoice)、[同文输入法](https://github.com/osfans/trime) 和 [Rime](https://github.com/rime) 开发，支持自定义 Rime 输入方案和词库。

手写识别结合 [ochwpro](https://github.com/ximeiorg/ochwpro) 对笔画轨迹的判断和 [DeepHCCR](https://github.com/chongyangtao/DeepHCCR) 对完整字形的判断。字形模型和字表采用 [Oime 的 ONNX 版本](https://github.com/AZNixl/Oime/releases/tag/models-hw)，拼音数据来自 [pypinyin](https://github.com/mozillazg/python-pinyin)。

[构建说明](BUILD.md) · [上游项目说明](README-LocalVoice.md) · [GPL-3.0-or-later](LICENSE)
