TADF-BDE 预测
=============

该模块读取一个 XYZ 三维结构，按元素和坐标推断分子邻接关系，定位其中 C–N、C–S 和 C–P 键，并计算相应逐键 BDE。文件上传后执行结构解析、描述符准备和支持键预测；选择结构上的键或左侧键记录时，界面读取已返回的对应结果。批量范围是当前单个分子中的全部已识别支持键。

界面与输入
----------

.. figure:: _static/screenshots/bde-prediction.png
   :alt: TADF-BDE 预测结构与逐键结果界面
   :class: app-screenshot
   :target: _static/screenshots/bde-prediction.png
   :width: 100%
   :align: center

   TADF-BDE 预测的分子结构、支持键和结果展示界面。

XYZ 文件首行为原子数，第二行为注释，其后每行依次写元素符号及 x、y、z 坐标（Å）。XYZ 本身不含化学键连接或键级；软件根据共价半径与原子间距离建立邻接关系，再筛选支持的元素对。识别阈值和推断结果受输入构型影响，因此应使用原子坐标完整、键长合理且单帧的三维结构。

可下载项目测试过的示例：:download:`BMesDABNA.xyz <_static/examples/BMesDABNA.xyz>`。

任务步骤
--------

1. 打开“TADF-BDE 预测”，载入 `.xyz` 文件。
2. 等待结构和支持键列表出现，并核对原子编号与目标键。
3. 等待预测结果加载完成；选择键可查看该键的 BDE，点击“预测全部支持键”查看当前结构中所有支持键。
4. 完成后下载 ZIP 结果包。

预测值以 eV 返回。对称等价键会显示组编号和组大小；组内逐键模型输出取算术平均并回写为统一结果。BDE 表示指定计算定义下的键均裂能量指标。训练标签的热力学校正细节未在运行输出中暴露，因此本文不将该结果进一步指定为 298 K 键解离焓。

ZIP 内容与字段
--------------

结果包包括预测结果 CSV/JSON、检测到的键、原始 XYZ、转换 MOL 文件及描述符摘要。CSV 的核心列如下：

.. list-table:: `prediction_results.csv` 字段
   :header-rows: 1
   :widths: 25 14 61

   * - 字段
     - 单位
     - 说明
   * - `molecule`
     - —
     - 分子标识。
   * - `atom_i`, `atom_j`
     - —
     - 目标键两端原子编号。
   * - `element_i`, `element_j`, `bond_type`
     - —
     - 原子元素及键型。
   * - `prediction_ev`
     - eV
     - 对称处理后的 BDE 预测值。
   * - `symmetry_group`, `symmetry_size`
     - —
     - 对称组标识及组内键数。
   * - `model_key`, `experiment_id`
     - —
     - 模型选择标识和部署实验标识。
   * - `missing_features`
     - —
     - 缺失描述符名称；空值表示无缺失项。

JSON 文件字段
--------------

`prediction_results.json` 顶层字段与逐键结果如下：

.. list-table:: TADF-BDE JSON 字段
   :header-rows: 1
   :widths: 30 20 50

   * - 字段
     - 类型
     - 含义
   * - `molecule`, `input_file`
     - 字符串
     - 分子标识和输入 XYZ 文件名。
   * - `supported_bond_count`
     - 整数
     - 本次识别并提交预测的支持键数量。
   * - `descriptors`
     - 对象
     - 描述符计算状态、分子信息、采用的方法、警告及耗时；具体子字段随运行结果变化。
   * - `results`
     - 数组
     - 逐键预测记录。
   * - `results[].atom_i`, `results[].atom_j`
     - 整数
     - 目标键两端的原子编号。
   * - `results[].element_i`, `results[].element_j`, `results[].bond_type`
     - 字符串
     - 两端元素及键型。
   * - `results[].prediction_ev`
     - 数值（eV）
     - 对称处理后的 BDE 预测值。
   * - `results[].symmetry_group`, `results[].symmetry_size`
     - 字符串、整数
     - 对称组标识及组内键数。
   * - `results[].model_key`, `results[].experiment_id`
     - 字符串
     - 模型选择标识及部署实验标识。
   * - `results[].missing_features`
     - 字符串数组
     - 本条记录缺失的描述符名称；空数组表示未标记缺失项。

JSON 的 `results` 数组记录逐键结果；CSV 文件另提供便于表格处理的列。描述符对象中的方法与运行信息应结合本次导出内容读取。

BDE 可比较同一输入和模型条件下的键强度，帮助定位可进一步研究的弱键位点。此结果不直接等同于器件寿命或分子稳定性实验结论。方法见 :doc:`TADF-BDE 模型 <principles>`。
