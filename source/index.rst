JLU-TADF-AI
===========

**TADF / MR-TADF 材料分子设计与性质预测软件使用说明书**

吉林大学 · 邹陆一教授团队 · Version 1.0.0

JLU-TADF-AI 面向热活化延迟荧光（TADF）和多重共振热活化延迟荧光（MR-TADF）材料研究，提供发光相关性质预测、MR-TADF 候选分子生成、C–N/C–S/C–P 键解离能（BDE）预测及 BDE 条件分子生成。

软件结合分子图模型、序列生成模型及计算化学描述符，处理结构文件或生成条件，并返回预测值、候选结构及相应导出数据。各模块的输入要求和操作流程见 :doc:`功能指南 <property-prediction>`。

.. figure:: _static/screenshots/home.png
   :alt: JLU-TADF-AI 首页与功能入口
   :class: app-screenshot
   :target: _static/screenshots/home.png
   :width: 100%
   :align: center

   JLU-TADF-AI 软件首页。

核心功能
--------

.. list-table:: 功能、输入与主要输出
   :header-rows: 1
   :widths: 22 27 37 14

   * - 功能模块
     - 主要输入
     - 主要输出
     - 使用指南
   * - 光物理性质预测
     - 优化后的 MOL2 三维结构
     - ΔEₛₜ、FWHM、PLQY、EQE
     - :doc:`打开 <property-prediction>`
   * - MR-TADF 分子生成
     - 候选数量（3–30）
     - 候选结构、SMILES、分子描述符
     - :doc:`打开 <mr-generation>`
   * - TADF-BDE 预测
     - XYZ 三维结构
     - 支持键的 BDE 及原子编号
     - :doc:`打开 <bde-prediction>`
   * - BDE 条件分子生成
     - 键型、目标 BDE、允许偏差、数量
     - 候选结构、代理 BDE 诊断信息
     - :doc:`打开 <bde-generation>`

开始使用
--------

- :doc:`安装与快速入门 <getting-started>`：安装、首次启动及示例预测。
- :doc:`软件概览 <overview>`：功能范围、输入输出及研究任务对应关系。
- :doc:`科研应用案例 <research-cases>`：按实际操作串联模块。
- :doc:`模型与计算方法 <principles>`：模型结构、描述符和实现说明。
- :doc:`技术参考 <results-data>`：文件规范、导出内容和数据管理。

.. list-table:: 软件信息
   :widths: 24 76

   * - 软件名称
     - JLU-TADF-AI
   * - 版本
     - 1.0.0（本文档对应版本）
   * - 开发团队
     - 吉林大学邹陆一教授团队
   * - 运行形式
     - Windows 桌面应用及本地计算服务
   * - 项目主页
     - `课题组网站 <https://www.x-mol.com/groups/zouly>`_

.. toctree::
   :maxdepth: 2
   :caption: 安装与入门
   :hidden:

   overview
   getting-started
   workspace
   desktop

.. toctree::
   :maxdepth: 2
   :caption: 功能指南
   :hidden:

   property-prediction
   mr-generation
   bde-prediction
   bde-generation

.. toctree::
   :maxdepth: 1
   :caption: 科研应用
   :hidden:

   research-cases

.. toctree::
   :maxdepth: 2
   :caption: 模型与技术参考
   :hidden:

   principles
   architecture
   results-data

.. toctree::
   :maxdepth: 1
   :caption: 维护与引用
   :hidden:

   faq
   references
