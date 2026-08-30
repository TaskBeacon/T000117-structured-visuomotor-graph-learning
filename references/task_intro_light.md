# 结构化视觉运动图学习：层级映射的形成、检索与动作准备

复杂动作技能要求个体从视觉信息中检索适当反应，但正确率提高和反应时缩短本身不足以说明所形成的知识如何组织。相同的刺激—反应对应关系既可以被逐项记忆，也可以通过共享特征形成层级结构；两种表征甚至可能产生相近的总体表现。结构化视觉运动图学习（Structured Visuomotor Graph Learning）通过操控视觉特征与手指反应之间的嵌套关系，并分析相邻试次的反应转移，研究学习者是否利用潜在结构选择动作。其方法学价值在于把表征组织与动作选择过程联系起来，同时保留能够检验视觉相似性、动作邻近性和重复促进效应的对照（Dykstra et al., 2022; Trach & McDougle, 2022, 2025）。

## 1. 范式提出与理论背景

层级规则学习研究表明，感觉输入与动作输出的组织会影响抽象规则的形成。Collins 和 Frank（2016）在二维视觉规则学习中发现，人们倾向于把可由相邻手指完成的动作归入同一规则集合；这一偏向在指令规定相反组织方式时仍可影响切换代价。由此，运动分组既是规则执行的结果，也可能约束学习者选择何种规则表征。该发现为采用“手—指对—单指”这一具有身体与空间基础的三级结构提供了依据，但运动邻近与空间邻近仍需通过实验区分。

Trach 和 McDougle（2022）将这一问题落实为八个刺激与八个按键的一一映射，提出以层级树上相邻反应节点间的距离预测反应时。2023 年的研究进一步加入强制反应程序，检验单次决策中各层信息何时开始影响动作选择；2025 年的正式论文扩展了结构破坏对照与多日练习实验。早期会议论文与正式论文属于同一研究路线，不能作为三次相互独立的完整重复验证（Trach & McDougle, 2022, 2023, 2025）。

这里的“图”指刺激—动作知识的假设组织形式。正式学习中的刺激顺序随机化，不要求参与者学习下一刺激的转移概率。另一些同样称为视觉运动图学习的研究则沿模块图或环形格状图生成刺激序列，其“边”表示经验中的转移关系（Kahn et al., 2025）。两类范式都研究结构学习，但一个主要操控静态映射关系，另一个主要操控时间统计；序列预测优势不能直接等同于本任务的层级检索优势。

## 2. 任务逻辑、流程与核心参数

典型刺激由两个形状、两种颜色和两种纹理全组合形成八个项目。每个项目始终对应一个按键，左右手各用四指，八选一随机猜测的正确概率为 12.5%。结构组将三个特征分别对应反应手、手内指对和指对内位置，例如形状决定左右手，颜色决定该手的哪一对手指，纹理决定指对中的具体手指。特征到层级的分配可在被试间平衡。参与者通过确定性正误反馈学习对应关系，不被明确告知层级，也不必发现层级才能完成任务。因此，“无结构指令”不能直接解释为学习完全无意识（Trach & McDougle, 2022, 2023）。

实验先以空间对应的按键任务估计运动基线：八个方框中的目标变色，参与者按下同位置按键，正确后出现 100 ms 全白方框间隔。接着进行三个表情与三个按键的简化练习，再进入正式映射学习。2025 年方案的学习试次采用“单刺激呈现与反应，最长 2.5 s—反馈 750 ms—下一试次”，超时单独提示加快反应；实验 1 每刺激至少呈现 125 次，实验 3 的同刺激结构破坏对照采用每刺激 55 次。原研究的实验 1 在学习前后均测量运动基线。不同研究阶段的暴露量和时限并不完全相同，复现时应指定所对应的实验版本（Trach & McDougle, 2025）。

核心因变量是按当前与前一试次共同分类的转移反应时，而非仅计算某个刺激的平均反应时。对于三级二叉树，同一反应重复的距离为 0；同一指对内换指为 2；同手换指对为 4；换手为 6。该距离表示假设树上的边数，不表示厘米距离或真实神经传导路径。层级模型预测距离增加伴随反应变慢；特征模型预测变化的视觉特征越多，反应越慢；平坦模型只区分重复和非重复。三者具有可区分的预测，例如换手试次无论还改变几个低层特征，其层级距离均为 6（Trach & McDougle, 2022）。

运动校正将特定手指转移的基线平均反应时，从学习阶段相同转移的反应时中扣除。通常还限制分析于连续两次均正确的试次，以减少未学会映射和错误后调整的影响。Dykstra 等人（2022）说明，全转移矩阵能够检出一般“切换—重复”对比遗漏的邻近组织。因此，分析应保留每个转移的有效试次数、正确率和反应分布，并比较多种模型；单一换手代价不足以确认层级树。

## 3. 主要行为与神经科学发现

### 3.1 结构检索与动作准备的时间进程

行为证据支持学习者利用映射结构组织检索。早期研究中，经运动基线校正后，转移反应时的模式更符合树结构预测，而不只是视觉特征变化数量；特别是换手以后，低层指对是否同时改变不再产生同样的追加代价（Trach & McDougle, 2022）。正式论文进一步发现，破坏结构后这种距离梯度不能照常重现。同刺激伪随机映射对照尤其有助于排除仅由刺激外观造成的解释，但该对照仍可表现动作邻近效应，不能把“结构破坏”理解为所有反应之间完全等距（Trach & McDougle, 2025）。

转移分析只观察最终作答，无法单独判定动作准备是否随检索展开。强制反应方法对此提供补充：参与者听到四个相隔 400 ms 的提示音，并与第四声同步按键；研究者改变视觉刺激出现时点，使准备时间覆盖约 100—1,200 ms。早期视觉运动习惯研究已证明，这种方法可在短准备时间下显露随后被新反应替代的旧映射，因而区分反应准备与最终反应表达（Hardwick et al., 2019）。层级映射研究利用相同原则，检验短准备时间下错误落在哪一级（Trach & McDougle, 2023）。

若目标属于某一指对，错误可来自另一只手、同手另一指对或同指对另一指。三类错误分别有四、二、一种可能反应，必须校正机会数量才能比较。结构化映射学习后的错误概率随准备时间呈有序变化：高层选择较早得到解决，低层具体手指选择较晚完成。计算模型以不同层级的准备时间分布描述这一过程，支持检索中的部分信息已经影响候选动作集合。该证据允许层级加工时间重叠，不能据此断言每一级必须完全结束后下一级才启动（Trach & McDougle, 2023）。

### 3.2 神经证据的适用范围

现有核心八刺激层级映射研究主要提供行为与计算证据，尚不能把树距离效应定位到某一脑区。相关脑电图（electroencephalography, EEG）研究为“结构可以被独立表征”提供支持：Collins 等人（2014）在规则学习中发现，与个体自发构建的规则集合相符的事件相关电位差异和多电极解码信息，并观察到这些指标与后续迁移相关。它们来自不同的规则学习设计，不能视为本任务已有特定 EEG 生物标志物。

加工顺序也依赖任务操作。Cellier 等人（2022）在具有明确情境线索的层级控制任务中，利用时间—频率分辨的表征相似性分析，观察到情境、相关特征和反应规则表征的层级互动，同时存在时间重叠。这与严格逐级串行的解释不符，却可与本任务的“高层优先、部分并行”解释相容。两项研究分别测量神经表征时间进程和准备时间条件下的错误分布；指标之间的对应仍需在同一映射任务内直接检验。

功能磁共振成像（functional magnetic resonance imaging, fMRI）的近期进展主要来自序列型视觉运动图学习。Kahn 等人（2025）比较模块图与环形格状图，发现前者在外侧枕叶皮层形成更稳定、可区分的刺激表征；该研究未发现相应的内侧颞叶图结构效应。Loman 等人（2026）对相关数据的学习阶段进行动态连接分析，发现部分系统间整合与反应速度的关系随图类型变化。两项研究使用同一实验数据来源的不同分析，不能计为独立影像重复。其意义在于提示视觉表征和网络协同均可能参与结构学习，尚不足以确认本任务存在沿层级树逐节点移动的神经过程。

## 4. 范式发展与主要应用

该范式的发展将两个研究目标区分开来：学习结束后的知识组织，以及检索尚未完成时的动作选择。前者可通过转移矩阵和模型比较测量，后者需要主动限制准备时间。因而，跨试次距离效应与试次内层级错误梯度应作为相互补充的结果，而不宜将一种指标直接替代另一种。强制反应研究也提醒，常规自由反应中的高正确率可能掩盖竞争性的候选动作；训练导致反应更快，并不充分说明表征已简化为直接检索（Hardwick et al., 2019; Trach & McDougle, 2023）。

正式论文的多日练习实验显示，八天训练后仍可观察到结构化动作选择特征。这为研究熟练化过程中层级检索是否保留提供了依据，但八天实验训练不等同于多年专业技能训练，也未直接验证乐谱阅读等自然技能（Trach & McDougle, 2025）。进一步检验迁移时，应区分对原刺激的熟练、对新特征组合的泛化，以及更换反应器官后能否保留结构知识；这些检验涉及不同的表征不变性，现有八刺激学习结果不能自动回答。

临床解释目前只能借助紧邻的任意视觉运动关联学习证据提出假设。McDougle 等人（2022）报告，一名严重内侧颞叶损伤患者在某些运动学习任务中仍有进步，却无法获得所测试的任意动作—结果映射。这提示“运动任务”并不排除关系记忆和策略检索的参与。然而，该患者研究并未使用这里的八刺激层级树任务，且单病例不能确立本任务的疾病特异性。儿童、老年人或神经疾病患者中的应用仍需分别验证视觉辨别、八指操作、规则理解和学习暴露是否可比。

## 5. 测量效度与解释边界

构念效度首先取决于竞争解释是否得到充分控制。运动基线能够减少固有手指转移差异，但基线中的直接位置反应与学习阶段的记忆检索并不等价，简单相减不能保证全部空间注意和运动准备效应消失。Collins 和 Frank（2016）的结果表明，动作聚类本身会塑造规则组织；Dykstra 等人（2022）也显示，刺激分类和反应位置能改变转移矩阵。因此，层级、视觉特征、物理距离与邻近模型应在相同有效试次上比较，并报告控制条件中的残余结构。

反馈后的行为调整是另一混淆来源。任意刺激—动作学习中的错误后减速会受到工作记忆负荷和选择策略影响，不能统一解释为一般控制能力增强（McDougle, 2022）。仅纳入连续正确试次有助于限制这种影响，但会使估计偏向已掌握映射的阶段。学习较慢者会贡献较少有效转移，从而降低与快速学习者比较时的可比性。正确率、超时率、学习进程和距离效应宜分别报告，避免将低正确率造成的数据稀疏误判为缺乏层级表征。

现有核心研究尚未建立该任务距离斜率、模型优势或层级错误指标的标准重测信度与临床常模。多日练习中持续存在的群体结构效应，并不等于个体排名在复测时稳定。基线和学习反应时相减会同时带入两部分估计误差，较少的转移重复及不均衡的有效试次还会增加不确定性。用于个体差异研究前，需要预先评估分半稳定性、跨会话一致性和模型参数可恢复性，并用独立样本检验。模型拟合优度支持的是候选解释中的相对优势，不能作为心理表征唯一形式或脑机制因果性的证明（Trach & McDougle, 2022, 2023, 2025）。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整实验源码 | T000117 | 中文本地行为实验 | [T 仓库](https://github.com/TaskBeacon/T000117-structured-visuomotor-graph-learning) |
| 浏览器预览源码 | H000117 | 缩短的行为演示 | [H 仓库](https://github.com/TaskBeacon/H000117-structured-visuomotor-graph-learning) |
| 网页体验 | H000117 | 直接运行浏览器预览 | [开始体验](https://taskbeacon.github.io/psyflow-web/?task=H000117-structured-visuomotor-graph-learning) |

上述公开仓库与官方任务清单中的运行入口已核验。T000117 是完整本地行为实现，并非 EEG 或 MRI 采集方案；H000117 保留映射和主要试次时序，但缩为 66 次运动基线、6 次练习和 32 次学习，共 104 次，不能替代充分训练后的结构效应测量。

### 6.2 实现流程与关键参数

TaskBeacon 当前版本依次采用指导语、262 次运动基线、15 次三刺激练习、八刺激预览和 5 个学习区组，每组 88 次，共 717 次。基线包括 5 次热身及覆盖 64 种有向转移各 4 次的序列；学习阶段每刺激呈现 55 次。实验者在开始时选择结构组或结构破坏组，组内映射固定，无在线自适应。

![结构化视觉运动图学习任务流程](../task_flow.png)

图 1. 当前实现的顺序为运动基线、简化练习和正式学习；图中后两行表示两种被试间条件。基线绿色目标对应 A/S/D/F/H/J/K/L，按对后进入 100 ms 全白间隔。练习中猫、蛙、熊猫分别对应 H/J/K，操作上不限时；基线和练习使用 3,600 s 技术上限。正式学习采用红/紫、方/圆、点/条纹的八种组合，刺激出现后最多 2.5 s 作答，随后反馈 750 ms，无时长抖动。结构组中方形对应左手、圆形对应右手；紫色对应各手左侧指对、红色对应右侧指对；点纹/条纹分别对应指对左/右位置。例如紫方点对应 A。结构破坏组按“红方点、紫圆条、紫方条、红圆点、红方条、紫方点、紫圆点、红圆条”依次对应 A/S/D/F/H/J/K/L，故同一紫方点改对应 J。正确显示“★ +1”，错误显示“×”，超时显示加快作答提示；没有难度滴定，现有仓库文件无法确认积分是否兑换金钱。

本地版采用固定特征—层级分配及原文较短暴露量，只保留学习前运动基线，未包含强制反应和多日训练。输出保留正确率、反应时、超时、前一刺激、前一正确按键、特征变化数及 0/2/4/6 图距离；图距离是预定义模型量，在结构破坏组中也保留以供对照，不能作为参与者已形成层级的证据。原文的特征平衡、学习后基线及准备时间操控仍需在对应研究设计中另行安排（Trach & McDougle, 2025）。

## 参考文献

Cellier, D., Petersen, I. T., & Hwang, K. (2022). Dynamics of hierarchical task representations. *The Journal of Neuroscience, 42*(38), 7276–7284. [https://doi.org/10.1523/JNEUROSCI.0233-22.2022](https://doi.org/10.1523/JNEUROSCI.0233-22.2022)

Collins, A. G. E., Cavanagh, J. F., & Frank, M. J. (2014). Human EEG uncovers latent generalizable rule structure during learning. *The Journal of Neuroscience, 34*(13), 4677–4685. [https://doi.org/10.1523/JNEUROSCI.3900-13.2014](https://doi.org/10.1523/JNEUROSCI.3900-13.2014)

Collins, A. G. E., & Frank, M. J. (2016). Motor demands constrain cognitive rule structures. *PLOS Computational Biology, 12*(3), Article e1004785. [https://doi.org/10.1371/journal.pcbi.1004785](https://doi.org/10.1371/journal.pcbi.1004785)

Dykstra, T., Smith, D. M., Schumacher, E. H., & Hazeltine, E. (2022). Measuring task structure with transitional response times: Task representations are more than task sets. *Psychonomic Bulletin & Review, 29*(5), 1812–1820. [https://doi.org/10.3758/s13423-021-02035-3](https://doi.org/10.3758/s13423-021-02035-3)

Hardwick, R. M., Forrence, A. D., Krakauer, J. W., & Haith, A. M. (2019). Time-dependent competition between goal-directed and habitual response preparation. *Nature Human Behaviour, 3*(12), 1252–1262. [https://doi.org/10.1038/s41562-019-0725-0](https://doi.org/10.1038/s41562-019-0725-0)

Kahn, A. E., Szymula, K., Loman, S., Haggerty, E. B., Nyema, N., Aguirre, G. K., & Bassett, D. S. (2025). Network structure influences the strength of learned neural representations. *Nature Communications, 16*, Article 994. [https://doi.org/10.1038/s41467-024-55459-5](https://doi.org/10.1038/s41467-024-55459-5)

Loman, S., Caciagli, L., Patankar, S. P., Kahn, A. E., Szymula, K. P., Nyema, N., & Bassett, D. S. (2026). Time-resolved functional connectivity during visuomotor graph learning. *NeuroImage, 325*, Article 121617. [https://doi.org/10.1016/j.neuroimage.2025.121617](https://doi.org/10.1016/j.neuroimage.2025.121617)

McDougle, S. D. (2022). Post-error slowing during instrumental learning is shaped by working memory-based choice strategies. *Neuroscience, 486*, 37–45. [https://doi.org/10.1016/j.neuroscience.2021.10.016](https://doi.org/10.1016/j.neuroscience.2021.10.016)

McDougle, S. D., Wilterson, S. A., Turk-Browne, N. B., & Taylor, J. A. (2022). Revisiting the role of the medial temporal lobe in motor learning. *Journal of Cognitive Neuroscience, 34*(3), 532–549. [https://doi.org/10.1162/jocn_a_01809](https://doi.org/10.1162/jocn_a_01809)

Trach, J. E., & McDougle, S. D. (2022). Climbing the tree: Structured hierarchical representations in visuomotor maps. In J. Culbertson, A. Perfors, H. Rabagliati, & V. Ramenzoni (Eds.), *Proceedings of the 44th Annual Conference of the Cognitive Science Society* (pp. 526–532). Cognitive Science Society. [https://escholarship.org/uc/item/3kq252jz](https://escholarship.org/uc/item/3kq252jz)

Trach, J. E., & McDougle, S. D. (2023). Structured dynamics of hierarchical action selection. In M. Goldwater, F. K. Anggoro, B. K. Hayes, & D. C. Ong (Eds.), *Proceedings of the 45th Annual Conference of the Cognitive Science Society* (pp. 427–433). Cognitive Science Society. [https://escholarship.org/uc/item/00q1v22d](https://escholarship.org/uc/item/00q1v22d)

Trach, J. E., & McDougle, S. D. (2025). Mental graphs structure the storage and retrieval of visuomotor associations. *Nature Human Behaviour, 9*, 1898–1912. [https://doi.org/10.1038/s41562-025-02217-2](https://doi.org/10.1038/s41562-025-02217-2)
