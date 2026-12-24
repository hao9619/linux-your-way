[首页](../README.md) / 05　工作环境　→　[下一步：换机验收](checklist.md)

# 从第一个脚本到第一篇中文论文

在 Kubuntu 的 Konsole 执行。只装需要的组合。下载前先确认网络、磁盘空间和软件源，`apt-get -s install 包名` 可以预览安装清单。项目在远程主机上时，先看 VS Code 左下角，确认命令到底在哪台机器执行。

## 1　Git、SSH、Python

```bash
sudo apt-get --no-remove install git openssh-client tar gzip xz-utils zstd curl ca-certificates ripgrep
git --version
ssh -V
python3 -c 'print("脚本正常", sum(range(1, 11)))'
```

第一次用 SSH 先向服务器管理者核对主机指纹。新机可以单独生成密钥并给它取独立文件名，上传公钥，私钥留在本机。已有密钥时不要覆盖。按[GitHub 的 SSH 说明](https://docs.github.com/zh/authentication/connecting-to-github-with-ssh)完成授权。认证成功后，在自己有权限的测试仓库试一次克隆和拉取，确认提交邮箱与身份。主机指纹意外变化先查清原因。

小脚本先用 `python3 script.py`。没有 `python` 别名也能运行。需要第三方依赖时，在自己的项目目录创建独立环境。

```bash
sudo apt-get --no-remove install python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip --version
# 项目提供且已核对 requirements.txt 时再执行下一行
python -m pip install -r requirements.txt
deactivate
```

切换系统后重新创建环境，保留依赖清单，别直接复制 Windows 虚拟环境。大规模训练和重型依赖留在开发机。用 [VS Code Remote - SSH](https://code.visualstudio.com/docs/remote/ssh) 打开远程项目，先试一个小改动，合盖再唤醒检查重连。按需参照 [Codex CLI](https://github.com/openai/codex) 和 [Claude Code](https://code.claude.com/docs/en/setup) 的官方安装页，登录后在不含私密数据的练习目录验证命令和权限提示。

## 2　按论文需要安装 TeX Live

中文、数学公式和常用字体：

```bash
sudo apt-get --no-remove --no-install-recommends install texlive-xetex texlive-lang-chinese texlive-fonts-recommended latexmk
```

中英文参考文献与 GB/T 7714 样式（本仓库样例需要）：

```bash
sudo apt-get --no-remove --no-install-recommends install biber texlive-bibtex-extra
```

IEEE 期刊模板和算法伪代码（按需）：

```bash
sudo apt-get --no-remove --no-install-recommends install texlive-publishers texlive-science
```

## 3　先用小文件验证，再打开正式论文

把 [paper 文件夹](../examples/paper) 复制到自己的写作目录，保留 `main.tex` 和 `refs.bib` 在一起。在该副本中打开终端。

```bash
latexmk -xelatex -synctex=1 main.tex
```

打开 `main.pdf`，检查中文标题、结果 80 分、公式编号、两个文献编号以及末尾的中英文条目。随附书目是虚构测试数据，不能作论文来源。用 XeLaTeX 配合 latexmk 时，第一次出现 `-no-pdf` 和 `.xdv` 可以是中间步骤，最终看任务退出状态和 PDF 修改时间。

### 学校模板用 BibTeX 怎么办

跟随模板已有的后端。示例用 `biblatex` 和 Biber。想单独验证 BibTeX 时复制一份 `main.tex` 为 `classic.tex`，用 `\usepackage{gbt7714}` 替换 biblatex 与 addbibresource 两行，再用下面两行替换 `\printbibliography`。执行 `latexmk -xelatex classic.tex`。

```tex
\bibliographystyle{gbt7714-numerical}
\bibliography{refs}
```

## 4　VS Code 里保存即编译

1. 按 Ctrl+Shift+X，搜索 `@id:James-Yu.latex-workshop`，核对 [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) 已安装并在当前窗口启用。远程窗口需核对远程扩展和 TeX 环境。
2. 用“打开文件夹”打开上述论文副本。把 [JSON 示例](../examples/vscode-settings.json) 的键合并到该项目的 `.vscode/settings.json`。空文件可直接复制完整内容。已有设置先备份，别覆盖其他设置。仅希望所有项目默认用 XeLaTeX 时才写用户设置。
3. 点开 `main.tex`，右下角语言模式选 LaTeX。按 Ctrl+Shift+P，搜 `LaTeX Workshop`，选 **Build with recipe / 使用配方构建**，再选 `latexmk (xelatex)`。若找不到命令，先检查扩展是否启用、是否在正确窗口，重新加载窗口。
4. Ctrl+Alt+V 打开 PDF，改一句话后 Ctrl+S，观察 PDF 刷新。Ctrl+Alt+J 从源码跳转；使用随附设置时双击 PDF 正文跳回。KDE 抢占快捷键时改用命令面板。详见[编译说明](https://github.com/James-Yu/LaTeX-Workshop/wiki/Compile)和[双向定位](https://github.com/James-Yu/LaTeX-Workshop/wiki/View)。

## 5　从真实报错中学到的几件事

| 先找日志中的第一条错误 | 处理 |
| --- | --- |
| `IEEEtran.cls` 找不到 | 安装 `texlive-publishers`，执行 `kpsewhich IEEEtran.cls` 应返回路径 |
| `algorithm.sty` 或 `algorithmic.sty` 找不到 | 安装 `texlive-science`，用 `kpsewhich` 分别查两个文件 |
| `Package caption Error`，每个 `\subfloat` 都报同一串怪词 | 先对照历史版本检查导言区 `\usepackage[...]{subfig}` 的字体参数。本次是 `normalsize` 中间混入一大段文字。不要直接改系统的 subfig.sty |
| 上百条 undefined reference / citation | 先修前面的错误，等 latexmk 完整运行。仍有问号再看 .bib 文件名、引用键、所选后端和 .blg 日志 |
| 字体回退或表格越界 | 生成 PDF 后对照投稿要求逐页检查。能生成 PDF 不代表排版符合模板 |

本机曾经使用的组合为 `\usepackage[caption=false,font=normalsize,labelfont=sf,textfont=sf]{subfig}`，只适合对应模板。处理正式稿先保留一份原件。
