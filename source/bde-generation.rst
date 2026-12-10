BDE 条件分子生成
================

该模块根据键型及目标 BDE 调用相应 Conditional VAE 生成候选结构，并进行严格结构筛选和规范结构去重。候选记录包含代理 BDE 及其相对目标值的偏差。生成模型与 BDE 预测模块用途不同：代理值服务于生成筛选或诊断；要计算候选结构中实际可识别键的逐键预测值，仍需将三维 XYZ 输入 :doc:`TADF-BDE 预测 <bde-prediction>`。

界面与参数
----------

.. figure:: _static/screenshots/bde-generation.png
   :alt: BDE 条件分子生成参数及候选结果
   :class: app-screenshot
   :target: _static/screenshots/bde-generation.png
   :width: 100%
   :align: center

   BDE 条件分子生成参数设置及候选展示界面。

一次任务选择一种键型。当前界面允许选择 C–N、C–S 或 C–P；数量范围为 1–50，默认值 12；目标 BDE 的界面通用范围为 1–8 eV，前端按键型来源数据范围限制输入；允许偏差范围为 0.01–1.00 eV。界面显示的来源范围可从服务配置读取，范围表示来源数据覆盖情况，不是目标预测保证范围。

.. list-table:: 参数定义与计算用途
   :header-rows: 1
   :widths: 23 22 55

   * - 参数
     - 单位/范围
     - 用途
   * - 目标键型
     - C–N、C–S、C–P
     - 选择对应条件生成模型及目标键环境。
   * - 目标 BDE，``D_target``
     - eV；依键型来源范围
     - 输入的生成条件。
   * - 允许偏差，``ε``
     - 0.01–1.00 eV
     - 用于展示代理预测值与目标值的偏差关系；筛选作用依键型而异。
   * - 目标生成数量
     - 1–50；默认 12
     - 本次任务期望返回的候选数量。

生成与筛选
----------

候选由键型对应模型采样，然后依次检查结构解析与价态、分子连通性、电荷和自由基、元素组成、环结构、目标键类型及局部环境、适用域、结构警示和唯一性。结构筛选通过后，RDKit 构建用于展示的三维结构。

界面返回的代理 BDE 记为 ``D_proxy``，与目标值的绝对偏差为：

.. math::

   \delta_{\mathrm{BDE}} = \left|D_{\mathrm{proxy}} - D_{\mathrm{target}}\right|

C–N 结果采用部署代码中的代理误差和不确定性门槛。C–S 与 C–P 的代理 BDE 及偏差作为诊断字段返回，不作为严格通过门槛。允许偏差的 ``matched`` 状态不能单独解释为所有键型共同使用的硬性筛选规则。来源数据范围外的目标条件可能在采样前被拒绝。

运行与导出
----------

1. 选择键型并设置目标 BDE、允许偏差和生成数量。
2. 点击“开始生成”，等待候选结果和返回统计显示。
3. 查看候选卡片中的 SMILES、目标值、代理预测值及绝对偏差；检查目标键高亮位置。
4. 使用卡片下载单个结构，或点击“导出 CSV”保存列表。

CSV 字段包括 `id`、`target_bde`、`predicted_bde`、`absolute_deviation`、`generation_bond_type`、`screening_status`、`screening_gate_policy`、`bde_tolerance_matched`、`surrogate_diagnostic_only`、`valid`、`duplicate`、`canonical_smiles` 和 `raw_smiles` 等。字段解释见 :doc:`技术参考 <results-data>`。

返回数量可能少于目标数量，因为后端采用带采样上限的严格唯一采样；未通过筛选或重复的结构不会作为候选卡片返回。模型方法见 :doc:`条件分子生成 <principles>`。
