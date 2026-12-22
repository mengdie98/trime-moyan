# 墨言输入法 · Moyan IME

日常用拼音，遇到不认识的字就写下来。墨言是一款基于 [Trime](https://github.com/osfans/trime) 的 Android 输入法，支持离线识别单个汉字，并在第一候选旁标注带声调的拼音。

[下载安装包](https://github.com/mengdie98/trime-moyan/releases/latest/download/Moyan-IME.apk) · [浅墨听音主题](https://github.com/mengdie98/trime-moyan/releases/latest/download/Qianmo.zip) · [构建说明](BUILD.md) · [版本记录](https://github.com/mengdie98/trime-moyan/releases)

<p align="center"><img src="doc/dong.png" width="480" alt="手机实测：手写懂，第一候选旁显示 dǒng"></p>

<p align="center">手写「懂」，看见 dǒng。点选后只输入汉字。</p>

## 为查一个字而设计

- **复杂字整字识别**　从落笔到选字，整块画布按一个汉字处理。超过 12 笔也不会自动拆成两个字。书写下一个字前，请先点选候选或清空画布。
- **笔顺记不清也能写**　同时看书写轨迹和最后的字形。左右部件先写哪边，都能用完整字形参与判断。
- **只显示汉字候选**　手写识别结果过滤拉丁字母、数字和特殊符号。键盘仍保留独立的数字和符号入口。
- **首选字注音**　离线查表，最多显示两种读音。单字缺少词语上下文，多音字读音仅供参考。
- **主题透底**　手写面板沿用键盘背景，保留辅助线、撤销和清空键。

## 在手机上使用

1. 从 [Releases](https://github.com/mengdie98/trime-moyan/releases) 下载 ARM64 安装包，安装后在系统输入法设置里启用「墨言输入法」。
2. 完成存储向导。首次使用可选择应用专属存储。已有同文用户请先备份自己的 Rime 数据，再迁移所需方案。
3. 在键盘工具栏点「更多」→「手写输入」。一次写一个字，停笔后查看候选。如果写得慢，可以在「手写输入」设置里调长停顿时长。
4. 要用日语等其他方案，请自行导入相应的 Rime 方案和词库。安装包不含个人配置或学习记录。

包名保留为 `com.osfans.trime.singlehan1`，可以与原版 Trime、Trime-LocalVoice 共存。安装同签名的墨言更新时无需卸载。卸载前请备份应用专属目录。

## 两个模型怎样配合

| 分支 | 来源 | 用途 |
| --- | --- | --- |
| 笔迹 | [ochwpro](https://github.com/ximeiorg/ochwpro) · [权重](https://modelscope.cn/models/bikeand/ochwpro) | StrokeTransformer 同时处理完整采样和保留笔画端点的稀疏采样。输入为 200 × 5 的轨迹序列。 |
| 字形 | [DeepHCCR](https://github.com/chongyangtao/DeepHCCR) · [Oime 的 ONNX 转换版及字表](https://github.com/AZNixl/Oime/releases/tag/models-hw) | 将整字绘制到 120 × 120 的黑白画布，按字形识别，降低笔顺变化的影响。 |
| 读音 | [pypinyin](https://github.com/mozillazg/python-pinyin) | 构建时生成本地拼音表，识别时查表。 |

两路按相同汉字合并得分。仅一两笔时降低字形分支权重。手写推理在本机运行，无需上传笔迹。模型沿用公开权重，没有重新训练。连笔、缺笔或字表以外的生僻字仍可能认错。单字模式不支持把多字叠写自动拆成一句话。

## 随附主题 · 浅墨听音

<p align="center"><img src="doc/qianmo.png" width="480" alt="浅墨听音背景图，浅色山峦与暖色落日"></p>

[下载主题压缩包](https://github.com/mengdie98/trime-moyan/releases/latest/download/Qianmo.zip) 或查看 [主题源文件](themes/qianmo)。将压缩包内的 `qianmo.trime.yaml` 和 `backgrounds` 文件夹合并到 Rime 用户目录，重新部署，在「键盘样式」中选择「浅墨听音」。配图为背景原图。主题基于风花絮的布局调整，保留原配色署名，附带独立绘制的浅色山景。

## 源码与致谢

本项目是 [Trime-LocalVoice v136](https://github.com/mrjay4377/Trime-LocalVoice/releases/tag/v136) 的社区衍生版本，继承 [Trime](https://github.com/osfans/trime) 和 [Rime](https://github.com/rime) 的工作。感谢上游作者、模型和词典维护者。

[单字识别源码](handwriting/src/main/java/com/osfans/trime/handwriting/StrokeSegmenter.java) · [手写界面](app/src/main/java/com/osfans/trime/ime/handwriting/HandwritingWindow.kt) · [上游说明](README-LocalVoice.md)

发布包通过编译手写模块、复用上游 v136 已编译组件构建，详细过程见 [BUILD.md](BUILD.md)。仓库同步提供 Gradle 工程，尚未验证完整的 Gradle 构建。代码遵循 [GPL-3.0-or-later](LICENSE)，第三方模型、词表和资源沿用各自许可。
