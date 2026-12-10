光物理性质预测
==============

该模块读取优化后的 MOL2 分子结构及其键连接，以部署的性质预测模型计算 ΔEₛₜ、FWHM、PLQY 和 EQE。当前页面每次处理一个结构文件。模型方法见 :doc:`SOGCN <principles>`。

界面与输入
----------

.. figure:: _static/screenshots/property-prediction.png
   :alt: 光物理性质预测操作界面
   :class: app-screenshot
   :target: _static/screenshots/property-prediction.png
   :width: 100%
   :align: center

   光物理性质预测的文件输入、结构显示与结果区域。

接受扩展名为 `.mol2` 的文件。文件应包含 `@<TRIPOS>MOLECULE`、`@<TRIPOS>ATOM` 和 `@<TRIPOS>BOND` 段：MOLECULE 段给出分子标题及原子、键数量等信息；ATOM 段给出原子编号、名称、三维坐标及原子类型；BOND 段给出键两端原子编号和键类型。软件会标准化 MOL2 原子信息后构建模型输入。请提供单个、具有合理价态和非重叠三维坐标的已优化分子结构；用于描述的原子连接关系来自文件中的 BOND 段。

可下载项目随附的真实示例：:download:`30-SQAO-gs.mol2 <_static/examples/30-SQAO-gs.mol2>`。

运行与结果
----------

1. 打开“光物理性质预测”，载入 MOL2 文件；解析完成后在结构区检查构型。
2. 点击“开始预测”，等待按钮状态恢复。
3. 在结果区域读取四个指标及其单位。点击“下载 JSON 结果”保存结构化结果。

.. list-table:: 输出指标
   :header-rows: 1
   :widths: 15 39 34 12

   * - 字段
     - 英文名称
     - 含义
     - 单位
   * - ΔEₛₜ
     - Singlet–Triplet Energy Gap
     - 最低单重态与最低三重态能级之差
     - eV
   * - FWHM
     - Full Width at Half Maximum
     - 发射谱半峰全宽
     - nm
   * - PLQY
     - Photoluminescence Quantum Yield
     - 光致发光量子产率
     - %
   * - EQE
     - External Quantum Efficiency
     - 发光器件外量子效率
     - %

JSON 文件字段
-------------

页面导出的 JSON 采用以下结构：

.. list-table:: 光物理性质结果 JSON
   :header-rows: 1
   :widths: 30 20 50

   * - 字段
     - 单位
     - 含义
   * - `input.name`
     - —
     - 上传文件名。
   * - `input.format`
     - —
     - 输入结构格式（`mol2`）。
   * - `result.model`, `result.inputType`
     - —
     - 后端返回的模型和输入类型标识。
   * - `result.est`
     - eV
     - ΔEₛₜ 预测值。
   * - `result.fwhm`
     - nm
     - FWHM 预测值。
   * - `result.extra.plqy`, `result.extra.eqe`
     - %
     - PLQY 与 EQE 预测值。
   * - `exportedAt`
     - ISO 8601 时间
     - 浏览器生成导出文件时的时间。

ΔEₛₜ 的定义为 ``E(S₁) − E(T₁)``。预测值可用于候选分子间的并列比较；PLQY 和 EQE 的具体训练标签测量条件没有随软件界面公开，故不据此推断器件实验条件或材料等级。EQE 属于器件指标。

结果以 JSON 下载。其字段以本次模型响应及前端序列化对象为准；跨版本使用时请同时记录软件版本和输入文件名。模型引用见 `[1] <https://doi.org/10.1016/j.cej.2024.157676>`_。
