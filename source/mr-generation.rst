MR-TADF 分子生成
================

该模块采用 Transformer-VAE 对分子 SMILES 序列进行编码、潜变量采样和序列解码，再经 RDKit 结构解析、MR-TADF 骨架规则筛选及去重返回候选分子。论文背景见 `[2] <https://doi.org/10.1016/j.cclet.2026.112633>`_；部署工作流见 :doc:`模型与计算方法 <principles>`。

界面与参数
----------

.. figure:: _static/screenshots/mr-generation.png
   :alt: MR-TADF 分子生成操作界面
   :class: app-screenshot
   :target: _static/screenshots/mr-generation.png
   :width: 100%
   :align: center

   MR-TADF 候选分子生成及结果展示界面。

界面提供“目标生成数量”滑块，可设置 3–30 个候选。模型名称和基础生成配置由当前软件固定选择，不作为用户可调参数。

生成与筛选
----------

后端维护候选池，并在模型后台任务中补充候选；用户提交任务时，服务从可用候选记录中挑选并校验所需结果，必要时触发补充流程。因此，单次页面请求可能返回候选池已有记录，也可能涉及新的模型采样；不应将每次点击都解释为从零开始完整生成。候选池按规范 SMILES 和 InChIKey 等结构标识去重，并执行 RDKit 化学结构校验和 MR 骨架筛选。

筛选策略包含结构有效性、单一连通性、中性电荷、无自由基、元素范围、分子量及重原子范围、5/6 元环及芳香骨架特征。具体固定阈值由部署版本的后端策略决定，页面不提供调节入口。

操作与结果
----------

1. 打开“MR-TADF 分子生成”，设置目标生成数量。
2. 点击“开始生成”，等待候选结构出现在结果区。
3. 检查 SMILES 与结构显示；可以点击“复制 SMILES”或下载单个候选结构。
4. 描述符表格信息随候选记录返回；有批量导出控件时可导出 CSV。

.. list-table:: 界面描述符
   :header-rows: 1
   :widths: 23 77

   * - 名称
     - 说明
   * - Molecular Weight
     - RDKit `Descriptors.MolWt` 计算的分子量，Da。
   * - LogP
     - RDKit `Descriptors.MolLogP` 估算的辛醇–水分配系数对数。
   * - HBA / HBD
     - RDKit `CalcNumHBA` / `CalcNumHBD` 规则计算的氢键受体数和供体数。
   * - Ring Count
     - RDKit 环信息中的环数；与不同环分解定义的计数可能不同。

SMILES 或结构文件可作为后续结构处理的起点。光物理性质预测需已优化的 MOL2 文件；若需该计算，应在外部完成构象建立、几何优化及 MOL2 导出，再进入 :doc:`光物理性质预测 <property-prediction>`。
