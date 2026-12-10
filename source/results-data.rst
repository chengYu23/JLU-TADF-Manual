输入文件与结果数据
==================

输入文件
--------

.. list-table:: 模块实际接收的主要输入
   :header-rows: 1
   :widths: 23 29 48

   * - 功能
     - 输入
     - 要求
   * - 光物理性质预测
     - MOL2
     - 单个已优化结构，含 MOLECULE、ATOM、BOND 段及坐标、键连接。
   * - MR-TADF 分子生成
     - 数量参数
     - 无需上传输入分子文件。
   * - TADF-BDE 预测
     - XYZ
     - 单帧结构，含原子数量、注释及元素坐标；键连接由坐标推断。
   * - BDE 条件分子生成
     - 键型、目标 BDE、容差、数量
     - 数值范围和来源区间依界面及键型配置。

SMILES 是生成结果和分子结构表示，不是上述两个预测页面的直接上传格式。MOL、SDF 等内部转换或中间文件也不代表前端模块支持相应上传。

导出文件
--------

.. list-table:: 各模块导出类型
   :header-rows: 1
   :widths: 24 24 52

   * - 模块
     - 文件
     - 说明
   * - 光物理性质预测
     - JSON
     - 预测响应及输入文件等任务信息。
   * - MR-TADF 分子生成
     - 单分子结构文件；每个候选可单独下载
     - SMILES、结构记录及界面描述符；实际按钮取决于页面返回结果。
   * - TADF-BDE 预测
     - ZIP
     - 预测结果、检测键、输入结构、MOL 转换文件及描述符摘要。
   * - BDE 条件分子生成
     - 单分子结构文件、CSV
     - 候选标识、目标及代理 BDE、键型、筛选状态和 SMILES。

MR-TADF 生成页面提供单个候选结构下载，没有批量 CSV 按钮；后端任务归档中的 CSV 并非页面导出控件。后端归档 CSV 使用 `smiles`、`inchikey`、`MW`、`LogP`、`HBA`、`HBD` 和 `valid` 等列。

TADF-BDE CSV 中 `prediction_results.csv` 的列说明见 :doc:`TADF-BDE 预测 <bde-prediction>`。`detected_bonds.csv` 包含 `atom_i`、`atom_j`、`element_i`、`element_j` 和 `model_key`；描述符摘要列出描述符名、采用方法和运行时间。`missing_features` 为空表示输出记录未标记缺失项。

BDE 条件生成 CSV 的常用字段如下：

.. list-table:: `bde_candidates_*.csv` 主要字段
   :header-rows: 1
   :widths: 30 70

   * - 字段
     - 含义
   * - `id`
     - 候选记录标识。
   * - `target_bde`, `predicted_bde`
     - 目标键解离能和代理模型预测值，单位 eV。
   * - `absolute_deviation`
     - 代理预测值与目标值的绝对差，单位 eV。
   * - `generation_bond_type`
     - 本次生成选择的键型。
   * - `screening_status`, `screening_gate_policy`
     - 筛选状态及所采用门槛策略。
   * - `bde_tolerance_matched`, `surrogate_diagnostic_only`
     - 容差比较结果及代理值是否仅作诊断。
   * - `valid`, `duplicate`
     - 结构有效性和重复标记。
   * - `canonical_smiles`, `raw_smiles`
     - 规范化结构串和生成的原始结构串。

缺失字段按空单元格或空值处理；不要将空值解释成数值零。原子编号对应输入结构中的原子顺序，保留原始文件以便复查。

示例文件
--------

- 光物理性质预测：:download:`30-SQAO-gs.mol2 <_static/examples/30-SQAO-gs.mol2>`。
- TADF-BDE 预测：:download:`BMesDABNA.xyz <_static/examples/BMesDABNA.xyz>`。

数据管理
--------

按任务保存原始结构、软件版本、生成参数和导出文件。跨分子比较时，记录 BDE 描述符摘要中的实际方法；不同描述符流程所得结果应分别标识。预测和代理结果适合候选比较，重要结论可继续通过独立计算或实验检查。
