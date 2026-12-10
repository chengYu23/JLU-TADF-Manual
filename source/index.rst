JLU-TADF-AI 软件使用说明书
==========================

**吉林大学 · 邹陆一教授团队**

TADF / MR-TADF 材料分子设计与性质预测平台

Version 1.0.0

JLU-TADF-AI 是由吉林大学邹陆一教授团队开发的人工智能辅助分子设计与性质预测软件，面向 TADF 和 MR-TADF 材料研究，提供光物理性质预测、候选分子生成及化学键解离能分析等功能。

核心功能
--------

光物理性质预测
~~~~~~~~~~~~~~

基于 SOGCN 模型，预测 TADF 分子的单重态–三重态能隙、发射光谱半峰全宽、光致发光量子产率及外量子效率（参考文献 :ref:`[1] <ref-1>`）。

MR-TADF 分子生成
~~~~~~~~~~~~~~~~

基于 Transformer-VAE 模型生成 MR-TADF 候选分子，支持结构筛选、三维结构查看及候选分子导出。

TADF-BDE 预测
~~~~~~~~~~~~~

预测 TADF 分子中 C–N、C–S 和 C–P 键的键解离能，支持单键分析及批量预测。

BDE 条件分子生成
~~~~~~~~~~~~~~~~

根据指定键型和目标键解离能生成候选分子，支持目标键识别、结构筛选及结果导出。


.. toctree::
   :maxdepth: 2
   :caption: 开始使用
   :hidden:

   overview
   getting-started
   workspace

.. toctree::
   :maxdepth: 3
   :caption: 功能指南
   :hidden:

   property-prediction
   mr-generation
   bde-prediction
   bde-generation
   results-data

.. toctree::
   :maxdepth: 2
   :caption: 部署与支持
   :hidden:

   desktop
   principles
   architecture
   references
