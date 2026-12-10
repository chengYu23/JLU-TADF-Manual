引用与参考文献
==============

软件引用
--------

引用软件时可写为：JLU-TADF-AI, Version 1.0.0，吉林大学邹陆一教授团队，软件使用说明书，`项目文档 <https://chengyu23.github.io/JLU-TADF-Manual/>`_，访问日期按实际使用日期填写。当前未提供软件 DOI，不应为软件虚构 DOI。

在论文中引用具体模型或计算方法时，应按其实际用途引用下列研究。SOGCN 和 MR-TADF 生成模型的引用也不代表本地部署权重已在用户数据上独立验证。

参考文献
--------

.. _ref-1:

[1] Li, Y.; Zhang, B.; Ren, A.; Wang, D.; Zhang, J.; Nie, C.; Su, Z.; Zou, L. SOGCN: Prediction of Key Properties of MR-TADF Materials Using Graph Convolutional Neural Networks. *Chemical Engineering Journal* **2024**, *501*, 157676. `doi:10.1016/j.cej.2024.157676 <https://doi.org/10.1016/j.cej.2024.157676>`_.

.. _ref-2:

[2] Yin, Y.-J.; Yin, L.-F.; Zhao, Y.; Xu, X.; Xia, Y.-Q.; Zhao, J.-J.; Bai, J.-Q.; Nan, G.-J.; Wang, J.-F.; Zou, L.-Y. Data-Driven Generation and Efficient Screening of MR-TADF Materials. *Chinese Chemical Letters* **2026**, *37* (9), 112633. `doi:10.1016/j.cclet.2026.112633 <https://doi.org/10.1016/j.cclet.2026.112633>`_.

.. _ref-3:

[3] Bannwarth, C.; Ehlert, S.; Grimme, S. GFN2-xTB—An Accurate and Broadly Parametrized Self-Consistent Tight-Binding Quantum Chemical Method with Multipole Electrostatics and Density-Dependent Dispersion Contributions. *Journal of Chemical Theory and Computation* **2019**, *15* (3), 1652–1671. `doi:10.1021/acs.jctc.8b01176 <https://doi.org/10.1021/acs.jctc.8b01176>`_.

.. _ref-4:

[4] Lu, T.; Chen, F. Multiwfn: A Multifunctional Wavefunction Analyzer. *Journal of Computational Chemistry* **2012**, *33* (5), 580–592. `doi:10.1002/jcc.22885 <https://doi.org/10.1002/jcc.22885>`_.

.. _ref-5:

[5] Lu, T. A Comprehensive Electron Wavefunction Analysis Toolbox for Chemists, Multiwfn. *The Journal of Chemical Physics* **2024**, *161* (8), 082503. `doi:10.1063/5.0216272 <https://doi.org/10.1063/5.0216272>`_.

.. _ref-6:

[6] Ehlert, S. Simple DFT-D3: Library First Implementation of the D3 Dispersion Correction. *Journal of Open Source Software* **2024**, *9* (103), 7169. `doi:10.21105/joss.07169 <https://doi.org/10.21105/joss.07169>`_.

.. _ref-7:

[7] Grimme, S.; Antony, J.; Ehrlich, S.; Krieg, H. A Consistent and Accurate ab Initio Parametrization of Density Functional Dispersion Correction (DFT-D) for the 94 Elements H–Pu. *The Journal of Chemical Physics* **2010**, *132* (15), 154104. `doi:10.1063/1.3382344 <https://doi.org/10.1063/1.3382344>`_.

第三方软件
----------

RDKit 用于分子结构解析与描述符计算，GFN2-xTB、Multiwfn 和 s-dftd3 用于 BDE 描述符准备。RDKit 没有官方期刊论文。其官方文档建议引用 “RDKit: Open-source cheminformatics”，并记录所用发行版本对应的 Zenodo DOI；本项目未在说明书中写入未核实的 RDKit 版本号。引用说明见 `RDKit 官方文档 <https://rdkit.org/docs/Overview.html#citing-the-rdkit>`_。软件部署时随附相应组件及其许可文本；再发布软件包时应一并保留上游许可和版权声明。算法与版本详情以相应发行包中的许可及版本信息为准。
