# Fluid-Mechanics

《Fluid Mechanics》第二英文版 LaTeX 重排本，含書前資料、目錄、16 章、141 節、136 張編號插圖及原書索引。

在本目錄執行以下指令即可重編。測試使用 Tectonic 0.17.0，首次執行可能需連網取得 TeX 套件與字型。

~~~sh
tectonic main.tex --keep-logs
~~~

- [全書 PDF](main.pdf) 的第 1 頁由 [cover.tex](cover.tex) 直接繪製，第 2 頁留白。
- [主檔](main.tex) 引用 chapter1.tex 至 chapter16.tex，各章按原始掃描頁保留搜尋標記，例如「% Source PDF 100」。索引保留原書印刷頁碼，點擊即可前往新版相應位置。
- [figures](figures/) 內的 fig001.tex 至 fig136.tex 各含一張 TikZ 圖。肖像及出版社徽記保留兩個 PNG 圖檔。
- [最小可編譯原始碼包](fluid-mechanics-latex.zip) 解壓後可獨立重編，無須原書掃描檔、暫存資料或 Python。
- [校對記錄](PROOFREADING.md) 列出分章對應、檢查方式、原書疑點及編排差異。
- [離線對照頁](compare.html) 需與 proof 資料夾一起保留。可按章、原始掃描頁序或圖號瀏覽，並使用方向鍵翻頁。
