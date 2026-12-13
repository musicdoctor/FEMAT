# FEMAT 五行音乐多维特征分析工具包

投稿前内部核对版。建议先上传至 GitHub 私有仓库。

## 使用
安装 Python 及依赖，在项目根目录运行：

```sh
python -m pip install -r requirements.txt
python scripts/classify.py --values 0.4 5 75 4
python scripts/classify.py --validate
python scripts/measure.py examples/onsets.txt --tempo examples/tempo.txt
python scripts/agreement.py data/expert_ratings.csv
python scripts/analyze.py
```

四项输入依次为平均IOI（秒）、长间隔（严格大于1秒）占比（百分数）、平均速度（BPM）、速度CV（百分数）。示例为模拟数值。模型推荐两个候选调式，不能替代人工综合归调。结合表5、图10、乐谱、声学图谱及听觉复核，必要时扩大候选范围或暂缓归调。

## 文件
- data：25首五维12项数据、匿名专家归调、参考特征及统计数据。
- scripts：指标计算、随机森林、专家一致性、置换检验、模型比较和嵌套验证。
- results：逐曲预测与模型比较结果。
- docs：表5 Excel及中英文图10。
- examples：模拟起音及速度输入。

本次实际复算固定随机森林留一验证为18/24、23/24；专家一致率24/26，κ=0.904587。上述分类结果为模型比较后的探索性内部结果，不是独立验证。嵌套验证评估的是模型选择流程。已测试随机森林、指标计算、一致性及置换检验；其余比较脚本本次未重跑。

## 公开前核对
十面埋伏平均速度采用作者确认的208 BPM，速度CV仍为原数据；部分音级指标来自图谱估读，须核对原始计数。统计脚本置换次数19999，与论文其他运行次数可能不同。表5和图10沿用已有稿件版本。未完整复现原始音频特征提取。匿名专家数据、图表及数据公开须经作者确认，确定许可证后再发布。未包含原始录音、乐谱或签名表。暂无DOI。
