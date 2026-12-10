系统架构
========

下图为随说明书发布的系统架构图，图片文件保持原样。图中概括了桌面程序、用户界面、本地计算服务和模型计算资源的关系。

.. figure:: _static/system-architecture.png
   :alt: JLU-TADF-AI 系统架构图
   :class: model-workflow
   :target: _static/system-architecture.png
   :width: 100%
   :align: center

   JLU-TADF-AI 系统架构。

任务处理
--------

用户在 Vue 3 页面选择结构或填写生成条件。Electron 桌面端启动本地 Django API；前端通过 API 请求发送文件和参数。Django 路由按任务类型调用对应服务：MOL2 光物理预测进入 SOGCN 服务；XYZ BDE 任务执行结构解析、描述符生成及目标键预测；分子生成请求调用候选池服务或条件生成服务。结果以 JSON 响应返回前端，下载任务由相应服务生成 JSON、CSV 或 ZIP 文件。

计算组件
--------

RDKit 用于 SMILES 解析、分子描述符、结构筛选及展示结构构建。BDE 流程从 XYZ 坐标按共价半径阈值推断邻接图，并按键型调用相应预测模型。部署环境可调用 GFN2-xTB、Multiwfn 和 s-dftd3 准备电子结构与色散描述符；摘要文件记录实际方法和计算时间。外部工具不可用或某项计算未完成时，以本次运行返回的摘要和警告为准。

数据与运行
----------

桌面应用、本地 API 和模型资源随软件部署。任务的结构文件、运行中间数据和日志由本地服务按任务目录组织；导出的结果由用户选择保存位置。应用退出时，本地服务随桌面程序结束。架构图展示组件关系，不展开各模型内部计算细节；模型计算见 :doc:`模型与方法 <principles>`。
