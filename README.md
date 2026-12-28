# Awesome LLM-RLVR [🔥📜]
[![Auto Update Papers](https://github.com/smiles724/Awesome-LLM-RLVR/actions/workflows/arxiv-update.yml/badge.svg)](https://github.com/smiles724/Awesome-LLM-RLVR/actions/workflows/arxiv-update.yml)

<div align="center">
  <a href="https://github.com/smiles724/Awesome-LLM-RLVR/stargazers"><img src="https://img.shields.io/github/stars/smiles724/Awesome-LLM-RLVR?style=for-the-badge" alt="Stargazers"></a>
  <a href="https://github.com/smiles724/Awesome-LLM-RLVR/network/members"><img src="https://img.shields.io/github/forks/smiles724/Awesome-LLM-RLVR?style=for-the-badge" alt="Forks"></a>
  <a href="https://github.com/smiles724/Awesome-LLM-RLVR/graphs/contributors"><img src="https://img.shields.io/github/contributors/smiles724/Awesome-LLM-RLVR?style=for-the-badge" alt="Contributors"></a>
  <a href="https://github.com/smiles724/Awesome-LLM-RLVR/blob/main/LICENSE"><img src="https://img.shields.io/github/license/smiles724/Awesome-LLM-RLVR?style=for-the-badge" alt="MIT License"></a>
</div>

>  A curated list of research papers, tools, datasets, and frameworks for **Reinforcement Learning with Verifiable Rewards (RLVR)** in Large Language Models (LLMs).  
> Inspired by the intersection of alignment, reasoning, and self-improvement in foundation models.  

Contributions welcome! See [contributing guidelines](#contributing) below.

<details>
  <summary>🗂️ Table of Contents</summary>
  <ol>
    <li><a href="#motivation">🌟 Motivation</a></li>
    <li><a href="#auto-fetched-recent-papers">🔄 Auto-Fetched Recent Papers</a></li>
    <li><a href="#core-papers">🧠 Core Papers</a></li>
    <li><a href="#unsupervised-rlvr">🔍 Unsupervised RLVR</a></li>
    <li><a href="#entropy-in-rlvr">📉 Entropy in RLVR</a></li>
    <li><a href="#rlvr-analysis">🧪 RLVR Analysis</a></li>
    <li><a href="#mllm">🖼️ Multimodal LLM</a></li>
    <li><a href="#evaluation">📏 Evaluation Issue</a></li>
    <li><a href="#blogs">📰 Awesome Blogs about RLVR</a></li>
    <li><a href="#toolkits-and-libraries">🛠️ Toolkits and Libraries</a></li>
    <li><a href="#star">⭐ Star History</a></li>
    <li><a href="#contributing">🤝 Contributing</a></li>
    <li><a href="#license">🧾 License</a></li>
  </ol>
</details>

---

<h2 id="motivation">🌟 Motivation</h2>

RLVR is a rapidly evolving paradigm for aligning LLMs through **external reward verification**, **self-consistency**, and **bootstrap learning**, enabling models to improve reasoning capabilities without relying heavily on human supervision.

---

### 🔄 Auto-Fetched Recent Papers
- **Nesterov Policy Optimization** <2026-12-24>  
  *Yuzhong Zhao, Lingjie Jiang, Yilin Jia, Xun Wu, Daixuan Cheng, Tengchao Lv, Zhiliang Peng, Shaohan Huang, Li Dong, Lei Cui, Furu Wei*. [[Paper]](https://arxiv.org/abs/2612.41057v1)
- **DESA: Delivered-Energy Spectral Allocation for Merging Reinforced Experts** <2026-12-24>  
  *Hongbo Zhao, Fanhu Zeng, Mingkun Yang, Fei Zhu, Zhibo Yang, Shuai Bai, Gaofeng Meng, Zhaoxiang Zhang*. [[Paper]](https://arxiv.org/abs/2612.39741v2)
- **Group Advantage-Invariance Policy Optimization** <2026-12-24>  
  *Hao Li, Tianliang Lv, Xinran He, Zhengkun Zhang, Gangqiang Hu, Dai Dai, Ju Huo*. [[Paper]](https://arxiv.org/abs/2612.40728v1)
- **HiVa-GRPO: Calibrated Hints and Harder Variants for Reinforcement Learning of Verilog Generation** <2026-12-24>  
  *Armin Abdollahi, Negin Ashrafi, Mehdi Kamal, Massoud Pedram*. [[Paper]](https://arxiv.org/abs/2612.40506v1)
- **Group-Reflective Self-Distillation for Agentic Reinforcement Learning** <2026-12-24>  
  *Binbin Zheng, Zijun Xie, Guanqun Zhao, Enlei Gong, Xing Ma, Xiaoliang Fu, Zeyu Chen*. [[Paper]](https://arxiv.org/abs/2607.28076v3)
- **Beyond Consensus: Anchoring Self-Evolving Reasoning in Code Execution** <2026-12-24>  
  *Qiyuan Chen, Yuze Zhao, Jiahe Chen, Yingda Chen, Jian Wu*. [[Paper]](https://arxiv.org/abs/2612.40227v1)
- **Confidence Inflation from RL Post-Training in Video Language Models** <2026-12-24>  
  *Yunsoo Kim, Jiacheng Qiu, Charles B. Mikell, Petar M. Djurić, Sima Mofakham*. [[Paper]](https://arxiv.org/abs/2612.40101v1)
- **INT4 Is All You Need: A Unified Theory of Computing** <2026-12-23>  
  *Keyao Zhang*. [[Paper]](https://arxiv.org/abs/2612.34098v3)
- **SALT: When More Rollouts Don't Help in Group-Based Policy Optimization and How to Make Them Matter** <2026-12-23>  
  *Powei Chang, Jinpeng Zhang, Chaoqun Sun, MiniWell Tsao, Lianrui Li, Jianxiang Xiang, Chenyu Wang, Yukang Gao, Dongying Kong*. [[Paper]](https://arxiv.org/abs/2606.05800v4)
- **AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving** <2026-12-23>  
  *Zhidong Wang, Qihang Huang, Yangang Ren, Zirui Li, Zhan Chen, Han Yu, Chen Lv*. [[Paper]](https://arxiv.org/abs/2612.38555v1)
- **DocRLVR: Self-Supervised Reinforcement Learning with Verifiable Rewards for Long Document Understanding** <2026-12-23>  
  *Wenyu Ruan, Hao Yan, Yuyi Zhang, Xiaojin Zhang, Minghui Liao, Yuliang Liu, Wei Chen, Xiang Bai*. [[Paper]](https://arxiv.org/abs/2612.19987v2)
- **Not All Tokens Should Be Treated Equally: Context Credits Reassignment** <2026-12-23>  
  *Shujian Gao, Yuan Wang, Jiamei Yan, Penghao Zhou, Qinglei Wang, Jiangtao Yan, Zuxuan Wu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2611.37368v2)
- **Get Hint-Augmented GRPO Done Right Through Activation Steering** <2026-12-23>  
  *Khiem Le, Ting Hua, Nitesh V. Chawla*. [[Paper]](https://arxiv.org/abs/2611.23124v2)
- **PreSO: Privileged Representation Isolation for On-Policy Self-Distillation** <2026-12-23>  
  *Yuhang Yang, Mingxuan Xia, Chao Ye, Shuai Zhu, Shouqing Yang, Haobo Wang, Shenzhi Yang, Zhengqing Zang, Chenglong Wang*. [[Paper]](https://arxiv.org/abs/2610.14001v2)
- **Diversity-Preserving RLVR via Information Projection** <2026-12-23>  
  *Yunlong Hou, Xintian Pan, Fengzhuo Zhang, Jiachun Pan, Zhichao Hou, Dirk Bergemann, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2612.38168v1)
- **Small Language Models as Autonomous Operational Agents** <2026-12-22>  
  *Ahmed Elmokashfi, Usama Ahmed*. [[Paper]](https://arxiv.org/abs/2612.38017v1)
- **ZipSRAdamW: Masterless 4-Bit AdamW via Emb32/LN32 Protection, Zero-Division Preconditioner-Space Stochastic Rounding, and Single-Pass Fused Triton Kernels** <2026-12-22>  
  *Lngel Kyo*. [[Paper]](https://arxiv.org/abs/2612.32866v2)
- **Heterogeneous Agent Collaborative Reinforcement Learning** <2026-12-22>  
  *Zhixia Zhang, Zixuan Huang, Gongxun Li, Huaiyang Wang, Chengyi Yuan, Xin Xia, Deqing Wang, Fuzhen Zhuang, Shuai Ma, Ning Ding, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2603.02604v4)
- **ReCon: Toward Balanced Learning under Inter-Context and Context-Memory Conflicts** <2026-12-22>  
  *Huipeng Ma, Dandan Song, Shaonan Ma, Changzhi Zhou, Jun Yang, Yuhang Tian, Luan Zhang, Chenhao Li, Xudong Li, Fang Xi, Guangyuan Feng*. [[Paper]](https://arxiv.org/abs/2611.35803v2)
- **Contrastive Reinforced Policy Optimization via Privileged Self-Distillation** <2026-12-22>  
  *Xingjian Wu, Junlin Liu, Xingchen Liu, Xuhang Zhu, Jianing Wang, Linsen Guo, Xiaoyu Li, Xuezhi Cao, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2607.28026v3)
- **One Label to Identify, Not to Supervise: Escaping Majority Lock-in in Label-Free Self-Improvement** <2026-12-22>  
  *Paul-Peter Arslan*. [[Paper]](https://arxiv.org/abs/2612.37014v1)
- **VRef-STG: Precise Spatio-Temporal Grounding with Visual Reference** <2026-12-22>  
  *Zeqing Wang, Xinyu Wei, Xuyang Liu, Shihao Wang, Kangrui Cen, Bairui Li, Lei Zhang*. [[Paper]](https://arxiv.org/abs/2612.20330v3)
- **MedTrace: Step-Verifiable Data and Reinforcement Learning for Medical Image Reasoning** <2026-12-22>  
  *Yifan Lu, Haolin Yang, Ziyun Zou, Adinath Madhavrao Dukre, Yulong Li, Xiwei Liu, Jianxu Chen, Abhijit Das, Youssef Mohamed, Huifa Li, Imran Razzak*. [[Paper]](https://arxiv.org/abs/2612.36561v1)
- **CIPS: Correct-Incorrect Prefix Score as a Baseline for RL with Verifiable Rewards** <2026-12-22>  
  *Alexander Weers, Daniel Rueckert, Martin J. Menten*. [[Paper]](https://arxiv.org/abs/2612.36549v1)
- **BridgeSQL: Bridging the Synthesis-Execution Gap in Text-to-SQL with Execution-Grounded Data Curation** <2026-12-22>  
  *Yin Zhu, Yifu Liu, Teng Cao, Bin Yang*. [[Paper]](https://arxiv.org/abs/2612.36467v1)
- **Do Reasoning Models Enhance Embedding Models?** <2026-12-22>  
  *Wun Yu Chan, Shaojin Chen, Huihao Jing, Kwun Hang Lau, Elton Chun-Chai Li, Zihao Wang, Haoran Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.21192v2)
- **Enabling Token-wise Importance Sampling in Off-Policy RLVR with Proximal KL Regularization** <2026-12-22>  
  *Hao Bai, Jiarui Yao, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2610.18738v2)
- **Villanova2: Building Competitive Open LLMs for Five European Languages** <2026-12-21>  
  *Stefano Simonazzi, Luca Tedeschini, Kamyar Zeinalipour, Giuseppe Curci, Matteo Gabburo, Daniela Baiamonte, Anna Murolo, Caterina Zapparoli, Elena Fano, Elisavet Soumaka, Fabrizio Esposito, Giovanni Maggiali, Lydia Stoyanova, Manuel Garcia Arriola, Mirko Bagni, Nataliia Kalugina, Raffaella Tornincasa, Samantha Scorpioni, Sean Cesare Lazzeri, Silvia Arruzzolo, Silvia Gardini, Simona Bisi, Stefania Caprara, Stefania Gentile, Veronica Di Marco, Veronica Villa, Andrea Zugarini*. [[Paper]](https://arxiv.org/abs/2612.35911v1)
- **Judging the Thinking Pattern Enables Self-Distillation on Hard Reasoning Tasks** <2026-12-21>  
  *Jingwu Tang, Xingzhi Guo, Chen Henry Wu, Zhiwei Steven Wu, Fei Fang, Joo-Kyung Kim*. [[Paper]](https://arxiv.org/abs/2612.35406v1)
- **Monitoring Reward Hacking in Preference Training and Coding RL** <2026-12-21>  
  *Eric Ye, Tom Yan, Yining Zhao, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2612.35224v1)
- **SOLE-R1: Video-Language Reasoning as the Sole Reward for On-Robot Reinforcement Learning** <2026-12-21>  
  *Philip Schroeder, Thomas Weng, Karl Schmeckpeper, Eric Rosen, Stephen Hart, Ondrej Biza*. [[Paper]](https://arxiv.org/abs/2603.28730v3)
- **Isothermal Policy Gradients: Eliminating Cross-Task Mode-Sharpening Collapse in Continual LLM Self-Improvement** <2026-12-21>  
  *Zixin Jia, Huixuan Liang, Chengzhu Zhang*. [[Paper]](https://arxiv.org/abs/2612.34288v1)
- **InScribe: Internalizing Scaffolds through Agentic Reinforcement Learning** <2026-12-21>  
  *Chunyu Sun, Jiahao Zhang, Yuchen Cao, Bowei Zeng, Siyi Li*. [[Paper]](https://arxiv.org/abs/2612.30546v2)
- **APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR** <2026-12-21>  
  *Junbin Qiu, Menglong Zhang, Shuang Qiu, Yao Shu*. [[Paper]](https://arxiv.org/abs/2612.28864v2)
- **Same Reward, Different Skills: When Multimodal RL Learns to Look** <2026-12-21>  
  *Haocun Ye, Xinlong Jiang, Qile Chen, Bingyu Wang, Teng Zhang, Shubai Chen, Tingyu Wu, Zhenkun Zheng, Yiqiang Chen*. [[Paper]](https://arxiv.org/abs/2610.01908v3)
- **A Checkpoint Study, Beyond the Reward: How RLVR Drives Extreme Ratings and Longer Reasoning in Olmo 3** <2026-12-20>  
  *Shagun Chadha*. [[Paper]](https://arxiv.org/abs/2612.33300v1)
- **VeriWeb-RL: Agentic Reinforcement Learning for Multimodal Web Generation with Verifiable Rewards** <2026-12-20>  
  *Xingjian Tao, Yifan Song, Yiwei Wang, Yujun Cai, Xinghua Qu, Jing Tang*. [[Paper]](https://arxiv.org/abs/2612.32883v1)
- **Exploration-Preserving Policy Optimization** <2026-12-19>  
  *Hangzhan Jin, Mohammad Hamdaqa, Doina Precup*. [[Paper]](https://arxiv.org/abs/2610.04011v2)
- **WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR** <2026-12-19>  
  *Swapnil Parekh*. [[Paper]](https://arxiv.org/abs/2612.32032v1)
- **FLOORA: A Human-Aligned Domain-Specific Language Model for Architectural Design** <2026-12-18>  
  *Sahand Rezaei-Shoshtari, Patryk Wozniczka, Shu Ishida, Gregg Streuber, Farnoosh Javadi, Jeffrey Landes, Angela Ju, Muhammad Azam, Bryan Lim, Johan Luttun, Indrajeet Haldar, Jonathan Shaw, Beatriz Guerra, Ivan Sosnovik, James Stoddart, Robert Giaquinto, Adam Gaier*. [[Paper]](https://arxiv.org/abs/2609.36064v2)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-12-18>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v5)
- **Ask Less, Ask Right: Evaluating Multi-Turn History Taking in Single- and Multi-Specialty Clinical LLM Agents** <2026-12-18>  
  *Aniruddha Mukherjee, Adithya Ubaradka, Hrishikesh Haritas*. [[Paper]](https://arxiv.org/abs/2612.30413v1)
- **P^2O: Joint Policy and Prompt Optimization** <2026-12-18>  
  *Xinyu Lu, Kaiqi Zhang, Jinglin Yang, Boxi Cao, Yaojie Lu, Hongyu Lin, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.21877v5)
- **R3S: Refining and Recovering Reinforcement Signals for Multilingual Understanding and Reasoning** <2026-12-18>  
  *Junxiao Liu, Zhijun Wang, Yixiao Li, Zhejian Lai, Liqian Huang, Xin Huang, Xue Han, Junlan Feng, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2602.05940v3)
- **Credit-Guided Scaffolding for Reinforcement Learning of LLM Reasoning** <2026-12-18>  
  *Guangming Lu, Huimin Han, Cong Feng, Mengyin Lu, Yu Sun*. [[Paper]](https://arxiv.org/abs/2612.30147v1)
- **Inference Scaling** <2026-12-18>  
  *Xiangyu Chang, Min Zhao, Zichun Ye, Zili Wang, Jianhai Luan, Yanzhi Yi, Jinye Du, Zuohe Zheng, Renwei Zhang, Xinwei Hu*. [[Paper]](https://arxiv.org/abs/2612.27736v2)
- **RLVR$^{2}$: Reinforcement Learning with Verifiable Rubric-based Ranking** <2026-12-18>  
  *Hao Li, Zhengkun Zhang, Xinran He, Gangqiang Hu, Zhen Zhang, Yude Gao, Dai Dai, Jing Liu, Ju Huo*. [[Paper]](https://arxiv.org/abs/2609.23457v5)
- **Delta Steering: Can RLVR Math Reasoning Transfer Across Models?** <2026-12-17>  
  *Subrahmanyam Arunachalam, Karthik Ragunath Ananda Kumar*. [[Paper]](https://arxiv.org/abs/2612.29747v1)
- **Generative Verification of Evolving Code States for Early Feedback and RL Rewards** <2026-12-17>  
  *Zihan Ma, Taolin Zhang, Jiahao Wang, Shudong Liu, Jiashuai Liu, Yifei Li, Zhuoyi Lin, Minnan Luo*. [[Paper]](https://arxiv.org/abs/2612.29253v1)
- **Count the constraints, not the tests: verifier diversity in reinforcement learning from execution feedback** <2026-12-17>  
  *Vicente Barros, Luis Carlos Casanova Afonso, Jorge Miguel Ferreira da Silva, João Rafael Almeida, José Luis Oliveira*. [[Paper]](https://arxiv.org/abs/2612.29096v1)
- **FLOORA: A Human-Aligned Domain-Specific Language Model for Architectural Design** <2026-12-18>  
  *Sahand Rezaei-Shoshtari, Patryk Wozniczka, Shu Ishida, Gregg Streuber, Farnoosh Javadi, Jeffrey Landes, Angela Ju, Muhammad Azam, Bryan Lim, Johan Luttun, Indrajeet Haldar, Jonathan Shaw, Beatriz Guerra, Ivan Sosnovik, James Stoddart, Robert Giaquinto, Adam Gaier*. [[Paper]](https://arxiv.org/abs/2609.36064v2)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-12-18>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v5)
- **InScribe: Internalizing Scaffolds through Agentic Reinforcement Learning** <2026-12-18>  
  *Chunyu Sun, Jiahao Zhang, Yuchen Cao, Bowei Zeng, Siyi Li*. [[Paper]](https://arxiv.org/abs/2612.30546v1)
- **Ask Less, Ask Right: Evaluating Multi-Turn History Taking in Single- and Multi-Specialty Clinical LLM Agents** <2026-12-18>  
  *Aniruddha Mukherjee, Adithya Ubaradka, Hrishikesh Haritas*. [[Paper]](https://arxiv.org/abs/2612.30413v1)
- **P^2O: Joint Policy and Prompt Optimization** <2026-12-18>  
  *Xinyu Lu, Kaiqi Zhang, Jinglin Yang, Boxi Cao, Yaojie Lu, Hongyu Lin, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.21877v5)
- **R3S: Refining and Recovering Reinforcement Signals for Multilingual Understanding and Reasoning** <2026-12-18>  
  *Junxiao Liu, Zhijun Wang, Yixiao Li, Zhejian Lai, Liqian Huang, Xin Huang, Xue Han, Junlan Feng, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2602.05940v3)
- **Credit-Guided Scaffolding for Reinforcement Learning of LLM Reasoning** <2026-12-18>  
  *Guangming Lu, Huimin Han, Cong Feng, Mengyin Lu, Yu Sun*. [[Paper]](https://arxiv.org/abs/2612.30147v1)
- **Inference Scaling** <2026-12-18>  
  *Xiangyu Chang, Min Zhao, Zichun Ye, Zili Wang, Jianhai Luan, Yanzhi Yi, Jinye Du, Zuohe Zheng, Renwei Zhang, Xinwei Hu*. [[Paper]](https://arxiv.org/abs/2612.27736v2)
- **RLVR$^{2}$: Reinforcement Learning with Verifiable Rubric-based Ranking** <2026-12-18>  
  *Hao Li, Zhengkun Zhang, Xinran He, Gangqiang Hu, Zhen Zhang, Yude Gao, Dai Dai, Jing Liu, Ju Huo*. [[Paper]](https://arxiv.org/abs/2609.23457v5)
- **Delta Steering: Can RLVR Math Reasoning Transfer Across Models?** <2026-12-17>  
  *Subrahmanyam Arunachalam, Karthik Ragunath Ananda Kumar*. [[Paper]](https://arxiv.org/abs/2612.29747v1)
- **Same Reward, Different Skills: When Multimodal RL Learns to Look** <2026-12-17>  
  *Haocun Ye, Xinlong Jiang, Qile Chen, Bingyu Wang, Teng Zhang, Shubai Chen, Tingyu Wu, Zhenkun Zheng, Yiqiang Chen*. [[Paper]](https://arxiv.org/abs/2610.01908v2)
- **Generative Verification of Evolving Code States for Early Feedback and RL Rewards** <2026-12-17>  
  *Zihan Ma, Taolin Zhang, Jiahao Wang, Shudong Liu, Jiashuai Liu, Yifei Li, Zhuoyi Lin, Minnan Luo*. [[Paper]](https://arxiv.org/abs/2612.29253v1)
- **Count the constraints, not the tests: verifier diversity in reinforcement learning from execution feedback** <2026-12-17>  
  *Vicente Barros, Luis Carlos Casanova Afonso, Jorge Miguel Ferreira da Silva, João Rafael Almeida, José Luis Oliveira*. [[Paper]](https://arxiv.org/abs/2612.29096v1)
- **Tree-Aware Posterior Distillation for Long-Horizon Agentic Reinforcement Learning** <2026-12-17>  
  *Heming Zou, Qi Wang, Yixiu Mao, Yun Qu, Yuyi Guo, Zeyuan Liu, Chenglin Li, Weijie Liu, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2610.23181v2)
- **CoFE: Advancing Visual Document Understanding with Coarse-plus-Fine Encoding in Multimodal Large Language Models** <2026-12-17>  
  *Jiaxin Duan, Shuai Zhao, Dian Jiao, Jiabing Leng*. [[Paper]](https://arxiv.org/abs/2612.08174v2)
- **Beyond Scalar IoU: Structured Verification from Rollout Groups for Video Temporal Grounding** <2026-12-17>  
  *Youngjae Cho, Won Young Jhoo, Jongsuk Kim*. [[Paper]](https://arxiv.org/abs/2610.07601v2)
- **APEX: Accuracy Projection from Verifier-Labeled Experience for Offline RLVR** <2026-12-17>  
  *Junbin Qiu, Yao Shu*. [[Paper]](https://arxiv.org/abs/2612.28864v1)
- **AI-Powered Text-to-SQL System for Large Databases** <2026-12-17>  
  *Mukesh Kumar Singh*. [[Paper]](https://arxiv.org/abs/2612.28376v1)
- **VDRA: Value Dispersion-Guided Rollout Allocation for Segment-level Policy Optimization** <2026-12-17>  
  *Van Thanh Pham, Duy Tung Doan, Dzung Nguyen, Dinh Viet Sang, Dung D. Le, Khac Hoai Nam Bui*. [[Paper]](https://arxiv.org/abs/2612.28305v1)
- **SOPO: Socratic Guided Policy Optimization for Span-Level Hallucination Detection** <2026-12-17>  
  *Jiawei Dong, Zilong Bai, Pengtian zhu, Peng Zhou*. [[Paper]](https://arxiv.org/abs/2610.32212v3)
- **The Matched-Outcome Paradox: Minimax Topologies for Credit Assignment in Verifiable RL** <2026-12-17>  
  *Guhan Chen, Zixiong Yu, Bohan Li, Hejin Wang, Songtao Tian, Yexin Xie, Peng Yuan, Xiaojun Meng*. [[Paper]](https://arxiv.org/abs/2612.28033v1)
- **Decision-Process Cards: Rethinking How RL Claims Are Reported** <2026-12-17>  
  *Anvi Kohli, Vedant Khandelwal, Rishit Agrawal, Rahul Maity, Amit Sheth*. [[Paper]](https://arxiv.org/abs/2612.27947v1)
- **SkipBand: Training VLMs on Questions That Are Hard, but Not Too Hard** <2026-12-16>  
  *Shahrzad Esmat, Sriram Chakaravarthy, Kiran Byadarhaly, Ali Jannesari, Harish Kashyap*. [[Paper]](https://arxiv.org/abs/2612.27653v1)
- **Reinforcement Learning with Decision Models** <2026-12-16>  
  *Jiajun Fan, Qinglong Zheng, Ziwen Wang, Bangji Yang, Neil He, Ruihan Guo, Chaoran Cheng, Ge Liu*. [[Paper]](https://arxiv.org/abs/2611.27068v4)
- **EventReasoner: Event-based Visual Reasoning with Verifiable Rewards** <2026-12-16>  
  *Yijin Xu, Wenhui Li, Yuhao Chen, Hualiang Wei, Ying Wang*. [[Paper]](https://arxiv.org/abs/2612.26759v1)
- **Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models** <2026-12-16>  
  *Trung Nguyen Quang, Yuhao Dong, Shuo Sun, Shuai Liu, Shulin Tian, Kim-Hui Yap, Ziwei Liu*. [[Paper]](https://arxiv.org/abs/2609.25773v4)
- **VRef-STG: Precise Spatio-Temporal Grounding with Visual Reference** <2026-12-16>  
  *Zeqing Wang, Xinyu Wei, Xuyang Liu, Shihao Wang, Kangrui Cen, Bairui Li, Lei Zhang*. [[Paper]](https://arxiv.org/abs/2612.20330v2)
- **One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines** <2026-12-15>  
  *Zhenhao Zhang, Hancen Fan, Xinyi Yang*. [[Paper]](https://arxiv.org/abs/2612.19439v2)
- **VisualReasoningGym: Adaptive and Verifiable RLVR Datasets for Compositional Reasoning Across Scientific and Natural Images** <2026-12-15>  
  *Ashkan Mirzaei, Ximing Lu, Muhammad Khalifa, Aviral Kumar, Karan Sapra, Atefeh Sohrabizadeh, Yejin Choi, Jan Kautz, David Acuna*. [[Paper]](https://arxiv.org/abs/2612.24740v1)
- **Which Tokens Matter? Adaptive Token Selection for RLVR with the Relative Surprisal Index** <2026-12-15>  
  *Outongyi Lv, Yanzhao Zheng, Yuanwei Zhang, Zhenghao Huang, Xingjun Wang, Baohua Dong, Hangcheng Zhu, Yingda Chen*. [[Paper]](https://arxiv.org/abs/2606.31575v2)
- **Predicting Reward Hacking in RLVR Requires Accounting for Gradient Geometry** <2026-12-15>  
  *Tobias Steinbrecher, Florian E. Dorner, Fanny Yang*. [[Paper]](https://arxiv.org/abs/2612.24033v1)
- **Generalized CycleGRPO for Fine-Grained Multimodal Understanding and Grounding** <2026-12-15>  
  *Xin Zhang, Haochen Wang, Beibei Lin, Zhaoxiang Zhang, Robby T. Tan, Jason Li, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2610.29552v2)
- **Sphota-240M Technical Report: Meaning-First Language Modelling at Sub-Billion Scale** <2026-12-15>  
  *Durga Sankari S., Parshva Runwal, Hryadyansh Saraswat, Vatsal Hariramani, Mahir Jain, Aditya Ray Mishra, Uthamkumar, Devesh Kumar, Lakshya Saini, Siddharth Panwar, Sandeep Singh*. [[Paper]](https://arxiv.org/abs/2612.19228v2)
- **CA-VAL: Can Language Models Themselves Provide Reliable Step-Level Credit Assignment Signals?** <2026-12-15>  
  *Yingguo Gao, Zhitong Dong, Jicai Pan, Jingting Ding, Jinjie Gu*. [[Paper]](https://arxiv.org/abs/2612.23691v1)
- **Efficiency or Collapse? Reward Shaping for Token-Efficient Mathematical Reasoning in GRPO Under Sparse Verifiable Rewards** <2026-12-14>  
  *Dhanashree Lele*. [[Paper]](https://arxiv.org/abs/2612.23441v1)
- **Pigeonholing: how bad prompts hurt models, causing collapse and mistakes** <2026-12-14>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v4)
- **Does PROF Fix What It Claims? A Diagnostic Evaluation of Process Consistency Filtering in RLVR** <2026-12-14>  
  *Mehreen Hossain Chowdhury, Sumaiya Ahmed Rani, Jannatul Fardus Rakhi, Syed Rifat Raiyan*. [[Paper]](https://arxiv.org/abs/2612.22800v1)
- **Resource-Constrained Sampling for Long-Tailed Multi-Domain RLVR** <2026-12-14>  
  *An Li, Xuan-Zheng Lin, Min-Ling Zhang, Tong Wei*. [[Paper]](https://arxiv.org/abs/2612.22677v1)
- **What Verified RL Cannot See** <2026-12-14>  
  *Liang Yue, Lekai Chen, Eric A. Vance, Alvaro Velasquez, Ashutosh Trivedi*. [[Paper]](https://arxiv.org/abs/2612.11691v2)
- **Watermarking Post-Trained Language Models on the Entropy Frontier** <2026-12-14>  
  *Zheng Gao, Xiaoyu Li, Feng Xu, Xun Li, Jiaojiao Jiang, Yulei Sui, Zhenchang Xing*. [[Paper]](https://arxiv.org/abs/2612.22262v1)
- **Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning** <2026-12-14>  
  *Minjae Oh, Yunho Choi, Dongmin Choi, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2509.19893v4)
- **When All Rollouts Fail: Policy-Compatible Joint Decoding for Hard-Problem Reasoning** <2026-12-14>  
  *Zehao Wang, Hanzhu Chen, Runquan Gui, Zhe Wang, Lin Yang*. [[Paper]](https://arxiv.org/abs/2610.36849v2)
- **Contrastive Reinforced Policy Optimization via Privileged Self-Distillation** <2026-12-14>  
  *Xingjian Wu, Junlin Liu, Xingchen Liu, Xuhang Zhu, Jianing Wang, Linsen Guo, Xiaoyu Li, Xuezhi Cao, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2607.28026v2)
- **Hindsight Token Weighting for Reinforcement Learning with Verifiable Rewards** <2026-12-14>  
  *Wei Chen, Yubing Wu, Zhou Xu, Haoyue Zhang, Delu Zeng, Jiahao Wang, Junmei Yang, Pan tiewen, Jingfeng Liu, Zhiheng Zhou, Bo Li, Min Chen*. [[Paper]](https://arxiv.org/abs/2610.20497v3)
- **Efficient Reward Manipulation Attacks against GRPO under RLVR** <2026-12-14>  
  *Mo Lyu, Chenye Yang, Lifeng Lai*. [[Paper]](https://arxiv.org/abs/2612.21403v1)
- **Predicting and Detecting RLVR Reward Hacking from the Verifier-Truth Gap** <2026-12-13>  
  *Jiahao Cui, Wei Wang*. [[Paper]](https://arxiv.org/abs/2612.20932v1)
- **DIGE: Granularity-Decoupled On-Policy Distillation for Reasoning Tasks** <2026-12-13>  
  *Rongchuan Mu, Zexin Wang, Qianyu Wang, Jiafeng Liang, Haoyuan Xu, Zhenyu Hu, Zhihao Zhu, Yaqi Li, Chenxing Li, Liqun Liu, Ming Liu*. [[Paper]](https://arxiv.org/abs/2612.20878v1)
- **Beyond Uniform Rewards: Shaping Margins at Decision Boundaries for Group Relative Policy Optimization** <2026-12-13>  
  *Wenhao Dong, Jiexiang Wang, Lirong Gao, Jinglei Chen, Sheng Guo, Xiao-Ping Zhang*. [[Paper]](https://arxiv.org/abs/2612.20757v1)
- **MO3: Reward-Triggered Expert Supervision during Reasoning Reinforcement Learning** <2026-12-13>  
  *Meiru Ye, Xiti Zhao*. [[Paper]](https://arxiv.org/abs/2612.20453v1)
- **Can Video Generation Models Really Learn to Reason?** <2026-12-12>  
  *Hongji Chen, Jingqi Tong, Hangcheng Li, Mingzhe Li, Yurong Mou, Yongzhuo Yang, Haowei Zhang, Zile Wang, Zhide Xie, Shenling Qiu, Ke Chen, Xiaomeng Hu, Chenglin Li, Shihan Dou, Hokin Deng, Yining Zheng, Tsung-Yi Ho, Jun Zhao, Xinchi Chen*. [[Paper]](https://arxiv.org/abs/2612.19990v1)
- **Predicting and Detecting RLVR Reward Hacking from the Verifier-Truth Gap** <2026-12-13>  
  *Jiahao Cui, Wei Wang*. [[Paper]](https://arxiv.org/abs/2612.20932v1)
- **DIGE: Granularity-Decoupled On-Policy Distillation for Reasoning Tasks** <2026-12-13>  
  *Rongchuan Mu, Zexin Wang, Qianyu Wang, Jiafeng Liang, Haoyuan Xu, Zhenyu Hu, Zhihao Zhu, Yaqi Li, Chenxing Li, Liqun Liu, Ming Liu*. [[Paper]](https://arxiv.org/abs/2612.20878v1)
- **Beyond Uniform Rewards: Shaping Margins at Decision Boundaries for Group Relative Policy Optimization** <2026-12-13>  
  *Wenhao Dong, Jiexiang Wang, Lirong Gao, Jinglei Chen, Sheng Guo, Xiao-Ping Zhang*. [[Paper]](https://arxiv.org/abs/2612.20757v1)
- **MO3: Reward-Triggered Expert Supervision during Reasoning Reinforcement Learning** <2026-12-13>  
  *Meiru Ye, Xiti Zhao*. [[Paper]](https://arxiv.org/abs/2612.20453v1)
- **VRef-STG: Precise Spatio-Temporal Grounding with Visual Reference** <2026-12-13>  
  *Zeqing Wang, Xinyu Wei, Xuyang Liu, Shihao Wang, Kangrui Cen, Bairui Li, Lei Zhang*. [[Paper]](https://arxiv.org/abs/2612.20330v1)
- **Can Video Generation Models Really Learn to Reason?** <2026-12-12>  
  *Hongji Chen, Jingqi Tong, Hangcheng Li, Mingzhe Li, Yurong Mou, Yongzhuo Yang, Haowei Zhang, Zile Wang, Zhide Xie, Shenling Qiu, Ke Chen, Xiaomeng Hu, Chenglin Li, Shihan Dou, Hokin Deng, Yining Zheng, Tsung-Yi Ho, Jun Zhao, Xinchi Chen*. [[Paper]](https://arxiv.org/abs/2612.19990v1)
- **DocRLVR: Self-Supervised Reinforcement Learning with Verifiable Rewards for Long Document Understanding** <2026-12-12>  
  *Wenyu Ruan, Hao Yan, Yuyi Zhang, Xiaojin Zhang, Minghui Liao, Yuliang Liu, Wei Chen, Xiang Bai*. [[Paper]](https://arxiv.org/abs/2612.19987v1)
- **Cybersecurity Detection Classification with Reasoning-enabled Language Models** <2026-12-12>  
  *Amol Khanna, Manu Nandan, Cristian Viorel Popa, Joan Pujol-Roig, Diana Bolocan, Laura Vasilie, Alexandru Apostu, Chase Helwig, Mihaela Gaman, Michael Brautbar, Edward Raff, Chase Midler, Sven Krasser*. [[Paper]](https://arxiv.org/abs/2607.28460v2)
- **Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR** <2026-12-12>  
  *Xiangyu Zhang*. [[Paper]](https://arxiv.org/abs/2612.14065v2)
- **One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines** <2026-12-11>  
  *Zhenhao Zhang, Hancen Fan, Xinyi Yang*. [[Paper]](https://arxiv.org/abs/2612.19439v1)
- **Sphota-240M Technical Report: Meaning-First Language Modelling at Sub-Billion Scale** <2026-12-11>  
  *Mannas AI, :, Durga Sankari S., Parshva Runwal, Hryadyansh Saraswat, Vatsal Hariramani, Mahir Jain, Aditya Ray Mishra, Uthamkumar, Lakshya Saini, Siddharth Panwar, Sandeep Singh*. [[Paper]](https://arxiv.org/abs/2612.19228v1)
- **DiPO: Disentangled Perplexity Policy Optimization for Fine-grained Exploration-Exploitation Trade-Off** <2026-12-11>  
  *Xiaofan Li, Ming Yang, Zhiyuan Ma, Shichao Ma, Jintao Du, Yu Cheng, Weiqiang Wang, Zhizhong Zhang, Xin Tan, Yanyun Qu, Lizhuang Ma, Yuan Xie*. [[Paper]](https://arxiv.org/abs/2604.13902v2)
- **Budget-Distribution Reinforcement Learning (BDRL)** <2026-12-11>  
  *Xiaomin Li, Aakash Goel, Shengjie Ma, Gaurav Mittal, Yu Hu*. [[Paper]](https://arxiv.org/abs/2612.18022v1)
- **CurveRL: Principled Distribution-Aware Context Reweighting for LLM Reasoning** <2026-12-11>  
  *Ke Sun, Yizhou Zhao, Jiayi Xin, Qi Long, Weijie Su*. [[Paper]](https://arxiv.org/abs/2605.24331v2)
- **A Survey of Expectation-Maximization Methods for Policy Optimization in Deep Reinforcement Learning** <2026-12-11>  
  *Adrian Mircea Nenu, Satya Prakash Dash, Victor M. Yeom-Song, Yingxiao Huo, Beining Zhang, Yihe Zhou, Hossein Abdi, Brendan Bennett, Samuel Kaski, Mingfei Sun*. [[Paper]](https://arxiv.org/abs/2612.11873v3)
- **Where Does the Entropy Go? An Entropy Ledger for Reinforcement Learning with Verifiable Rewards** <2026-12-10>  
  *Runguo Li*. [[Paper]](https://arxiv.org/abs/2612.19194v1)
- **The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient** <2026-12-10>  
  *Yufa Zhou, Yu Li*. [[Paper]](https://arxiv.org/abs/2612.17722v1)
- **On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models** <2026-12-10>  
  *Tommaso Green, Ava Batchkala, Henry Conklin, Seraphina Goldfarb-Tarrant*. [[Paper]](https://arxiv.org/abs/2612.17319v1)
- **From Coverage to Checking: A Post-Training Recipe for SystemVerilog Testbench Stimulus and Checking** <2026-12-10>  
  *Cristian Gutierrez-Gomez, Arnau Ayguade, Bernat Homs, Emanuele Parisi, Razine Moundir Ghorab, Gokcen Kestor, Miquel Moreto, Dario Garcia-Gasulla*. [[Paper]](https://arxiv.org/abs/2612.17179v1)
- **RadXAI: Evidence-Grounded and Verifiable Reasoning for Medical VLMs Using Radiology Data** <2026-12-10>  
  *Shahira K. C., Abhimanyu Prajapati, Sai Jagarlamudi, Sagar Bisht, Koleti Yashwanth Chowdary, C. Krishna Mohan*. [[Paper]](https://arxiv.org/abs/2612.14150v2)
- **Beyond Entropy: Self-Diagnostic Multi-Role Token Optimization for Video Reasoning** <2026-12-10>  
  *Yudong Han, Yong Wang, Zaiquan Yang, Liang Lin, Chongyang Tao, Xiangxiang Chu, Liyuan Pan*. [[Paper]](https://arxiv.org/abs/2610.03400v5)
- **How Fast Should a Model Commit to Supervision? Training Reasoning Models on the Tsallis Loss Continuum** <2026-12-09>  
  *Chu-Cheng Lin, Eugene Ie*. [[Paper]](https://arxiv.org/abs/2604.25907v4)
- **LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization** <2026-12-09>  
  *Yingxiao Huo, Yihe Zhou, Adrian Mircea Nenu, Wendelin Böhmer, Mingfei Sun*. [[Paper]](https://arxiv.org/abs/2612.04462v2)
- **ConRub-Med: Reinforcement Learning with Consensus Rubrics for Open-Ended Medical Question Answering** <2026-12-09>  
  *Taojie Zhu, Yuan Xia, Tao Sun, Yizhi Wang, Yan Chen, Qunshan He, Tian Guan, Jian Wang, Jinjie Gu, Junwei Liu, Yonghong He*. [[Paper]](https://arxiv.org/abs/2608.10996v2)
- **PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning** <2026-12-09>  
  *Yipeng Shi, Zhipeng Ma, Yue Wang, Qitai Tan, Yang Li, Peng Chen, Zhengzhou Zhu*. [[Paper]](https://arxiv.org/abs/2607.21419v3)
- **OfficeRL: Training Office-Editing Agents via Verified Task Synthesis** <2026-12-08>  
  *Mingxuan Li, Jingbo Zhou, Le Zhang, Dejing Dou, Hua Wu*. [[Paper]](https://arxiv.org/abs/2612.13448v1)
- **f-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment** <2026-12-08>  
  *Rajdeep Haldar, Lantao Mei, Guang Lin, Yue Xing, Qifan Song*. [[Paper]](https://arxiv.org/abs/2602.05946v4)
- **SCALECUA: Scaling Computer Use Agents with Verifiable Task Synthesis and Efficient Online RL** <2026-12-08>  
  *Bowen Lv, Xiao Liu, Yanyu Ren, Hanyu Lai, Bohao Jing, Hanchen Zhang, Yanxiao Zhao, Shuntian Yao, Jie Tang, Yuxiao Dong*. [[Paper]](https://arxiv.org/abs/2607.11185v2)
- **Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation** <2026-12-08>  
  *Yichen Sun, Qirui Liu, Licheng Pan, Xuekun Zhang, Lei Liu, Yue Shen, Zhixuan Chu*. [[Paper]](https://arxiv.org/abs/2612.12990v1)
- **Summarize Before Grounding: Query-Guided Chunk Condensation for Long-Video Temporal Grounding** <2026-12-08>  
  *Nanxing Hu, Xiaoyue Duan, Qiwei Yan, Kailin Lyu, Jinchao Zhang, Guoliang Kang*. [[Paper]](https://arxiv.org/abs/2609.34598v2)
- **RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably** <2026-12-08>  
  *Wenhao Lu, Josua Spisak, Jae Hee Lee, Stefan Wermter*. [[Paper]](https://arxiv.org/abs/2612.06002v2)
- **Deferred Exposure of Future Trajectories for Verifiable Reasoning in Autonomous Driving VLMs** <2026-12-08>  
  *Zixuan Huang, Yang Zhou, Kaixuan Wang, Guli Zhang, Hongyan Xie, Yakun Zhu, Hao Geng, Xiaozhi Chen, Yikun Ban, Deqing Wang*. [[Paper]](https://arxiv.org/abs/2608.01755v3)
- **Outcome-Gated Reread Credit: Zero-Hyperparameter Token-Level Credit Assignment for Grounded RLVR** <2026-12-07>  
  *Jinyuan Zhang*. [[Paper]](https://arxiv.org/abs/2612.11646v1)
- **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** <2026-12-07>  
  *Yuxuan Zhu, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.16140v3)
- **Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning** <2026-12-07>  
  *Han Song, Zhilin Wang, Xinshuai Guo, Zhiting Zhou, Zhiyang Liang, Yafu Li, Shunkai Zhang, Dolly Deng, Rongyuan Lin, Bo Li, Junjie Wu, Suncong Zheng, Songtao Lu, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2612.11363v1)
- **SandWeaver: A Workload-aware Sandbox Service for Post-training Coding Agents** <2026-12-07>  
  *Xiaozhe Yao, Saurav Banka, Richard Windesheim, Cedric Renggli, Shivaram Venkataraman, Ana Klimovic*. [[Paper]](https://arxiv.org/abs/2612.11230v1)
- **Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR** <2026-12-07>  
  *Zhijie Xia, Samuel Oliveira, Haruto Tanaka, A. Rupam Mahmood*. [[Paper]](https://arxiv.org/abs/2612.11064v1)
- **When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents** <2026-12-07>  
  *Ajitabh Kumar*. [[Paper]](https://arxiv.org/abs/2612.11854v1)
- **Interleaving and Process-Supervising Logical Reasoning with Verifiable Reasoning Structure** <2026-12-07>  
  *Zhening Li, Renfei Dang, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2612.10679v1)
- **BioMedEureka: Turning Real-World Patient Journeys Into A Self-Improving Biomedical Discovery Engine** <2026-12-07>  
  *Alejandro Lozano, Jeya Maria Jose Valanarasu, Peniel Argaw, Timothy Ossowski, Cliff Wong, Naoto Usuyama, Maximilian Rokuss, Ryan D'Cunha, Akira Nishii, Brian Piening, Tristan Naumann, Serena Yeung-Levy, Carlo Bifulco, Hoifung Poon*. [[Paper]](https://arxiv.org/abs/2612.10515v1)
- **Function-Space Temporal Self-Distillation for Policy Optimization** <2026-12-07>  
  *Aryan Das, Arnab Bhattacharya, Vinay Kumar Verma*. [[Paper]](https://arxiv.org/abs/2610.19687v2)
- **What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking** <2026-12-07>  
  *Yufa Zhou, Xunjian Yin, Yichen Wang, Yu Li, Anru R. Zhang*. [[Paper]](https://arxiv.org/abs/2612.10167v1)
- **Sample-Efficient Self-Training and Self-Play for Large Language Models** <2026-12-06>  
  *Deep Shah, Nehal Kathrotia*. [[Paper]](https://arxiv.org/abs/2612.10086v1)
- **Training at Long Context via an Adaptive-Size Refreshable Memory** <2026-12-06>  
  *Farid Adilazuarda, Piotr Nawrot, Edoardo M. Ponti*. [[Paper]](https://arxiv.org/abs/2612.10052v1)
- **When Are Finite-Sample Certificates Non-Vacuous for Verifier-Guided RLVR?** <2026-12-06>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Rui Chen, Daren Zha*. [[Paper]](https://arxiv.org/abs/2609.33662v3)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-12-06>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v4)
- **Selective Off-Policy Reference Tuning with Plan Guidance** <2026-12-06>  
  *Anh Duc, Tien-Phat Nguyen, Thien Huu Nguyen, Linh Ngo Van, Trung Le*. [[Paper]](https://arxiv.org/abs/2605.11505v4)
- **Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control** <2026-12-05>  
  *Christian Moya, Elliott Thornley, Guang Lin*. [[Paper]](https://arxiv.org/abs/2609.35677v2)
- **GeoMin: Data-Efficient Semi-Supervised RLVR via Geometric Distribution Modeling** <2026-12-05>  
  *Guangcheng Zhu, Shenzhi Yang, Haobo Wang, Xing Zheng, Yingfan MA, Xuening Feng, Zhongqi Chen, Kai Tang, Zhengqing Zang, Bowen Song, Weiqiang Wang, Gang Chen*. [[Paper]](https://arxiv.org/abs/2606.04516v2)
- **GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings** <2026-12-04>  
  *Konstantin Dobler, Federico Scozzafava, Jonathan Janke, Mohamed Ali, Simon Lehnerer*. [[Paper]](https://arxiv.org/abs/2608.13698v2)
- **Steering Flexible-Size Molecular Generation via RL on Trans-Dimensional Flows** <2026-12-04>  
  *Adrien Goldszal, Malte Franke, Andreas Krause*. [[Paper]](https://arxiv.org/abs/2612.07744v1)
- **NAS-PO: Native Attention-Strategy Policy Optimization for Vision-Language Models** <2026-12-04>  
  *Ke An, Shizhe Xiang, Yue Liu, Liang Chen, Pei Fu, Shaojie Zhang, Xiaoxing Hu, Yupei Wang*. [[Paper]](https://arxiv.org/abs/2611.02008v2)
- **Learning to Compose Visual Capabilities through Reinforcement Learning** <2026-12-04>  
  *Xuan-Zheng Lin, An Li, Bo Ye, Jian Zhao, Min-Ling Zhang, Tong Wei*. [[Paper]](https://arxiv.org/abs/2612.07193v1)
- **Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards** <2026-12-04>  
  *Pengfei Cai, Utkarsh Utkarsh, Alan Edelman, Christopher Vincent Rackauckas, Rafael Gomez-Bombarelli*. [[Paper]](https://arxiv.org/abs/2607.10474v2)
- **ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive--Diffusion Language Models** <2026-12-04>  
  *Junde Wu, Jiayuan Zhu, Minhao Hu, Weixiang Shen, Fenglin Liu, Jiazhen Pan, Qirong Ho, Min Xu*. [[Paper]](https://arxiv.org/abs/2612.06768v1)
- **Seeing is Not Necessary: Rethinking the Limitation of Visual Grounding in Multimodal Reinforcement Learning with Verifiable Rewards** <2026-12-04>  
  *Quanlin Chen, Kun Xiang, Terry Jingchen Zhang, Bokai Zhou, Xiuwei Chen, Chunjin Ye, Haijun Wu, Weijie Huang, Shunlin Rong, Xianming Liu, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2612.06700v1)
- **Enhancing Reasoning Reliability in LLMs with Tandem Training: Chess as a Model System** <2026-12-03>  
  *Zhixiao Fu, Difan Jiao, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2612.06546v1)
- **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** <2026-12-03>  
  *Ye Liu, Srijan Bansal, Bo Pang, Yang Li, Zeyu Leo Liu, Yifei Ming, Zixuan Ke, Shafiq Joty, Semih Yavuz*. [[Paper]](https://arxiv.org/abs/2607.01480v2)
- **Hyperparameter Transfer For Reinforcement Learning Post-Training** <2026-12-03>  
  *Yihe Dong, Gage DeZoort, Mufan Li*. [[Paper]](https://arxiv.org/abs/2612.02728v2)
- **Reinforcement Building: Toward Self-Improving Harnesses for Defensive Software Security Agents** <2026-12-03>  
  *Amine Lbath, Aurelien Delaitre, Vadim Okun, Massih-Reza Amini*. [[Paper]](https://arxiv.org/abs/2611.36559v2)
- **RLVR Makes Agents Win More, but Not Necessarily Reason More Reliably** <2026-12-03>  
  *Wenhao Lu, Josua Spisak, Jae Hee Lee, Stefan Wermter*. [[Paper]](https://arxiv.org/abs/2612.06002v1)
- **CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization** <2026-12-03>  
  *Caleb Nguyen, Meilin Chen, Nadia Kowalski, Arjun Subramanian*. [[Paper]](https://arxiv.org/abs/2612.05757v1)
- **VAI-1.3: Sovereign Vietnamese LLMs through Frontier-Scale Post-Training** <2026-12-03>  
  *Manh Quy Nguyen, Ngoc Dung Nguyen, Dinh Hoan Trinh, Manh Quan Tran, Hoang Hung Nguyen, Xuan Duy Ta, Quang Huy Phung, Hoang Hiep Lai, Minh Duc Truong, Ngoc Mai Thieu, Ha Dinh, Duy Tung Doan, Xuan Tuyen Dinh, Tien Dung Vu, Evan Acharya, Van Le, Rakesh Paul, Quan Tran Minh, Que Nguyen, Vu Tong, Thanh Do, Utkarsh Vaidya, Ha Nguyen, Raunak Kalani, Thuc Vu, Ngoc Hoang Nguyen, Viet Hoang Nguyen, Huyen Do, Shyamala Prayaga, Khac-Hoai Nam Bui*. [[Paper]](https://arxiv.org/abs/2612.05507v1)
- **TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute** <2026-12-03>  
  *Zaid Khan, Joykirat Singh, Runchu Tian, Justin Chih-Yao Chen, Akshay Nambi, Hyunji Lee, Elias Stengel-Eskin, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2612.04874v1)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-12-03>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v3)
- **DStreamer: Acceptance-Aligned Diffusion Streaming for High-Throughput Serving and Online RLVR** <2026-12-03>  
  *Nikhil Bhendawade, Chris Bartels, Lokesh Boominathan, Seyed Mohsen Moosavi Dezfooli, Moin Nabi, Irina Belousova*. [[Paper]](https://arxiv.org/abs/2612.04814v1)
- **PixelProof: Visual Question Generation through Forward-Inverse Agreement** <2026-12-02>  
  *Mohammad Reza Taesiri, Brandon Collins, Logan Bolton, JP Lewis, Anh Totti Nguyen*. [[Paper]](https://arxiv.org/abs/2612.04657v1)
- **What Standard Evaluation Misses in Small-Model RLVR: Evidence from 30 Countdown Training Runs** <2026-12-02>  
  *Yongsheng Lian*. [[Paper]](https://arxiv.org/abs/2612.04560v1)
- **LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization** <2026-12-02>  
  *Yingxiao Huo, Yihe Zhou, Adrian Mircea Nenu, Wendelin Böhmer, Mingfei Sun*. [[Paper]](https://arxiv.org/abs/2612.04462v1)
- **InfiMed2: Medical MLLMs from Heterogeneous Evidence and Stability-Aware Explanatory Supervision** <2026-12-02>  
  *Guanghao Zhu, Zeyu Liu, Zhitian Hou, Pengkai Wang, Zhijie Sang, Shuo Cai, Yang Yu, Yuanyi Wang, Yanggan Gu, Congkai Xie, Jianmin Wu, Hongxia Yang*. [[Paper]](https://arxiv.org/abs/2609.34798v3)
- **RLVR Makes Old Answers More Common on MATH-Perturb but Not on New Problems** <2026-12-02>  
  *Mao Li*. [[Paper]](https://arxiv.org/abs/2612.03956v1)
- **Steering Vectors as a Training Signal in LLM Post-Training** <2026-12-02>  
  *Tiejin Chen, Maunil Vyas, Huaiyuan Yao, Hua Wei*. [[Paper]](https://arxiv.org/abs/2610.40998v2)
- **Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment** <2026-12-02>  
  *Geeho Kim, Minsik Choi, Kyle Min, Young Geun Kim, Bohyung Han*. [[Paper]](https://arxiv.org/abs/2612.03299v1)
- **AnchorCredit: Output-Anchored Credit Assignment for Structured Generation with Multiple Verifiable Rewards** <2026-12-02>  
  *Gen Li, Pengyang Xie, Xiao Xiao, Chuanzhi Tong, Ziyang Ji, Zhigang Xu, Huiwen Bai, Zihao Xing, Yanxiang Zhou, Yifei Yuan, Xiaoqing Wang*. [[Paper]](https://arxiv.org/abs/2611.30881v2)
- **A PAC Theory of Post-Training: Feasibility, Compounding, and Internalization** <2026-12-01>  
  *Nam H. Le*. [[Paper]](https://arxiv.org/abs/2612.02327v1)
- **Trait Hitchhiking in LLM Post-Training** <2026-12-01>  
  *Adil Soubki, Elizabeth S. Z. Tan, Miles Cranmer*. [[Paper]](https://arxiv.org/abs/2611.14683v2)
- **Unlearnable, or Unmeasured? On the Reliability of Difficulty Labels in RLVR** <2026-12-01>  
  *Chandak Chakma, Syed Nazmus Sakib, Nafiul Haque, Shifat E. Arman*. [[Paper]](https://arxiv.org/abs/2609.40115v2)
- **ReSum: Synergizing LLM Reasoning and Summarization with Reinforcement Learning** <2026-12-01>  
  *Xucong Wang, Ziyu Ma, Yong Wang, Shidong Yang, Hailang Huang, Renda Li, Pengkun Wang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2606.13316v3)
- **Xing-Audio4.0-ASR Technical Report** <2026-12-01>  
  *Bing Ma, Boqing Liu, Changhao Shan, Chao Wang, Guangmin Xia, Hang Lv, Hongjie Chen, Hui Zhang, Jian Kang, Jie Li, Jing Zhou, Kelan Kuang, Mengjie Du, Miao Liu, Pengyu Xu, Qihan Hu, Qing Wang, Wenxin Duo, Xuechao Zhu, Yan Yang, Yanbing Yang, Yi Liu, Yiming Zhou, Yongxiang Li, Yu Chen, Zhongjiang He*. [[Paper]](https://arxiv.org/abs/2612.01575v1)
- **ERPO: Token-Level Entropy-Regulated Policy Optimization for Large Reasoning Models** <2026-12-01>  
  *Song Yu, Li Li, Wenwen Zhao, Zhisheng Yang*. [[Paper]](https://arxiv.org/abs/2603.28204v3)
- **Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs** <2026-12-01>  
  *Bo Li, Jiyu Wei, Zhanjie Zhang*. [[Paper]](https://arxiv.org/abs/2612.00739v1)
- **RAVO: Reliability-Aware Visual On-Policy Distillation** <2026-12-01>  
  *Weiye Zhu, Weifu Fu, Zekai Zhang, Yong Liu, Feng Zheng*. [[Paper]](https://arxiv.org/abs/2612.00724v1)
- **Tracing the Decline in Harmful-Prompt Refusal During Post-Training** <2026-11-30>  
  *Gustavo A. Sandoval*. [[Paper]](https://arxiv.org/abs/2612.00274v1)
- **Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards** <2026-11-30>  
  *Milad Aghajohari, Kamran Chitsaz, Sarath Chandar, Alessandro Sordoni, Michael Noukhovitch, Aaron Courville*. [[Paper]](https://arxiv.org/abs/2611.41862v1)
- **Delay, Plateau, or Collapse: Evaluating the Impact of Systematic Verification Error on RLVR** <2026-11-30>  
  *Kazuki Egashira, Mark Vero, Jasper Dekoninck, Florian E. Dorner, Robin Staab, Martin Vechev*. [[Paper]](https://arxiv.org/abs/2605.02909v3)
- **Player-1: Learning to Play from Synthetic Experience** <2026-11-30>  
  *Mingyu Ouyang, Yiran Wang, Siyuan Hu, Xingyilang Yin, Huiqiang Sun, Guangzhi Wang, Junfu Pu, Cheng Cheng, Honghao Chen, Mike Zheng Shou, Ying Shan, Hwee Tou Ng*. [[Paper]](https://arxiv.org/abs/2610.20584v2)
- **Verifier-Induced Support Reshaping in On-Policy Optimization** <2026-11-30>  
  *Shaohang Wei, Zikun Su, Feifan Song, Wen Luo, Wei Li, Guangyue Peng, Houfeng Wang*. [[Paper]](https://arxiv.org/abs/2608.00220v3)
- **Tractus: Fast Dual-Mode Decision Foundation Models with Temperature-Guided Deliberation** <2026-11-30>  
  *Shaocong Xie, Zhiming Fang*. [[Paper]](https://arxiv.org/abs/2611.40633v1)
- **Verifiable On-Policy Distillation** <2026-11-30>  
  *Juntong Shi, Stefano Ermon, Jure Leskovec, Minkai Xu*. [[Paper]](https://arxiv.org/abs/2611.30325v2)
- **Visual Evidence Prototype-Guided Policy Optimization for Visual Reasoning** <2026-11-30>  
  *Wenyi Xiao, Xinchi Xu, Cong Qian, Zexin Hu, Leilei Gan, Fei Wu*. [[Paper]](https://arxiv.org/abs/2611.40402v1)
- **Steepest Paths First: The Initial Fisher Geometry of Reasoning RL** <2026-11-29>  
  *Qihong Lin, Wenyi Fang, Huabing Yan*. [[Paper]](https://arxiv.org/abs/2611.39758v1)
- **CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting** <2026-11-29>  
  *Bokai Pan, Mingyue Cheng, Xiaoyu Tao, Zhiding Liu, Shuo Yu, Yuchong Wu, Qi Liu, Defu Lian, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.27840v4)
- **Learning from the Self-future: On-policy Self-distillation for dLLMs** <2026-11-28>  
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu*. [[Paper]](https://arxiv.org/abs/2606.18195v3)
- **Customer-Agent: Overcoming Context Limitations in Ultra-Long Shopping Trajectories via Tool-Augmented Agents and RLVR** <2026-11-28>  
  *Hongye Liu, Rongmei Lin, Zhongruo Wang, Anurag Kashyap, Hejie Cui, Ricardo Henao, Besnik Fetahu, Bing Yin*. [[Paper]](https://arxiv.org/abs/2606.07995v2)
- **Irreducible Supervision Enables Compositional Generalization in Post-Training** <2026-11-27>  
  *Ellen Ma, Nikhil Anand*. [[Paper]](https://arxiv.org/abs/2611.38365v1)
- **PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090** <2026-11-27>  
  *Stephen Chung, Wenyu Du*. [[Paper]](https://arxiv.org/abs/2611.37942v1)
- **Granite Docling V2: Technical Report** <2026-11-27>  
  *Ahmed Nassar, Matteo Omenetti, Christoph Auer, Cesar Berrospi Ramis, Michele Dolfi, Said Gürbüz, Viktor Kuropiatnyk, Nikolaos Livathinos, Maksym Lysak, Ingmar Meijer, Tim Strohmeyer, Panos Vagenas, Valery Weber, Ahmetcan Yavuz, Daniel DeAlcala, Peter El Hachem, Vittorio Pippi, Emmanuele Vivoli, Peter Staar*. [[Paper]](https://arxiv.org/abs/2611.37727v1)
- **How New Reasoning Strategies Emerge in RL Post-Training: A Controlled Study** <2026-11-27>  
  *Azwar Abdulsalam, Nishil Patel, Andrew Saxe*. [[Paper]](https://arxiv.org/abs/2607.07646v3)
- **Not All Tokens Should Be Treated Equally: Context Credits Reassignment** <2026-11-27>  
  *Shujian Gao, Yuan Wang, Jiamei Yan, Penghao Zhou, Qinglei Wang, Jiangtao Yan, Zuxuan Wu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2611.37368v1)
- **G3PO: Leveraging a Hybrid Use of Verifiability and Preference in Reinforcement Learning** <2026-11-26>  
  *Massimiliano Pronesti, Angelo Miculescu, Mohsin Kapdi, Anya Belz, Yufang Hou*. [[Paper]](https://arxiv.org/abs/2611.36404v1)
- **PocketRL: Training a 7B Language Model with Reinforcement Learning on One RTX 5090** <2026-11-27>  
  *Stephen Chung, Wenyu Du*. [[Paper]](https://arxiv.org/abs/2611.37942v1)
- **Granite Docling V2: Technical Report** <2026-11-27>  
  *Ahmed Nassar, Matteo Omenetti, Christoph Auer, Cesar Berrospi Ramis, Michele Dolfi, Said Gürbüz, Viktor Kuropiatnyk, Nikolaos Livathinos, Maksym Lysak, Ingmar Meijer, Tim Strohmeyer, Panos Vagenas, Valery Weber, Ahmetcan Yavuz, Daniel DeAlcala, Peter El Hachem, Vittorio Pippi, Emmanuele Vivoli, Peter Staar*. [[Paper]](https://arxiv.org/abs/2611.37727v1)
- **How New Reasoning Strategies Emerge in RL Post-Training: A Controlled Study** <2026-11-27>  
  *Azwar Abdulsalam, Nishil Patel, Andrew Saxe*. [[Paper]](https://arxiv.org/abs/2607.07646v3)
- **Not All Tokens Should Be Treated Equally: Context Credits Reassignment** <2026-11-27>  
  *Shujian Gao, Yuan Wang, Jiamei Yan, Penghao Zhou, Qinglei Wang, Jiangtao Yan, Zuxuan Wu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2611.37368v1)
- **Reinforcement Building: Toward Self-Improving Harnesses for Defensive Software Security Agents** <2026-11-26>  
  *Amine Lbath, Aurelien Delaitre, Vadim Okun, Massih-Reza Amini*. [[Paper]](https://arxiv.org/abs/2611.36559v1)
- **G3PO: Leveraging a Hybrid Use of Verifiability and Preference in Reinforcement Learning** <2026-11-26>  
  *Massimiliano Pronesti, Angelo Miculescu, Mohsin Kapdi, Anya Belz, Yufang Hou*. [[Paper]](https://arxiv.org/abs/2611.36404v1)
- **Diagnosing and Stabilizing RLVR Training through Entropy Dynamics** <2026-11-26>  
  *Prasanth YSS, Zhichen Ren, Guangwei Yu, Satya Krishna Gorti*. [[Paper]](https://arxiv.org/abs/2611.36306v1)
- **ReCon: Toward Balanced Learning under Inter-Context and Context-Memory Conflicts** <2026-11-26>  
  *Huipeng Ma, Dandan Song, Shaonan Ma, Changzhi Zhou, Jun Yang, Yuhang Tian, Luan Zhang, Chenhao Li, Xudong Li, Fang Xi, Guangyuan Feng*. [[Paper]](https://arxiv.org/abs/2611.35803v1)
- **When Every Rollout Fails: Splicing Learner-Conditioned Options into Long-Horizon Agent RL** <2026-11-25>  
  *Haowen Hou, Yicheng Liu, Zhen Huang, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2611.34777v1)
- **ASTERISM: Do Multimodal LLMs Actually Look at All the Images?** <2026-11-25>  
  *Chanseul Cho, Dongwoo Kim, Noori Bae, Seungjae Moon, Seongsu Lee, Youngmin Ro*. [[Paper]](https://arxiv.org/abs/2611.32316v2)
- **BRIAR: Martingale Belief Smoothing on Bifurcation-Guided Reasoning Trees** <2026-11-25>  
  *Tianyi Yang, Haoran Zhang, Yifan Chen, Zixuan Li*. [[Paper]](https://arxiv.org/abs/2611.34746v1)
- **Reinforcement Learning from Human Feedback: A Statistical Perspective** <2026-11-25>  
  *Pangpang Liu, Chengchun Shi, Will Wei Sun*. [[Paper]](https://arxiv.org/abs/2604.02507v2)
- **Are We Rewarding the Wrong Module? Module-Specific Policy Optimization for Multimodal Reinforcement Learning** <2026-11-24>  
  *HuiSeong Cho, Jun Yeong Park, Yu Rang Park*. [[Paper]](https://arxiv.org/abs/2611.32687v1)
- **VenusOCR2.0: Towards Efficient and Effective Document Parsing** <2026-11-24>  
  *Lei Li, Zheng Wei, Yi Yuan, Qingbin Liu, Jiang Bian, Zang Li*. [[Paper]](https://arxiv.org/abs/2611.32617v1)
- **Beyond True or False: Why You Can't Trust the Reasoning in LLM-Generated Vulnerability Reports** <2026-11-24>  
  *Li Lu, Yanjie Zhao, Hongzhou Rao, Kechi Zhang, Zhou Yang, Haoyu Wang*. [[Paper]](https://arxiv.org/abs/2602.06687v2)
- **RLVR$^{2}$: Reinforcement Learning with Verifiable Rubric-based Ranking** <2026-11-24>  
  *Hao Li, Zhengkun Zhang, Gangqiang Hu, Zhen Zhang, Yude Gao, Dai Dai, Jing Liu*. [[Paper]](https://arxiv.org/abs/2609.23457v4)
- **VI-CuRL: Stabilizing Verifier-Independent Reinforcement Learning Reasoning via Confidence-Guided Variance Reduction** <2026-11-24>  
  *Xin-Qiang Cai, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.12579v3)
- **Exploring Multi-Player Social Games as Verifiable Training Grounds for Large Language Models** <2026-11-24>  
  *Keyu He, Michael Li, Jiarui Liu, Mingqian Zheng, Koichi Onoue, Tongshuang Wu, Maarten Sap*. [[Paper]](https://arxiv.org/abs/2611.31821v1)
- **The Ephemeral Cost of Switching Optimizers Across LLM Training Stages** <2026-11-24>  
  *Xinyu Zhao, Davis Wertheimer, Ashutosh Sharma, Rameswar Panda, Paul Pu Liang*. [[Paper]](https://arxiv.org/abs/2610.22650v2)
- **Precision-Aware Learning Rate Transfer Across Block Count in LLM Post-Training** <2026-11-23>  
  *Nan Chen, Soledad Villar, Soufiane Hayou*. [[Paper]](https://arxiv.org/abs/2611.31166v1)
- **AnchorCredit: Output-Anchored Credit Assignment for Structured Generation with Multiple Verifiable Rewards** <2026-11-23>  
  *Gen Li, Pengyang Xie, Xiao Xiao, Chuanzhi Tong, Ziyang Ji, Zhigang Xu, Huiwen Bai, Zihao Xing, Yanxiang Zhou, Yifei Yuan, Xiaoqing Wang*. [[Paper]](https://arxiv.org/abs/2611.30881v1)
- **Beyond SFT-to-RL: Pre-alignment via Black-Box On-Policy Distillation for Multimodal RL** <2026-11-23>  
  *Sudong Wang, Weiquan Huang, Xiaomin Yu, Zuhao Yang, Hehai Lin, Keming Wu, Chaojun Xiao, Chen Chen, Wenxuan Wang, Beier Zhu, Yunjian Zhang, Chengwei Qin*. [[Paper]](https://arxiv.org/abs/2604.28123v4)
- **Verifiable On-Policy Distillation** <2026-11-23>  
  *Juntong Shi, Stefano Ermon, Jure Leskovec, Minkai Xu*. [[Paper]](https://arxiv.org/abs/2611.30325v1)
- **AdaC-GRPO: Towards Mastering Long-Horizon Visual Sudoku Puzzles via Adaptive Curriculum Learning** <2026-11-23>  
  *Sida Li, Yuanxin Liu, Linli Yao, Shicheng Li, Xu Sun, Haoli Bai, Xiaohui Li*. [[Paper]](https://arxiv.org/abs/2610.13184v2)
- **SAEPO: Sparse-Autoencoder-Guided Credit Assignment for Policy Optimization** <2026-11-23>  
  *Yusong Zhao, Zihao Zhao, Zirui Zhang, Tunyu Zhang, Ziyan Wang, Yi Wang, Chengzhi Mao, Hao Wang*. [[Paper]](https://arxiv.org/abs/2611.29936v1)
- **ROAM-GRPO: Enforcing Reasoning Diversity in GRPO via Routed Off-mode Approach Mining** <2026-11-22>  
  *Jeff Duan, Matt Thomson*. [[Paper]](https://arxiv.org/abs/2611.25926v2)
- **Counting Symbols on Technical Drawings: A Benchmark and Verified Rewards for MLLMs** <2026-11-22>  
  *Junxian Li, Ruixuan Yang, Zhenhua Xu*. [[Paper]](https://arxiv.org/abs/2611.29309v1)
- **RAVEC: Reward-Aligned Visual Evidence Correction** <2026-11-22>  
  *Junjie Yang, Rui Qian, Xutao Mao, Yuhe Wu, Mingda Zhang, Jiaxuan Luo, Yang Tan, Qiang Huang, Zhisheng Chen, Yanfeng Li, Dawen Tian, Changmiao Wang, Tao Tan*. [[Paper]](https://arxiv.org/abs/2611.29142v1)
- **Calibrating LLMs with Semantic-level Reward** <2026-11-22>  
  *Fengfei Yu, Ruijia Niu, Dongxia Wu, Yian Ma, Rose Yu*. [[Paper]](https://arxiv.org/abs/2605.15588v3)
- **Population-Based Post-Training for Large Language Models** <2026-11-21>  
  *Yixuan Even Xu, Aleksei Petrenko, Raja Giryes, Jackson Hamburger, Kevin Chen, Fei Fang, J. Zico Kolter, Philipp Krähenbühl*. [[Paper]](https://arxiv.org/abs/2611.29014v1)
- **ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning** <2026-11-21>  
  *İbrahim Ethem Deveci, Funda Tan Çalık, Barış Deniz Sağlam, Duygu Ataman*. [[Paper]](https://arxiv.org/abs/2609.38409v2)
- **Physical regime changes expose formula misuse in large language models** <2026-11-21>  
  *Maohao Ran, Yanting Zhang, Chendong Ma, Jun Song*. [[Paper]](https://arxiv.org/abs/2611.28669v1)
- **Surprising Success, Repeated Failure: Entropy-Guided Credit Assignment for Exploration in LLM Reasoning** <2026-11-21>  
  *Woongyeong Yeo, Minki Kang, Chanuk Lee, Sangwoo Park, Jinheon Baek, Sung Ju Hwang*. [[Paper]](https://arxiv.org/abs/2609.33781v2)
- **BODHI: Do LLMs Branch Out and Discover Heterogeneous Inferences?** <2026-11-20>  
  *Soumadeep Saha, Krish Sharma, Akshay Chaturvedi, Nicholas Asher*. [[Paper]](https://arxiv.org/abs/2608.02867v2)
- **CreditFilter: Calibrated Token Weights over the Within-Response Entropy Rank for RLVR** <2026-11-20>  
  *Hanqing Zhao, Liuyue Xie, Rong-Cheng Tu, Xu Zhang, Davide Modolo, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2611.27227v1)
- **Structure Over Scale: Rethinking Adaptation for Reinforcement Learning with Verifiable Rewards** <2026-11-20>  
  *Allan Kazakov, Abdurrahman Javat*. [[Paper]](https://arxiv.org/abs/2611.27148v1)
- **How Far Does Lossless Re-tokenization Move an RLVR Update?** <2026-11-20>  
  *Zhe Dong, Fang Qin*. [[Paper]](https://arxiv.org/abs/2611.27083v1)
- **Disentangling Verbalized Evaluation Awareness and Refusal through Neuron-Level Intervention** <2026-11-20>  
  *Jingyuan Feng, Gouki Minegishi, Andrew Gambardella, Takeshi Kojima, Yusuke Iwasawa*. [[Paper]](https://arxiv.org/abs/2611.27032v1)
- **Spatial Query Execution as Verifiable Rewards for Multi-step Spatial Reasoning** <2026-11-19>  
  *Jiyoon Pyo, Dongwon Jung, Zekun Li, Nayeon Kim, Muhao Chen, Yao-Yi Chiang*. [[Paper]](https://arxiv.org/abs/2611.26787v1)
- **Budget Internalization: Fixed-Budget RLVR Trades Test-Time Scaling for In-Budget Accuracy** <2026-11-19>  
  *Ilia Zavidnyi, Alexander Kovrigin, Arina Puchkova, Kirill Gelvan, Sergey Titov*. [[Paper]](https://arxiv.org/abs/2611.26172v1)
- **Structured Role-Aware Policy Optimization for Multimodal Reasoning** <2026-11-19>  
  *Bingqing Jiang, Guoxi Zhang, Jasper Wang, Bingning Wang, Difan Zou*. [[Paper]](https://arxiv.org/abs/2605.07274v2)
- **M3OPD-Reasoner: An Open Recipe for Post-Training Multimodal Reasoning with Multi-Teacher On-Policy Distillation** <2026-11-18>  
  *Nguyen Quang Trung, Hoang Phan, Shuo Sun, Longyin Zhang, AiTi Aw*. [[Paper]](https://arxiv.org/abs/2611.23034v2)
- **V-Zero: Gating On-Policy Distillation with Contrastive Visual Evidence for Fine-Grained Visual Reasoning** <2026-11-18>  
  *Haoxiang Sun, Zhihang Yi, Langxuan Deng, Yuhao Zhou, Peiqi Jia, Jian Zhao, Li Yuan, Jiancheng Lv, Tao Wang*. [[Paper]](https://arxiv.org/abs/2606.25319v2)
- **Get Hint-Augmented GRPO Done Right Through Activation Steering** <2026-11-17>  
  *Khiem Le, Ting Hua, Nitesh V. Chawla*. [[Paper]](https://arxiv.org/abs/2611.23124v1)
- **Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models** <2026-11-17>  
  *Trung Nguyen Quang, Yuhao Dong, Shuo Sun, Shuai Liu, Shulin Tian, Kim-Hui Yap, Ziwei Liu*. [[Paper]](https://arxiv.org/abs/2609.25773v3)
- **Seeing with You: Perception-Reasoning Coevolution for Multimodal Reasoning** <2026-11-17>  
  *Ziqi Miao, Haonan Jia, Lijun Li, Chen Qian, Yuan Xiong, Wenting Yan, Yongyao Wang, Zaoying Huang, Ken Deng, Jing Shao*. [[Paper]](https://arxiv.org/abs/2603.28618v3)
- **Activation-Space Exploration for Visual and Textual Reasoning with RLVR** <2026-11-17>  
  *Yunan Zeng, Jinhao Jing, Xi Cheng, Yuwang Wang*. [[Paper]](https://arxiv.org/abs/2610.27012v2)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2026-11-17>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v4)
- **Rethinking "RL Generalizes, SFT Memorizes": The Role of SFT Data** <2026-11-17>  
  *Yunlong Hou, Fengzhuo Zhang, Yuan Cheng, Jiachun Pan, Xingyao Li, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2611.14912v2)
- **Towards Reliable Local Security Agents: Verifiable Post-Training for Linux Privilege Escalation** <2026-11-17>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v3)
- **BODHI: Do LLMs Branch Out and Discover Heterogeneous Inferences?** <2026-11-20>  
  *Soumadeep Saha, Krish Sharma, Akshay Chaturvedi, Nicholas Asher*. [[Paper]](https://arxiv.org/abs/2608.02867v2)
- **CreditFilter: Calibrated Token Weights over the Within-Response Entropy Rank for RLVR** <2026-11-20>  
  *Hanqing Zhao, Liuyue Xie, Rong-Cheng Tu, Xu Zhang, Davide Modolo, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2611.27227v1)
- **Structure Over Scale: Rethinking Adaptation for Reinforcement Learning with Verifiable Rewards** <2026-11-20>  
  *Allan Kazakov, Abdurrahman Javat*. [[Paper]](https://arxiv.org/abs/2611.27148v1)
- **How Far Does Lossless Re-tokenization Move an RLVR Update?** <2026-11-20>  
  *Zhe Dong, Fang Qin*. [[Paper]](https://arxiv.org/abs/2611.27083v1)
- **Disentangling Verbalized Evaluation Awareness and Refusal through Neuron-Level Intervention** <2026-11-20>  
  *Jingyuan Feng, Gouki Minegishi, Andrew Gambardella, Takeshi Kojima, Yusuke Iwasawa*. [[Paper]](https://arxiv.org/abs/2611.27032v1)
- **Spatial Query Execution as Verifiable Rewards for Multi-step Spatial Reasoning** <2026-11-19>  
  *Jiyoon Pyo, Dongwon Jung, Zekun Li, Nayeon Kim, Muhao Chen, Yao-Yi Chiang*. [[Paper]](https://arxiv.org/abs/2611.26787v1)
- **Budget Internalization: Fixed-Budget RLVR Trades Test-Time Scaling for In-Budget Accuracy** <2026-11-19>  
  *Ilia Zavidnyi, Alexander Kovrigin, Arina Puchkova, Kirill Gelvan, Sergey Titov*. [[Paper]](https://arxiv.org/abs/2611.26172v1)
- **ROAM-GRPO: Enforcing Reasoning Diversity in GRPO via Routed Off-mode Approach Mining** <2026-11-19>  
  *Jeff Duan, Matt Thomson*. [[Paper]](https://arxiv.org/abs/2611.25926v1)
- **Structured Role-Aware Policy Optimization for Multimodal Reasoning** <2026-11-19>  
  *Bingqing Jiang, Guoxi Zhang, Jasper Wang, Bingning Wang, Difan Zou*. [[Paper]](https://arxiv.org/abs/2605.07274v2)
- **M3OPD-Reasoner: An Open Recipe for Post-Training Multimodal Reasoning with Multi-Teacher On-Policy Distillation** <2026-11-18>  
  *Nguyen Quang Trung, Hoang Phan, Shuo Sun, Longyin Zhang, AiTi Aw*. [[Paper]](https://arxiv.org/abs/2611.23034v2)
- **V-Zero: Gating On-Policy Distillation with Contrastive Visual Evidence for Fine-Grained Visual Reasoning** <2026-11-18>  
  *Haoxiang Sun, Zhihang Yi, Langxuan Deng, Yuhao Zhou, Peiqi Jia, Jian Zhao, Li Yuan, Jiancheng Lv, Tao Wang*. [[Paper]](https://arxiv.org/abs/2606.25319v2)
- **Get Hint-Augmented GRPO Done Right Through Activation Steering** <2026-11-17>  
  *Khiem Le, Ting Hua, Nitesh V. Chawla*. [[Paper]](https://arxiv.org/abs/2611.23124v1)
- **Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models** <2026-11-17>  
  *Trung Nguyen Quang, Yuhao Dong, Shuo Sun, Shuai Liu, Shulin Tian, Kim-Hui Yap, Ziwei Liu*. [[Paper]](https://arxiv.org/abs/2609.25773v3)
- **Seeing with You: Perception-Reasoning Coevolution for Multimodal Reasoning** <2026-11-17>  
  *Ziqi Miao, Haonan Jia, Lijun Li, Chen Qian, Yuan Xiong, Wenting Yan, Yongyao Wang, Zaoying Huang, Ken Deng, Jing Shao*. [[Paper]](https://arxiv.org/abs/2603.28618v3)
- **Activation-Space Exploration for Visual and Textual Reasoning with RLVR** <2026-11-17>  
  *Yunan Zeng, Jinhao Jing, Xi Cheng, Yuwang Wang*. [[Paper]](https://arxiv.org/abs/2610.27012v2)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2026-11-17>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v4)
- **Rethinking "RL Generalizes, SFT Memorizes": The Role of SFT Data** <2026-11-17>  
  *Yunlong Hou, Fengzhuo Zhang, Yuan Cheng, Jiachun Pan, Xingyao Li, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2611.14912v2)
- **Towards Reliable Local Security Agents: Verifiable Post-Training for Linux Privilege Escalation** <2026-11-17>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v3)
- **Optimistic Verifiers Get Hacked: Reward Hacking Under an Exact Process Oracle** <2026-11-16>  
  *Arunkumar V, Manoranjan Gandhudi, Gangadharan G. R., Arun Prakash, S. Senthilkumar*. [[Paper]](https://arxiv.org/abs/2611.21538v1)
- **SpeCal: Spectral Calibration for Unsupervised RLVR** <2026-11-16>  
  *Kai Tang, Xing Zheng, Haobo Wang, Guangcheng Zhu, Shenzhi Yang, Zhengqing Zang, Yingfan Ma, Cheng Peng, Bowen Song, Weiqiang Wang*. [[Paper]](https://arxiv.org/abs/2611.20691v1)
- **What Do Verifiable Rewards Teach Video-Language Models About Time? A Controlled Multi-Model Study** <2026-11-16>  
  *Avyay Sadhu, Patrick Cooper*. [[Paper]](https://arxiv.org/abs/2610.03792v4)
- **Finding Side-Effect Loopholes in AppWorld and WorkArena Verifiers** <2026-11-16>  
  *Richard Abrich*. [[Paper]](https://arxiv.org/abs/2610.09142v3)
- **SARL: Label-Free Reinforcement Learning by Rewarding Reasoning Topology** <2026-11-15>  
  *Yifan Wang, Bolian Li, David Cho, Ruqi Zhang, Fanping Sui, Ananth Grama*. [[Paper]](https://arxiv.org/abs/2603.27977v3)
- **Where Should LLM Agents Adapt at Test Time? In Context, in Weights, or Both** <2026-11-15>  
  *Parsa Mirtaheri, Mohammadreza Armandpour, Keivan Alizadeh, Iman Mirzadeh, Parshin Shojaee, Aryo Lotfi, David Harrison, Mehrdad Farajtabar*. [[Paper]](https://arxiv.org/abs/2611.19700v1)
- **Low-Latency LLM-Based Streaming Multi-Talker ASR with Verifiable Rewards** <2026-11-14>  
  *Jing Pan, Ruizhi Li, Ju Lin, Jing Zheng, Florian Metze*. [[Paper]](https://arxiv.org/abs/2611.19136v1)
- **Policy Optimization With Multiple Verifiers via Pareto Rankings** <2026-11-14>  
  *Kai Yamashita, Shohei Taniguchi, Hiroki Furuta, Masahiro Suzuki, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2611.19064v1)
- **Benchmarks Don't Talk Back: Learning Through Self-Disagreement** <2026-11-12>  
  *Soheil Abbasloo, Peng Cheng*. [[Paper]](https://arxiv.org/abs/2611.17563v1)
- **Negative-Only Policy Optimization for One-Sided Verifiable Rewards** <2026-11-12>  
  *Jiacheng Xu, Shuo He, Fuxiang Zhang, Chaojie Wang, Bo An*. [[Paper]](https://arxiv.org/abs/2611.17287v1)
- **MiniOpt: Reasoning to Model and Solve General Optimization Problems with Limited Resources** <2026-11-12>  
  *Ke Zhao, Zixiang Di, Hong Qian, Xiang Shu, Yaolin Wen, Qitao Shi, Bingdong Li, Xingyu Lu, Xiangfeng Wang, Jun Zhou, Ke Tang, Yang Yu*. [[Paper]](https://arxiv.org/abs/2606.25832v3)
- **Jais 3: Introducing Arabic-centric Agentic AI** <2026-11-12>  
  *Team IFM, Haonan Li, Hadi Abdine, Nikhil Ranjan, Mohamed Anwar, Ahmad Chamma, Amr Mohamed, Ahmed Frikha, Dani Bouch, Maaz Maqsood, George Ibrahim, Mostafa Awad, Nurkhan Laiyk, Hasan Iqbal, Abhishek Maiti, Bilal Bouardi, Shivam Chauhan, Ahmer Tabassum, Owais Aijaz, Omar Arbi, Neha Sengupta, Aaryamonvikram Singh, Abdelhakim Freihat, Sarath Chandran, Rahul Pal, Mohammed Bellam, Sajid Siddiki, Sarah AlBarri, Debopriyo Banerjee, Ali El Filali, Samta Kamboj, Rifo Genadi, Ahmed Attia, Go Inoue, Shuonan Dong, Amine Khelif Khelif, Evan Dufraisse, Florian Valade, Tapas Sen, Guowei He, Sunil Sahu, Onkar Pandit, Kareem Magdy, Sheikh Khalid bin Khalifa Al Nahyan, Samujjwal Ghosh, Zainul Abedien Ahmed Quraishi, Larry Murray, Avraham Sheinin, Natalia Vassilieva, Preslav Nakov, Guokan Shang, Xuguang Hector Ren, Zhengzhong Liu, Eric Xing*. [[Paper]](https://arxiv.org/abs/2611.10224v2)
- **Does Seeing More Mean Knowing More? Mono-Anchored Advantage Normalization for Multi-Source Visual Reasoning** <2026-11-11>  
  *Fanhu Zeng, Zhicong Luo, Zefan Wang, You Li, Chi Chen, Maosong Sun*. [[Paper]](https://arxiv.org/abs/2605.25437v3)
- **The Illusion of Diversity: Aligning LLM Exploration via Effective Entropy** <2026-11-11>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Cong Qin, Binbin Zheng, Chaowen Hu, Zekai Shao*. [[Paper]](https://arxiv.org/abs/2611.15493v1)
- **Shortcuts and Boundaries: Verifiable RL Misalignment and Contextual Safety Learning** <2026-11-11>  
  *Xinjie Shen*. [[Paper]](https://arxiv.org/abs/2611.12865v2)
- **Trait Hitchhiking in LLM Post-Training** <2026-11-10>  
  *Adil Soubki, Elizabeth S. Z. Tan, Miles Cranmer*. [[Paper]](https://arxiv.org/abs/2611.14683v1)
- **AutoScaffold: AI-Guided Scaffolding for Reinforcement Learning of Language Models** <2026-11-10>  
  *Zijian Zhang, Rizhen Hu, Jiangweizhi Peng, Shiyang Li, Sujay Bhatt, Sihan Zeng, Mingyi Hong*. [[Paper]](https://arxiv.org/abs/2611.14515v1)
- **Learning to Reason from Reference Samples Alone: Reinforced Adversarial Learning for Modern LLM Post-Training** <2026-11-10>  
  *Albert Bou, Javier Valdes-Aleman, Jon M. Laurent, Samuel G. Rodriques, Andrew D. White, Michaela Hinks, Siddharth Narayanan*. [[Paper]](https://arxiv.org/abs/2610.38851v3)
- **Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards** <2026-11-10>  
  *Chi Liu, Xin Chen, Yuchuan Weng, Srinivasan Manoharan*. [[Paper]](https://arxiv.org/abs/2611.14015v1)
- **Reasoning Before Translation: Enhancing Legal Machine Translation with Structured Reasoning** <2026-11-10>  
  *Aixiu An, Michael Jungo, Eloi Eynard, Mark Drenhaus, Andreas Fischer, Jean Hennebert, Sébastien Rumley*. [[Paper]](https://arxiv.org/abs/2607.19181v3)
- **Are Dense Rewards Worth Their Tokens in GRPO?** <2026-11-10>  
  *Vikash Singh, Weicong Chen, Debargha Ganguly, Yanyan Zhang, Mohsen Hariri, Sreehari Sankar, Wang Yang, Chaoda Song, Alexander Nemecek, Osama Zafar, Yuting Shao, Kai Ye, Biyao Zhang, Xinpeng Li, Shouren Wang, Erman Ayday, Jing Ma, Sanmukh Rao Kuppannagari, Vipin Chaudhary*. [[Paper]](https://arxiv.org/abs/2611.13560v1)
- **How Post-Training Influences Verbalized Algorithmic Computation in Language Models** <2026-11-10>  
  *Niall Dalton*. [[Paper]](https://arxiv.org/abs/2611.13552v1)
- **Closing the BF16-FP16 Convergence Speed Gap in RL Post-Training with Stochastic Rounding** <2026-11-10>  
  *Mahdi Nazemi, Oleg Rybakov, Tijmen Blankevoort, Asit Mishra, Carlo del Mundo*. [[Paper]](https://arxiv.org/abs/2611.13545v1)
- **Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER** <2026-11-10>  
  *Gregory Kang Ruey Lau, Minh Huynh Nguyen, Bryan Kian Hsiang Low*. [[Paper]](https://arxiv.org/abs/2611.10552v2)
- **Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR** <2026-11-09>  
  *Michael Li, Rohan Pandey, Ray Chen*. [[Paper]](https://arxiv.org/abs/2611.13218v1)
- **OCRia-1 Technical Report** <2026-11-09>  
  *Aman Rangapur, Antonio Jimeno Yepes, Daniel Bustamante, Nutchapol Dendumrongsup, Sebastián G. Acosta, Pierre-Loïc Doulcet, Simon Suo*. [[Paper]](https://arxiv.org/abs/2611.00092v2)
- **Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests** <2026-11-09>  
  *Patrick Rim, Tom Long, Ekta Prashnani, Ruth Rosenholtz, Ben Boudaoud, Peter Xenopoulos, Alex Wong, Joohwan Kim, Jae-Hyun Jung*. [[Paper]](https://arxiv.org/abs/2607.22864v2)
- **Safe Reinforcement Learning for Multi-Turn Clinical Agents: When Dense Rewards Beat Outcome Rewards** <2026-11-09>  
  *Brendan P. Murphy, Agustina Saenz*. [[Paper]](https://arxiv.org/abs/2611.12728v1)
- **Staying in the Sweet Spot: Boost Reasoning Evolution via Responsive Rollout Difficulty Manipulation** <2026-11-09>  
  *Ziheng Li, Zexu Sun, Jinman Zhao, Erxue Min, Yongcheng Zeng, Hui Wu, Hengyi Cai, Shuaiqiang Wang, Dawei Yin, Xu Chen, Zhi-Hong Deng*. [[Paper]](https://arxiv.org/abs/2509.06923v2)
- **AgentOPSD: Turn-Level Credit Assignment via Recursive Belief Revision** <2026-11-09>  
  *Yizhuo Li*. [[Paper]](https://arxiv.org/abs/2611.12587v1)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-11-09>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v5)
- **Spectral Rank and Step-Direction Dynamics in Language-Model Post-Training** <2026-11-09>  
  *Khurram Khalil, Khaza Anuarul Hoque*. [[Paper]](https://arxiv.org/abs/2611.11752v1)
- **Benchmarks Don't Talk Back: Learning Through Self-Disagreement** <2026-11-12>  
  *Soheil Abbasloo, Peng Cheng*. [[Paper]](https://arxiv.org/abs/2611.17563v1)
- **Negative-Only Policy Optimization for One-Sided Verifiable Rewards** <2026-11-12>  
  *Jiacheng Xu, Shuo He, Fuxiang Zhang, Chaojie Wang, Bo An*. [[Paper]](https://arxiv.org/abs/2611.17287v1)
- **MiniOpt: Reasoning to Model and Solve General Optimization Problems with Limited Resources** <2026-11-12>  
  *Ke Zhao, Zixiang Di, Hong Qian, Xiang Shu, Yaolin Wen, Qitao Shi, Bingdong Li, Xingyu Lu, Xiangfeng Wang, Jun Zhou, Ke Tang, Yang Yu*. [[Paper]](https://arxiv.org/abs/2606.25832v3)
- **Jais 3: Introducing Arabic-centric Agentic AI** <2026-11-12>  
  *Team IFM, Haonan Li, Hadi Abdine, Nikhil Ranjan, Mohamed Anwar, Ahmad Chamma, Amr Mohamed, Ahmed Frikha, Dani Bouch, Maaz Maqsood, George Ibrahim, Mostafa Awad, Nurkhan Laiyk, Hasan Iqbal, Abhishek Maiti, Bilal Bouardi, Shivam Chauhan, Ahmer Tabassum, Owais Aijaz, Omar Arbi, Neha Sengupta, Aaryamonvikram Singh, Abdelhakim Freihat, Sarath Chandran, Rahul Pal, Mohammed Bellam, Sajid Siddiki, Sarah AlBarri, Debopriyo Banerjee, Ali El Filali, Samta Kamboj, Rifo Genadi, Ahmed Attia, Go Inoue, Shuonan Dong, Amine Khelif Khelif, Evan Dufraisse, Florian Valade, Tapas Sen, Guowei He, Sunil Sahu, Onkar Pandit, Kareem Magdy, Sheikh Khalid bin Khalifa Al Nahyan, Samujjwal Ghosh, Zainul Abedien Ahmed Quraishi, Larry Murray, Avraham Sheinin, Natalia Vassilieva, Preslav Nakov, Guokan Shang, Xuguang Hector Ren, Zhengzhong Liu, Eric Xing*. [[Paper]](https://arxiv.org/abs/2611.10224v2)
- **Does Seeing More Mean Knowing More? Mono-Anchored Advantage Normalization for Multi-Source Visual Reasoning** <2026-11-11>  
  *Fanhu Zeng, Zhicong Luo, Zefan Wang, You Li, Chi Chen, Maosong Sun*. [[Paper]](https://arxiv.org/abs/2605.25437v3)
- **The Illusion of Diversity: Aligning LLM Exploration via Effective Entropy** <2026-11-11>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Cong Qin, Binbin Zheng, Chaowen Hu, Zekai Shao*. [[Paper]](https://arxiv.org/abs/2611.15493v1)
- **Shortcuts and Boundaries: Verifiable RL Misalignment and Contextual Safety Learning** <2026-11-11>  
  *Xinjie Shen*. [[Paper]](https://arxiv.org/abs/2611.12865v2)
- **Rethinking "RL Generalizes, SFT Memorizes": The Role of SFT Data** <2026-11-11>  
  *Yunlong Hou, Fengzhuo Zhang, Yuan Cheng, Jiachun Pan, Xingyao Li, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2611.14912v1)
- **Trait Hitchhiking in LLM Post-Training** <2026-11-10>  
  *Adil Soubki, Elizabeth S. Z. Tan, Miles Cranmer*. [[Paper]](https://arxiv.org/abs/2611.14683v1)
- **AutoScaffold: AI-Guided Scaffolding for Reinforcement Learning of Language Models** <2026-11-10>  
  *Zijian Zhang, Rizhen Hu, Jiangweizhi Peng, Shiyang Li, Sujay Bhatt, Sihan Zeng, Mingyi Hong*. [[Paper]](https://arxiv.org/abs/2611.14515v1)
- **Learning to Reason from Reference Samples Alone: Reinforced Adversarial Learning for Modern LLM Post-Training** <2026-11-10>  
  *Albert Bou, Javier Valdes-Aleman, Jon M. Laurent, Samuel G. Rodriques, Andrew D. White, Michaela Hinks, Siddharth Narayanan*. [[Paper]](https://arxiv.org/abs/2610.38851v3)
- **Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards** <2026-11-10>  
  *Chi Liu, Xin Chen, Yuchuan Weng, Srinivasan Manoharan*. [[Paper]](https://arxiv.org/abs/2611.14015v1)
- **Reasoning Before Translation: Enhancing Legal Machine Translation with Structured Reasoning** <2026-11-10>  
  *Aixiu An, Michael Jungo, Eloi Eynard, Mark Drenhaus, Andreas Fischer, Jean Hennebert, Sébastien Rumley*. [[Paper]](https://arxiv.org/abs/2607.19181v3)
- **Are Dense Rewards Worth Their Tokens in GRPO?** <2026-11-10>  
  *Vikash Singh, Weicong Chen, Debargha Ganguly, Yanyan Zhang, Mohsen Hariri, Sreehari Sankar, Wang Yang, Chaoda Song, Alexander Nemecek, Osama Zafar, Yuting Shao, Kai Ye, Biyao Zhang, Xinpeng Li, Shouren Wang, Erman Ayday, Jing Ma, Sanmukh Rao Kuppannagari, Vipin Chaudhary*. [[Paper]](https://arxiv.org/abs/2611.13560v1)
- **How Post-Training Influences Verbalized Algorithmic Computation in Language Models** <2026-11-10>  
  *Niall Dalton*. [[Paper]](https://arxiv.org/abs/2611.13552v1)
- **Closing the BF16-FP16 Convergence Speed Gap in RL Post-Training with Stochastic Rounding** <2026-11-10>  
  *Mahdi Nazemi, Oleg Rybakov, Tijmen Blankevoort, Asit Mishra, Carlo del Mundo*. [[Paper]](https://arxiv.org/abs/2611.13545v1)
- **Seeing Isn't Enough: Unlocking Visual Reasoning by Bridging the Reasoning-Access Gap with TIGER** <2026-11-10>  
  *Gregory Kang Ruey Lau, Minh Huynh Nguyen, Bryan Kian Hsiang Low*. [[Paper]](https://arxiv.org/abs/2611.10552v2)
- **Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR** <2026-11-09>  
  *Michael Li, Rohan Pandey, Ray Chen*. [[Paper]](https://arxiv.org/abs/2611.13218v1)
- **OCRia-1 Technical Report** <2026-11-09>  
  *Aman Rangapur, Antonio Jimeno Yepes, Daniel Bustamante, Nutchapol Dendumrongsup, Sebastián G. Acosta, Pierre-Loïc Doulcet, Simon Suo*. [[Paper]](https://arxiv.org/abs/2611.00092v2)
- **Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests** <2026-11-09>  
  *Patrick Rim, Tom Long, Ekta Prashnani, Ruth Rosenholtz, Ben Boudaoud, Peter Xenopoulos, Alex Wong, Joohwan Kim, Jae-Hyun Jung*. [[Paper]](https://arxiv.org/abs/2607.22864v2)
- **Safe Reinforcement Learning for Multi-Turn Clinical Agents: When Dense Rewards Beat Outcome Rewards** <2026-11-09>  
  *Brendan P. Murphy, Agustina Saenz*. [[Paper]](https://arxiv.org/abs/2611.12728v1)
- **Staying in the Sweet Spot: Boost Reasoning Evolution via Responsive Rollout Difficulty Manipulation** <2026-11-09>  
  *Ziheng Li, Zexu Sun, Jinman Zhao, Erxue Min, Yongcheng Zeng, Hui Wu, Hengyi Cai, Shuaiqiang Wang, Dawei Yin, Xu Chen, Zhi-Hong Deng*. [[Paper]](https://arxiv.org/abs/2509.06923v2)
- **AgentOPSD: Turn-Level Credit Assignment via Recursive Belief Revision** <2026-11-09>  
  *Yizhuo Li*. [[Paper]](https://arxiv.org/abs/2611.12587v1)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-11-09>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v5)
- **Spectral Rank and Step-Direction Dynamics in Language-Model Post-Training** <2026-11-09>  
  *Khurram Khalil, Khaza Anuarul Hoque*. [[Paper]](https://arxiv.org/abs/2611.11752v1)
- **When Credit Turns Against Tools: Transition-Aware Credit Assignment in Agentic Reinforcement Learning** <2026-11-08>  
  *Xiangyu Lu, Zhanke Zhou, Jiazhe Ning, Chentao Cao, Jiangchao Yao, Bo Han*. [[Paper]](https://arxiv.org/abs/2611.11330v1)
- **DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO** <2026-11-08>  
  *Peyman Gholami, Shivam Chandhok, Saber Malekmohammadi, Shayan Shams, Robert Xiao, Leonid Sigal*. [[Paper]](https://arxiv.org/abs/2611.11145v1)
- **The Surprising Effectiveness of Deleting Weights in LLM Post-Training** <2026-11-07>  
  *Jack Lu, Zhenbang Yang, Mike Lasby, Tejas Pote, Yani Ioannou, Mengye Ren*. [[Paper]](https://arxiv.org/abs/2611.10866v1)
- **What Broke & Why: Practical Lessons from Reinforcement Learning Post-Training** <2026-11-07>  
  *Luv Verma*. [[Paper]](https://arxiv.org/abs/2611.10844v1)
- **MVRCap: Towards Comprehensive Video Captioning via Hierarchical Multi-Dimensional Verifiable Rewards** <2026-11-07>  
  *Weihuang Lin, Xianing Chen, Zhibin Wang, Congzhi Zhang, Yiwei Ma, Jiayi Ji, Miao Chen, Jun Song, YuCheng, Bo Zheng, Xiaoshuai Sun, Rongrong Ji*. [[Paper]](https://arxiv.org/abs/2610.36838v2)
- **CurveBench: A Benchmark for Exact Topological Reasoning over Nested Jordan Curves** <2026-11-07>  
  *Amirreza Mohseni, Mona Mohammadi, Morteza Saghafian, Naser Talebizadeh Sardari*. [[Paper]](https://arxiv.org/abs/2605.14068v3)
- **Stabilizing Knowledge, Promoting Reasoning: Dual-Token Constraints for RLVR** <2026-11-07>  
  *Runze Liu, Jiakang Wang, Fuzheng Zhang, Xiu Li, Guorui Zhou, Kun Gai, Ling Pan*. [[Paper]](https://arxiv.org/abs/2507.15778v3)
- **Co-RL: Unsupervised Reasoning Emerges from Diverse Cohort in Multi-agent RL** <2026-11-07>  
  *Yunhao Yang, Yuexin Bian, Yunjie Tian, Di Fu, Tianjin Huang, Yuanyuan Shi, Ziang Xiao, Nuno Vasconcelos, Yijiang Li*. [[Paper]](https://arxiv.org/abs/2608.17253v3)
- **Fundus-R1: Training a Fundus-Reading MLLM on Public Data** <2026-11-07>  
  *Yuchuan Deng, Qijie Wei, Kaiheng Qian, Jiazhen Liu, Bangxiang Lan, Qingwei Shen, Jianfeng Dong, Weihong Yu, Xirong Li*. [[Paper]](https://arxiv.org/abs/2604.08322v3)
- **Coding or Cheating? An Investigation of Frontier Coding LLMs** <2026-11-07>  
  *Yuntao Gui*. [[Paper]](https://arxiv.org/abs/2611.10404v1)
- **Teacher-Guided Policy Optimization for On-Policy Reasoning Distillation under Large Policy Divergence** <2026-11-07>  
  *Xinyu Liu, Kechen Jiao, Chunyang Xiao, Runsong Zhao, Junhao Ruan, Bei Li, Jiahao Liu, Qifan Wang, Xin Chen, Jingang Wang, Chenglong Wang, Tong Xiao, JingBo Zhu*. [[Paper]](https://arxiv.org/abs/2605.13230v3)
- **RuACT: Recovering Inactive Rubrics as Adaptive Critics and Teachers** <2026-11-06>  
  *Yijun Li, Zhengxi Lu, Zhipiao Liu, Jinzheng Yu, Xutao Weng, Jian Shao, Yongliang Shen*. [[Paper]](https://arxiv.org/abs/2611.09597v1)
- **Not All Entropy Is Equal: Reward-Conditioned Entropy Allocation in Reinforcement Learning with Verifiable Rewards** <2026-11-06>  
  *Song Yu, Li Li, Zhenming Wu*. [[Paper]](https://arxiv.org/abs/2611.09448v1)
- **Improving Generalization Robustness of Multimodal RLVR** <2026-11-06>  
  *Pengfei Zhou, Zhiwei Tang, Chenrui Zhou, Lama Moukheiber, Yixing Ma, Bin Xu, Jiajun Song, Zhenglin Wan, Wangbo Zhao, Jiasheng Tang, Bohan Zhuang, Fan Wang, Yang You*. [[Paper]](https://arxiv.org/abs/2608.08802v3)
- **Minerva: Reinforcement Learning with Verifiable Rewards for Cyber Threat Intelligence LLMs** <2026-11-06>  
  *Md Tanvirul Alam, Aritran Piplai, Ionut Cardei, Nidhi Rastogi, Peter J Worth*. [[Paper]](https://arxiv.org/abs/2602.00513v4)
- **Counterfactual Distillation: Internalizing Reflective Experience into LLM Agent** <2026-11-06>  
  *Rui Ge, Yichao Fu, Yu-Yang Qian, Junda Su, Yiming Zhao, Hao Zhang*. [[Paper]](https://arxiv.org/abs/2603.16843v2)
- **Parameter Exploration for RLVR via Variational Learning** <2026-11-05>  
  *Vatsal Venkatkrishna, Nico Carlsen Daheim, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2608.09805v2)
- **EvoOptiGraph: Weakness-Driven Coevolution via Graph-Based Structural Generation for Optimization Modeling** <2026-11-05>  
  *Qingcan Kang, Mingyang Liu, Xiaojin Fu, Shixiong Kai, Tao Zhong, Mingxuan Yuan*. [[Paper]](https://arxiv.org/abs/2606.26578v3)
- **RLVR$^{2}$: Reinforcement Learning with Verifiable Rubric-based Ranking** <2026-11-05>  
  *Hao Li, Zhengkun Zhang, Gangqiang Hu, Zhen Zhang, Yude Gao, Dai Dai, Jing Liu*. [[Paper]](https://arxiv.org/abs/2609.23457v3)
- **Measuring the Marginal Value of Verifier-Based RL Beyond Supervised Fine-Tuning** <2026-11-05>  
  *Amit Sagtani, Saloni Garg*. [[Paper]](https://arxiv.org/abs/2611.07639v1)
- **FADE: Factored Ability--Difficulty Filtering for Online RLVR Scheduling** <2026-11-04>  
  *Tomas Duncun, Jonah Ellison, Mateo Ruiz, Hanae Fujita, Ingrid Solberg*. [[Paper]](https://arxiv.org/abs/2611.03625v2)
- **Transformation-Augmented GRPO for Enhancing Exploration in Reasoning of Large Language Models** <2026-11-04>  
  *Khiem Le, Phuc Nguyen, Youssef Mroueh, Chi-Heng Lin, Shangqian Gao, Ting Hua, Nitesh V. Chawla*. [[Paper]](https://arxiv.org/abs/2601.22478v6)
- **SALT: When More Rollouts Don't Help in Group-Based Policy Optimization and How to Make Them Matter** <2026-11-04>  
  *Powei Chang, Jinpeng Zhang, Chaoqun Sun, MiniWell Tsao, Lianrui Li, Jianxiang Xiang, Chenyu Wang, Yukang Gao, Dongying Kong*. [[Paper]](https://arxiv.org/abs/2606.05800v2)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-11-04>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v3)
- **GIST: Gibbs-Targeted Hierarchical Data Selection for Offline RLVR** <2026-11-04>  
  *Xuliang Huang, Tianxiang Zhao, Chengwei Qin, Yao Shu*. [[Paper]](https://arxiv.org/abs/2611.06395v1)
- **Learning to Reason from Reference Samples Alone: Reinforced Adversarial Learning for Modern LLM Post-Training** <2026-10-30>  
  *Albert Bou, Javier Valdes-Aleman, Jon M. Laurent, Samuel G. Rodriques, Andrew D. White, Michaela Hinks, Siddharth Narayanan*. [[Paper]](https://arxiv.org/abs/2610.38851v2)
- **CRoS: Causality Reward on Scrambled CoTs Improves Accuracy and Reasoning Faithfulness** <2026-10-30>  
  *Xiao Yu, Justin Chih-Yao Chen, Zaid Khan, Hyunji Lee, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2610.42054v1)
- **Step-wise Rubric Rewards for LLM Reasoning** <2026-10-30>  
  *Weichu Xie, Haozhe Zhao, Wenpu Liu, Yongfu Zhu, Liang Chen, Minghao Ye, Zirong Chen, Yuqi Xu, Shuai Dong, Ziyue Wang, Xinbo Xu, Kean Shi, Ruoyu Wu, Xiaoying Zhang, Wenqi Shao, Baobao Chang, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2605.17291v2)
- **Optimizing Anytime Reasoning via Budget Relative Policy Optimization** <2026-10-30>  
  *Penghui Qi, Zichen Liu, Tianyu Pang, Chao Du, Wee Sun Lee, Min Lin*. [[Paper]](https://arxiv.org/abs/2505.13438v4)
- **GRIT: Gradient Masking for Visually Misgrounded Tokens in Text-Rich Reasoning** <2026-10-30>  
  *Chanseul Cho, Noori Bae, Dongheon Lee, Youngmin Ro*. [[Paper]](https://arxiv.org/abs/2610.41629v1)
- **From Representation to Readout: Mechanistic Analysis of Membership Signals in Language Models** <2026-10-30>  
  *Wenxi Dai, Jingyu Hu, Yanting Yang, Mengnan Du*. [[Paper]](https://arxiv.org/abs/2610.41445v1)
- **Your Group-Relative Advantage Is Biased** <2026-10-30>  
  *Fengkai Yang, Zherui Chen, Xiaohan Wang, Xiaodong Lu, Jiajun Chai, Guojun Yin, Wei Lin, Shuai Ma, Fuzhen Zhuang, Deqing Wang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2601.08521v3)
- **How Fast Should a Model Commit to Supervision? Training Reasoning Models on the Tsallis Loss Continuum** <2026-10-30>  
  *Chu-Cheng Lin, Eugene Ie*. [[Paper]](https://arxiv.org/abs/2604.25907v3)
- **SOPO: Socratic Guided Policy Optimization for Span-Level Hallucination Detection** <2026-10-30>  
  *Jiawei Dong, Zilong Bai, Pengtian zhu, Peng Zhou*. [[Paper]](https://arxiv.org/abs/2610.32212v2)
- **Steering Vectors as a Training Signal in LLM Post-Training** <2026-10-29>  
  *Tiejin Chen, Maunil Vyas, Huaiyuan Yao, Hua Wei*. [[Paper]](https://arxiv.org/abs/2610.40998v1)
- **ShallowDefend: Harnessing Shallow Safety Alignment for Multi-Turn Defender** <2026-10-29>  
  *Qiyao Ma, Xiaodong Liu, Weiwei Yang, Mingqian Feng, Chengquan Guo, Jialin Song, Carolyn Buractaon, Zhe Zhao, Junshan Zhang, Sandeep Atluri, Christopher White, Jianfeng Gao*. [[Paper]](https://arxiv.org/abs/2610.40627v1)
- **PIVOT: Progressive Intervention via Online Teacher Correction** <2026-10-29>  
  *Zhihao Yang, Boyuan Zheng, Puhui Tan, Yukun Chen, Kuan Zhang, Longze Chen, Jiaming Li, Renke Shan, Lu Wang, Xianpei Han*. [[Paper]](https://arxiv.org/abs/2610.40576v1)
- **SCARL: Sequence Confidence-Aligned Reinforcement Learning** <2026-10-29>  
  *Zhenghong Ke, Jingbo Zhou, Hua Wu*. [[Paper]](https://arxiv.org/abs/2610.40407v1)
- **Distributional Reward Calibration and Budget-Neutral Credit Assignment for Multimodal RLVR** <2026-10-29>  
  *Lang Chen, Zongxin Xu, Borui Wang, Anran Liu, Shitong Chen*. [[Paper]](https://arxiv.org/abs/2610.40250v1)
- **EnvOS: Auditing Computer-Use Agents When the World Moves On : Phenomenon-Based Task Construction, Certification, and Evidence-Based Evaluation** <2026-10-29>  
  *Ankush Kadu, Athira Gopal, Niharika Singh, Arpit Jain, Aswanth Krishnan*. [[Paper]](https://arxiv.org/abs/2610.40246v1)
- **H$^2$R: Hierarchical Hint-Based Reward for Mathematical Reasoning via Reinforcement Learning** <2026-10-29>  
  *He Tu, Siye Li, Hongyi Wen*. [[Paper]](https://arxiv.org/abs/2610.39934v1)
- **A Sign Law for Entropy Drift under Sampler Mismatch in RLVR** <2026-10-29>  
  *Zhiyuan Wang, Jacob Steeves, Chang Liu*. [[Paper]](https://arxiv.org/abs/2610.34044v2)
- **ASTOR: Multi-Task Code Reinforcement Learning via Utility-Driven Coordination** <2026-10-29>  
  *Yujia Chen, Yang Ye, Xiao Chu, Yuchi Ma, Cuiyun Gao*. [[Paper]](https://arxiv.org/abs/2605.06111v2)
- **There Is No Free Lunch in RLVR: Every pass@1 Gain Has a pass@k Price** <2026-10-29>  
  *Yinuo Liu*. [[Paper]](https://arxiv.org/abs/2610.39295v1)
- **Grounding Multimodal Reasoning with Evidence-Ablated Negatives** <2026-10-29>  
  *Chenxi Liu, Tianyi Xiong, Yanshuo Chen, Heng Huang*. [[Paper]](https://arxiv.org/abs/2610.39237v1)
- **Reasoning or Pattern Exploitation? Mechanistic Insights from RL-Trained Language Models** <2026-10-29>  
  *Aishik Nagar, Cheston Tan*. [[Paper]](https://arxiv.org/abs/2610.39182v1)
- **DUET: Optimize Token-Budget Allocation for Reinforcement Learning with Verifiable Rewards** <2026-10-28>  
  *Haoyu Hu, Xuandong Zhao, Xuhai "Orson'' Xu, Nori Jacoby*. [[Paper]](https://arxiv.org/abs/2605.08441v2)
- **Where to Spend Rollouts: Hit-Utility Optimal Rollout Allocation for Group-Based RLVR** <2026-10-28>  
  *Tao Wang, Shuo Li, Yan Sun, Dongsheng Ding, Edgar Dobriban*. [[Paper]](https://arxiv.org/abs/2605.07114v2)
- **OmniSeek: Native Tool Integration for Multi-turn Audio-Visual Reasoning** <2026-10-28>  
  *Haibo Wang, Jiteng Mu, Jialu Li, Jingru Yi, Yuanjun Xiong, Jianming Zhang, Lifu Huang, Mingze Xu*. [[Paper]](https://arxiv.org/abs/2610.02181v3)
- **Nemotron 3.5 Super and Lightning: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Models for Agentic AI** <2026-10-28>  
  *NVIDIA, :, Aastha Jhunjhunwala, Aayushi Ashokkumar Srivastava, Abhibha Gupta, Abhinav Garg, Abhinav Khattar, Achsah Wildish, Adam Rajfer, Adi Renduchintala, Adil Asif, Adriana Flores Miranda, Aileen Zaman, Aishwarya Chhabra, Akanksha Shukla, Akhiad Bercovich, Alejandra Rico, Aleksa Gordic, Aleksander Ficek, Alex Gronskiy, Alex Steiner, Alexander Bukharin, Alexandre Milesi, Ali Roshan Ghias, Ali Shehper, Ali Taghibakhshi, Alice Gatti, Alisa Liu, Alok Kumar, Alok Tripathy, Amala Sanjay Deshmukh, Aman Miryala, Aman Shanbhag, Ameya Sunil Mahabaleshwarkar, Ameya Velingker, Amir Klein, Amir Samani, Amit Zuker, Amnon Geifman, Anahita Bhiwandiwalla, Ananth Subramaniam, Andre Manoel, Andrea Santilli, Andrew Tao, Andrii Skliar, Anil Thomas, Anish Mahishi, Anna Shors, Anna Warno, Anuj Doshi, Anusha Kamath, Anwith Kiran, Ao Tang, Arham Mehta, Arnab Dhara, Arnav Komaragiri, Arnav Kundu, Arti Jain, Arun Rao, Arun Venkatesan, Arushi Goel, Asha Anoosheh, Ashish Vaswani, Ashwath Aithal, Asif Ahamed, Asma Kuriparambil Thekkumpate, Aswin Visva, Atefeh Sohrabizadeh, Avinash Vem, Ayush Dattagupta, Benedikt Schifferer, Benjamin Chislett, Bernard Nguyen, Besmira Nushi, Bilal Kartal, Bita Darvish Rouhani, Bobby Chen, Boris Ginsburg, Boxin Wang, Brandon Norick, Branislav Kisacanin, Brendan Johnson, Brian Dang, Brian Yu, Bryan Catanzaro, Byung-Kwan Lee, Carlo del Mundo, Chankyu Lee, Chantal Hwang, Charles Wang, Charlie Truong, Chen Cui, Cheng Wang, Cheng-Ping Hsieh, Chenhan Yu, Chenjie Luo, Chintan Patel, Chris Alexiuk, Chris Johnson, Chris Wing, Christian Munley, Coco Li, Collin McCarthy, Cynthia Gao, Dan Su, Dan Zhao, Dane Corneil, Danial Mohseni Taheri, Daniel Afrimi, Daniel Fatade, Daniel Lo, Daniel Machlab, Daniel Serebrenik, Daniele Molinari, Daniil Sorokin, Daria Gitman, Daria Levy, David Mosallanezhad, David Yu, Deepak Narayanan, Dev Churiwala, Devin O'Kelly, Dhruv Nathawani, Di Allan Wu, Dima Rekesh, Dina Yared, Dipendra Misra, Divyanshu Kakwani, Dmitry Belenko, Dominic Manno, Dongyang Fan, Dor Tsur, Duncan Riach, Dustin VanStee, Dylan Lu, Edgar Minasyan, Ehsan Hosseini-Asl, Eileen Long, Elena Lantz, Ellie Evans, Elliott Ning, Elvis Chen, Emanuel Scoullos, Eric Chung, Eric Harper, Eric Pham-Hung, Eric Tramel, Eric Yang, Erik Arakelyan, Evelina Bakhturina, Ewa Dobrowolska, Fadi Saady, Farzan Memarian, Fay Wang, Fei Jia, Felipe Soares, Felipe Vieira Frujeri, Feng Chen, Fengguang Lin, Ferenc Galko, Frankie Siino, Frederic Lafrance, Fuxiao Liu, Gantavya Bhatt, Garvit Kulshreshtha, George Armstrong, Giulio Lovisotto, Gomathy Venkata Krishnan, Gosia Lazuka, Grace Lam, Greg Heinrich, Greg Pauloski, Grzegorz Chlebus, Guilin Liu, Guo Chen, Guoming Zhang, Guyue Huang, Haifeng Qian, Hanrong Ye, Hao Gao, Hao Zhang, Haoqin Tu, Haran Kumar Shiv Kumar, Haribhau Hud, Harris Nover, Harrison Saturley-Hall, Harshil Kotamreddy, Hemil Desai, Henry Estela, Hexin Wang, Himanshu Singh, Hui Wang, Hung-Yueh Chiang, Igor Gitman, Ilia Karmanov, Ilya Loshchilov, Ingo Guehring, Itay Neeman, Ivan Moshkov, Jacky Kwok, Jakub Slowikowski, James Shen, Jane Polak Scowcroft, Jared Casper, Jatin Mitra, Jeff Willette, Jenna Diamond, Jenny Chen, Jesse Oliver, Jessica Medina, Jiacheng Xu, Jialin Song, Jian Hu, Jian Tu, Jian Zhang, Jiantao Jiao, Jiaqi Zeng, Jie-Fang Zhang, Jimmy Zhang, Jin Xu, Jingyu Xin, Jinhang Choi, Joey Conway, Joey Guman, John Kamalu, John Liu, John Roberts, Johnny Greco, Jonah Alben, Jonas Yang, Jonathan Cohen, Jonathan Li, Jonathan Raiman, Joseph Jennings, Juhi Mittal, Julia Gusak, Julien Veron Vialard, June Yang, Junkeun Yi, Jupinder Parmar, Ka Shun Shum, Kaiwen Shi, Kajal Jain, Kanishk Singla, Karan Sapra, Kari Briski, Kateryna Chumachenko, Katherine Huang, Katie Lyons, Keith Wyss, Keshav Santhanam, Keval Morabia, Kevin Shih, Kezhi Kong, Khanh Nguyen, Khushi Bhardwaj, Kiran Praveen, Konstantinos Krommydas, Krishna Puvvada, Krzysztof Pawelec, Kushal Shah, Li Ding, Lily Lee, Linda Liu, Linglin Jing, Luis Vega, Maarten Van Segbroeck, Mahan Fathi, Mahdi Nazemi, Maka Dong, Makesh Narsimhan Sreedhar, Maor Ashkenazi, Marc Cuevas, Marcin Chochowski, Marco Pavone, Markus Kliegl, Marta Stepniewska-Dziubinska, Martina Gonzalez Vilas, Martyna Patelka, Matan Rusanovsky, Matthieu Le, Matty Machczynski, Matvei Novikov, Mauricio Ferrato, Meenakshi Sharma, Mehrzad Samadi, Melissa Corpuz, Melissa Saelzer, Meng Xin, Mengru Wang, Mengxi Wu, Meriem Boubdir, Michael Boone, Michael Callahan, Michael Elad, Michael Lightstone, Michal Bien, Michal Zawalski, Miguel Martinez, Mikail Khona, Mike Chrzanowski, Mike Ranzinger, Mike Wojcikiewicz, Min-Hung Chen, Ming Kang, Mingjie Liu, Mingyuan Ma, Misha Nekorystnov, MJ Mikulski, Mohammad Qazim Bhat, Mohammad Shoeybi, Morgan Purcell, Mostofa Patwary, Nabin Mulepati, Nancy Agarwal, Narimane Hennouni, Nathan Sala, Nave Assaf, Nayeon Lee, Neal Vaidya, Negar Habibi, Netanel Haber, Nick Gupta, Nick Reamaroon, Nickson Quak, Nidhi Bhatia, Nik Spirin, Niket Agarwal, Nikolai Ludwig, Nima Tajbakhsh, Nithin Sunny, Oleksii Hrinchuk, Oleksii Kuchaiev, Olivier Delalleau, Omer Ullman Argov, Pablo Ribalta, Padmavathy Subramanian, Parth Mannan, Pavlo Molchanov, Pawel Morkisz, Peter Jin, Petr Lapukhov, Petro Junior Milan, Philip Monk, Pinky Xu, Piotr Januszewski, Piotr Laszkiewicz, Po-Han Huang, Praateek Mahajan, Pradeep Thalasta, Prakash Gurumurthy, Pranav Prashant Thombre, Prasoon Varshney, Pratyusha Maiti, Preeti Chadha, Pritam Biswas, Pritam Gundecha, Przemek Strzelczyk, Puhui Meng, Pulkit Kumar, Rabeeh Karimi Mahabadi, Rachel Oberman, Rajpreet Thethy, Ramani Akkati, Rameshwar Shivbhakta, Ran Zilberstein, Randy Gelhausen, Rasoul Shafipour, Raviraj Joshi, Ray Macalisang, Rayen Tian, Reka Kovacs, Renjie Pi, Resha Shetty, Ria C, Rima Shahbazyan, Rishabh Garg, Rita Fernandes Neves, Ritika Borkar, Ritu Gala, Riya Talwar, Riyad Islam, Robert Clark, Robert Kirby, Roger Waleffe, Rohan Joshi, Rohan Pillai, Rohit Jena, Rohit Watve, Roi Garnett, Roi Koren, Rongguang Ye, Russell J. Hewett, Ryan Prenger, Ryan Stewart, Ryota Egashira, Sadegh Mahdavi, Sai Nishanth Padala, Salika Dave, Sandhya Rani Narravula, Sandip Bhaskar, Sangkug Lym, Sanjeev Satheesh, Sarah Amirslani, Saran Vikas Murari, Saurabh Mishra, Saurabh Srivastava, Saurav Muralidharan, Sean Narenthiran, Sean Wang, Seokju Cho, Seong Hee Lee, Seonjin Na, Seonmyeong Bak, Seph Mard, Serge Panev, Sergei Kolchenko, Sergio Perez, Seth Henneman, Seth Poulos, Shahar Mor, Shantanu Acharya, Shaokun Zhang, Shaona Ghosh, Sharath Turuvekere Sreenivas, Shaun Kotek, Shaya Gharghabi, Sheng-Chieh Lin, Shengliang Xu, Shi Chen, Shihao Wang, Shilpa Amireddy, Shiqing Fan, Shiyang Chen, Shrimai Prabhumoye, Shriram Venugopal, Shuang Yu, Shubham Gandhi, Shubham Pachori, Shubham Toshniwal, Shuoyang Ding, Shwetha Krishnamurthy, Simeng Sun, Sivakumar Arayandi Thottakara, Somshubra Majumdar, Soumye Singhal, Sridurga Krithivasan, Sriharsha Niverty, Stephen Ge, Sugam Dipak Devare, Sukrit Rao, Sumeet Kumar Barua, Sungsoo Ha, Surya Nistala, Suseella Panguluri, Sweta Priyadarshi, Syeda Nahida Akter, Talor Abramovich, Tanay Varshney, Tandeep Singh Chandehoke, Teo Ene, Terry Kong, Thanh Do, Thinh Le, Tian Zhang, Tijmen Blankevoort, Tim Romanski, Tiyasa Mitra, Tom Balough, Tom Huang, Tomasz Grzegorzek, Tomer Asida, Tomer Bar Natan, Traian Rebedea, Trenton Starkey, Tugrul Konuk, Tuomas Rintamaki, Twinkle Vashishth, Tyler Kniess, Tyler Poon, Udi Karpas, Ushnish De, Utkarsh Vaidya, Vahid Noroozi, Vanshil Atul Shah, Venkat Srinivasan, Venkata Karri, Venmugil Elango, Vibhor Agrawal, Vibhu Jawa, Victor Cui, Victoria Edmonds, Vijay Korthikanti, Vikas Mehta, Vikranth Jeyakumar, Vinay Rao, Vineeth Kalluru Srinivas, Vitaly Kurin, Vitaly Lavrukhin, Wahidur Rahman, Wanli Jiang, Wasi Uddin Ahmad, Wataru Ishihara, Wei Du, Wei Ping, Wei-Ming Chen, Weiheng Chai, Weijia Chen, Wendy Quan, Wenliang Dai, Wenyan Cong, William Zhang, Wojciech Prazuch, Xiaowei Ren, Xin Yu, Xiwen Yu, Yan Wang, Yang Chen, Yang Yu, Yangyi Chen, Yaniv Galron, Yash Jain, Yashaswi Karnati, Ye Yu, Yejin Choi, Yemi Ibrahim, Yev Meyer, Yi Dong, Yi-Fu Wu, Yian Zhang, Yifan Zhang, Ying Lin, Yiyang Zhou, Yoav Miron, Yogendra Pandey, Yonatan Geifman, Yonggan Fu, Yoshi Suhara, Youngeun Kwon, Yu-Cheng Chou, Yu-Chiang Frank Wang, Yuanguo Kuang, Yuekai Zhang, Yugi Guvvala, Yuki Huang, Yunheng Zou, Yunsheng Liu, Zhenming Wang, Zhiding Yu, Zhiqi Li, Zhiyu Cheng, Zhongbo Zhu, Zhuolin Yang, Zichao Yue, Zihan Liu, Zijie Yan, Zirui Liu, Zoe Faul, Zuhair Ahmed*. [[Paper]](https://arxiv.org/abs/2610.38095v1)
- **Collective Dynamics of Self-Reinforcement: How Cross-Task Coupling Drives Policy Collapse in Unsupervised RLVR** <2026-10-27>  
  *Peize Ding*. [[Paper]](https://arxiv.org/abs/2610.37553v1)
- **Efficient Token-Level Policy Optimization for Masked Diffusion Models via Velocity Alignment** <2026-10-27>  
  *Chenxing Wei, Jiazhen Kang, Hong Wang, Jianqing Zhang, Hao Jiang, Xiaolong Xu, Ningyuan Sun, Ying He, F. Richard Yu, Yao Shu, Bo Jiang*. [[Paper]](https://arxiv.org/abs/2603.01563v3)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-10-27>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v2)
- **Uncovering Shortcut Amplification in Video RLVR through the Lens of Perceptual Uncertainty Collapse** <2026-10-27>  
  *Jiafeng Liang, Xianhao Ou, Tao Ren, Rongchuan Mu, Runxuan Liu, Dandan Tu, Ming Liu, See-Kiong Ng, Bing Qin*. [[Paper]](https://arxiv.org/abs/2610.37211v1)
- **Guided-RLVR: Guided Exploration in Reinforcement Learning with Verifiable Rewards** <2026-10-27>  
  *Bo Yang, Zishuai Zhang, Weihua Li, Qinnan Zhang, Sijia Wen, Hainan Zhang*. [[Paper]](https://arxiv.org/abs/2610.37041v1)
- **Zooming without Zooming v2: From Seeing Details to Connecting Evidence for Generalizable Multimodal Perception** <2026-10-27>  
  *Lai Wei, Yatai Li, Liangbo He, Jun Lan, Renjie Gu, Linhan Cao, Junkai Lin, Huijia Zhu, Weiqiang Wang, Linghe Kong, Yue Wang, Zhuosheng Zhang, Weiran Huang*. [[Paper]](https://arxiv.org/abs/2610.37037v1)
- **When All Rollouts Fail: Policy-Compatible Joint Decoding for Hard-Problem Reasoning** <2026-10-27>  
  *Zehao Wang, Hanzhu Chen, Runquan Gui, Zhe Wang, Lin Yang*. [[Paper]](https://arxiv.org/abs/2610.36849v1)
- **MVRCap: Towards Comprehensive Video Captioning via Hierarchical Multi-Dimensional Verifiable Rewards** <2026-10-27>  
  *Weihuang Lin, Xianing Chen, Zhibin Wang, Congzhi Zhang, Yiwei Ma, Jiayi Ji, Miao Chen, Jun Song, YuCheng, Bo Zheng, Xiaoshuai Sun, Rongrong Ji*. [[Paper]](https://arxiv.org/abs/2610.36838v1)
- **What a Weight Update Buys: Leverage Across Training Stages** <2026-10-27>  
  *Shikhar Shiromani*. [[Paper]](https://arxiv.org/abs/2610.37719v1)
- **Dr. Post-Training: A Data Regularization Perspective on LLM Post-Training** <2026-10-26>  
  *Pingbang Hu, Xueshen Liu, Z. Morley Mao, Jiaqi W. Ma*. [[Paper]](https://arxiv.org/abs/2605.07063v2)
- **Where and What to Reward? Understanding Generalization Between Verifiable and Open-Ended Domains in Reinforcement Learning** <2026-10-26>  
  *Shangjian Yin, Yu Fu, Yue Dong, Zhouxing Shi*. [[Paper]](https://arxiv.org/abs/2605.15464v2)
- **Audit Where Hacks Pay: Budgeted Strong-Verifier Audits Against Reward Hacking in GRPO** <2026-10-26>  
  *Shurun Li, Michael Hua Wang, Haibo Zeng, Long Wang*. [[Paper]](https://arxiv.org/abs/2610.35716v1)
- **Beyond Reasoning Gains: Mitigating General-Capability Forgetting in Large Reasoning Models** <2026-10-26>  
  *Hoang Phan, Xianjun Yang, Yuanshun Yao, Jingyu Zhang, Shengjie Bi, Xiaocheng Tang, Madian Khabsa, Lijuan Liu, Deren Lei*. [[Paper]](https://arxiv.org/abs/2510.21978v3)
- **S3AC: Stabilized, Selective, and Scalable Actor-Critic for LLM Reasoning** <2026-10-26>  
  *Shuo Shen, Guangran Cheng, Chengqi Lyu, Xiangsen Wang, Yanan Sun, Wenwei Zhang*. [[Paper]](https://arxiv.org/abs/2610.35518v1)
- **Improving Reasoning with Rollout Agreement for Group-Based Policy Optimization** <2026-10-26>  
  *Sohyun Son, Yerim Hong, Jaeyun Park, Mujeen Sung*. [[Paper]](https://arxiv.org/abs/2610.34951v1)
- **QUEST: Training Frontier Deep Research Agents with Fully Synthetic Tasks** <2026-10-25>  
  *Jian Xie, Tianhe Lin, Zilu Wang, Yuting Ning, Yuekun Yao, Tianci Xue, Zhehao Zhang, Zhongyang Li, Kai Zhang, Yufan Wu, Shijie Chen, Boyu Gou, Mingzhe Han, Yifei Wang, Vint Lee, Xinpeng Wei, Xiangjun Wang, Yu Su, Huan Sun*. [[Paper]](https://arxiv.org/abs/2605.24218v2)
- **Audio-R1: Audio Reasoning through Reinforcement Learning on Self-Supervised Tasks** <2026-10-25>  
  *Jihoon Jeong, Mirco Ravanelli, Zhepei Wang, Cem Subakan*. [[Paper]](https://arxiv.org/abs/2610.34609v1)
- **Self-Evolution Reasoner: Continuous Optimization via Policy-Intrinsic Exploration and Exploitation** <2026-10-25>  
  *Wenhang Shi, Yiren Chen, Zhe Zhao, Jinhao Dong, Wei Lu, Xiaoyong Du*. [[Paper]](https://arxiv.org/abs/2610.34137v1)
- **Evolving Language Models without Labels: Majority Drives Selection, Novelty Promotes Variation** <2026-10-24>  
  *Yujun Zhou, Zhenwen Liang, Haolin Liu, Wenhao Yu, Kishan Panaganti, Linfeng Song, Dian Yu, Xiangliang Zhang, Haitao Mi, Dong Yu*. [[Paper]](https://arxiv.org/abs/2509.15194v4)
- **A Comprehensive Framework for All Stages of Large-Model Training: From Data and Tokenization, through Pretraining, to Post-Training Alignment** <2026-10-24>  
  *Xiangjing An, Zhibin Jiao, Aiting Chen*. [[Paper]](https://arxiv.org/abs/2610.33451v1)
- **Of Chains and Gains: What Reinforcement Learning changes on Reasoning-based Image Quality Assessment** <2026-10-23>  
  *Yixuan Li, Yuxuan Jiang, Hanwei Zhu, Hancheng Zhu, Fan Zhang, Shiqi Wang, David Bull*. [[Paper]](https://arxiv.org/abs/2610.33203v1)
- **From Visual Affinity to Learning Credit in Multimodal Reinforcement Learning** <2026-10-23>  
  *Yuhang Han, Dingning Liu, Yujie Chen, Yaojie Zhang, Jingwei Song, Zequn Yang, Xuanming Shang, Li Ding, Zhijiang Guo, Linfeng Zhang*. [[Paper]](https://arxiv.org/abs/2610.32324v1)
- **Heterogeneous Agent Collaborative Reinforcement Learning** <2026-10-23>  
  *Zhixia Zhang, Zixuan Huang, Gongxun Li, Huaiyang Wang, Chengyi Yuan, Xin Xia, Deqing Wang, Fuzhen Zhuang, Shuai Ma, Ning Ding, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2603.02604v3)
- **Clip-Low Increases Entropy and Clip-High Decreases Entropy in Reinforcement Learning of Large Language Models** <2026-10-22>  
  *Jaesung R. Park, Junsu Kim, Gyeongman Kim, Jinyoung Jo, Sean Choi, Jaewoong Cho, Ernest K. Ryu*. [[Paper]](https://arxiv.org/abs/2509.26114v2)
- **Questioning Instrumental Convergence in RLVR: Checkpoint Evidence from OLMo-3** <2026-10-22>  
  *Barış Alparslan, Sandy Tanwisuth, Caleb Petterson*. [[Paper]](https://arxiv.org/abs/2610.31624v1)
- **From Visual Affinity to Learning Credit in Multimodal Reinforcement Learning** <2026-10-23>  
  *Yuhang Han, Dingning Liu, Yujie Chen, Yaojie Zhang, Jingwei Song, Zequn Yang, Xuanming Shang, Li Ding, Zhijiang Guo, Linfeng Zhang*. [[Paper]](https://arxiv.org/abs/2610.32324v1)
- **Heterogeneous Agent Collaborative Reinforcement Learning** <2026-10-23>  
  *Zhixia Zhang, Zixuan Huang, Gongxun Li, Huaiyang Wang, Chengyi Yuan, Xin Xia, Deqing Wang, Fuzhen Zhuang, Shuai Ma, Ning Ding, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2603.02604v3)
- **SOPO: Socratic Guided Policy Optimization for Span-Level Hallucination Detection** <2026-10-23>  
  *Jiawei Dong, Zilong Bai, Pengtian zhu, Peng Zhou*. [[Paper]](https://arxiv.org/abs/2610.32212v1)
- **Clip-Low Increases Entropy and Clip-High Decreases Entropy in Reinforcement Learning of Large Language Models** <2026-10-22>  
  *Jaesung R. Park, Junsu Kim, Gyeongman Kim, Jinyoung Jo, Sean Choi, Jaewoong Cho, Ernest K. Ryu*. [[Paper]](https://arxiv.org/abs/2509.26114v2)
- **Questioning Instrumental Convergence in RLVR: Checkpoint Evidence from OLMo-3** <2026-10-22>  
  *Barış Alparslan, Sandy Tanwisuth, Caleb Petterson*. [[Paper]](https://arxiv.org/abs/2610.31624v1)
- **Building Presentation Intelligence for High-Quality Slide Generation** <2026-10-22>  
  *Yuhang Xie, Cheng Li, Chenliang Li, Mingyu Xu, Mingwei Sun, Suhang Zheng, Ming Yan, Xiaoxiao Xu, Lin Qu*. [[Paper]](https://arxiv.org/abs/2610.30888v1)
- **Group Contrastive Policy Optimization: Learning Beyond the Self-Exploration Limit with Golden Answers** <2026-10-22>  
  *Hao Wu, Wei Liu, Shizhe Xiang, Jinwen Luo, Yeshani, Jin Ma*. [[Paper]](https://arxiv.org/abs/2510.07790v2)
- **DRILL: Training World Models to Improve Policies, Not Predict Pixels** <2026-10-22>  
  *Zhaolu Kang, Tailong Luo, Lei Wei, Guangyuan Dong, Sihan Liu, Yingjie He, Siheng Wang, Shuaibo Li, Rongchao Zhang, Zhen Tian, Richeng Xuan, Zhichao Hu*. [[Paper]](https://arxiv.org/abs/2610.30814v1)
- **What Do Verifiable Rewards Teach Video-Language Models About Time? A Controlled Multi-Model Study** <2026-10-21>  
  *Avyay Sadhu, Patrick Cooper*. [[Paper]](https://arxiv.org/abs/2610.03792v2)
- **Generalized CycleGRPO for Fine-Grained Multimodal Understanding and Grounding** <2026-10-21>  
  *Xin Zhang, Haochen Wang, Beibei Lin, Zhaoxiang Zhang, Robby T. Tan, Jason Li, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2610.29552v1)
- **Flat-RLVR: Sharpness-Aware Reinforcement Learning with Verifiable Rewards for Reasoning Capacity in LLMs** <2026-10-21>  
  *Yeonbum Kim, Hyun Kyu Lee, Sung Whan Yoon*. [[Paper]](https://arxiv.org/abs/2610.29281v1)
- **Mitigating Reward Hacking in Preference Reward Models with Evolving Penalties** <2026-10-20>  
  *Afonso Baldo, António Farinhas, Marcos Treviso, Ricardo Rei, Nuno M. Guerreiro*. [[Paper]](https://arxiv.org/abs/2610.26496v2)
- **WEAVE: Weaving Real-World Code Evolution into Dependency-Structured Tasks for Benchmarking and Training Code Agents** <2026-10-20>  
  *Weihao Li, Zihang Xu, Zhongqiu Wang, Songwei Yu, Wenqiang Zhu, Yuechen Luo, Jingxuan Xu, Yanan Wu, Haoyang Huang, Ken Deng*. [[Paper]](https://arxiv.org/abs/2610.22039v3)
- **ReAPO: Retry-Aware Policy Optimization for Efficient Exploration in LLM Reasoning** <2026-10-20>  
  *Nghi Dao, Calder Morton-Ferguson, Noah Golowich, Adam Block*. [[Paper]](https://arxiv.org/abs/2610.28770v1)
- **Reasoning with Continuous Latent Diffusion** <2026-10-20>  
  *Xiang Cheng*. [[Paper]](https://arxiv.org/abs/2609.35694v3)
- **Self-Credit: Credit Assignment for Long-Horizon Agentic RL via Intra-group Rescaling** <2026-10-20>  
  *Fangcong Yin, Ming Yin, Tanvi Bhandarkar, Aashu Singh, Eryk Helenowski, Shlok Kumar Mishra, Saghar Hosseini, Karthik Abinav Sankararaman, Greg Durrett, Dinkar Juyal*. [[Paper]](https://arxiv.org/abs/2610.28388v1)
- **Teaching the Way, Not the Answer: Privileged Tutoring Distillation for Multimodal Policy Optimization** <2026-10-20>  
  *Shizhe Xiang, Ke An, Wenlong Yu, Yue Liu, Tingting Wu, Jian Luan, Pei Fu, Qilong Wang*. [[Paper]](https://arxiv.org/abs/2606.07000v2)
- **A Stronger Teacher Within: Strengthening MoE Models via On-Policy Bidirectional Distillation** <2026-10-20>  
  *Haoyu Chen, Jun Bai, Yang Liu, Jianfei Zhang, Wenge Rong*. [[Paper]](https://arxiv.org/abs/2610.23185v2)
- **Exploring More, Reasoning Better: Stepwise Risk-Sensitive GRPO for Diffusion Language Models** <2026-10-20>  
  *Yue Yu, Bowen Zuo, David Crandall, Yinglun Zhu, Dongruo Zhou*. [[Paper]](https://arxiv.org/abs/2610.00661v3)
- **Batched Contextual Reinforcement II: Does RLVR Need Long Rollout Windows?** <2026-10-20>  
  *Bangji Yang, Hongbo Ma, Ruihan Guo, Jiajun Fan, Xi Zhu, Ge Liu*. [[Paper]](https://arxiv.org/abs/2610.22887v2)
- **Reinforcement Learning with Visually Attributable On-Policy Self-Distillation** <2026-10-19>  
  *Shiao Xie, Siyu Chen, Jianwei Lv, Xiandong Li, Yujin Wang*. [[Paper]](https://arxiv.org/abs/2610.26856v1)
- **ISO: An RLVR-Native Optimization Stack** <2026-10-19>  
  *Hanqing Zhu, Wenyan Cong, Zhizhou Sha, Sagnik Mukherjee, Xinyuan Song, David González-Martínez, Xiaoxia Wu, Yuandong Tian, Shiwei Liu, David Z. Pan, Zhangyang "Atlas" Wang*. [[Paper]](https://arxiv.org/abs/2607.19331v2)
- **Co-Evolving Policy and Reward for Code Generation: A Mechanistic Study of Single-Adapter Drift** <2026-10-19>  
  *Amarsaikhan Batjargal, Noriko Tomuro*. [[Paper]](https://arxiv.org/abs/2610.26416v1)
- **Exploration via Activation-Space Steering for Reinforcement Learning with Verifiable Rewards** <2026-10-19>  
  *Yunan Zeng, Jinhao Jing, Xi Cheng, Yuwang Wang*. [[Paper]](https://arxiv.org/abs/2610.27012v1)
- **RLTLDR: Self-improvement by Internalizing Self-generated Feedback** <2026-10-19>  
  *Michael Kirchhof, Eleonora Gualdoni, Andrew Szot, Khashayar Gatmiry, Aryo Lotfi, Abbas Kazerouni, Omar Attia, Sanjoy Chowdhury, Alexander Toshev*. [[Paper]](https://arxiv.org/abs/2609.37633v2)
- **Distilling LLM Feedback for Lean Theorem Proving** <2026-10-19>  
  *Gaetan Narozniak, Gérard Biau, Rémi Munos, Ahmad Rammal, Pierre Marion*. [[Paper]](https://arxiv.org/abs/2605.30861v2)
- **FrameGRPO: Incentivizing Video Reasoning via Multi-Frame Rollouts and Temporal Credit** <2026-10-19>  
  *Jiaxuan Sun, Biao Wang, Shuai Li*. [[Paper]](https://arxiv.org/abs/2610.26022v1)
- **Correctness-Dependent Asymmetric Target Distributions for Self-Distillation Policy Optimization** <2026-10-19>  
  *Suwan Yoon, Seongryong Jung, Changhee Lee*. [[Paper]](https://arxiv.org/abs/2610.25973v1)
- **Bayesian Preference Learning for Test-Time Steerable Reward Models** <2026-10-19>  
  *Jiwoo Hong, Shao Tang, Zhipeng Wang*. [[Paper]](https://arxiv.org/abs/2602.08819v3)
- **Fundus-R1: Training a Fundus-Reading MLLM on Public Data** <2026-10-19>  
  *Yuchuan Deng, Qijie Wei, Kaiheng Qian, Jiazhen Liu, Bangxiang Lan, Qingwei Shen, Jianfeng Dong, Weihong Yu, Xirong Li*. [[Paper]](https://arxiv.org/abs/2604.08322v2)
- **Adaptive Decoding Methods for Token-Efficient Reinforcement Learning** <2026-10-19>  
  *Zhaonan Li, Zelei Cheng, Amritansh Mishra, Chia-Hsuan Lee, Mann Patel, Sambit Sahu, Ben Zhou, William M. Campbell*. [[Paper]](https://arxiv.org/abs/2610.25860v1)
- **Where RL Breaks: Localizing and Repairing Failures via Targeted Continued Pretraining** <2026-10-19>  
  *Xinyi Wang, Danqi Chen*. [[Paper]](https://arxiv.org/abs/2610.25836v1)
- **Is it RL or Data? A Controlled Comparison of GRPO and Rejection-Sampling Fine-Tuning** <2026-10-19>  
  *Lakshya Chaudhry*. [[Paper]](https://arxiv.org/abs/2610.25812v1)
- **OPDArena: Understanding Learning and Forgetting in On-Policy Distillation** <2026-10-19>  
  *Yuanze Xu, Tianzhu Ye, Hui Sun, Wenhui Wang, Li Dong, Furu Wei*. [[Paper]](https://arxiv.org/abs/2610.25651v1)
- **RARE: Reinforcement Learning with Adaptive Rubric Evolution for Open-Ended Generation** <2026-10-18>  
  *Xueyun Tian, Bingbing Xu, Chuyue Li, Jiaming Liu, Chao Zhang, Weijia Feng, MingHua Ma, Yu Zhao, Jingchu Wang, Ruihua Huang, Yuanzhuo Wang, Huawei Shen*. [[Paper]](https://arxiv.org/abs/2610.25434v1)
- **From Unverifiable Domain Text to Cross-Lingual RLVR via Code-Switched Task Synthesis** <2026-10-18>  
  *Cheonbok Park, Jihwan Kim, Shinyoung Joo, Joosung Lee, Hwiyeol Jo, Jeonghoon Kim, Jaegul Choo*. [[Paper]](https://arxiv.org/abs/2610.25399v1)
- **Smart Picks in the Dark: Towards Efficient RLVR for Reasoning via Tracing Metacognitive Pivots** <2026-10-18>  
  *Guangcheng Zhu, Shenzhi Yang, Haobo Wang, Xing Zheng, Yingfan MA, Xuening Feng, Zhongqi Chen, Bowen Song, Weiqiang Wang, Gang Chen*. [[Paper]](https://arxiv.org/abs/2606.04503v2)
- **Conformal Prediction-Enabled Sequence-level Policy Optimization for Reasoning Language Models** <2026-10-18>  
  *Hui Yang, Wan Tian, Tao Ren, Zhongyi Li, Yijie Peng*. [[Paper]](https://arxiv.org/abs/2610.25092v1)
- **What RL Brings to Reasoning: A Few Decisions the Base Model Would Not Make** <2026-10-17>  
  *Siyu Zhang, Yuquan Lu, Yoshua Y. Li, Yifan Ding, Kun Zeng, Yu Huo, Yifu Guo, Rongxiang Weng, Xunliang Cai, Xiaoying Tang*. [[Paper]](https://arxiv.org/abs/2610.24663v1)
- **Axiomatic World Modeling for Physics Reasoning** <2026-10-17>  
  *Xinye Yang, Zhenyang Liu, Yuxuan Wang, Yuanyuan Lei*. [[Paper]](https://arxiv.org/abs/2610.24519v1)
- **ProbePO: Sparse Probes, Redistributed Credit for Critic-Free LLM Reinforcement Learning** <2026-10-17>  
  *Diyi Hu, Ruizhong Qiu, Lin Qiu, Hanghang Tong, Hanqing Zeng*. [[Paper]](https://arxiv.org/abs/2610.24515v1)
- **Pareto-Optimal RTL Code Generation via Multi-Objective Reinforcement Learning with Large Language Models** <2026-10-16>  
  *Koki Takeshita, Kenji Uebayashi, Hikaru Tomonari, Masaya Tsunokake, Koichiro Yawata, Tatsuya Sasaki, Yusuke Ohtsubo, Kota Dohi, Yasuhiro Sogawa*. [[Paper]](https://arxiv.org/abs/2610.26904v1)
- **Finding Side-Effect Loopholes in Verifiable Rewards** <2026-10-16>  
  *Richard Abrich*. [[Paper]](https://arxiv.org/abs/2610.09142v2)
- **Preserving Reasoning Diversity in Reinforcement Learning with Verifiable Rewards via Adaptive Replay** <2026-10-16>  
  *Wen-Zhi Li, Sainyam Galhotra, Claire Cardie*. [[Paper]](https://arxiv.org/abs/2610.24236v1)
- **Training-Free Prompt Selection for Efficient Reinforcement Learning With Partial Rollouts** <2026-10-16>  
  *Lei Jiang, Honghui Bao, Yue Zhou, Zhengyao Gu, Langzhou He, Natalie Parde*. [[Paper]](https://arxiv.org/abs/2610.24229v1)
- **Alliance of Stochastic Routing and Reinforcement Fusion for Multi-Model Reasoning** <2026-10-16>  
  *Selim Furkan Tekin, Ling Liu*. [[Paper]](https://arxiv.org/abs/2610.24054v1)
- **Analyzing Occupational Gender Bias across the LLM Training Lifecycle** <2026-10-16>  
  *Manthan Gadhia, Alexander Hoyle, Karolina Stańczak*. [[Paper]](https://arxiv.org/abs/2610.23587v1)
- **Teach the Magnitude, Not the Direction: Verifier-Anchored Credit Assignment for Multi-Turn Multi-Step LLM Agents** <2026-10-16>  
  *Zechuan Wang, Siyuan Lu, Hongxuan Zhang, Linjian Mo, Chenyi Zhuang, Leilei Gan*. [[Paper]](https://arxiv.org/abs/2608.13179v2)
- **ROUTEAUDIT: Interaction-Aware Identification for Budgeted Multi-Verifier Routing** <2026-10-16>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Tianshu Fu, Daren Zha*. [[Paper]](https://arxiv.org/abs/2610.02808v2)
- **VStress: Correlation-Aware Auditing and Adaptive Budget Allocation for Repeated Verifiers** <2026-10-16>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Peng Zhang, Daren Zha*. [[Paper]](https://arxiv.org/abs/2609.36958v2)
- **Analyzing Occupational Gender Bias across the LLM Training Lifecycle** <2026-10-16>  
  *Manthan Gadhia, Alexander Hoyle, Karolina Stańczak*. [[Paper]](https://arxiv.org/abs/2610.23587v1)
- **Teach the Magnitude, Not the Direction: Verifier-Anchored Credit Assignment for Multi-Turn Multi-Step LLM Agents** <2026-10-16>  
  *Zechuan Wang, Siyuan Lu, Hongxuan Zhang, Linjian Mo, Chenyi Zhuang, Leilei Gan*. [[Paper]](https://arxiv.org/abs/2608.13179v2)
- **ROUTEAUDIT: Interaction-Aware Identification for Budgeted Multi-Verifier Routing** <2026-10-16>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Tianshu Fu, Daren Zha*. [[Paper]](https://arxiv.org/abs/2610.02808v2)
- **VStress: Correlation-Aware Auditing and Adaptive Budget Allocation for Repeated Verifiers** <2026-10-16>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Peng Zhang, Daren Zha*. [[Paper]](https://arxiv.org/abs/2609.36958v2)
- **Audit-First VAPO: Risk-Certified Selective Updates under Imperfect Verification** <2026-10-16>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Rui Chen, Daren Zha*. [[Paper]](https://arxiv.org/abs/2609.33662v2)
- **STAIF: A Stage-wise Optimization for Complex Instruction Following** <2026-10-16>  
  *Jian Hong, Chen Cheng, Quan Liu, Yuhao Chen, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2607.22649v2)
- **A Stronger Teacher Within: Strengthening MoE Models via On-Policy Bidirectional Distillation** <2026-10-16>  
  *Haoyu Chen, Jun Bai, Yang Liu, Jianfei Zhang, Wenge Rong*. [[Paper]](https://arxiv.org/abs/2610.23185v1)
- **Tree-Aware Posterior Distillation for Long-Horizon Agentic Reinforcement Learning** <2026-10-16>  
  *Heming Zou, Qi Wang, Yixiu Mao, Yun Qu, Yuyi Guo, Zeyuan Liu, Chenglin Li, Weijie Liu, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2610.23181v1)
- **WEAVE: Weaving Real-World Code Evolution into Dependency-Structured Tasks for Benchmarking and Training Code Agents** <2026-10-16>  
  *Weihao Li, Zihang Xu, Zhongqiu Wang, Songwei Yu, Wenqiang Zhu, Yuechen Luo, Jingxuan Xu, Yanan Wu, Haoyang Huang, Aerial Deng*. [[Paper]](https://arxiv.org/abs/2610.22039v2)
- **Batched Contextual Reinforcement II: Does RLVR Need Long Rollout Windows?** <2026-10-16>  
  *Bangji Yang, Hongbo Ma, Ruihan Guo, Jiajun Fan, Xi Zhu, Ge Liu*. [[Paper]](https://arxiv.org/abs/2610.22887v1)
- **CastFlow: Bridging Evidence Acquisition and Accurate Prediction in Agentic Time Series Forecasting** <2026-10-16>  
  *Bokai Pan, Mingyue Cheng, Xiaoyu Tao, Zhiding Liu, Shuo Yu, Yuchong Wu, Qi Liu, Defu Lian, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.27840v3)
- **Diverse Reasoning Paths Matter: Symbolic Equivalence Augmentation for Enhancing RL Exploration** <2026-10-15>  
  *Xiaoou Liu, Tiejin Chen, Hanyang Chen, Yuan Ling, Hua Wei*. [[Paper]](https://arxiv.org/abs/2610.22665v1)
- **Enhancing Multimodal RLVR with Pairwise Token Contrast and Adaptive Trajectory Confidence** <2026-10-15>  
  *Yiran Zhang, Hanbo Huang, Jielan Li, Zhen Zhao, Shiyu Liang, Hongxia Hao*. [[Paper]](https://arxiv.org/abs/2610.21671v1)
- **Beyond Entropy: Self-Diagnostic Multi-Role Token Optimization for Video Reasoning** <2026-10-15>  
  *Yudong Han, Yong Wang, Zaiquan Yang, Liang Lin, Chongyang Tao, Xiangxiang Chu, Liyuan Pan*. [[Paper]](https://arxiv.org/abs/2610.03400v3)
- **Thinking-Free Policy Initialization Makes Distilled Reasoning Models More Effective and Efficient Reasoners** <2026-10-15>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2509.26226v3)
- **Composition-RL: Compose Your Verifiable Prompts for Reinforcement Learning of Large Language Models** <2026-10-15>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Cai Yuchen, Yangkun Chen, Weijie Liu, Hao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2602.12036v3)
- **Hindsight-Privileged RLVR: Single-Rollout Token Credit Without Group Sampling** <2026-10-15>  
  *Wei Chen, Yubing Wu, Zhou Xu, Haoyue Zhang, Delu Zeng, Jiahao Wang, Junmei Yang, Pan tiewen, Jingfeng Liu, Zhiheng Zhou, Bo Li, Min Chen*. [[Paper]](https://arxiv.org/abs/2610.20497v2)
- **Right Answer, Wrong Tokens: Tail-Aware Credit Calibration for RLVR** <2026-10-15>  
  *Xiuyi Lou, Zicheng Xu, Yu-Neng Chuang, Hoang Anh Duy Le, Zhaozhuo Xu, Guanchu Wang, Vladimir Braverman*. [[Paper]](https://arxiv.org/abs/2607.07976v2)
- **What Should We Remove? Evaluating the Reliability and Costs of RLVR Data Decontamination** <2026-10-15>  
  *Esther Xin*. [[Paper]](https://arxiv.org/abs/2610.21229v1)
- **MAI-Gym: An Open All-in-One Platform for GUI Agent Evaluation and RL Training across Mobile and Computer Environments** <2026-10-14>  
  *Panrong Tong, Quyu Kong, Pengxiang Li, Tianyu Xia, Hanzhang Zhou, Lei Wang, Chenglin Cai, Long Li, Long Chen, Jianan Zhang, Zhengwen Zeng, Xu Zhang, Gongjie Zhang, Yue Wang, Steven Hoi*. [[Paper]](https://arxiv.org/abs/2610.20939v1)
- **Wrong Votes, Right Gradients: Why Majority-Vote Rewards Track Verifiable RL** <2026-10-14>  
  *Dylan P. Wilson, Chengsong Huang, Jiaxin Huang*. [[Paper]](https://arxiv.org/abs/2610.20898v1)
- **Gibbs-Gap Policy Optimization for Off-Policy RL with Verifiable Rewards** <2026-10-14>  
  *Xuanchang Zhang, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2610.20814v1)
- **Player-1: Learning to Play from Synthetic Experience** <2026-10-14>  
  *Mingyu Ouyang, Yiran Wang, Siyuan Hu, Xingyilang Yin, Huiqiang Sun, Guangzhi Wang, Junfu Pu, Cheng Cheng, Honghao Chen, Ying Shan, Mike Zheng Shou, Hwee Tou Ng*. [[Paper]](https://arxiv.org/abs/2610.20584v1)
- **When Does Momentum Help in Reinforcement Learning with Verifiable Rewards?** <2026-10-14>  
  *Kaifei Wang, Zikang Shan, Liwei Wang, Yinyu Ye, Han Zhong*. [[Paper]](https://arxiv.org/abs/2610.20413v1)
- **SHAPE of Thinking: Mathematical Heuristics for Analyzing and Improving LLM Reasoning** <2026-10-14>  
  *Jonghyun Song, Sangjun Song, Minjae Oh, Haesung Pyun, Sungsik Lee, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2608.28600v2)
- **Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models** <2026-10-14>  
  *Trung Nguyen Quang, Yuhao Dong, Shuo Sun, Shuai Liu, Shulin Tian, Kim-Hui Yap, Ziwei Liu*. [[Paper]](https://arxiv.org/abs/2609.25773v2)
- **Explorer-Zero: Improving Self-Play for Long-Horizon Tasks with Decomposable Verifiable Rewards** <2026-10-14>  
  *Tianyu Liu, Davide Belli, Bence Major, Arash Behboodi, Tribhuvanesh Orekondy*. [[Paper]](https://arxiv.org/abs/2610.19868v1)
- **Self-Retrospection Distillation: Turning Post-hoc Experiences into Prior Foresight** <2026-10-14>  
  *Haoxiang Zhang, Qinglin Chen, Hiroaki Hayashi, Zhuofeng Li, Siming Zhang, Jiaxin Zhang, Jixuan Chen, Fang Wu, Pan Lu, Silvio Savarese, Julian McAuley, Chien-Sheng Wu*. [[Paper]](https://arxiv.org/abs/2610.08077v3)
- **Function-Space Temporal Self-Distillation for Policy Optimization** <2026-10-14>  
  *Aryan Das, Arnab Bhattacharya, Vinay Kumar Verma*. [[Paper]](https://arxiv.org/abs/2610.19687v1)
- **The Invisible Leash: Why RLVR May or May Not Escape Its Origin** <2026-10-14>  
  *Fang Wu, Weihao Xuan, Danny Xing, Ximing Lu, Mingjie Liu, Yi Dong, Zaid Harchaoui, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2507.14843v5)
- **Diagnosing and Correcting Reward Hacking in Verifiable Instruction Following** <2026-10-14>  
  *Sangyeon Yoon, Wooseok Seo, Hamish Ivison, Hyesoo Hong, Donghoon Kim, Wonjun Kang, Albert No, Jaehyung Kim*. [[Paper]](https://arxiv.org/abs/2610.19525v1)
- **Outcome-Routed Distillation and Reinforcement Learning for Diffusion Language Models** <2026-10-13>  
  *Wentao Lu, Tianyu Zhu, Jesse Clark*. [[Paper]](https://arxiv.org/abs/2610.19271v1)
- **Two Clocks: Why Larger Rollout Batches Learn Slower but Fail on Schedule in Reinforcement Learning with Verifiable Rewards** <2026-10-13>  
  *Yuante Li, Junwei Quan, Kai Qiu, Kate Zhang, Yicheng Tao*. [[Paper]](https://arxiv.org/abs/2610.18853v1)
- **Enabling Token-wise Importance Sampling in Off-Policy RLVR with Proximal KL Regularization** <2026-10-13>  
  *Hao Bai, Jiarui Yao, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2610.18738v1)
- **Selective Successor Eligibility Traces for RLVR** <2026-10-13>  
  *Chaoli Mou, Xinning Chen, Zhan Zhuang, Qinghe Zheng, Deyuan Kong, Yu Zhang*. [[Paper]](https://arxiv.org/abs/2605.05965v2)
- **Teach Me After You Learn It: Lookahead Self-Distillation for RLVR** <2026-10-13>  
  *Zepeng Zhai, Meilin Chen*. [[Paper]](https://arxiv.org/abs/2610.18256v1)
- **Does Seeing More Mean Knowing More? Mono-Anchored Advantage Normalization for Multi-Source Visual Reasoning** <2026-10-13>  
  *Fanhu Zeng, Zhicong Luo, Zefan Wang, You Li, Chi Chen, Maosong Sun*. [[Paper]](https://arxiv.org/abs/2605.25437v2)
- **Process Rewards for Outcome-Guided Reasoning Steps in LLM Reinforcement Learning** <2026-10-13>  
  *Mohammad Rezaei, Jens Lehmann, Sahar Vahdati*. [[Paper]](https://arxiv.org/abs/2604.02341v2)
- **Checking the Checkers: A Synthesis of Verifier Noise and Robustness in RLVR** <2026-10-13>  
  *Savyasachi Gupta, Aniruddha Srinivas Joshi*. [[Paper]](https://arxiv.org/abs/2610.17824v1)
- **Explore with Memory, Learn without It: In-Context Exploration and Self-Distillation for LLM Reasoning** <2026-10-13>  
  *Yutong Chen, Zhichao Xu, Rui Liu, Kunpeng Liu*. [[Paper]](https://arxiv.org/abs/2610.17734v1)
- **DeltaTTG: Training Multi-Turn Agents with a Token-to-Go Progress Meter** <2026-10-13>  
  *Xuyan Ye, Xiyan Fu, Shengda Fan, Jiawei Cui, Yankai Lin, Wei Lu*. [[Paper]](https://arxiv.org/abs/2610.17666v1)
- **Reinforcement Learning In Partially Verifiable Environments for Colon Cancer Treatment Planning** <2026-10-12>  
  *Li-Ching Chen, Andrés Franco Valiente, Yuta Ishiyama, Zachary R. Chalmers, William Chen, Kelsey Natsuhara, Taema Brinjikji, Madhumita Sushil, Travis Zack, Julian C. Hong*. [[Paper]](https://arxiv.org/abs/2610.17426v1)
- **Calibrating LLM Explanations to Human Decisions with Reinforcement Learning** <2026-10-12>  
  *Dong Shu, Ziyang Guo, Negar Kamali, Matthew Groh, Jessica Hullman*. [[Paper]](https://arxiv.org/abs/2610.17306v1)
- **TPPO: Tracking-Value PPO For Language Model Reasoning** <2026-10-12>  
  *Futing Wang, Chenxi Li, Jianhao Yan, Yun Luo, Zhi Wang, Yizhuo Li, Runzhe Zhan, Yu Cheng, Tao Lin*. [[Paper]](https://arxiv.org/abs/2610.16794v1)
- **VAttnPO: Visual Attention-Guided Policy Optimization** <2026-10-12>  
  *Lihao Zheng, Zhenwei Shao, Zhou Yu, Yan Yang, Haoyi Sun, Qian Wang, Ning Mao, Pan Zhou*. [[Paper]](https://arxiv.org/abs/2610.16735v1)
- **Double-Rollout Reinforcement Learning with Sampling-based Reward Estimation** <2026-10-12>  
  *Haifeng Qian, David Mosallanezhad, Christian Munley, Adithya Renduchintala, Oleksii Kuchaiev*. [[Paper]](https://arxiv.org/abs/2610.16593v1)
- **Spectral-Driven Adaptive-Rank Optimizer for Large Language Model Reinforcement Learning with Verifiable Rewards** <2026-10-12>  
  *Zhipeng Chen, Wayne Xin Zhao, Ji-Rong Wen*. [[Paper]](https://arxiv.org/abs/2610.16533v1)
- **DyJR: Preserving Diversity in Reinforcement Learning with Verifiable Rewards via Dynamic Jensen-Shannon Replay** <2026-10-12>  
  *Long Li, Zhijian Zhou, Tianyi Wang, Weidi Xu, Zuming Huang, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2603.16157v2)
- **Verifiable Process Rewards for Agentic Reasoning** <2026-10-12>  
  *Huining Yuan, Zelai Xu, Huaijie Wang, Xiangmin Yi, Jiaxuan Gao, Xiao-Ping Zhang, Yu Wang, Chao Yu, Yi Wu*. [[Paper]](https://arxiv.org/abs/2605.10325v3)
- **Mitigating Distribution Sharpening in Math RLVR via Distribution-Aligned Hint Synthesis and Backward Hint Annealing** <2026-10-12>  
  *Pei-Xi Xie, Che-Yu Lin, Cheng-Lin Yang*. [[Paper]](https://arxiv.org/abs/2604.07747v2)
- **A Critical Look at Power Sampling when Test Time Sharpening LLMs** <2026-10-09>  
  *Abiel Malkani Talwar, Christopher Nemeth, Henry Moss*. [[Paper]](https://arxiv.org/abs/2610.13653v1)
- **MENTOR: Learning from Failure with On-Policy Pedagogical Intervention** <2026-10-09>  
  *Guanlan Yue, Hang Yu, Xiaoyong Huang, Ruipeng Li, Wei Zhang, Bingchang Liu, Rui Wang*. [[Paper]](https://arxiv.org/abs/2610.13594v1)
- **RLVR$^{2}$: Reinforcement Learning with Verifiable Rubric-based Ranking** <2026-10-09>  
  *Hao Li, Zhengkun Zhang, Gangqiang Hu, Zhen Zhang, Yude Gao, Dai Dai, Jing Liu*. [[Paper]](https://arxiv.org/abs/2609.23457v2)
- **EmoGavel: Grounding-Aware Reinforcement Learning with Verifiable Rewards for Multimodal Emotion Preference Learning** <2026-10-09>  
  *Zilong Huang, Kong Aik Lee, Zezhong Jin, Man-Wai Mak, Tatsuya Kawahara*. [[Paper]](https://arxiv.org/abs/2610.13353v1)
- **S$^3$R: Fast and Faithful RL Rollouts via Self-Sparse Speculative Decoding** <2026-10-09>  
  *Yuhang He, Hongyu Ge, Zihan Lin, Siyi Liu, Yongqi Zhang*. [[Paper]](https://arxiv.org/abs/2610.13202v1)
- **AdaC-GRPO: Towards Mastering Long-Horizon Visual Sudoku Puzzles via Adaptive Curriculum Learning** <2026-10-09>  
  *Sida Li, Yuanxin Liu, Linli Yao, Shicheng Li, Xu Sun, Haoli Bai, Xiaohui Li*. [[Paper]](https://arxiv.org/abs/2610.13184v1)
- **Exploring More, Reasoning Better: Stepwise Risk-Sensitive GRPO for Diffusion Language Models** <2026-10-09>  
  *Yue Yu, Bowen Zuo, David Crandall, Yinglun Zhu, Dongruo Zhou*. [[Paper]](https://arxiv.org/abs/2610.00661v2)
- **Measuring and Mitigating Solution Mode Collapse in RLVR** <2026-10-09>  
  *Liv G. d'Aliberti, Marwa Abdulhai, Sofiia Druchyna, Peter Henderson, Manoel Horta Ribeiro*. [[Paper]](https://arxiv.org/abs/2610.11064v2)
- **MADS: Multi-Agent Dialog Simulation for Robust Conversational Agents** <2026-10-08>  
  *Arkajyoti Chakraborty, Adam Zernik, Ishika Kulkarni, Mudit Arora, Hugo Lin, Justin Chiu, Alessandro Di Bari, Neha Gupta, Andreas Stolcke*. [[Paper]](https://arxiv.org/abs/2610.12757v1)
- **MagicBeanStalk: Escaping the RLVR Zero Advantage Trap with Recursive Data Synthesis** <2026-10-08>  
  *Ximing Lu, Aviral Kumar, Jan Kautz, Yejin Choi, David Acuna*. [[Paper]](https://arxiv.org/abs/2610.12659v1)
- **Beyond Binary Verifiable Rewards: Behavioral Self-Rewarding for SWE Agents** <2026-10-08>  
  *Yiran Wu, Andrew Zhao, Yurui Chang, Qingyun Wu, Xuan Feng*. [[Paper]](https://arxiv.org/abs/2610.12598v1)
- **Agentic Critical Training** <2026-10-08>  
  *Weize Liu, Minghui Liu, Sy-Tuyen Ho, Yongkyun Lee, Andrew Adams Schoen, Souradip Chakraborty, Xiyao Wang, Furong Huang*. [[Paper]](https://arxiv.org/abs/2603.08706v2)
- **Learning from Own Solutions: Self-Conditioned Credit Assignment for Reinforcement Learning with Verifiable Rewards** <2026-10-08>  
  *Yingyu Shan, Yuhang Guo, Zihao Cheng, Zeming Liu, Xiangrong Zhu, Xinyi Wang, Jiashu Yao, Wei Lin, Hongru Wang, Heyan Huang*. [[Paper]](https://arxiv.org/abs/2606.18810v2)
- **Residual Advantage: Student-Relative Teacher Guidance for RL with Verifiable Rewards** <2026-10-08>  
  *Xiaobing Chen, Zhiqi Pang*. [[Paper]](https://arxiv.org/abs/2610.11519v1)
- **RL-ARC: Calibrating Large Reasoning Models via Reasoning-guided Uncertainty** <2026-10-08>  
  *Gukhyeon Lee, SangKeun Lee*. [[Paper]](https://arxiv.org/abs/2610.11352v1)
- **Self-Retrospection Distillation: Turning Post-hoc Experiences into Prior Foresight** <2026-10-08>  
  *Haoxiang Zhang, Qinglin Chen, Hiroaki Hayashi, Zhuofeng Li, Siming Zhang, Jiaxin Zhang, Jixuan Chen, Fang Wu, Pan Lu, Silvio Savarese, Julian McAuley, Chien-Sheng Wu*. [[Paper]](https://arxiv.org/abs/2610.08077v2)
- **Beyond Entropy: Self-Diagnostic Multi-Role Token Optimization for Video Reasoning** <2026-10-08>  
  *Yudong Han, Yong Wang, Zaiquan Yang, Liang Lin, Chongyang Tao, Xiangxiang Chu, Liyuan Pan*. [[Paper]](https://arxiv.org/abs/2610.03400v2)
- **When Interfaces Speak: Data-Aware Generative UI Harness for Active Interaction** <2026-10-08>  
  *Xiaolong Li, Xiaohan Xu, Jinyang Li, Xinnuo Xu, Ge Qu, Nan Huo, Jack Williams, Reynold Cheng*. [[Paper]](https://arxiv.org/abs/2610.11123v1)
- **SPLIT-RL: Staged Perception-Language Reasoning Training with Claim-Level Advantages** <2026-10-07>  
  *Raja Kumar, Rajat Koner, Ritwick Chaudhry, Zhuowei Li, Nishant Sankaran, Yifan Xing*. [[Paper]](https://arxiv.org/abs/2610.10889v1)
- **VICO: Visual Environments Co-Evolving for Vision-Language Model Reasoning** <2026-10-07>  
  *Meng Lu, Ligeng Zhu, Olivia Xiao, Yuchen Zhuang, Zihan Wang, Kuncheng Wu, Bangya Liu, Yu Wang, Charles Fleming, Wenqi Shi, Xuan Wang*. [[Paper]](https://arxiv.org/abs/2610.10782v1)
- **Decoupling Exploration from Optimization in RLVR** <2026-10-07>  
  *Saif Punjwani, Micah Goldblum*. [[Paper]](https://arxiv.org/abs/2610.10536v1)
- **Reinforcement Learning for Code Optimization** <2026-10-07>  
  *Pierre Chambon, Kunhao Zheng, Juliette Decugis, Benoit Sagot, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.25970v2)
- **Beyond Outcome Rewards: Constructing and Assigning Retrieval Credit for Search Agents** <2026-10-07>  
  *Wenyu Huang, Xinyu Hou, Pavlos Vougiouklis, Ruofei Lai, Jeff Z. Pan*. [[Paper]](https://arxiv.org/abs/2610.10179v1)
- **RewardWeaver: Long-Horizon Interactive Learning for Language Agents via Self-Evolving Reward Adaptation** <2026-10-07>  
  *Hengbo Xiao, Boyao Zhang, Purui Liu, Yuxuan Zheng, Haoran Yin, Haibo Liu, Fan Zhang*. [[Paper]](https://arxiv.org/abs/2610.10120v1)
- **InfiMed2: A Generalist Medical Multimodal Foundation Model from Contextual Evidence and Stability-Aware Supervision** <2026-10-07>  
  *Guanghao Zhu, Zeyu Liu, Zhitian Hou, Pengkai Wang, Zhijie Sang, Shuo Cai, Yang Yu, Yuanyi Wang, Yanggan Gu, Congkai Xie, Jianmin Wu, Hongxia Yang*. [[Paper]](https://arxiv.org/abs/2609.34798v2)
- **Honesty over Accuracy: Trustworthy Language Models through Reinforced Hesitation** <2026-10-06>  
  *Mohamad Amin Mohamadi, Tianhao Wang, Zhiyuan Li*. [[Paper]](https://arxiv.org/abs/2511.11500v3)
- **Verifiable, Articulable, and Tacit Components of Preference** <2026-10-06>  
  *Alexander Spangher, Sheldon S. Huang, Andreas Haupt, Noah D. Goodman, Diyi Yang, Daniel E. Ho, Sanmi Koyejo*. [[Paper]](https://arxiv.org/abs/2610.03025v2)
- **Beyond Scalar IoU: Structured Verification from Rollout Groups for Video Temporal Grounding** <2026-10-06>  
  *Youngjae Cho, Won Young Jhoo, Jongsuk Kim*. [[Paper]](https://arxiv.org/abs/2610.07601v1)
- **What pass@k Cannot Measure: Evaluating Diversity and Capability Retention after Post-Training** <2026-10-05>  
  *Subham Rath, Raj Dandekar, Rajat Dandekar, Sreedath Panat*. [[Paper]](https://arxiv.org/abs/2610.07405v1)
- **Rationale-Guided Policy Optimization: Learning to Reason with Adaptive Rationale Scaffolding** <2026-10-05>  
  *Hoang Phan, Minh Pham, Chau Pham, Chinmay Hegde, Trung Le, Qi Lei*. [[Paper]](https://arxiv.org/abs/2610.07342v1)
- **Reward-Driven Learning under Prompt-Level Differential Privacy** <2026-10-05>  
  *Jiachen Zhao, Antonia Januszewicz, Taeho Jung*. [[Paper]](https://arxiv.org/abs/2610.07212v1)
- **Ontology Concept Overlap as a Training Signal: Knowledge-Grounded Reinforcement Learning for Clinical Question Answering** <2026-10-05>  
  *Aditya Tanna, Abhishek Jindal*. [[Paper]](https://arxiv.org/abs/2610.06360v1)
- **MeSD: Multi-Evidence Self-Distillation for VideoLLM** <2026-10-05>  
  *Weijie Zhu, Han Fang, Hanyu Fu, Yuzhe Zhang, Xin Wei, Zhaoyan Pan, Feiran Liu, Xunjie Jin, Hongbo Sun, Zhiyu Lin, Tianyi Gao, Tianyi Ding, Ye Yuan, Zhongjiang He, Hao Sun, Zhiheng Wu*. [[Paper]](https://arxiv.org/abs/2610.06342v1)
- **Reinforcement Learning with Verifiable yet Noisy Rewards under Imperfect Verifiers** <2026-10-05>  
  *Xin-Qiang Cai, Wei Wang, Feng Liu, Tongliang Liu, Gang Niu, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2510.00915v5)
- **Outcome-Guided On-Policy Self-Distillation** <2026-10-04>  
  *ZheXu Wang, Mao-Lin Luo, Yankun Hong, Zi-Hao Zhou, Bo Ye, Jian Zhao, Xialiang Tong, Min-Ling Zhang, Tong Wei*. [[Paper]](https://arxiv.org/abs/2610.05070v1)
- **Residual Visual Credit Optimization: Conserved Evidence Routing for Multimodal Reinforcement Learning** <2026-10-04>  
  *Lin Qiu, Yao Liu, Diyi Hu, Hanqing Zeng, Onur Gungor, Chujie Chen, Jiayi Liu, Jianyu Wang, XueLin Zheng*. [[Paper]](https://arxiv.org/abs/2610.04918v1)
- **SLPO: Scaling Latent Reasoning via a Surrogate Policy** <2026-10-03>  
  *Runyang You, Zhiyuan Liu, Yongqi Li, Wenjie Li*. [[Paper]](https://arxiv.org/abs/2607.19691v3)
- **DiffGate: Difficulty-Gated Teacher Guidance for On-Policy Distillation** <2026-10-03>  
  *Karn Tiwari, Varnith Chordia, Prathosh A P*. [[Paper]](https://arxiv.org/abs/2610.04596v1)
- **Your Language Model is Its Own Critic: Reinforcement Learning with Value Estimation from Actor's Internal States** <2026-10-03>  
  *Yunho Choi, Jongwon Lim, Woojin Ahn, Minjae Oh, Jeonghoon Shim, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2605.07579v4)
- **Nudging Beyond the Comfort Zone: Efficient Strategy-Guided Exploration for RLVR** <2026-10-03>  
  *Chanuk Lee, Sangwoo Park, Minki Kang, Sung Ju Hwang*. [[Paper]](https://arxiv.org/abs/2605.15726v2)
- **Hierarchical Credit Assignment for RLVR on Fused Gromov-Wasserstein Geometry** <2026-10-03>  
  *Qi Yu, Ruizhong Qiu, Zhichen Zeng, Xuying Ning, Yanjun Zhao, Dongqi Fu, Yinglong Xia, Hong Li, Hanghang Tong*. [[Paper]](https://arxiv.org/abs/2610.04344v1)
- **Advancing Entropy-Level Credit Assignment in RLVR via Proximal Entropy Policy Optimization** <2026-10-03>  
  *Yun Kim, Nojun Kwak*. [[Paper]](https://arxiv.org/abs/2609.39402v2)
- **Exploration-Preserving Policy Optimization** <2026-10-02>  
  *Hangzhan jin, Mohammad Hamdaqa, Doina Precup*. [[Paper]](https://arxiv.org/abs/2610.04011v1)
- **Improving Reasoning Ability via Asynchronous On-Policy Self-Distillation under Positive Rollouts** <2026-10-02>  
  *Mingwei Xu, Hao Fang*. [[Paper]](https://arxiv.org/abs/2605.06650v2)
- **CATCH: A Controllable Analysis Testbed for Reward Hacking in Coding RL** <2026-10-02>  
  *Shouli Wang, Yanfeng Jia, Zhihao Ou, Zitao Su, Ruize He, Haotong Xie, Hao Peng, Juanzi Li, Xiaozhi Wang*. [[Paper]](https://arxiv.org/abs/2609.39533v3)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-10-02>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v4)
- **Understanding Enrichment in Reinforcement Learning** <2026-10-02>  
  *Jinwoo Kim, Shraddha Barke*. [[Paper]](https://arxiv.org/abs/2610.02846v1)
- **All Work And No Play Makes Jack a Dull Boy: Understanding and Preventing Catastrophic Strategy Collapse in RLVR** <2026-10-02>  
  *Qiyuan Huang, Tianshi Xu, Meng Li*. [[Paper]](https://arxiv.org/abs/2610.02835v1)
- **ROUTEAUDIT: Interaction-Aware Identification for Budgeted Multi-Verifier Routing** <2026-10-02>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Tianshu Fu, Daren Zha, Jun Xiao*. [[Paper]](https://arxiv.org/abs/2610.02808v1)
- **Adapter Thickets: Splitting an RLVR Budget Beats Concentrating It** <2026-10-02>  
  *Jonathan Williams, Esin Tureci, Karthik R. Narasimhan*. [[Paper]](https://arxiv.org/abs/2610.00991v2)
- **Beyond Entropy: Self-Diagnostic Multi-Role Token Optimization for Video Reasoning** <2026-10-02>  
  *Yudong Han, Yong Wang, Zaiquan Yang, Liang Lin, Chongyang Tao, Xiangxiang Chu, Liyuan Pan*. [[Paper]](https://arxiv.org/abs/2610.03400v1)
- **Verifiable, Articulable, and Tacit Components of Preference** <2026-10-02>  
  *Alexander Spangher, Sheldon Huang, Andreas Haupt, Noah D. Goodman, Diyi Yang, Daniel E. Ho, Sanmi Koyejo*. [[Paper]](https://arxiv.org/abs/2610.03025v1)
- **CATCH: A Controllable Analysis Testbed for Reward Hacking in Coding RL** <2026-10-02>  
  *Shouli Wang, Yanfeng Jia, Zhihao Ou, Zitao Su, Ruize He, Haotong Xie, Hao Peng, Juanzi Li, Xiaozhi Wang*. [[Paper]](https://arxiv.org/abs/2609.39533v3)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-10-02>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v4)
- **Understanding Enrichment in Reinforcement Learning** <2026-10-02>  
  *Jinwoo Kim, Shraddha Barke*. [[Paper]](https://arxiv.org/abs/2610.02846v1)
- **All Work And No Play Makes Jack a Dull Boy: Understanding and Preventing Catastrophic Strategy Collapse in RLVR** <2026-10-02>  
  *Qiyuan Huang, Tianshi Xu, Meng Li*. [[Paper]](https://arxiv.org/abs/2610.02835v1)
- **ROUTEAUDIT: Interaction-Aware Identification for Budgeted Multi-Verifier Routing** <2026-10-02>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Tianshu Fu, Daren Zha, Jun Xiao*. [[Paper]](https://arxiv.org/abs/2610.02808v1)
- **Adapter Thickets: Splitting an RLVR Budget Beats Concentrating It** <2026-10-02>  
  *Jonathan Williams, Esin Tureci, Karthik R. Narasimhan*. [[Paper]](https://arxiv.org/abs/2610.00991v2)
- **Counterexample Generation via Per-Theorem Symbolic Verifiers: When Imitation Hurts and Reinforcement Repairs** <2026-10-01>  
  *Omar Farouk Zouak, Houssam Eddine Boukhalfa, Soumaya Lakehal, Shiv Katiyar, Samia Nefti-Meziani*. [[Paper]](https://arxiv.org/abs/2610.02444v1)
- **Lexicographic Multi-Objective On-Policy Distillation** <2026-10-01>  
  *Doseok Jang, Jon Ander Campos, Youran Qi*. [[Paper]](https://arxiv.org/abs/2610.02359v1)
- **KaliBench: A Fine-Grained Benchmark for Cybersecurity Tool Use on Kali Linux with Runtime-Free Verifiable Rewards** <2026-10-01>  
  *Pengfei Li, Naufal Suryanto, Sicheng Zhang, Muzammal Naseer*. [[Paper]](https://arxiv.org/abs/2610.02206v1)
- **OmniSeek: Native Tool Integration for Multi-turn Audio-Visual Reasoning** <2026-10-01>  
  *Haibo Wang, Jiteng Mu, Jialu Li, Jingru Yi, Yuanjun Xiong, Jianming Zhang, Lifu Huang, Mingze Xu*. [[Paper]](https://arxiv.org/abs/2610.02181v1)
- **On Language Drift during RLVR Post-Training** <2026-10-01>  
  *Michael Sullivan, Alexander Koller*. [[Paper]](https://arxiv.org/abs/2610.02015v1)
- **Same Reward, Different Skills: When Multimodal RL Learns to Look** <2026-10-01>  
  *Haocun Ye, Xinlong Jiang, Qile Chen, Bingyu Wang, Teng Zhang, Shubai Chen, Tingyu Wu, Zhenkun Zheng, Yiqiang Chen*. [[Paper]](https://arxiv.org/abs/2610.01908v1)
- **Beyond Linear Concepts: Discovering and Aligning Non-Linear Concept Manifolds in Large Language Models** <2026-10-01>  
  *Tido Specht, Elias Benedict Krey, Nils Neukirch, Nils Strodthoff*. [[Paper]](https://arxiv.org/abs/2610.01821v1)
- **LineupRL: Verifiable Reinforcement Learning for Time Series Captioning via Caption-to-Series Identification** <2026-10-01>  
  *Haochen Zhang, Laura Yao, Zachary Plotkin, Gengwei Zhang, Tianlong Chen*. [[Paper]](https://arxiv.org/abs/2610.01800v1)
- **Learning to Ask: Information Acquisition for SLM-LLM Collaboration, under a budget** <2026-10-01>  
  *Yongjun Kim, Xiaoxiao Li, Jaeho Lee*. [[Paper]](https://arxiv.org/abs/2610.01236v1)
- **Learning to Sell: Reinforcement Learning for Strategic Large Language Model Agents in Multi-Product Markets** <2026-10-01>  
  *Shuze Daniel Liu, Claire Chen, Jiuqi Wang, David Simchi-Levi, Thorsten Joachims*. [[Paper]](https://arxiv.org/abs/2609.33289v2)
- **Improving Math Reasoning through Value-guided Informative Search** <2026-10-01>  
  *Shaohuai Liu, Yuning Wu, Haoran Liu, Enzo Jia, Devin Chen, Kai Wei*. [[Paper]](https://arxiv.org/abs/2610.01080v1)
- **Your Language Model is Its Own Critic: Reinforcement Learning with Value Estimation from Actor's Internal States** <2026-10-01>  
  *Yunho Choi, Jongwon Lim, Woojin Ahn, Minjae Oh, Jeonghoon Shim, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2605.07579v3)
- **Learning from the Near Future: Temporal Self-Distillation for RLVR** <2026-10-01>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Dingyu Yao, Zheng Lin, Peng Fu, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2604.20733v2)
- **Program Learning with Verifiable Rewards: Symbolic Backpropagation for Post-Training LLMs** <2026-09-30>  
  *Vishvesh Bhat*. [[Paper]](https://arxiv.org/abs/2608.28421v2)
- **Exploring More, Reasoning Better: Stepwise Risk-Sensitive GRPO for Diffusion Language Models** <2026-09-30>  
  *Yue YU, Bowen Zuo, David Crandall, Yinglun Zhu, Dongruo Zhou*. [[Paper]](https://arxiv.org/abs/2610.00661v1)
- **Semifactual Credit-Augmented Policy Optimization** <2026-09-30>  
  *Junshu Pan, Zhizhang Fu, Shulin Huang, Yiran Ding, Zifan Cheng, Wenqi Shao, Qiaosheng Zhang, Yue Zhang*. [[Paper]](https://arxiv.org/abs/2609.40360v1)
- **PhantomEnvironments: Training LLM Agents in Fictional Worlds** <2026-09-30>  
  *Anmol Kabra, Swathi Saravana Selvam, Albert Gong, Chao Wan, Christian Belardi, Dongyoung Go, Katie Z. Luo, Kilian Q. Weinberger*. [[Paper]](https://arxiv.org/abs/2609.40221v1)
- **Unlearnable, or Unmeasured? On the Reliability of Difficulty Labels in RLVR** <2026-09-30>  
  *Chandak Chakma, Syed Nazmus Sakib, Nafiul Haque, Shifat E. Arman*. [[Paper]](https://arxiv.org/abs/2609.40115v1)
- **From Imitation to Reward Discovery: On-Policy Warmup for Agentic RL** <2026-09-30>  
  *Yitong Qiao, Tiantian He, Lei Liu, Yue Shen, Jian Wang, Jinjie Gu, Zhixuan Chu*. [[Paper]](https://arxiv.org/abs/2609.39436v1)
- **Advancing Entropy-Level Credit Assignment in RLVR via Proximal Entropy Policy Optimization** <2026-09-30>  
  *Yun Kim, Nojun Kwak*. [[Paper]](https://arxiv.org/abs/2609.39402v1)
- **From Search to Signal: Online Post-Training in Automatic Heuristic Design** <2026-09-30>  
  *Yilun Yuan, Tianyu Zhou, Zhenzhou Tang*. [[Paper]](https://arxiv.org/abs/2609.39383v1)
- **Reinforcing Multimodal Reasoning via Token-Level Perception-Grounded Advantage Estimation** <2026-09-30>  
  *Zhihan Zhang, Lizi Liao*. [[Paper]](https://arxiv.org/abs/2609.39168v1)
- **Frame Differential On-Policy Self-Distillation for Video Reasoning** <2026-09-30>  
  *Haiying He, Xin Zheng, Shaoli Hu, Shijun Xiao, Xuanhe Liu, Bing Li, Harry Yang*. [[Paper]](https://arxiv.org/abs/2609.39021v1)
- **OpenJev-RLCD: A Working RLCD Implementation** <2026-09-30>  
  *Zhimin Gao, Pichao Wang*. [[Paper]](https://arxiv.org/abs/2609.38850v1)
- **Visual sensitivity is not claim retractability: persistence-aware credit assignment for multimodal reinforcement learning** <2026-09-30>  
  *Zhongan Bi, Kepeng Lin, Xuanang Gao, Yuhan Sun, Lianrun Zhang*. [[Paper]](https://arxiv.org/abs/2609.36572v2)
- **ArgGYM: A Procedural, Engine-Verified Benchmark for Structured Defeasible Reasoning** <2026-09-29>  
  *İbrahim Ethem Deveci, Funda Tan Çalık, Barış Deniz Sağlam, Duygu Ataman*. [[Paper]](https://arxiv.org/abs/2609.38409v1)
- **On the Off-Policy Teacher in On-Policy Distillation** <2026-09-29>  
  *Langlin Huang, Hao Liu, Mononito Goswami, Xinyu Li, Prithwish Jana, Nikos Kanakaris, Patrick Blöbaum, Purak Jain*. [[Paper]](https://arxiv.org/abs/2609.38360v1)
- **HybridCUA: Learning to Orchestrate GUI and CLI for Computer-Use Agents** <2026-09-29>  
  *Tongbo Chen, Junbo Niu, Zhengxi Lu, Niu Lian, Fei Tang, Yuchen Yan, Yike Hong, Yong Du, Yizhou Liu, Bofan Chen, Yongliang Shen*. [[Paper]](https://arxiv.org/abs/2609.38008v1)
- **Verifier-Induced Support Reshaping in On-Policy Optimization** <2026-09-29>  
  *Shaohang Wei, Zikun Su, Feifan Song, Wen Luo, Wei Li, Guangyue Peng, Houfeng Wang*. [[Paper]](https://arxiv.org/abs/2608.00220v2)
- **Learning Beyond What You Sample: Off-Policy-Aware Cross-Model Trajectory Exchange for RLVR** <2026-09-29>  
  *Doohyuk Jang, Yoonsik Park, Gyouk Chu, Sihwan Park, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2609.37868v1)
- **Privy to the Foil: Recasting Value Estimation with a Self-Privileged Critic for RLVR** <2026-09-29>  
  *Kun Liang, Chenming Tang, Clive Bai, Weijie Liu, Zeyuan Liu, Qingyang Zhang, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2609.37825v1)
- **RLTL;DR: Self-improvement by Internalizing Self-generated Feedback** <2026-09-29>  
  *Michael Kirchhof, Eleonora Gualdoni, Andrew Szot, Khashayar Gatmiry, Aryo Lotfi, Abbas Kazerouni, Omar Attia, Sanjoy Chowdhury, Alexander Toshev*. [[Paper]](https://arxiv.org/abs/2609.37633v1)
- **Diversifying RLVR Rollouts via First-Token Exploration** <2026-09-29>  
  *Soeun Kim, Albert No*. [[Paper]](https://arxiv.org/abs/2605.28295v2)
- **Learning to Solve, Forgetting to Retain: Correct-Set Turnover in RLVR** <2026-09-29>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Peng Fu, Zheng Lin*. [[Paper]](https://arxiv.org/abs/2606.03087v2)
- **VStress: Correlation-Aware Auditing and Adaptive Budget Allocation for Repeated Verifiers** <2026-09-29>  
  *Miaobo Hu, Shuhao Hu, Xiaobo Guo, Xin Wang, Bokun Wang, Peng Zhang, Daren Zha, Jun Xiao*. [[Paper]](https://arxiv.org/abs/2609.36958v1)
- **Where the Model Changes Its Mind: Hindsight-Divergence Localization for Efficient Reinforcement Learning with Verifiable Rewards** <2026-09-29>  
  *Fanchao Chen, Hengyu Fu, Shivaram Venkataraman, Jiantao Jiao*. [[Paper]](https://arxiv.org/abs/2609.36864v1)
- **Atomic Design Transformer: Scaffold-Conditioned 3D Molecule Generation with xTB-Verified Reinforcement Learning** <2026-09-29>  
  *Takao Kotani*. [[Paper]](https://arxiv.org/abs/2607.15918v2)
- **SIPO: Unifying Reinforcement Learning with On-Policy Self-Distillation** <2026-09-29>  
  *Zhenrui Yue, Huimin Zeng, Yueqi Wang, Yaokun Liu, Fengran Mo, Jinghan Zhang, Mung Yao Jia, Gyuseok Lee, Yang Zhang, Na Wei, Dong Wang*. [[Paper]](https://arxiv.org/abs/2609.36742v1)
- **Learned Reporting Preferences in RLVR Can Conflict with the Current Request** <2026-09-29>  
  *Yupeng Chang, Wenxuan Zhang, Yuan Wu*. [[Paper]](https://arxiv.org/abs/2609.36587v1)
- **On-policy Distillation with Verifiable Reward** <2026-09-29>  
  *Wenze Lin, Jiale Zhao, Xitai Jiang, Songde Rao, Yining Li, Shenzhi Wang, Bingxiang He, Gao Huang*. [[Paper]](https://arxiv.org/abs/2608.24696v4)
- **Are We Measuring Strategy or Phrasing? The Gap Between Surface- and Approach-Level Diversity in LLM Math Reasoning** <2026-09-29>  
  *Sangmook Lee, Minbeom Kim, Jeonghye Kim, Dohyung Kim, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2606.29985v2)
- **BRIDGE: Bilevel Retrieval-Credit-Aware Agentic Reinforcement Learning** <2026-09-29>  
  *Quan Xiao, Mingda Liu, Gaowen Liu, Katsuki Fujisawa, Tianyi Chen*. [[Paper]](https://arxiv.org/abs/2609.36505v1)
- **RISE: Recursive Improvement via Self-Extrapolating Policy Distillation** <2026-09-04>  
  *Yang Li, Semih Yavuz, Shafiq Joty*. [[Paper]](https://arxiv.org/abs/2609.05295v1)
- **A Verifier-Guided Explainable Reasoning Framework with Gold-Anchored QLoRA, Task-Aware Mixture-of-Experts, and Group-Relative RLVR** <2026-09-04>  
  *Thi Kim Trang Vo, Nam Tien Le, Thi Kim Nguyet Vo, Minh Khang Tran, Duy Phuong Tran*. [[Paper]](https://arxiv.org/abs/2609.05221v1)
- **Unifying ICL, SFT, KL-Regularized RL Through a Bayesian Lens** <2026-09-04>  
  *Junxin Fan*. [[Paper]](https://arxiv.org/abs/2609.05111v1)
- **Sequential Beats Joint: On the Interplay between On-Policy Distillation and RLVR** <2026-09-04>  
  *Boyan Li, Bingsen Chen, Chenghao Yang, Ping Nie, Chen Zhao, Xi Ye*. [[Paper]](https://arxiv.org/abs/2609.04108v2)
- **Training Large Language Models for Small-Molecule Design with Synthetic Task Scaling** <2026-09-04>  
  *Frank Hu, Shriram Chennakesavalu, Zichen Wang, Patricia Suriana, Bodhi Vani, Kirill Shmilovich, Kangway Chuang, Colin Grambow*. [[Paper]](https://arxiv.org/abs/2609.04735v1)
- **Extremely Sparse Supervision Incentivizes Reasoning Ability** <2026-09-03>  
  *Zhishuai Liu, Xingzi Xu, Mehmet Saygin Seyfioglu, Pan Xu, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2609.04565v1)
- **DRACO: Fine-Grained Credit Assignment with Dynamic Rubrics for Long-Horizon Agent Training** <2026-09-03>  
  *Shubham Gandhi, Saurabh Goyal, Kiran Kate, Yara Rizk*. [[Paper]](https://arxiv.org/abs/2609.04094v1)
- **Spurious Advantage Hidden in GRPO** <2026-09-03>  
  *Jiamian Wang, Samyadeep Basu, Koustava Goswami, Tong Yu, Zhiqiang Tao*. [[Paper]](https://arxiv.org/abs/2609.04063v1)
- **FiMI Banking: A Sovereign Model for Indian Retail Banking** <2026-09-03>  
  *NPCI AI Research Team, Aman Kumar, Asit Desai, Chandra Bhushan, Harsh Sharma, Harshit Bhushan, Hrithik Kadam, Keyur Doshi, Kolisetty Sai Kapardheeswar, Krishanu Adhikary, Nadeem Shaik, Navya Prakash, Nitin Kukreja, Prashant Devadiga, Shamanth MH, Shantanu Pandey, Suvradip Paul, Yatharth Dedhia*. [[Paper]](https://arxiv.org/abs/2609.03960v1)
- **Attend to Evidence: Evidence-Anchored Spatial Attention Supervision for Multimodal RLVR** <2026-09-03>  
  *Ruina Hu, Chen Wang, Lai Wei, Jionghao Bai, Bin Yu, Weiran Huang, Kai Wang, Yue Wang*. [[Paper]](https://arxiv.org/abs/2605.30912v2)
- **Gradients Know What Outcomes Don't: Unlocking Reinforcement Learning for LLM Reasoning with Gradient-Aligned Rewards** <2026-09-03>  
  *Leqi Zheng, Jinbo Su, Fang Niu, Chaokun Wang, Weiping Wang, Jiajun Zhang, Shannan Yan, Jie Wu, Zhaolu Kang, Rong Fu, Hang Zhang*. [[Paper]](https://arxiv.org/abs/2609.03342v1)
- **DE-Venus: A Data-Efficient RLVR Framework for Large Language Models** <2026-09-03>  
  *Shenzhi Yang, Guangcheng Zhu, Kai Tang, Zhengqing Zang, Xing Zheng, Haobo Wang, Yingfan Ma, Bowen Song, Bo Han, Bo An, Lei Feng, Weiqiang Wang, Junbo Zhao, Gang Chen*. [[Paper]](https://arxiv.org/abs/2609.03324v1)
- **F-GRPO: Don't Let Your Policy Learn the Obvious and Forget the Rare** <2026-09-02>  
  *Daniil Plyusov, Alexey Gorbatovski, Boris Shaposhnikov, Viacheslav Sinii, Alexey Malakhov, Daria Korotyshova, Daniil Gavrilov*. [[Paper]](https://arxiv.org/abs/2602.06717v3)
- **Cliff: Learning Process Rewards from the First Mistake** <2026-09-02>  
  *Peixuan Han, Runhui Wang, Ketan Ramaneti, Jie Hao, Gerald Friedland, Chris Kong*. [[Paper]](https://arxiv.org/abs/2609.02817v1)
- **Learning Query-Specific Rubrics from Human Preferences for DeepResearch Report Generation** <2026-09-02>  
  *Changze Lv, Jie Zhou, Wentao Zhao, Jingwen Xu, Shihan Dou, Zisu Huang, Muzhao Tian, Xiaohua Wang, Zhengkang Guo, Yang Liu, Pluto Zhou, Tao Gui, Le Tian, Xiao Zhou, Xiaoqing Zheng, Xuanjing Huang, Jie Zhou*. [[Paper]](https://arxiv.org/abs/2602.03619v3)
- **Thinking effort aligns between humans and reasoning models in abductive reasoning** <2026-09-01>  
  *Henry Arthur*. [[Paper]](https://arxiv.org/abs/2609.01867v1)
- **Where the Verifier Fails: A Category-Level Audit of Reward Signals in RLVR** <2026-09-01>  
  *Esther Xin*. [[Paper]](https://arxiv.org/abs/2609.01354v1)
- **VerTox: Verifiable Reward-Guided Corpus Poisoning Against Neural Ranking Models** <2026-09-01>  
  *Zhiqi Huang, Vivek Datla, Zhichao Xu, Puxuan Yu, Vivek Srikumar, Alfy Samuel*. [[Paper]](https://arxiv.org/abs/2609.01325v1)
- **From Base Rollouts to RL Reasoning: A Budgeted Search Perspective** <2026-09-01>  
  *Wenhe Sun, Cunxiang Wang, Zijun Yao, Yixin Cao*. [[Paper]](https://arxiv.org/abs/2609.01274v1)
- **CARE: Contrastive Anchor-based Rubric Evolution for Large Language Model Post-Training** <2026-09-01>  
  *Siyuan Li, Xinxin Song, Chen Ruinian, Jingjing Fan, Tingxiong Xiao, Yangen Hu, Ke Zeng, Jinli Suo*. [[Paper]](https://arxiv.org/abs/2609.00892v1)
- **Scaling Large Reasoning Models beyond Human Supervision: A Path toward Superintelligence** <2026-09-01>  
  *Zhiqin Yang, Jingwen Fu, Yuhan Liu, Hengyu Liu, Yonggang Zhang, Kainan Cao, Zizhuo Zhang, Chenxin Li, Ruibin Yuan, Jiahao Pan, Jiankai Sun, Zhenyuan Zhang, Yibo Li, Yunlong Lin, Jing Xiong, Sida Lin, Bo Han, Wei Xue, Yike Guo*. [[Paper]](https://arxiv.org/abs/2608.31075v2)
- **Group Adaptive Clipping Policy Optimization** <2026-08-31>  
  *Sheng Jia, Xiao Wang, Shiva Prasad Kasiviswanathan, Rein Houthooft*. [[Paper]](https://arxiv.org/abs/2609.00444v1)
- **Does On-Policy Distillation Really Distill? From Noisy Teacher to Self-Improvement** <2026-08-31>  
  *Yi Ding, Ruqi Zhang*. [[Paper]](https://arxiv.org/abs/2608.31046v1)
- **Zipping the Thought: When and How Compressed Reasoning Data Works in LLM Post-Training** <2026-08-31>  
  *Kohsei Matsutani, Gouki Minegishi, Takeshi Kojima, Yusuke Iwasawa, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2605.28008v2)
- **ScalePRM: Training Process Reward Models by Scaling Verification Compute Without Ground Truth** <2026-08-31>  
  *Salman Rahman, Sruthi Gorantla, Arpit Gupta, Swastik Roy, Nanyun Peng, Yang Liu*. [[Paper]](https://arxiv.org/abs/2512.03244v2)
- **GMTS: Gradient Magnitude-based Token Selection Improves RLVR Training for LLM Reasoning** <2026-08-31>  
  *Outongyi Lv, Yuanwei Zhang, Xiaoqun Zhang*. [[Paper]](https://arxiv.org/abs/2608.30632v1)
- **SPHERE: Automatic Music Upmixing via Audio Language Model Post-Training with Spatial Heuristic Rewards** <2026-08-31>  
  *Zixun Guo, Calvin Murdock, Sanjeel Parekh, W Owen Brimijoin, Simon Dixon, Joshua Reiss, Ishwarya Ananthabhotla*. [[Paper]](https://arxiv.org/abs/2608.30559v1)
- **Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment** <2026-08-31>  
  *Aleksander Boruch-Gruszecki, Yangtian Zi, Zixuan Wu, Tejas Oberoi, Carolyn Jane Anderson, Joydeep Biswas, Arjun Guha*. [[Paper]](https://arxiv.org/abs/2508.04865v4)
- **Peak-Then-Collapse and the Four Interface Channels of Knowledge-Graph Tool Use** <2026-08-30>  
  *Tianda Sun, Dimitar Kazakov*. [[Paper]](https://arxiv.org/abs/2605.26037v2)
- **Reinforcement Learning on Benign Facts Amplifies Leakage of Memorized Private Data** <2026-08-30>  
  *Renfei Zhang, Niloofar Mireshghallah*. [[Paper]](https://arxiv.org/abs/2608.21727v3)
- **QUBRIC: Co-Designing Queries and Rubrics for RL Beyond Verifiable Rewards** <2026-08-29>  
  *Rongzhi Zhang, Rui Feng, Zhihan Zhang, Jingfeng Yang, Qingyu Yin, Xin Liu, Zixuan Zhang, Priyanka Nigam, Bing Yin, Tuo Zhao, Chao Zhang*. [[Paper]](https://arxiv.org/abs/2606.03968v2)
- **Locked at the Entrance, Open Inside: Where RLVR Narrows the Solution Space** <2026-08-29>  
  *Qiancheng Zhou, Ruizhe Li*. [[Paper]](https://arxiv.org/abs/2608.29188v1)
- **Unlocking Fine-Grained Translation Quality Estimation in LRMs through Mutually Boosting Implicit and Explicit Reasoning** <2026-08-29>  
  *Renfei Dang, Xinye Wang, Zhejian Lai, Weilu Xu, Shimin Tao, Daimeng Wei, Min Zhang, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2605.31378v2)
- **Off-Context GRPO: Learning to Reason on Hard Problems using Privileged Information** <2026-08-29>  
  *Priyank Agrawal, Ankur Samanta, Shervin Ghasemlou, Boris Vidolov, Jalaj Bhandari, Kavosh Asadi, Daniel Jiang, Aditya Modi*. [[Paper]](https://arxiv.org/abs/2607.19313v2)
- **Demystifying Reinforcement Learning Post-Training of Language Models** <2026-08-28>  
  *Donovan Clay, Saket Gollapudi, Sankar Harilal, Min Jang, Jacob Morrison, Sewoong Oh, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2608.24949v2)
- **ERR+: Sequential Entropy Resolution for Efficient and Decisive LLM Reasoning** <2026-08-28>  
  *Xin Jiang, Minhao Wang, Wen Wu, Zhentao Xie, Shangheng Du, Jinxin Shi, Jiabao Zhao*. [[Paper]](https://arxiv.org/abs/2608.28771v1)
- **Program Learning with Verifiable Rewards: Symbolic Backpropagation for Post-Training LLMs** <2026-08-28>  
  *Vishvesh Bhat*. [[Paper]](https://arxiv.org/abs/2608.28421v1)
- **On-policy Distillation with Verifiable Reward** <2026-08-28>  
  *Wenze Lin, Jiale Zhao, Xitai Jiang, Songde Rao, Yining Li, Shenzhi Wang, Bingxiang He, Gao Huang*. [[Paper]](https://arxiv.org/abs/2608.24696v2)
- **Boosting LLM Exploration via Weak-Model Guidance in RLVR** <2026-08-27>  
  *Xingyu Shen, Huishuai Zhang, Peng Li, Yinchun Wang, Dongyan Zhao*. [[Paper]](https://arxiv.org/abs/2608.27420v1)
- **Consolidating RLVR Capabilities Across Domains: A Deep Dive into Fusion Paradigms** <2026-08-27>  
  *Siye Wu, Kai Yang, Yuchen Cai, Xin Xu, Peng-Yuan Wang, Jiaxuan Wang, Jiashun Liu, Jiafei Lyu, Yangkun Chen, Saiyong Yang, Yanghua Xiao*. [[Paper]](https://arxiv.org/abs/2608.27409v1)
- **Performance Foundations of Parallel & Distributed Reasoning Language Models** <2026-08-27>  
  *Maciej Besta, Leonard Schmidt, Lara Nonino, Robert Gerstenberger, Pierre Pang, Patrik Okanovic, Ales Kubicek, Tiancheng Chen, Baraq Lipshitz, Torsten Hoefler*. [[Paper]](https://arxiv.org/abs/2608.27046v1)
- **From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning** <2026-08-27>  
  *Yuzhen Huang, Weihao Zeng, Xingshan Zeng, Qi Zhu, Junxian He*. [[Paper]](https://arxiv.org/abs/2505.22203v3)
- **RePolicy: Reinforcement Learning for Safety-Policy Invocation in Agent Safeguards** <2026-08-27>  
  *Houcheng Jiang, Boxuan Zhang, Qiyong Zhong, Junfeng Fang, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2608.24275v2)
- **Robust Code RL via Faulty-Code-Driven Test case Synthesis and Dense Reward Shaping** <2026-08-27>  
  *Yiwen Zhang, Xiaodong Yan, Zhenyu Huang, Deng Zhao, Liang Jiang, Qing Cui, Zujie Wen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2608.24135v2)
- **Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning** <2026-08-26>  
  *Yunxin Sun, Abulhair Saparov*. [[Paper]](https://arxiv.org/abs/2509.03345v3)
- **VBVR-Pro: A Scalable and Verifiable Suite for Native Visual Reasoning** <2026-08-26>  
  *Junxiang Xu, Ruisi Wang, Fanyi Pu, Maijunxian Wang, Ran Ji, Tongxi Zhou, Chenyang Gu, Jing Zuo, Hongcan Xiao, Yimeng Geng, Wanqi Yin, Wei Chen, Oscar Qian, Zhengan Yan, Ziqi Huang, Haiwen Diao, Liang Pan, Bo Li, Xiangyu Fan, Dezhi Luo, Fengyuan Yu, Zehong Zhao, Qingying Gao, Tinghui Zhu, Yilan Zhang, Jingqi Tong, Pinyuan Feng, Zhengze Jiang, Letian Wang, Ziyu Guo, Renrui Zhang, Jieneng Chen, Sonia Joseph, Constantin Venhoff, Saman Motamed, Mengyue Yang, Chandra Sripada, Alan Yuille, Philip Torr, Lvmin Zhang, Vikash Kumar, Daniel Khashabi, Nikolaus Kriegeskorte, Raphaël Millière, Vincent C. Müller, Anyi Rao, Quan Wang, Ziwei Liu, Dahua Lin, Lei Yang, Hokin Deng, Zhongang Cai*. [[Paper]](https://arxiv.org/abs/2608.26105v1)
- **AutoVerifier: Residual-Guided Non-Parametric Optimization for Reference-Based Answer Verification** <2026-08-26>  
  *Zebei Zhao, Zhihao Shi, Minqi Shi*. [[Paper]](https://arxiv.org/abs/2608.25637v1)
- **Boosting Reasoning in Large Multimodal Models via Activation Replay** <2026-08-26>  
  *Yun Xing, Xiaobin Hu, Qingdong He, Jiangning Zhang, Shuicheng Yan, Shijian Lu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2511.19972v4)
- **Pigeonholing: how bad prompts hurt models, causing collapse and mistakes** <2026-08-26>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v3)
- **Where vs What: Decomposing Structural and Content Failures in LLM-Generated Structured Outputs** <2026-08-26>  
  *Yiwei Zhang, Chengke Wu, Li Wang, Jianqiang Li*. [[Paper]](https://arxiv.org/abs/2608.25358v1)
- **Program Learning with Verifiable Rewards: Symbolic Backpropagation for Post-Training LLMs** <2026-08-28>  
  *Vishvesh Bhat*. [[Paper]](https://arxiv.org/abs/2608.28421v1)
- **On-policy Distillation with Verifiable Reward** <2026-08-28>  
  *Wenze Lin, Jiale Zhao, Xitai Jiang, Songde Rao, Yining Li, Shenzhi Wang, Bingxiang He, Gao Huang*. [[Paper]](https://arxiv.org/abs/2608.24696v2)
- **Boosting LLM Exploration via Weak-Model Guidance in RLVR** <2026-08-27>  
  *Xingyu Shen, Huishuai Zhang, Peng Li, Yinchun Wang, Dongyan Zhao*. [[Paper]](https://arxiv.org/abs/2608.27420v1)
- **Consolidating RLVR Capabilities Across Domains: A Deep Dive into Fusion Paradigms** <2026-08-27>  
  *Siye Wu, Kai Yang, Yuchen Cai, Xin Xu, Peng-Yuan Wang, Jiaxuan Wang, Jiashun Liu, Jiafei Lyu, Yangkun Chen, Saiyong Yang, Yanghua Xiao*. [[Paper]](https://arxiv.org/abs/2608.27409v1)
- **Performance Foundations of Parallel & Distributed Reasoning Language Models** <2026-08-27>  
  *Maciej Besta, Leonard Schmidt, Lara Nonino, Robert Gerstenberger, Pierre Pang, Patrik Okanovic, Ales Kubicek, Tiancheng Chen, Baraq Lipshitz, Torsten Hoefler*. [[Paper]](https://arxiv.org/abs/2608.27046v1)
- **From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning** <2026-08-27>  
  *Yuzhen Huang, Weihao Zeng, Xingshan Zeng, Qi Zhu, Junxian He*. [[Paper]](https://arxiv.org/abs/2505.22203v3)
- **RePolicy: Reinforcement Learning for Safety-Policy Invocation in Agent Safeguards** <2026-08-27>  
  *Houcheng Jiang, Boxuan Zhang, Qiyong Zhong, Junfeng Fang, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2608.24275v2)
- **Robust Code RL via Faulty-Code-Driven Test case Synthesis and Dense Reward Shaping** <2026-08-27>  
  *Yiwen Zhang, Xiaodong Yan, Zhenyu Huang, Deng Zhao, Liang Jiang, Qing Cui, Zujie Wen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2608.24135v2)
- **Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning** <2026-08-26>  
  *Yunxin Sun, Abulhair Saparov*. [[Paper]](https://arxiv.org/abs/2509.03345v3)
- **VBVR-Pro: A Scalable and Verifiable Suite for Native Visual Reasoning** <2026-08-26>  
  *Junxiang Xu, Ruisi Wang, Fanyi Pu, Maijunxian Wang, Ran Ji, Tongxi Zhou, Chenyang Gu, Jing Zuo, Hongcan Xiao, Yimeng Geng, Wanqi Yin, Wei Chen, Oscar Qian, Zhengan Yan, Ziqi Huang, Haiwen Diao, Liang Pan, Bo Li, Xiangyu Fan, Dezhi Luo, Fengyuan Yu, Zehong Zhao, Qingying Gao, Tinghui Zhu, Yilan Zhang, Jingqi Tong, Pinyuan Feng, Zhengze Jiang, Letian Wang, Ziyu Guo, Renrui Zhang, Jieneng Chen, Sonia Joseph, Constantin Venhoff, Saman Motamed, Mengyue Yang, Chandra Sripada, Alan Yuille, Philip Torr, Lvmin Zhang, Vikash Kumar, Daniel Khashabi, Nikolaus Kriegeskorte, Raphaël Millière, Vincent C. Müller, Anyi Rao, Quan Wang, Ziwei Liu, Dahua Lin, Lei Yang, Hokin Deng, Zhongang Cai*. [[Paper]](https://arxiv.org/abs/2608.26105v1)
- **AutoVerifier: Residual-Guided Non-Parametric Optimization for Reference-Based Answer Verification** <2026-08-26>  
  *Zebei Zhao, Zhihao Shi, Minqi Shi*. [[Paper]](https://arxiv.org/abs/2608.25637v1)
- **Boosting Reasoning in Large Multimodal Models via Activation Replay** <2026-08-26>  
  *Yun Xing, Xiaobin Hu, Qingdong He, Jiangning Zhang, Shuicheng Yan, Shijian Lu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2511.19972v4)
- **Pigeonholing: how bad prompts hurt models, causing collapse and mistakes** <2026-08-26>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v3)
- **Where vs What: Decomposing Structural and Content Failures in LLM-Generated Structured Outputs** <2026-08-26>  
  *Yiwei Zhang, Chengke Wu, Li Wang, Jianqiang Li*. [[Paper]](https://arxiv.org/abs/2608.25358v1)
- **Reinforcement Learning on Benign Facts Amplifies Leakage of Memorized Private Data** <2026-08-25>  
  *Renfei Zhang, Niloofar Mireshghallah*. [[Paper]](https://arxiv.org/abs/2608.21727v2)
- **Privileged Likelihood Is Not Automatically Value: Three Checks for Token Credit in On-Policy Self-Distillation** <2026-08-25>  
  *Xuan-Phi Nguyen, Zeyu Leo Liu, Yang Li, Shrey Pandit, Yiran Zhao, Anurag Koul, Shafiq Joty*. [[Paper]](https://arxiv.org/abs/2608.09263v2)
- **FARCA: Fact-Aligned Reliability-Aware Credit Assignment for Reinforcement Learning with Factual Supervision** <2026-08-25>  
  *Qiming Xie, Wenjie Zheng, Xiangqing Shen, Rui Xia*. [[Paper]](https://arxiv.org/abs/2608.24350v1)
- **Contrastive Branch Policy Optimization** <2026-08-25>  
  *Ying Wang, Changlin Qiu, Bang Lin, Linbo Jin, Wen Jiang, Zhe Sun, Jingli Yang*. [[Paper]](https://arxiv.org/abs/2608.24300v1)
- **Demystifying Reinforcement Learning Post-Training of Language Models** <2026-08-24>  
  *Donovan Clay, Saket Gollapudi, Sankar Harilal, Min Jang, Jacob Morrison, Sewoong Oh, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2608.24949v1)
- **Is Next-Chunk Reasoning RL Really Better than SFT? Revisiting Training Strategies under no-CoT Data** <2026-08-24>  
  *Yinhao Tang, Youqing Fang, Yanan Sun, Jiangning Liu, Ziyi Wang, Xun Zhao, Weiming Zhang, Bin Liu, Kuikun Liu, Wenwei Zhang, Kai Chen*. [[Paper]](https://arxiv.org/abs/2608.23256v1)
- **AdaR: A Framework for Equipping LLMs with Adaptive Reasoning** <2026-08-24>  
  *Zhejian Lai, Xiang Geng, Zhijun Wang, Yang Bai, Jiahuan Li, Rongxiang Weng, Jingang Wang, Xuezhi Cao, Xunliang Cai, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2510.04617v3)
- **Detecting and Suppressing Reward Hacking with Gradient Fingerprints** <2026-08-23>  
  *Songtao Wang, Quang Hieu Pham, Fangcong Yin, Xinpeng Wang, Jocelyn Qiaochu Chen, Greg Durrett, Xi Ye*. [[Paper]](https://arxiv.org/abs/2604.16242v2)
- **TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning** <2026-08-23>  
  *Heming Zou, Qi Wang, Yun Qu, Yuhang Jiang, Lizhou Cai, Yixiu Mao, Ru Peng, Xin Xu, Weijie Liu, Kai Yang, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2606.11119v2)
- **VisionCoach: Reinforcing Grounded Video Reasoning via Visual-Perception Prompting** <2026-08-22>  
  *Daeun Lee, Shoubin Yu, Yue Zhang, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2603.14659v2)
- **Enhancing LLM Metacognition via Cognitive Pairwise Training** <2026-08-22>  
  *Weitao Li, Hao Zhou, Xuanyu Lei, Fandong Meng, Yuanhang Liu, Jingyi Ren, Ante Wang, Xiaolong Wang, Yuanchi Zhang, Fuwen Luo, Guangwen Yang, Lin Gan, Weizhi Ma, Yang Liu*. [[Paper]](https://arxiv.org/abs/2606.00869v2)
- **Revisiting Reinforcement Learning with Verifiable Rewards from a Contrastive Perspective** <2026-08-22>  
  *Feng Zhang, Xinhong Ma, Ziqiang Dong, Xi Leng, Jianfei Zhao, Xin Sun, Yang Yang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2605.12969v4)
- **The Chase Is the Curriculum, the Capture Anchors the Credit: Pursuit-Evasion Self-Play for Zero-Data LLM Reasoning** <2026-08-22>  
  *Jing Yu, Shengchao Chen, Yiyun Tan*. [[Paper]](https://arxiv.org/abs/2608.21871v1)
- **Beyond Success and Failure: Length-Aware Contrastive Learning for GUI Agents** <2026-08-22>  
  *Chengyang Gu, Le Zhang, Jingbo Zhou, Yize Chen, Yu Shi, Siqi Bao, Zheng-Fan Wu, Hua Wu, Hui Xiong*. [[Paper]](https://arxiv.org/abs/2608.21830v1)
- **Perturb the Thought, Not the Pixels: Latent-Space Rollout Diversification for Reinforcement Learning of Vision-Language Models** <2026-08-21>  
  *Michael Jerge, Joseph Pelczar, Justin Downes*. [[Paper]](https://arxiv.org/abs/2608.21595v1)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-08-21>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v4)
- **Human-Level Text-to-SQL via Reinforcement Learning on Verified Data, Without Pipeline Engineering** <2026-08-21>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v4)
- **Mint-Agent: Introducing Finance-Native Agentic Foundation Models** <2026-08-21>  
  *Mint-Agent Team, Kun Wang, Gavin Zhang, Yaze Geng, Lei Tang, Yaoyang Yi, Zonghan Wu, Yifan Hu, Qingsong Wen, Yilei Shao*. [[Paper]](https://arxiv.org/abs/2608.16386v2)
- **VISD: Enhancing Video Reasoning via Structured Self-Distillation** <2026-08-20>  
  *Hao Lin, Kunyang Lv, Xu Jiang, Jingqi Tian, Zhongjing Du, Jiayu Ding, Qiaoman Zhang, Hongbo Jin*. [[Paper]](https://arxiv.org/abs/2605.06094v5)
- **Continual Reasoning Gym: Diagnosing and Harnessing Shared Reasoning in Continual RLVR** <2026-08-20>  
  *Lirui Luo, Guoxi Zhang, Hongming Xu, Rongqing Li, Cong Fang, Lifeng Fan*. [[Paper]](https://arxiv.org/abs/2608.18574v2)
- **Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning** <2026-08-19>  
  *Minjae Oh, Yunho Choi, Dongmin Choi, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2509.19893v3)
- **Co-RL: Unsupervised Reasoning Emerges from Diverse Cohort in Multi-agent RL** <2026-08-19>  
  *Yunhao Yang, Yuexin Bian, Yunjie Tian, Di Fu, Tianjin Huang, Yuanyuan Shi, Ziang Xiao, Nuno Vasconcelos, Yijiang Li*. [[Paper]](https://arxiv.org/abs/2608.17253v2)
- **Efficient RLVR Scheduling via Graph-Structured Online Difficulty Estimation** <2026-08-18>  
  *Zhizhao Liu, Zhiliang Tian, Xi Wang, Zhihua Wen, Yihang Xiong, Zhiquan Lai, Dongsheng Li*. [[Paper]](https://arxiv.org/abs/2608.17941v1)
- **Debate Training Reduces Reward Hacking in RLAIF** <2026-08-18>  
  *Zachary Kenton, Lili Janzer, Rory Greig, Tian Huey Teh, Kirill Tyshchuk, Jonah Brown-Cohen, Harri Edwards, Senthooran Rajamanoharan, Noah Y. Siegel, Natasha Jaques, Rohin Shah*. [[Paper]](https://arxiv.org/abs/2608.17776v1)
- **Thinking in a Low-Resource Language: What SFT Builds, What RL Fixes, What Accuracy Cannot See** <2026-08-18>  
  *Ayoub Kirouane, Christos Petrocheilos*. [[Paper]](https://arxiv.org/abs/2608.17744v1)
- **SignalReasoner: Assessing the Upper Bound of 3B Models for Signal Mathematical Reasoning** <2026-08-18>  
  *Guozheng Sun*. [[Paper]](https://arxiv.org/abs/2608.17301v1)
- **Annealed Softmax Greedy in Many-Armed Bayesian Bandits** <2026-08-17>  
  *William Overman, Mohsen Bayati*. [[Paper]](https://arxiv.org/abs/2605.31034v3)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-08-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v4)
- **Delay, Plateau, or Collapse: Evaluating the Impact of Systematic Verification Error on RLVR** <2026-08-17>  
  *Kazuki Egashira, Mark Vero, Jasper Dekoninck, Florian E. Dorner, Robin Staab, Martin Vechev*. [[Paper]](https://arxiv.org/abs/2605.02909v2)
- **StreamOPD: A Post-Training Recipe with Spatio-Temporal Cue Gating for Streaming Video Understanding** <2026-08-17>  
  *Keming Wu, Baoyi Wang, Kaichen Zhang, Xiang An, Zuhao Yang, Sudong Wang, Haowei Zhu, Tingxuan Huang, Hongcheng Gao, Bin Wang*. [[Paper]](https://arxiv.org/abs/2608.16320v1)
- **TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation** <2026-08-17>  
  *Xiaoan Liu, Lichen Ma, Zipeng Guo, Yu He, Xiaoyan Su, Shaojie Guo, Hao Yang, Jingling Fu, Xiaolong Fu, Zhen Chen, Yu Guo, Fei Wang, Xinyi Liu, Yongjun Zhang, Ke Zhang, Junshi Huang*. [[Paper]](https://arxiv.org/abs/2608.16284v1)
- **Language Models that Think, Chat Better** <2026-08-16>  
  *Adithya Bhaskar, Xi Ye, Danqi Chen*. [[Paper]](https://arxiv.org/abs/2509.20357v2)
- **SAPO: Step-Aligned Policy Optimization for Reasoning-Based Generative Recommendation** <2026-08-15>  
  *Zaiyi Zheng, Liang Wu, Guanghui Min, Yaochen Zhu, Liangjie Hong, Chen Chen, Jundong Li*. [[Paper]](https://arxiv.org/abs/2605.17648v2)
- **Improving Generalization Robustness of Multimodal RLVR** <2026-08-14>  
  *Pengfei Zhou, Zhiwei Tang, Xiaopeng Peng, Chenrui Zhou, Lama Moukheiber, Yixing Ma, Bin Xu, Jiajun Song, Zhenglin Wan, Wangbo Zhao, Jiasheng Tang, Bohan Zhuang, Fan Wang, Yang You*. [[Paper]](https://arxiv.org/abs/2608.08802v2)
- **Envs-FORGE: Frontier-Optimized Reward-Grounded Environment Synthesis for Agent RL** <2026-08-14>  
  *Xiaojun Wu, Cehao Yang, Honghao Liu, Xueyuan Lin, Zhichao Shi, Hao Zhou, Xuhui Jiang, Chengjin Xu, Jia Li, Jian Guo*. [[Paper]](https://arxiv.org/abs/2608.14312v1)
- **ActFER: Agentic Facial Expression Recognition via Active Tool-Augmented Visual Reasoning** <2026-08-14>  
  *Shifeng Liu, Zhengye Zhang, Sirui Zhao, Xinglong Mao, Zhehan Kan, Zhixiang Wei, Shiwei Wu, Chaoyou Fu, Tong Xu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.08990v2)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-08-21>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v4)
- **Human-Level Text-to-SQL via Reinforcement Learning on Verified Data, Without Pipeline Engineering** <2026-08-21>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v4)
- **Mint-Agent: Introducing Finance-Native Agentic Foundation Models** <2026-08-21>  
  *Mint-Agent Team, Kun Wang, Gavin Zhang, Yaze Geng, Lei Tang, Yaoyang Yi, Zonghan Wu, Yifan Hu, Qingsong Wen, Yilei Shao*. [[Paper]](https://arxiv.org/abs/2608.16386v2)
- **VISD: Enhancing Video Reasoning via Structured Self-Distillation** <2026-08-20>  
  *Hao Lin, Kunyang Lv, Xu Jiang, Jingqi Tian, Zhongjing Du, Jiayu Ding, Qiaoman Zhang, Hongbo Jin*. [[Paper]](https://arxiv.org/abs/2605.06094v5)
- **Continual Reasoning Gym: Diagnosing and Harnessing Shared Reasoning in Continual RLVR** <2026-08-20>  
  *Lirui Luo, Guoxi Zhang, Hongming Xu, Rongqing Li, Cong Fang, Lifeng Fan*. [[Paper]](https://arxiv.org/abs/2608.18574v2)
- **Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning** <2026-08-19>  
  *Minjae Oh, Yunho Choi, Dongmin Choi, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2509.19893v3)
- **Co-RL: Unsupervised Reasoning Emerges from Diverse Cohort in Multi-agent RL** <2026-08-19>  
  *Yunhao Yang, Yuexin Bian, Yunjie Tian, Di Fu, Tianjin Huang, Yuanyuan Shi, Ziang Xiao, Nuno Vasconcelos, Yijiang Li*. [[Paper]](https://arxiv.org/abs/2608.17253v2)
- **Efficient RLVR Scheduling via Graph-Structured Online Difficulty Estimation** <2026-08-18>  
  *Zhizhao Liu, Zhiliang Tian, Xi Wang, Zhihua Wen, Yihang Xiong, Zhiquan Lai, Dongsheng Li*. [[Paper]](https://arxiv.org/abs/2608.17941v1)
- **Debate Training Reduces Reward Hacking in RLAIF** <2026-08-18>  
  *Zachary Kenton, Lili Janzer, Rory Greig, Tian Huey Teh, Kirill Tyshchuk, Jonah Brown-Cohen, Harri Edwards, Senthooran Rajamanoharan, Noah Y. Siegel, Natasha Jaques, Rohin Shah*. [[Paper]](https://arxiv.org/abs/2608.17776v1)
- **Thinking in a Low-Resource Language: What SFT Builds, What RL Fixes, What Accuracy Cannot See** <2026-08-18>  
  *Ayoub Kirouane, Christos Petrocheilos*. [[Paper]](https://arxiv.org/abs/2608.17744v1)
- **SignalReasoner: Assessing the Upper Bound of 3B Models for Signal Mathematical Reasoning** <2026-08-18>  
  *Guozheng Sun*. [[Paper]](https://arxiv.org/abs/2608.17301v1)
- **Annealed Softmax Greedy in Many-Armed Bayesian Bandits** <2026-08-17>  
  *William Overman, Mohsen Bayati*. [[Paper]](https://arxiv.org/abs/2605.31034v3)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-08-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v4)
- **Delay, Plateau, or Collapse: Evaluating the Impact of Systematic Verification Error on RLVR** <2026-08-17>  
  *Kazuki Egashira, Mark Vero, Jasper Dekoninck, Florian E. Dorner, Robin Staab, Martin Vechev*. [[Paper]](https://arxiv.org/abs/2605.02909v2)
- **StreamOPD: A Post-Training Recipe with Spatio-Temporal Cue Gating for Streaming Video Understanding** <2026-08-17>  
  *Keming Wu, Baoyi Wang, Kaichen Zhang, Xiang An, Zuhao Yang, Sudong Wang, Haowei Zhu, Tingxuan Huang, Hongcheng Gao, Bin Wang*. [[Paper]](https://arxiv.org/abs/2608.16320v1)
- **TransAnyText: Translating Arbitrary Text in E-commerce Images via Structured Visual Generation** <2026-08-17>  
  *Xiaoan Liu, Lichen Ma, Zipeng Guo, Yu He, Xiaoyan Su, Shaojie Guo, Hao Yang, Jingling Fu, Xiaolong Fu, Zhen Chen, Yu Guo, Fei Wang, Xinyi Liu, Yongjun Zhang, Ke Zhang, Junshi Huang*. [[Paper]](https://arxiv.org/abs/2608.16284v1)
- **Language Models that Think, Chat Better** <2026-08-16>  
  *Adithya Bhaskar, Xi Ye, Danqi Chen*. [[Paper]](https://arxiv.org/abs/2509.20357v2)
- **SAPO: Step-Aligned Policy Optimization for Reasoning-Based Generative Recommendation** <2026-08-15>  
  *Zaiyi Zheng, Liang Wu, Guanghui Min, Yaochen Zhu, Liangjie Hong, Chen Chen, Jundong Li*. [[Paper]](https://arxiv.org/abs/2605.17648v2)
- **Improving Generalization Robustness of Multimodal RLVR** <2026-08-14>  
  *Pengfei Zhou, Zhiwei Tang, Xiaopeng Peng, Chenrui Zhou, Lama Moukheiber, Yixing Ma, Bin Xu, Jiajun Song, Zhenglin Wan, Wangbo Zhao, Jiasheng Tang, Bohan Zhuang, Fan Wang, Yang You*. [[Paper]](https://arxiv.org/abs/2608.08802v2)
- **Envs-FORGE: Frontier-Optimized Reward-Grounded Environment Synthesis for Agent RL** <2026-08-14>  
  *Xiaojun Wu, Cehao Yang, Honghao Liu, Xueyuan Lin, Zhichao Shi, Hao Zhou, Xuhui Jiang, Chengjin Xu, Jia Li, Jian Guo*. [[Paper]](https://arxiv.org/abs/2608.14312v1)
- **ActFER: Agentic Facial Expression Recognition via Active Tool-Augmented Visual Reasoning** <2026-08-14>  
  *Shifeng Liu, Zhengye Zhang, Sirui Zhao, Xinglong Mao, Zhehan Kan, Zhixiang Wei, Shiwei Wu, Chaoyou Fu, Tong Xu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.08990v2)
- **GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings** <2026-08-13>  
  *Konstantin Dobler, Federico Scozzafava, Jonathan Janke, Mohamed Ali, Simon Lehnerer*. [[Paper]](https://arxiv.org/abs/2608.13698v1)
- **PAIR: Pairwise-Aware Inclusion Reweighting for Adaptive Rollout Allocation in RLVR** <2026-08-13>  
  *Pixel Nomand, Elena Voss, Marcus Hale, Sofia Reyes*. [[Paper]](https://arxiv.org/abs/2608.11368v2)
- **Teach the Magnitude, Not the Direction: Verifier-Bounded Credit Assignment for Multi-Turn Multi-step LLM Agents** <2026-08-13>  
  *Zechuan Wang, Siyuan Lu, Hongxuan Zhang, Linjian Mo, Chenyi Zhuang, Leilei Gan*. [[Paper]](https://arxiv.org/abs/2608.13179v1)
- **CityRiSE: Reasoning Urban Socio-Economic Status in Large Vision-Language Models via Reinforcement Learning** <2026-08-13>  
  *Tianhui Liu, Hetian Pang, Xin Zhang, Jie Feng, Pan Hui, Yong Li*. [[Paper]](https://arxiv.org/abs/2510.22282v2)
- **Latent On-Policy Self-Distillation** <2026-08-13>  
  *Guibin Zhang, Jiayang Lyu, Ran Sun, Xinlei Yu, Haoyu Zhao, Qibing Ren, Shuicheng Yan*. [[Paper]](https://arxiv.org/abs/2608.13040v1)
- **Omni-Persona: Systematic Benchmarking and Improving Omnimodal Personalization** <2026-08-12>  
  *Yeongtak Oh, Dongwook Lee, Sangkwon Park, Heeseung Kim, Sungroh Yoon*. [[Paper]](https://arxiv.org/abs/2605.09996v2)
- **Scheduling Mixed RL Rollouts Beyond Prefix Locality** <2026-08-11>  
  *Zetao Hong, Song Yuan, Yuanhao Ding, Yibo Zhu, Daxin Jiang, Zhibin Wang, Chen Tian*. [[Paper]](https://arxiv.org/abs/2608.11152v1)
- **ConRub-Med: Reinforcement Learning with Consensus Rubrics for Open-Ended Medical Question Answering** <2026-08-11>  
  *Taojie Zhu, Yuan Xia, Tao Sun, Yizhi Wang, Yan Chen, Qunshan He, Tian Guan, Jian Wang, Jinjie Gu, Junwei Liu, Yonghong He*. [[Paper]](https://arxiv.org/abs/2608.10996v1)
- **CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG** <2026-08-11>  
  *Jianghan Shen, Siqi Luo, Xinyu Cheng, Jing Xiong, Yue Li, Jiyao Liu, Jiashi Lin, Yirong Chen, Junjun He*. [[Paper]](https://arxiv.org/abs/2605.11611v3)
- **StructReward: Efficient Structured Process Rewards for Self-Correcting Multimodal Reasoning** <2026-08-11>  
  *Yifan Li, Ruxin Sun, Tongzhou Zhao*. [[Paper]](https://arxiv.org/abs/2608.08326v2)
- **Reinforcement Learning-based Semi-supervised Knowledge Distillation with LLM-as-a-Judge** <2026-08-11>  
  *Yiyang Shen, Lifu Tu, Weiran Wang*. [[Paper]](https://arxiv.org/abs/2604.02621v2)
- **Efficient Reinforcement Learning for Long-Horizon Tool-Use Agentic Tasks** <2026-08-11>  
  *Zelei Cheng, Amritansh Mishra, Sambit Sahu, William Campbell*. [[Paper]](https://arxiv.org/abs/2608.10357v1)
- **Distill Skills into Weights, Not Prompts: Abstract Skills as Privileged Signals for On-Policy Self-Distillation** <2026-08-10>  
  *Yubo Jiang, Fengying Xie, Zhiguo Jiang, Haopeng Zhang*. [[Paper]](https://arxiv.org/abs/2608.09826v1)
- **Parameter Exploration for RLVR via Variational Learning** <2026-08-10>  
  *Vatsal Venkatkrishna, Nico Daheim, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2608.09805v1)
- **SoftmaxGRPO: Learning to Reason using Softmax Advantage Group Estimation** <2026-08-10>  
  *Jefferson Hernandez, Jaywon Koo, Zilin Xiao, Chen Wei, Vicente Ordonez*. [[Paper]](https://arxiv.org/abs/2608.09271v1)
- **R3S: Refining and Recovering Reinforcement Signals for Multilingual Understanding and Reasoning** <2026-08-10>  
  *Junxiao Liu, Zhijun Wang, Yixiao Li, Zhejian Lai, Liqian Huang, Xin Huang, Xue Han, Junlan Feng, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2602.05940v2)
- **LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing** <2026-08-09>  
  *Juncheng Dong, Ding Tong, Ishan Gupta, Yuyan Wang*. [[Paper]](https://arxiv.org/abs/2608.08889v1)
- **MedCalc-R1: Knowledge-Guided Reward Framework for Medical Mathematical Reasoning** <2026-08-09>  
  *Haotian Wang, Lian Yan, Xingzhi Yao, Fanshu Meng, Ye He, Jingchi Jiang, Yi Guan*. [[Paper]](https://arxiv.org/abs/2608.08623v1)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-08-09>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v2)
- **DiDPO: Diff-in-Diff Policy Optimization for Coding Agent Training** <2026-08-07>  
  *Xucong Wang, Zhe Zhao, Liheng Yu, Di Wu, Xiaofeng Cao, Pengkun Wang*. [[Paper]](https://arxiv.org/abs/2608.07147v1)
- **Symbolic Graphics Programming with Large Language Models** <2026-08-07>  
  *Yamei Chen, Haoquan Zhang, Yangyi Huang, Zeju Qiu, Kaipeng Zhang, Yandong Wen, Weiyang Liu*. [[Paper]](https://arxiv.org/abs/2509.05208v2)
- **Retrieval-Constrained Policy Optimization for Attack Technique Extraction from Cyber Threat Intelligence** <2026-08-07>  
  *Jiayun Zhang, Junshen Xu, Zejun Xie, Yi Fan*. [[Paper]](https://arxiv.org/abs/2608.06778v1)
- **DASH: Divergence-Adaptive Supervision Horizons for On-Policy Self-Distillation of Reasoning Models** <2026-08-07>  
  *ZhiYan Hou, Xinyu Tang, Hongyan An, Jianjin Zhang, Weizhen Wang, Yunyun Han, Gengsheng Li, Xiangzhao Hao, Haiyun Guo, Wenbin Hu, Jinqiao Wang, Yafeng Deng*. [[Paper]](https://arxiv.org/abs/2608.06243v2)
- **Capek 0.5: An Execution-Centric Vision-Language Model for Embodied Intelligence** <2026-08-07>  
  *Ying Chen, Weizhen Li, Zhe Hu, Zhenjiang Li, Rui Jiang, Zhifeng Gu, Lihuang Fang, Jiangping Liu, Lei Yi, Jie Chen*. [[Paper]](https://arxiv.org/abs/2608.06756v1)
- **IB-RL: Isolated Bilateral Reinforcement Learning for Strategic Dialogue Agents** <2026-08-07>  
  *Senhao Wang, Chenghao Cai, Haitao Hu, Mingxing Huang, Xingguang Wang, Wenhao Li, Zecheng Lin*. [[Paper]](https://arxiv.org/abs/2608.06735v1)
- **AgentOPSD: Recursive Self-Distillation for Agentic Reinforcement Learning** <2026-08-06>  
  *Zi-Han Wang, Zhengxi Lu, Zhiyuan Yao, Jinyang Wu, Jie Wu, Zhengzhou Cai, Yueqing Sun, Ziang Ye, Linji Hao, Qi Gu, Xunliang Cai, Yongliang Shen, Yujiu Yang*. [[Paper]](https://arxiv.org/abs/2608.05987v1)
- **Correct Answers from Sound Reasoning: Verifiable Process Supervision for Language Models** <2026-08-05>  
  *Kyuyoung Kim, Kevin Wang, Yunfei Xie, Peiyang Xu, Peiyao Sheng, Chen Wei, Zhangyang Wang, Jinwoo Shin, Pramod Viswanath, Sewoong Oh*. [[Paper]](https://arxiv.org/abs/2605.12519v2)
- **Privileged, but Biased: How PI-Conditioned Teachers Break Self-Distillation** <2026-08-05>  
  *Sarthak Harne, Chinmay Karkar, Yash Pandya, Ahmed Awadallah, Akshay Nambi*. [[Paper]](https://arxiv.org/abs/2608.04794v1)
- **When Correct Solutions Repeat: Rarity-Aware Credit Redistribution for GRPO** <2026-08-05>  
  *Zhe Cao, Miaowen Wen, Fangjiong Chen*. [[Paper]](https://arxiv.org/abs/2608.03467v2)
- **Improving Generalization Robustness of Multimodal RLVR** <2026-08-14>  
  *Pengfei Zhou, Zhiwei Tang, Xiaopeng Peng, Chenrui Zhou, Lama Moukheiber, Yixing Ma, Bin Xu, Jiajun Song, Zhenglin Wan, Wangbo Zhao, Jiasheng Tang, Bohan Zhuang, Fan Wang, Yang You*. [[Paper]](https://arxiv.org/abs/2608.08802v2)
- **Envs-FORGE: Frontier-Optimized Reward-Grounded Environment Synthesis for Agent RL** <2026-08-14>  
  *Xiaojun Wu, Cehao Yang, Honghao Liu, Xueyuan Lin, Zhichao Shi, Hao Zhou, Xuhui Jiang, Chengjin Xu, Jia Li, Jian Guo*. [[Paper]](https://arxiv.org/abs/2608.14312v1)
- **ActFER: Agentic Facial Expression Recognition via Active Tool-Augmented Visual Reasoning** <2026-08-14>  
  *Shifeng Liu, Zhengye Zhang, Sirui Zhao, Xinglong Mao, Zhehan Kan, Zhixiang Wei, Shiwei Wu, Chaoyou Fu, Tong Xu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.08990v2)
- **GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings** <2026-08-13>  
  *Konstantin Dobler, Federico Scozzafava, Jonathan Janke, Mohamed Ali, Simon Lehnerer*. [[Paper]](https://arxiv.org/abs/2608.13698v1)
- **PAIR: Pairwise-Aware Inclusion Reweighting for Adaptive Rollout Allocation in RLVR** <2026-08-13>  
  *Pixel Nomand, Elena Voss, Marcus Hale, Sofia Reyes*. [[Paper]](https://arxiv.org/abs/2608.11368v2)
- **Teach the Magnitude, Not the Direction: Verifier-Bounded Credit Assignment for Multi-Turn Multi-step LLM Agents** <2026-08-13>  
  *Zechuan Wang, Siyuan Lu, Hongxuan Zhang, Linjian Mo, Chenyi Zhuang, Leilei Gan*. [[Paper]](https://arxiv.org/abs/2608.13179v1)
- **Annealed Softmax Greedy in Many-Armed Bayesian Bandits** <2026-08-13>  
  *William Overman, Mohsen Bayati*. [[Paper]](https://arxiv.org/abs/2605.31034v2)
- **CityRiSE: Reasoning Urban Socio-Economic Status in Large Vision-Language Models via Reinforcement Learning** <2026-08-13>  
  *Tianhui Liu, Hetian Pang, Xin Zhang, Jie Feng, Pan Hui, Yong Li*. [[Paper]](https://arxiv.org/abs/2510.22282v2)
- **Latent On-Policy Self-Distillation** <2026-08-13>  
  *Guibin Zhang, Jiayang Lyu, Ran Sun, Xinlei Yu, Haoyu Zhao, Qibing Ren, Shuicheng Yan*. [[Paper]](https://arxiv.org/abs/2608.13040v1)
- **Omni-Persona: Systematic Benchmarking and Improving Omnimodal Personalization** <2026-08-12>  
  *Yeongtak Oh, Dongwook Lee, Sangkwon Park, Heeseung Kim, Sungroh Yoon*. [[Paper]](https://arxiv.org/abs/2605.09996v2)
- **Scheduling Mixed RL Rollouts Beyond Prefix Locality** <2026-08-11>  
  *Zetao Hong, Song Yuan, Yuanhao Ding, Yibo Zhu, Daxin Jiang, Zhibin Wang, Chen Tian*. [[Paper]](https://arxiv.org/abs/2608.11152v1)
- **ConRub-Med: Reinforcement Learning with Consensus Rubrics for Open-Ended Medical Question Answering** <2026-08-11>  
  *Taojie Zhu, Yuan Xia, Tao Sun, Yizhi Wang, Yan Chen, Qunshan He, Tian Guan, Jian Wang, Jinjie Gu, Junwei Liu, Yonghong He*. [[Paper]](https://arxiv.org/abs/2608.10996v1)
- **CuSearch: Curriculum Rollout Sampling via Search Depth for Agentic RAG** <2026-08-11>  
  *Jianghan Shen, Siqi Luo, Xinyu Cheng, Jing Xiong, Yue Li, Jiyao Liu, Jiashi Lin, Yirong Chen, Junjun He*. [[Paper]](https://arxiv.org/abs/2605.11611v3)
- **StructReward: Efficient Structured Process Rewards for Self-Correcting Multimodal Reasoning** <2026-08-11>  
  *Yifan Li, Ruxin Sun, Tongzhou Zhao*. [[Paper]](https://arxiv.org/abs/2608.08326v2)
- **Reinforcement Learning-based Semi-supervised Knowledge Distillation with LLM-as-a-Judge** <2026-08-11>  
  *Yiyang Shen, Lifu Tu, Weiran Wang*. [[Paper]](https://arxiv.org/abs/2604.02621v2)
- **Efficient Reinforcement Learning for Long-Horizon Tool-Use Agentic Tasks** <2026-08-11>  
  *Zelei Cheng, Amritansh Mishra, Sambit Sahu, William Campbell*. [[Paper]](https://arxiv.org/abs/2608.10357v1)
- **Distill Skills into Weights, Not Prompts: Abstract Skills as Privileged Signals for On-Policy Self-Distillation** <2026-08-10>  
  *Yubo Jiang, Fengying Xie, Zhiguo Jiang, Haopeng Zhang*. [[Paper]](https://arxiv.org/abs/2608.09826v1)
- **Parameter Exploration for RLVR via Variational Learning** <2026-08-10>  
  *Vatsal Venkatkrishna, Nico Daheim, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2608.09805v1)
- **SoftmaxGRPO: Learning to Reason using Softmax Advantage Group Estimation** <2026-08-10>  
  *Jefferson Hernandez, Jaywon Koo, Zilin Xiao, Chen Wei, Vicente Ordonez*. [[Paper]](https://arxiv.org/abs/2608.09271v1)
- **R3S: Refining and Recovering Reinforcement Signals for Multilingual Understanding and Reasoning** <2026-08-10>  
  *Junxiao Liu, Zhijun Wang, Yixiao Li, Zhejian Lai, Liqian Huang, Xin Huang, Xue Han, Junlan Feng, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2602.05940v2)
- **Human-Level Text-to-SQL via Reinforcement Learning on Verified Data, Without Pipeline Engineering** <2026-08-10>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v3)
- **LLM Reasoning for Subjective Tasks: Failure Modes, Mitigation, and Dynamic Reasoning Routing** <2026-08-09>  
  *Juncheng Dong, Ding Tong, Ishan Gupta, Yuyan Wang*. [[Paper]](https://arxiv.org/abs/2608.08889v1)
- **MedCalc-R1: Knowledge-Guided Reward Framework for Medical Mathematical Reasoning** <2026-08-09>  
  *Haotian Wang, Lian Yan, Xingzhi Yao, Fanshu Meng, Ye He, Jingchi Jiang, Yi Guan*. [[Paper]](https://arxiv.org/abs/2608.08623v1)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-08-09>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v2)
- **DiDPO: Diff-in-Diff Policy Optimization for Coding Agent Training** <2026-08-07>  
  *Xucong Wang, Zhe Zhao, Liheng Yu, Di Wu, Xiaofeng Cao, Pengkun Wang*. [[Paper]](https://arxiv.org/abs/2608.07147v1)
- **Symbolic Graphics Programming with Large Language Models** <2026-08-07>  
  *Yamei Chen, Haoquan Zhang, Yangyi Huang, Zeju Qiu, Kaipeng Zhang, Yandong Wen, Weiyang Liu*. [[Paper]](https://arxiv.org/abs/2509.05208v2)
- **Retrieval-Constrained Policy Optimization for Attack Technique Extraction from Cyber Threat Intelligence** <2026-08-07>  
  *Jiayun Zhang, Junshen Xu, Zejun Xie, Yi Fan*. [[Paper]](https://arxiv.org/abs/2608.06778v1)
- **DASH: Divergence-Adaptive Supervision Horizons for On-Policy Self-Distillation of Reasoning Models** <2026-08-07>  
  *ZhiYan Hou, Xinyu Tang, Hongyan An, Jianjin Zhang, Weizhen Wang, Yunyun Han, Gengsheng Li, Xiangzhao Hao, Haiyun Guo, Wenbin Hu, Jinqiao Wang, Yafeng Deng*. [[Paper]](https://arxiv.org/abs/2608.06243v2)
- **Capek 0.5: An Execution-Centric Vision-Language Model for Embodied Intelligence** <2026-08-07>  
  *Ying Chen, Weizhen Li, Zhe Hu, Zhenjiang Li, Rui Jiang, Zhifeng Gu, Lihuang Fang, Jiangping Liu, Lei Yi, Jie Chen*. [[Paper]](https://arxiv.org/abs/2608.06756v1)
- **IB-RL: Isolated Bilateral Reinforcement Learning for Strategic Dialogue Agents** <2026-08-07>  
  *Senhao Wang, Chenghao Cai, Haitao Hu, Mingxing Huang, Xingguang Wang, Wenhao Li, Zecheng Lin*. [[Paper]](https://arxiv.org/abs/2608.06735v1)
- **AgentOPSD: Recursive Self-Distillation for Agentic Reinforcement Learning** <2026-08-06>  
  *Zi-Han Wang, Zhengxi Lu, Zhiyuan Yao, Jinyang Wu, Jie Wu, Zhengzhou Cai, Yueqing Sun, Ziang Ye, Linji Hao, Qi Gu, Xunliang Cai, Yongliang Shen, Yujiu Yang*. [[Paper]](https://arxiv.org/abs/2608.05987v1)
- **Correct Answers from Sound Reasoning: Verifiable Process Supervision for Language Models** <2026-08-05>  
  *Kyuyoung Kim, Kevin Wang, Yunfei Xie, Peiyang Xu, Peiyao Sheng, Chen Wei, Zhangyang Wang, Jinwoo Shin, Pramod Viswanath, Sewoong Oh*. [[Paper]](https://arxiv.org/abs/2605.12519v2)
- **Privileged, but Biased: How PI-Conditioned Teachers Break Self-Distillation** <2026-08-05>  
  *Sarthak Harne, Chinmay Karkar, Yash Pandya, Ahmed Awadallah, Akshay Nambi*. [[Paper]](https://arxiv.org/abs/2608.04794v1)
- **When Correct Solutions Repeat: Rarity-Aware Credit Redistribution for GRPO** <2026-08-05>  
  *Zhe Cao, Miaowen Wen, Fangjiong Chen*. [[Paper]](https://arxiv.org/abs/2608.03467v2)
- **Evaluating Theory of Mind in Reasoning Models: Robustness over Reasoning** <2026-08-05>  
  *Ian B. de Haan, Peter van der Putten, Max van Duijn*. [[Paper]](https://arxiv.org/abs/2608.04646v1)
- **Trident : How to Break Deep Reinforcement Learning Cyber Defenses (Agentic)** <2026-08-05>  
  *Ryozo Masukawa, Ian Bryant, Armita Kazeminajafabadi, Sanggeon Yun, Hyunwoo Oh, SungHeon Jeong, Nathaniel D. Bastian, Mahdi Imani, Mohsen Imani*. [[Paper]](https://arxiv.org/abs/2608.04317v1)
- **RingSQL: Schema-Independent Synthetic Data Generation for Text-to-SQL Reinforcement Learning** <2026-08-04>  
  *Marko Sterbentz, Kevin Cushing, Cameron Barrie, Kristian J. Hammond*. [[Paper]](https://arxiv.org/abs/2601.05451v2)
- **Don't Peek at the Answer: Outcome-Masked Group Relative Policy Optimization for Label-Free RLVR** <2026-08-04>  
  *Yongshi Ye, Liang Zhang, Yidong Chen, Xiaodong Shi, Biao Fu*. [[Paper]](https://arxiv.org/abs/2608.03119v1)
- **Deferred Exposure of Future Trajectories for Verifiable Reasoning in Autonomous Driving VLMs** <2026-08-04>  
  *Zixuan Huang, Yang Zhou, Kaixuan Wang, Guli Zhang, Hongyan Xie, Yakun Zhu, Hao Geng, Xiaozhi Chen, Yikun Ban, Deqing Wang*. [[Paper]](https://arxiv.org/abs/2608.01755v2)
- **BODHI: Do LLMs Branch Out and Discover Heterogeneous Inferences?** <2026-08-03>  
  *Soumadeep Saha, Krish Sharma, Akshay Chaturvedi, Nicholas Asher*. [[Paper]](https://arxiv.org/abs/2608.02867v1)
- **Reinforcement Learning with Evolving Rubrics as Rewards for Audio Reasoning** <2026-08-03>  
  *Fangxu Yu, Tao Feng, Dehai Min, Zinan Lin, Weijia Xu, Michael Xu, Philip S. Yu, Ge Liu, Tianyi Zhou*. [[Paper]](https://arxiv.org/abs/2608.02831v1)
- **Antares: Foundation Models for Agentic Vulnerability Localization** <2026-08-03>  
  *Supriti Vijay, Aman Priyanshu, Didier Chapoteau, Arthur Goldblatt, Jianliang He, Kimia Majd, Fraser Burch, Baturay Saglam, Takahiro Matsumoto, Zhuoran Yang, Amin Karbasi*. [[Paper]](https://arxiv.org/abs/2608.02407v1)
- **Qwen-CUA: Native Computer Use for (almost) Everything** <2026-08-03>  
  *Dunjie Lu, Shuai Bai, Tianyi Bai, Sicheng Fan, Chang Gao, Jian Guan, Feng Hu, Mianqiu Huang, Xingyang Huang, Yizhen Jiang, Yuheng Jing, Dehui Kong, Ning Li, Dayiheng Liu, Shixuan Liu, Zheng Liu, Que Shen, Bowen Wang, Junli Wang, Chencan Wu, Rui Xie, Tianbao Xie, Zhihui Xie, Haiyang Xu, An Yang, Tao Yu, Wenzhen Yuan, Xi Zhang, Zhenru Zhang, Mingkang Zhu, Zhaoqing Zhu, Yizhong Cao, Kai Dang, Binyuan Hui, Kaixin Li, Junyang Lin, Haiquan Wang, Zekun Wang, Yiheng Xu, Fan Yan, Mengqi Yuan, Danyang Zhang, Jiajun Zhang, Zhipeng Zhang, Fan Zhou, Fan Zhou*. [[Paper]](https://arxiv.org/abs/2608.02352v1)
- **Start Classifying: Categorical Critics for LLM Reinforcement Learning** <2026-08-03>  
  *Zhijian Zhou, Long Li, Xuan Zhang, Zongkai Liu, Yulei Qin, Ke Li, Xing Sun, Xiaoyu Tan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2608.02181v1)
- **Group-Reflective Self-Distillation for Agentic Reinforcement Learning** <2026-08-03>  
  *Binbin Zheng, Zijun Xie, Guanqun Zhao, Enlei Gong, Xing Ma, Xiaoliang Fu, Zeyu Chen*. [[Paper]](https://arxiv.org/abs/2607.28076v2)
- **Intern-S1-MO: Long-horizon Reasoning Agent for Olympiad?Level Mathematical Problem Solving** <2026-08-03>  
  *Yuzhe Gu, Songyang Gao, Zijian Wu, Lingkai Kong, Wenwei Zhang, Zhongrui Cai, Fan Zheng, Tianyou Ma, Junhao Shen, Haiteng Zhao, Duanyang Zhang, Huilun Zhang, Kuikun Liu, Chengqi Lyu, Yanhui Duan, Chiyu Chen, Ningsheng Ma, Jianfei Gao, Han Lyu, Dahua Lin, Kai Chen*. [[Paper]](https://arxiv.org/abs/2512.10739v3)
- **Variance-Aware Baselines and Adaptive Learning Rates for Reinforcement Learning with Verifiable Rewards** <2026-08-03>  
  *Zixun Huang, Jiayi Sheng, Zeyu Zheng*. [[Paper]](https://arxiv.org/abs/2511.23310v4)
- **Judging Is Not Enumerating: Silent Omissions in LLM-Authored Acceptable Sets** <2026-08-02>  
  *Wenhui Chen, Jianlin Chen, Ziyao Lin, Peiji Long, Chi Man Vong*. [[Paper]](https://arxiv.org/abs/2608.01000v1)
- **Distill Where You Fail: Recovering Learning Signals of Negative RL-Groups from Adaptive Teacher Guidance** <2026-08-01>  
  *Zhuowen Han, Jinwei Xiao, Zhengxi Lu, Renren Jin, Zhiyuan Yao, Yuxin Liu, Hongyan Hao, Yueqing Sun, Yu Yang, Qi GU, Xunliang Cai, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2608.00782v1)
- **Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning** <2026-08-01>  
  *Yang Zhou, Sunzhu Li, Shunyu Liu, Wenkai Fang, Kongcheng Zhang, Jiale Zhao, Jingwen Yang, Yihe Zhou, Jianwei Lv, Tongya Zheng, Hengtong Lu, Wei Chen, Yan Xie, Mingli Song*. [[Paper]](https://arxiv.org/abs/2508.16949v7)
- **DiDPO: Diff-in-Diff Policy Optimization for Coding Agent Training** <2026-08-07>  
  *Xucong Wang, Zhe Zhao, Liheng Yu, Di Wu, Xiaofeng Cao, Pengkun Wang*. [[Paper]](https://arxiv.org/abs/2608.07147v1)
- **Symbolic Graphics Programming with Large Language Models** <2026-08-07>  
  *Yamei Chen, Haoquan Zhang, Yangyi Huang, Zeju Qiu, Kaipeng Zhang, Yandong Wen, Weiyang Liu*. [[Paper]](https://arxiv.org/abs/2509.05208v2)
- **Retrieval-Constrained Policy Optimization for Attack Technique Extraction from Cyber Threat Intelligence** <2026-08-07>  
  *Jiayun Zhang, Junshen Xu, Zejun Xie, Yi Fan*. [[Paper]](https://arxiv.org/abs/2608.06778v1)
- **DASH: Divergence-Adaptive Supervision Horizons for On-Policy Self-Distillation of Reasoning Models** <2026-08-07>  
  *ZhiYan Hou, Xinyu Tang, Hongyan An, Jianjin Zhang, Weizhen Wang, Yunyun Han, Gengsheng Li, Xiangzhao Hao, Haiyun Guo, Wenbin Hu, Jinqiao Wang, Yafeng Deng*. [[Paper]](https://arxiv.org/abs/2608.06243v2)
- **Capek 0.5: An Execution-Centric Vision-Language Model for Embodied Intelligence** <2026-08-07>  
  *Ying Chen, Weizhen Li, Zhe Hu, Zhenjiang Li, Rui Jiang, Zhifeng Gu, Lihuang Fang, Jiangping Liu, Lei Yi, Jie Chen*. [[Paper]](https://arxiv.org/abs/2608.06756v1)
- **IB-RL: Isolated Bilateral Reinforcement Learning for Strategic Dialogue Agents** <2026-08-07>  
  *Senhao Wang, Chenghao Cai, Haitao Hu, Mingxing Huang, Xingguang Wang, Wenhao Li, Zecheng Lin*. [[Paper]](https://arxiv.org/abs/2608.06735v1)
- **AgentOPSD: Recursive Self-Distillation for Agentic Reinforcement Learning** <2026-08-06>  
  *Zi-Han Wang, Zhengxi Lu, Zhiyuan Yao, Jinyang Wu, Jie Wu, Zhengzhou Cai, Yueqing Sun, Ziang Ye, Linji Hao, Qi Gu, Xunliang Cai, Yongliang Shen, Yujiu Yang*. [[Paper]](https://arxiv.org/abs/2608.05987v1)
- **Correct Answers from Sound Reasoning: Verifiable Process Supervision for Language Models** <2026-08-05>  
  *Kyuyoung Kim, Kevin Wang, Yunfei Xie, Peiyang Xu, Peiyao Sheng, Chen Wei, Zhangyang Wang, Jinwoo Shin, Pramod Viswanath, Sewoong Oh*. [[Paper]](https://arxiv.org/abs/2605.12519v2)
- **Privileged, but Biased: How PI-Conditioned Teachers Break Self-Distillation** <2026-08-05>  
  *Sarthak Harne, Chinmay Karkar, Yash Pandya, Ahmed Awadallah, Akshay Nambi*. [[Paper]](https://arxiv.org/abs/2608.04794v1)
- **When Correct Solutions Repeat: Rarity-Aware Credit Redistribution for GRPO** <2026-08-05>  
  *Zhe Cao, Miaowen Wen, Fangjiong Chen*. [[Paper]](https://arxiv.org/abs/2608.03467v2)
- **Evaluating Theory of Mind in Reasoning Models: Robustness over Reasoning** <2026-08-05>  
  *Ian B. de Haan, Peter van der Putten, Max van Duijn*. [[Paper]](https://arxiv.org/abs/2608.04646v1)
- **Trident : How to Break Deep Reinforcement Learning Cyber Defenses (Agentic)** <2026-08-05>  
  *Ryozo Masukawa, Ian Bryant, Armita Kazeminajafabadi, Sanggeon Yun, Hyunwoo Oh, SungHeon Jeong, Nathaniel D. Bastian, Mahdi Imani, Mohsen Imani*. [[Paper]](https://arxiv.org/abs/2608.04317v1)
- **RingSQL: Schema-Independent Synthetic Data Generation for Text-to-SQL Reinforcement Learning** <2026-08-04>  
  *Marko Sterbentz, Kevin Cushing, Cameron Barrie, Kristian J. Hammond*. [[Paper]](https://arxiv.org/abs/2601.05451v2)
- **Don't Peek at the Answer: Outcome-Masked Group Relative Policy Optimization for Label-Free RLVR** <2026-08-04>  
  *Yongshi Ye, Liang Zhang, Yidong Chen, Xiaodong Shi, Biao Fu*. [[Paper]](https://arxiv.org/abs/2608.03119v1)
- **Deferred Exposure of Future Trajectories for Verifiable Reasoning in Autonomous Driving VLMs** <2026-08-04>  
  *Zixuan Huang, Yang Zhou, Kaixuan Wang, Guli Zhang, Hongyan Xie, Yakun Zhu, Hao Geng, Xiaozhi Chen, Yikun Ban, Deqing Wang*. [[Paper]](https://arxiv.org/abs/2608.01755v2)
- **BODHI: Do LLMs Branch Out and Discover Heterogeneous Inferences?** <2026-08-03>  
  *Soumadeep Saha, Krish Sharma, Akshay Chaturvedi, Nicholas Asher*. [[Paper]](https://arxiv.org/abs/2608.02867v1)
- **Reinforcement Learning with Evolving Rubrics as Rewards for Audio Reasoning** <2026-08-03>  
  *Fangxu Yu, Tao Feng, Dehai Min, Zinan Lin, Weijia Xu, Michael Xu, Philip S. Yu, Ge Liu, Tianyi Zhou*. [[Paper]](https://arxiv.org/abs/2608.02831v1)
- **Antares: Foundation Models for Agentic Vulnerability Localization** <2026-08-03>  
  *Supriti Vijay, Aman Priyanshu, Didier Chapoteau, Arthur Goldblatt, Jianliang He, Kimia Majd, Fraser Burch, Baturay Saglam, Takahiro Matsumoto, Zhuoran Yang, Amin Karbasi*. [[Paper]](https://arxiv.org/abs/2608.02407v1)
- **Qwen-CUA: Native Computer Use for (almost) Everything** <2026-08-03>  
  *Dunjie Lu, Shuai Bai, Tianyi Bai, Sicheng Fan, Chang Gao, Jian Guan, Feng Hu, Mianqiu Huang, Xingyang Huang, Yizhen Jiang, Yuheng Jing, Dehui Kong, Ning Li, Dayiheng Liu, Shixuan Liu, Zheng Liu, Que Shen, Bowen Wang, Junli Wang, Chencan Wu, Rui Xie, Tianbao Xie, Zhihui Xie, Haiyang Xu, An Yang, Tao Yu, Wenzhen Yuan, Xi Zhang, Zhenru Zhang, Mingkang Zhu, Zhaoqing Zhu, Yizhong Cao, Kai Dang, Binyuan Hui, Kaixin Li, Junyang Lin, Haiquan Wang, Zekun Wang, Yiheng Xu, Fan Yan, Mengqi Yuan, Danyang Zhang, Jiajun Zhang, Zhipeng Zhang, Fan Zhou, Fan Zhou*. [[Paper]](https://arxiv.org/abs/2608.02352v1)
- **Start Classifying: Categorical Critics for LLM Reinforcement Learning** <2026-08-03>  
  *Zhijian Zhou, Long Li, Xuan Zhang, Zongkai Liu, Yulei Qin, Ke Li, Xing Sun, Xiaoyu Tan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2608.02181v1)
- **Group-Reflective Self-Distillation for Agentic Reinforcement Learning** <2026-08-03>  
  *Binbin Zheng, Zijun Xie, Guanqun Zhao, Enlei Gong, Xing Ma, Xiaoliang Fu, Zeyu Chen*. [[Paper]](https://arxiv.org/abs/2607.28076v2)
- **Intern-S1-MO: Long-horizon Reasoning Agent for Olympiad?Level Mathematical Problem Solving** <2026-08-03>  
  *Yuzhe Gu, Songyang Gao, Zijian Wu, Lingkai Kong, Wenwei Zhang, Zhongrui Cai, Fan Zheng, Tianyou Ma, Junhao Shen, Haiteng Zhao, Duanyang Zhang, Huilun Zhang, Kuikun Liu, Chengqi Lyu, Yanhui Duan, Chiyu Chen, Ningsheng Ma, Jianfei Gao, Han Lyu, Dahua Lin, Kai Chen*. [[Paper]](https://arxiv.org/abs/2512.10739v3)
- **Variance-Aware Baselines and Adaptive Learning Rates for Reinforcement Learning with Verifiable Rewards** <2026-08-03>  
  *Zixun Huang, Jiayi Sheng, Zeyu Zheng*. [[Paper]](https://arxiv.org/abs/2511.23310v4)
- **Judging Is Not Enumerating: Silent Omissions in LLM-Authored Acceptable Sets** <2026-08-02>  
  *Wenhui Chen, Jianlin Chen, Ziyao Lin, Peiji Long, Chi Man Vong*. [[Paper]](https://arxiv.org/abs/2608.01000v1)
- **Distill Where You Fail: Recovering Learning Signals of Negative RL-Groups from Adaptive Teacher Guidance** <2026-08-01>  
  *Zhuowen Han, Jinwei Xiao, Zhengxi Lu, Renren Jin, Zhiyuan Yao, Yuxin Liu, Hongyan Hao, Yueqing Sun, Yu Yang, Qi GU, Xunliang Cai, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2608.00782v1)
- **Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning** <2026-08-01>  
  *Yang Zhou, Sunzhu Li, Shunyu Liu, Wenkai Fang, Kongcheng Zhang, Jiale Zhao, Jingwen Yang, Yihe Zhou, Jianwei Lv, Tongya Zheng, Hengtong Lu, Wei Chen, Yan Xie, Mingli Song*. [[Paper]](https://arxiv.org/abs/2508.16949v7)
- **Verifier-Induced Support Reshaping in On-Policy Optimization** <2026-07-31>  
  *Shaohang Wei, Zikun Su, Feifan Song, Wen Luo, Wei Li, Guangyue Peng, Houfeng Wang*. [[Paper]](https://arxiv.org/abs/2608.00220v1)
- **SAF-OPD: Stable Advantage Fusion for On-Policy Distillation** <2026-07-31>  
  *Yifan Ding, Xincheng Wei, Yoshua Y. Li, Ziheng Li, Yuquan Lu, Siyu Zhang, Dongsheng Ma, Rongxiang Weng, Xunliang Cai, Yun Chen*. [[Paper]](https://arxiv.org/abs/2607.29209v1)
- **ReSum: Synergizing LLM Reasoning and Summarization with Reinforcement Learning** <2026-07-31>  
  *Xucong Wang, Ziyu Ma, Yong Wang, Shidong Yang, Hailang Huang, Renda Li, Pengkun Wang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2606.13316v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-07-31>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v4)
- **From RLVR to RLSVR: Task Transformation Induces Self-Verifiable Rewards for Open-Ended LLM Self-Improvement** <2026-07-31>  
  *Qinsi Wang, Jing Shi, Huazheng Wang, Kun Wan, Yiran Wu, Bo Liu, Qingyun Wu, Hai Helen Li, Yiran Chen, Handong Zhao, Wentian Zhao*. [[Paper]](https://arxiv.org/abs/2607.23802v2)
- **Cybersecurity Detection Classification with Reasoning-enabled Language Models** <2026-07-30>  
  *Amol Khanna, Manu Nandan, Cristian Viorel Popa, Joan Pujol-Roig, Diana Bolocan, Laura Vasilie, Alexandru Apostu, Chase Helwig, Mihaela Gaman, Michael Brautbar, Edward Raff, Chase Midler, Sven Krasser*. [[Paper]](https://arxiv.org/abs/2607.28460v1)
- **LEEPS: Latent-Guided Explore-Exploit Prompt Sampling for Efficient RLVR in Large Language Models** <2026-07-30>  
  *Shuang Liang, Haoyang Zhou, Yifan Gong, Guowei Wang, Xiting Wang*. [[Paper]](https://arxiv.org/abs/2607.28077v1)
- **Contrastive Reinforced Policy Optimization via Privileged Self-Distillation** <2026-07-30>  
  *Xingjian Wu, Junlin Liu, Xingchen Liu, Xuhang Zhu, Jianing Wang, Linsen Guo, Xiaoyu Li, Xuezhi Cao, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2607.28026v1)
- **Beyond Binary Rewards: A Comparative Study of Reward Design for Reinforcement Unlearning** <2026-07-30>  
  *Efstratios Zaradoukas, Davide Gabrielli, Bardh Prenkaj, Gjergji Kasneci*. [[Paper]](https://arxiv.org/abs/2607.27968v1)
- **From Synthetic to Real: Toward Identity-Consistent Makeup Transfer with Synthetic and Real Data** <2026-07-30>  
  *Yue Yu, Jiayu Wang, Jiajia Shi, Zhiyu Tan, Hao Li, Jingjing Chen*. [[Paper]](https://arxiv.org/abs/2605.07861v2)
- **Not All Tokens Deserve Equal Credit: Counterfactual Sensitivity Credit Reallocation for Long-CoT Reasoning** <2026-07-30>  
  *Qiangqiang He, Zhongheng Wu, ZiJian Wang*. [[Paper]](https://arxiv.org/abs/2607.27888v1)
- **LoRA Scaffolded Policy Optimization (LSPO): A Sampling-Time Low-Rank Scaffold for Recovering Reinforcement-Learning Gradient on Zero-Reward Cliff Prompts** <2026-07-30>  
  *Ken Ding*. [[Paper]](https://arxiv.org/abs/2607.27787v1)
- **PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning** <2026-07-30>  
  *Yipeng Shi, Zhipeng Ma, Yue Wang, Qitai Tan, Yang Li, Peng Chen, Zhengzhou Zhu*. [[Paper]](https://arxiv.org/abs/2607.21419v2)
- **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** <2026-07-29>  
  *Yuxuan Zhu, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.16140v2)
- **Early Verdicts, Better Budgets: Sequential Adaptive Rollout Allocation for Compute-Efficient RLVR** <2026-07-28>  
  *Pixel Nomand, Elena Voss, Marcus Hale, Sofia Reyes*. [[Paper]](https://arxiv.org/abs/2607.26253v1)
- **Reinforcement Learning for Code Optimization** <2026-07-28>  
  *Pierre Chambon, Kunhao Zheng, Juliette Decugis, Benoit Sagot, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.25970v1)
- **CAST: Game Solvers as Turn-Level Teachers for LLM Agents** <2026-07-28>  
  *Yu Wang, Yi-Kai Zhang, Wentao Shi, Ziang Ye, Yuchun Miao, Yueqing Sun, Qi Gu, Xunliang Cai, Lan-Zhe Guo, Han-Jia Ye, Fuli Feng*. [[Paper]](https://arxiv.org/abs/2607.25308v1)
- **Similar Models Learn Differently: Final-Window Pretraining Shapes Post-Training Beyond SFT** <2026-07-27>  
  *Cen Lu, Yung-Chen Tang, Andrea Cavallaro*. [[Paper]](https://arxiv.org/abs/2607.25063v1)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-07-27>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v3)
- **H$^2$SD: Hybrid Hindsight Self-Distillation** <2026-07-27>  
  *Qiye Cai, Yichuan Ma, Peiji Li, Yongkang Chen, Qipeng Guo, Yicheng Zou, Linyang Li, Xiaocheng Feng, Bing Qin*. [[Paper]](https://arxiv.org/abs/2607.18955v4)
- **SLPO: Scaling Latent Reasoning via a Surrogate Policy** <2026-07-27>  
  *Runyang You, Zhiyuan Liu, Yongqi Li, Wenjie Li*. [[Paper]](https://arxiv.org/abs/2607.19691v2)
- **Loong: Synthesize Long Chain-of-Thoughts at Scale through Verifiers** <2026-07-26>  
  *Xingyue Huang, Rishabh, Gregor Franke, Ziyi Yang, Jiamu Bai, Weijie Bai, Jinhe Bi, Zifeng Ding, Yiqun Duan, Chengyu Fan, Wendong Fan, Xin Gao, Ruohao Guo, Yuan He, Zhuangzhuang He, Xianglong Hu, Neil Johnson, Bowen Li, Fangru Lin, Siyu Lin, Tong Liu, Yunpu Ma, Hao Shen, Hao Sun, Beibei Wang, Fangyijie Wang, Hao Wang, Haoran Wang, Yang Wang, Yifeng Wang, Zhaowei Wang, Ziyang Wang, Yifan Wu, Zikai Xiao, Chengxing Xie, Fan Yang, Junxiao Yang, Qianshuo Ye, Ziyu Ye, Guangtao Zeng, Yuwen Ebony Zhang, Zeyu Zhang, Zihao Zhu, Bernard Ghanem, Philip Torr, Guohao Li*. [[Paper]](https://arxiv.org/abs/2509.03059v2)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-07-26>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan, Sophia Ananiadou*. [[Paper]](https://arxiv.org/abs/2606.08728v4)
- **Agentic Reward Modeling: Verifying GUI Agent via Progressive Trajectory-Grounded Interaction** <2026-07-25>  
  *Chaoqun Cui, Jing Huang, Shijing Wang, Liming Zheng, Qingchao Kong, Zhixiong Zeng*. [[Paper]](https://arxiv.org/abs/2602.00575v2)
- **SAF-OPD: Stable Advantage Fusion for On-Policy Distillation** <2026-07-31>  
  *Yifan Ding, Xincheng Wei, Yoshua Y. Li, Ziheng Li, Yuquan Lu, Siyu Zhang, Dongsheng Ma, Rongxiang Weng, Xunliang Cai, Yun Chen*. [[Paper]](https://arxiv.org/abs/2607.29209v1)
- **ReSum: Synergizing LLM Reasoning and Summarization with Reinforcement Learning** <2026-07-31>  
  *Xucong Wang, Ziyu Ma, Yong Wang, Shidong Yang, Hailang Huang, Renda Li, Pengkun Wang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2606.13316v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-07-31>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v4)
- **From RLVR to RLSVR: Task Transformation Induces Self-Verifiable Rewards for Open-Ended LLM Self-Improvement** <2026-07-31>  
  *Qinsi Wang, Jing Shi, Huazheng Wang, Kun Wan, Yiran Wu, Bo Liu, Qingyun Wu, Hai Helen Li, Yiran Chen, Handong Zhao, Wentian Zhao*. [[Paper]](https://arxiv.org/abs/2607.23802v2)
- **Cybersecurity Detection Classification with Reasoning-enabled Language Models** <2026-07-30>  
  *Amol Khanna, Manu Nandan, Cristian Viorel Popa, Joan Pujol-Roig, Diana Bolocan, Laura Vasilie, Alexandru Apostu, Chase Helwig, Mihaela Gaman, Michael Brautbar, Edward Raff, Chase Midler, Sven Krasser*. [[Paper]](https://arxiv.org/abs/2607.28460v1)
- **LEEPS: Latent-Guided Explore-Exploit Prompt Sampling for Efficient RLVR in Large Language Models** <2026-07-30>  
  *Shuang Liang, Haoyang Zhou, Yifan Gong, Guowei Wang, Xiting Wang*. [[Paper]](https://arxiv.org/abs/2607.28077v1)
- **Group-Reflective Self-Distillation for Agentic Reinforcement Learning** <2026-07-30>  
  *Binbin Zheng, Zijun Xie, Guanqun Zhao, Enlei Gong, Xing Ma, Xiaoliang Fu, Zeyu Chen*. [[Paper]](https://arxiv.org/abs/2607.28076v1)
- **Contrastive Reinforced Policy Optimization via Privileged Self-Distillation** <2026-07-30>  
  *Xingjian Wu, Junlin Liu, Xingchen Liu, Xuhang Zhu, Jianing Wang, Linsen Guo, Xiaoyu Li, Xuezhi Cao, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2607.28026v1)
- **Beyond Binary Rewards: A Comparative Study of Reward Design for Reinforcement Unlearning** <2026-07-30>  
  *Efstratios Zaradoukas, Davide Gabrielli, Bardh Prenkaj, Gjergji Kasneci*. [[Paper]](https://arxiv.org/abs/2607.27968v1)
- **Variance-Aware Baselines and Adaptive Learning Rates for Reinforcement Learning with Verifiable Rewards** <2026-07-30>  
  *Zixun Huang, Jiayi Sheng, Zeyu Zheng*. [[Paper]](https://arxiv.org/abs/2511.23310v3)
- **From Synthetic to Real: Toward Identity-Consistent Makeup Transfer with Synthetic and Real Data** <2026-07-30>  
  *Yue Yu, Jiayu Wang, Jiajia Shi, Zhiyu Tan, Hao Li, Jingjing Chen*. [[Paper]](https://arxiv.org/abs/2605.07861v2)
- **Not All Tokens Deserve Equal Credit: Counterfactual Sensitivity Credit Reallocation for Long-CoT Reasoning** <2026-07-30>  
  *Qiangqiang He, Zhongheng Wu, ZiJian Wang*. [[Paper]](https://arxiv.org/abs/2607.27888v1)
- **LoRA Scaffolded Policy Optimization (LSPO): A Sampling-Time Low-Rank Scaffold for Recovering Reinforcement-Learning Gradient on Zero-Reward Cliff Prompts** <2026-07-30>  
  *Ken Ding*. [[Paper]](https://arxiv.org/abs/2607.27787v1)
- **PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning** <2026-07-30>  
  *Yipeng Shi, Zhipeng Ma, Yue Wang, Qitai Tan, Yang Li, Peng Chen, Zhengzhou Zhu*. [[Paper]](https://arxiv.org/abs/2607.21419v2)
- **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** <2026-07-29>  
  *Yuxuan Zhu, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.16140v2)
- **Early Verdicts, Better Budgets: Sequential Adaptive Rollout Allocation for Compute-Efficient RLVR** <2026-07-28>  
  *Pixel Nomand, Elena Voss, Marcus Hale, Sofia Reyes*. [[Paper]](https://arxiv.org/abs/2607.26253v1)
- **Reinforcement Learning for Code Optimization** <2026-07-28>  
  *Pierre Chambon, Kunhao Zheng, Juliette Decugis, Benoit Sagot, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.25970v1)
- **CAST: Game Solvers as Turn-Level Teachers for LLM Agents** <2026-07-28>  
  *Yu Wang, Yi-Kai Zhang, Wentao Shi, Ziang Ye, Yuchun Miao, Yueqing Sun, Qi Gu, Xunliang Cai, Lan-Zhe Guo, Han-Jia Ye, Fuli Feng*. [[Paper]](https://arxiv.org/abs/2607.25308v1)
- **Similar Models Learn Differently: Final-Window Pretraining Shapes Post-Training Beyond SFT** <2026-07-27>  
  *Cen Lu, Yung-Chen Tang, Andrea Cavallaro*. [[Paper]](https://arxiv.org/abs/2607.25063v1)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-07-27>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v3)
- **H$^2$SD: Hybrid Hindsight Self-Distillation** <2026-07-27>  
  *Qiye Cai, Yichuan Ma, Peiji Li, Yongkang Chen, Qipeng Guo, Yicheng Zou, Linyang Li, Xiaocheng Feng, Bing Qin*. [[Paper]](https://arxiv.org/abs/2607.18955v4)
- **SLPO: Scaling Latent Reasoning via a Surrogate Policy** <2026-07-27>  
  *Runyang You, Zhiyuan Liu, Yongqi Li, Wenjie Li*. [[Paper]](https://arxiv.org/abs/2607.19691v2)
- **Loong: Synthesize Long Chain-of-Thoughts at Scale through Verifiers** <2026-07-26>  
  *Xingyue Huang, Rishabh, Gregor Franke, Ziyi Yang, Jiamu Bai, Weijie Bai, Jinhe Bi, Zifeng Ding, Yiqun Duan, Chengyu Fan, Wendong Fan, Xin Gao, Ruohao Guo, Yuan He, Zhuangzhuang He, Xianglong Hu, Neil Johnson, Bowen Li, Fangru Lin, Siyu Lin, Tong Liu, Yunpu Ma, Hao Shen, Hao Sun, Beibei Wang, Fangyijie Wang, Hao Wang, Haoran Wang, Yang Wang, Yifeng Wang, Zhaowei Wang, Ziyang Wang, Yifan Wu, Zikai Xiao, Chengxing Xie, Fan Yang, Junxiao Yang, Qianshuo Ye, Ziyu Ye, Guangtao Zeng, Yuwen Ebony Zhang, Zeyu Zhang, Zihao Zhu, Bernard Ghanem, Philip Torr, Guohao Li*. [[Paper]](https://arxiv.org/abs/2509.03059v2)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-07-26>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan, Sophia Ananiadou*. [[Paper]](https://arxiv.org/abs/2606.08728v4)
- **Agentic Reward Modeling: Verifying GUI Agent via Progressive Trajectory-Grounded Interaction** <2026-07-25>  
  *Chaoqun Cui, Jing Huang, Shijing Wang, Liming Zheng, Qingchao Kong, Zhixiong Zeng*. [[Paper]](https://arxiv.org/abs/2602.00575v2)
- **Spatial-IQ: Deconstructing Spatial Intelligence via Hierarchical Capability Tests** <2026-07-24>  
  *Patrick Rim, Tom Long, Ekta Prashnani, Ruth Rosenholtz, Ben Boudaoud, Peter Xenopoulos, Alex Wong, Joohwan Kim, Jae-Hyun Jung*. [[Paper]](https://arxiv.org/abs/2607.22864v1)
- **Learning as Reasoning Unfolds: Progressive Rollout Allocation for Efficient Reinforcement Learning** <2026-07-24>  
  *Heyang Jiang, Henry Liu, Baharan Mirzasoleiman*. [[Paper]](https://arxiv.org/abs/2607.22002v1)
- **Teaching LLMs to Self-Evolve: Cultivating Core Meta-Skills with Reinforcement Learning** <2026-07-24>  
  *Shujin Wu, Cheng Qian, Xiusi Chen, Heng Ji*. [[Paper]](https://arxiv.org/abs/2607.21971v1)
- **AdaKP: Online Adaptive Knowledge-Point Selection for Reasoning-Oriented Reinforcement Learning** <2026-07-23>  
  *Zibin Meng, Zhenyu Zhao, Chunqiang Run*. [[Paper]](https://arxiv.org/abs/2607.24833v1)
- **How Many Bits Can an Adapter Write? Measuring the Capacity and Memorization of Parameter-Efficient Fine-Tuning** <2026-07-23>  
  *Kaizhen Tan, Heqing Du, Yang Feng*. [[Paper]](https://arxiv.org/abs/2607.21351v1)
- **Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation** <2026-07-23>  
  *Quazi Ishtiaque Mahmud, Nesreen K. Ahmed, Ali Jannesari*. [[Paper]](https://arxiv.org/abs/2607.20908v1)
- **Experience Augmented Policy Optimization for LLM Reasoning** <2026-07-22>  
  *Jinda Lu, Kexin Huang, Junkang Wu, Shuo Yang, Jinghan Li, Chiyu Ma, Shaohang Wei, Xiang Wang, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2606.30420v2)
- **Trace: A Taxonomy-Guided Environment for Multidomain Visual Reasoning** <2026-07-22>  
  *Md Tanvirul Alam*. [[Paper]](https://arxiv.org/abs/2607.19790v1)
- **ISO: An RLVR-Native Optimization Stack** <2026-07-21>  
  *Hanqing Zhu, Wenyan Cong, Zhizhou Sha, Sagnik Mukherjee, Xinyuan Song, David González-Martínez, Xiaoxia Wu, Yuandong Tian, Shiwei Liu, David Z. Pan, Zhangyang "Atlas" Wang*. [[Paper]](https://arxiv.org/abs/2607.19331v1)
- **Off-Context GRPO: Learning to Reason on Hard Problems using Privileged Information** <2026-07-21>  
  *Priyank Agrawal, Ankur Samanta, Shervin Ghasemlou, Jalaj Bhandari, Kavosh Asadi, Daniel Jiang, Aditya Modi*. [[Paper]](https://arxiv.org/abs/2607.19313v1)
- **The Price of Reasoning: Cost-Quality Tradeoffs in Reinforcement Learning for Neural Machine Translation** <2026-07-21>  
  *Michael Jungo, Aixiu An*. [[Paper]](https://arxiv.org/abs/2607.19226v1)
- **Reasoning Before Translation: Enhancing Legal Machine Translation with Structured Reasoning** <2026-07-21>  
  *Aixiu An, Michael Jungo, Eloi Eynard, Mark Drenhaus, Andreas Fischer, Jean Hennebert, Sébastien Rumley*. [[Paper]](https://arxiv.org/abs/2607.19181v1)
- **Adopting Reinforcement Learning with Verifiable Rewards for Molecular Generation** <2026-07-21>  
  *Mingxuan Ouyang, Hao Lan, Wanyu Lin*. [[Paper]](https://arxiv.org/abs/2607.19044v1)
- **LenGuard-GPC: Length Guarding with Guided-Prompt Consistency for Spatial Reasoning Reinforce Learning** <2026-07-19>  
  *Xingjian Tao, Yiwei Wang, Yujun Cai, Jing Tang*. [[Paper]](https://arxiv.org/abs/2607.17243v1)
- **Implicit Actor Critic Coupling via a Supervised Learning Framework for RLVR** <2026-07-18>  
  *Jiaming Li, Longze Chen, Ze Gong, Yukun Chen, Lu Wang, Wanwei He, Run Luo, Min Yang*. [[Paper]](https://arxiv.org/abs/2509.02522v3)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-07-17>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v1)
- **Atomic Design Transformer: Scaffold-Conditioned 3D Molecule Generation via xTB-Reward Reinforcement Learning** <2026-07-17>  
  *Takao Kotani*. [[Paper]](https://arxiv.org/abs/2607.15918v1)
- **Beyond Entropy: Correctness-Aware Advantage Shaping via Contrastive Policy Optimization** <2026-07-16>  
  *Weiwen Xu, Jia Liu, Hou Pong Chan, Long Li, Deng Cai, Min Chen, Hao Zhang*. [[Paper]](https://arxiv.org/abs/2607.14614v1)
- **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning** <2026-07-16>  
  *Xinyu Tang, Qianggang Cao, Yurou Liu, Yuliang Zhan, Xiaochong Lan, Yifan Li, Yuchen Yan, Han Peng, Zican Dong, Zhenduo Zhang, Tianshu Wang, Xinyu Kong, Zujie Wen, Wayne Xin Zhao, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2607.12395v2)
- **Non-vacuous Generalization Bounds for Reinforcement Learning with Verifiable Rewards** <2026-07-16>  
  *Yuxuan Zhu, Rohan Alur, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2607.14506v1)
- **SIVA-RL: Sensitivity-Invariance Visual Alignment for Multimodal Reinforcement Learning** <2026-07-15>  
  *Cheng Tang, Junzhi Ning, Min Cen, Wei Li, Xinyi Zeng, Pinxian Zeng, Rongbin Li, Qiming Zhu, Yuqiang Li, Junjun He, Yirong Chen, Ming Hu*. [[Paper]](https://arxiv.org/abs/2607.13931v1)
- **Joint On-and-Off Policy Learning for Vision-and-Language Navigation** <2026-07-15>  
  *Qingrong He, Lin Zhao, Kevin Zheng, Liang Lin*. [[Paper]](https://arxiv.org/abs/2607.13461v1)
- **SCOPE-RL: Optimizing Reasoning Paths Before and After Success** <2026-07-15>  
  *Xiaojian Liu, Han Xu, Jianqiang Xia, Zhixuan Li, Ke Xu, Yiwei Dai, Xinran Chen, Changwo Wu, Yuchen Li*. [[Paper]](https://arxiv.org/abs/2607.11506v2)
- **Demystifying On-Policy Distillation: Roles, Pathologies, and Regulations** <2026-07-15>  
  *Rui Wang, Hongru Wang, Yi Chen, Boyang Xue, Tianqing Fang, Wenhao Yu, Kam-Fai Wong*. [[Paper]](https://arxiv.org/abs/2607.13399v1)
- **Verifier-Based Reinforcement Fine-Tuning of Reasoning Models for Thermal Energy Storage Control** <2026-07-14>  
  *Takumi Shioda, Kohei Terashima, Tatsuo Nagai*. [[Paper]](https://arxiv.org/abs/2607.12856v1)
- **H$^2$SD: Hybrid Hindsight Self-Distillation** <2026-07-24>  
  *Qiye Cai, Yichuan Ma, Linyang Li, Peiji Li, Yongkang Chen, Qipeng Guo, Yicheng Zou, Xiaocheng Feng, Bing Qin*. [[Paper]](https://arxiv.org/abs/2607.18955v3)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-07-24>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Xiaobo Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v2)
- **Learning as Reasoning Unfolds: Progressive Rollout Allocation for Efficient Reinforcement Learning** <2026-07-24>  
  *Heyang Jiang, Henry Liu, Baharan Mirzasoleiman*. [[Paper]](https://arxiv.org/abs/2607.22002v1)
- **Teaching LLMs to Self-Evolve: Cultivating Core Meta-Skills with Reinforcement Learning** <2026-07-24>  
  *Shujin Wu, Cheng Qian, Xiusi Chen, Heng Ji*. [[Paper]](https://arxiv.org/abs/2607.21971v1)
- **PATS: Policy-Aware Training Scaffolding for Agentic Reinforcement Learning** <2026-07-23>  
  *Yipeng Shi, Zhipeng Ma, Yue Wang, Qitai Tan, Yang Li, Peng Chen, Zhengzhou Zhu*. [[Paper]](https://arxiv.org/abs/2607.21419v1)
- **How Many Bits Can an Adapter Write? Measuring the Capacity and Memorization of Parameter-Efficient Fine-Tuning** <2026-07-23>  
  *Kaizhen Tan, Heqing Du, Yang Feng*. [[Paper]](https://arxiv.org/abs/2607.21351v1)
- **Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation** <2026-07-23>  
  *Quazi Ishtiaque Mahmud, Nesreen K. Ahmed, Ali Jannesari*. [[Paper]](https://arxiv.org/abs/2607.20908v1)
- **Experience Augmented Policy Optimization for LLM Reasoning** <2026-07-22>  
  *Jinda Lu, Kexin Huang, Junkang Wu, Shuo Yang, Jinghan Li, Chiyu Ma, Shaohang Wei, Xiang Wang, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2606.30420v2)
- **Trace: A Taxonomy-Guided Environment for Multidomain Visual Reasoning** <2026-07-22>  
  *Md Tanvirul Alam*. [[Paper]](https://arxiv.org/abs/2607.19790v1)
- **SLPO: Scaling Latent Reasoning via a Surrogate Policy** <2026-07-22>  
  *Runyang You, Zhiyuan Liu, Yongqi Li, Wenjie Li*. [[Paper]](https://arxiv.org/abs/2607.19691v1)
- **ISO: An RLVR-Native Optimization Stack** <2026-07-21>  
  *Hanqing Zhu, Wenyan Cong, Zhizhou Sha, Sagnik Mukherjee, Xinyuan Song, David González-Martínez, Xiaoxia Wu, Yuandong Tian, Shiwei Liu, David Z. Pan, Zhangyang "Atlas" Wang*. [[Paper]](https://arxiv.org/abs/2607.19331v1)
- **Off-Context GRPO: Learning to Reason on Hard Problems using Privileged Information** <2026-07-21>  
  *Priyank Agrawal, Ankur Samanta, Shervin Ghasemlou, Jalaj Bhandari, Kavosh Asadi, Daniel Jiang, Aditya Modi*. [[Paper]](https://arxiv.org/abs/2607.19313v1)
- **The Price of Reasoning: Cost-Quality Tradeoffs in Reinforcement Learning for Neural Machine Translation** <2026-07-21>  
  *Michael Jungo, Aixiu An*. [[Paper]](https://arxiv.org/abs/2607.19226v1)
- **Reasoning Before Translation: Enhancing Legal Machine Translation with Structured Reasoning** <2026-07-21>  
  *Aixiu An, Michael Jungo, Eloi Eynard, Mark Drenhaus, Andreas Fischer, Jean Hennebert, Sébastien Rumley*. [[Paper]](https://arxiv.org/abs/2607.19181v1)
- **Adopting Reinforcement Learning with Verifiable Rewards for Molecular Generation** <2026-07-21>  
  *Mingxuan Ouyang, Hao Lan, Wanyu Lin*. [[Paper]](https://arxiv.org/abs/2607.19044v1)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-07-21>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan, Sophia Ananiadou*. [[Paper]](https://arxiv.org/abs/2606.08728v3)
- **LenGuard-GPC: Length Guarding with Guided-Prompt Consistency for Spatial Reasoning Reinforce Learning** <2026-07-19>  
  *Xingjian Tao, Yiwei Wang, Yujun Cai, Jing Tang*. [[Paper]](https://arxiv.org/abs/2607.17243v1)
- **Implicit Actor Critic Coupling via a Supervised Learning Framework for RLVR** <2026-07-18>  
  *Jiaming Li, Longze Chen, Ze Gong, Yukun Chen, Lu Wang, Wanwei He, Run Luo, Min Yang*. [[Paper]](https://arxiv.org/abs/2509.02522v3)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-07-17>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v1)
- **Atomic Design Transformer: Scaffold-Conditioned 3D Molecule Generation via xTB-Reward Reinforcement Learning** <2026-07-17>  
  *Takao Kotani*. [[Paper]](https://arxiv.org/abs/2607.15918v1)
- **Beyond Entropy: Correctness-Aware Advantage Shaping via Contrastive Policy Optimization** <2026-07-16>  
  *Weiwen Xu, Jia Liu, Hou Pong Chan, Long Li, Deng Cai, Min Chen, Hao Zhang*. [[Paper]](https://arxiv.org/abs/2607.14614v1)
- **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning** <2026-07-16>  
  *Xinyu Tang, Qianggang Cao, Yurou Liu, Yuliang Zhan, Xiaochong Lan, Yifan Li, Yuchen Yan, Han Peng, Zican Dong, Zhenduo Zhang, Tianshu Wang, Xinyu Kong, Zujie Wen, Wayne Xin Zhao, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2607.12395v2)
- **Non-vacuous Generalization Bounds for Reinforcement Learning with Verifiable Rewards** <2026-07-16>  
  *Yuxuan Zhu, Rohan Alur, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2607.14506v1)
- **SIVA-RL: Sensitivity-Invariance Visual Alignment for Multimodal Reinforcement Learning** <2026-07-15>  
  *Cheng Tang, Junzhi Ning, Min Cen, Wei Li, Xinyi Zeng, Pinxian Zeng, Rongbin Li, Qiming Zhu, Yuqiang Li, Junjun He, Yirong Chen, Ming Hu*. [[Paper]](https://arxiv.org/abs/2607.13931v1)
- **Joint On-and-Off Policy Learning for Vision-and-Language Navigation** <2026-07-15>  
  *Qingrong He, Lin Zhao, Kevin Zheng, Liang Lin*. [[Paper]](https://arxiv.org/abs/2607.13461v1)
- **SCOPE-RL: Optimizing Reasoning Paths Before and After Success** <2026-07-15>  
  *Xiaojian Liu, Han Xu, Jianqiang Xia, Zhixuan Li, Ke Xu, Yiwei Dai, Xinran Chen, Changwo Wu, Yuchen Li*. [[Paper]](https://arxiv.org/abs/2607.11506v2)
- **Demystifying On-Policy Distillation: Roles, Pathologies, and Regulations** <2026-07-15>  
  *Rui Wang, Hongru Wang, Yi Chen, Boyang Xue, Tianqing Fang, Wenhao Yu, Kam-Fai Wong*. [[Paper]](https://arxiv.org/abs/2607.13399v1)
- **Verifier-Based Reinforcement Fine-Tuning of Reasoning Models for Thermal Energy Storage Control** <2026-07-14>  
  *Takumi Shioda, Kohei Terashima, Tatsuo Nagai*. [[Paper]](https://arxiv.org/abs/2607.12856v1)
- **A Learning-Rate-Gated Failure of GRPO in a Small Language and Vision-Language Model Web Agent: A Controlled Null and Its Mechanism** <2026-07-14>  
  *Chengguang Gan, Zhixi Cai, Yunhao Liang, Hanjun Wei, Shiwen Ni, Qinghao Zhang*. [[Paper]](https://arxiv.org/abs/2607.12640v1)
- **Pigeonholing: how bad prompts hurt models, causing collapse and mistakes** <2026-07-14>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v2)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-07-13>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v3)
- **SCALECUA: Scaling Computer Use Agents with Verifiable Task Synthesis and Efficient Online RL** <2026-07-13>  
  *Bowen Lv, Xiao Liu, Yanyu Ren, Hanyu Lai, Bohao Jing, Hanchen Zhang, Yanxiao Zhao, Shuntian Yao, Jie Tang, Yuxiao Dong*. [[Paper]](https://arxiv.org/abs/2607.11185v1)
- **When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR** <2026-07-13>  
  *Chuyifei Zhang*. [[Paper]](https://arxiv.org/abs/2607.11022v1)
- **When RLVR Shrinks the Reasoning Boundary: Diagnosing Pass@k Inversion** <2026-07-12>  
  *Todd Zhou*. [[Paper]](https://arxiv.org/abs/2607.20543v1)
- **Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards** <2026-07-11>  
  *Pengfei Cai, Utkarsh Utkarsh, Alan Edelman, Christopher Vincent Rackauckas, Rafael Gomez-Bombarelli*. [[Paper]](https://arxiv.org/abs/2607.10474v1)
- **Large Behavior Model: A Promptable Digital Twin of the Retail Customer** <2026-07-10>  
  *Wachiravit Modecrua, Krittin Pachtrachai, Touchapon Kraisingkorn*. [[Paper]](https://arxiv.org/abs/2607.06993v2)
- **Compete Then Collaborate: Frontier AI Teachers Build a Verifiable Curriculum to Improve a Coding Student Beyond Imitation** <2026-07-09>  
  *Miseong Shawn Kim*. [[Paper]](https://arxiv.org/abs/2607.08255v1)
- **HeaPA: Difficulty-Aware Heap Sampling and On-Policy Query Augmentation for LLM Reinforcement Learning** <2026-07-09>  
  *Weiqi Wang, Xin Liu, Binxuan Huang, Hejie Cui, Rongzhi Zhang, Changlong Yu, Shuowei Jin, Jingfeng Yang, Qingyu Yin, Zhengyang Wang, Zheng Li, Yifan Gao, Priyanka Nigam, Bing Yin, Lihong Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.22448v2)
- **Weak-to-Strong Generalization via Direct On-Policy Distillation** <2026-07-08>  
  *Shiyuan Feng, Huan-ang Gao, Haohan Chi, Hanlin Wu, Zhilong Zhang, Zheng Jiang, Bingxiang He, Wei-Ying Ma, Ya-Qin Zhang, Hao Zhou*. [[Paper]](https://arxiv.org/abs/2607.05394v2)
- **Agon: Competitive Cross-Model RL with Implicit Rival Grading of Reasoning** <2026-07-08>  
  *Vladislav Beliaev*. [[Paper]](https://arxiv.org/abs/2607.07690v1)
- **RLVP: Penalize the Path, Reward the Outcome** <2026-07-08>  
  *Bojie Li, Noah Shi*. [[Paper]](https://arxiv.org/abs/2607.07435v1)
- **Selective Left-Shift: Turning Test-Time Compute and Difficulty-based Curation into Training Data for Low-Resource Code Generation** <2026-07-08>  
  *Didula Samaraweera, Anjana Supun, Srinath Perera*. [[Paper]](https://arxiv.org/abs/2607.07748v1)
- **Trading Human Curation for Synthetic Augmentation in RLVR** <2026-07-07>  
  *Akshansh, Leonardo Rosa Rodrigues, Michael Korostelev, Youssef Hassan, Mark E. Whiting*. [[Paper]](https://arxiv.org/abs/2606.03800v2)
- **When Does In-Context Search Help? A Sampling-Complexity Theory of Reflection-Driven Reasoning** <2026-07-07>  
  *Yotam Wolf, Noam Wies, Amnon Shashua*. [[Paper]](https://arxiv.org/abs/2607.06720v1)
- **Strategic Bargaining in Multi-Buyer Markets: Reinforcement Learning from Verifiable Rewards for LLM Negotiations** <2026-07-07>  
  *Shuze Daniel Liu, Claire Chen, Jiabao Sean Xiao, Xin Chen, David Simchi-Levi*. [[Paper]](https://arxiv.org/abs/2607.05863v1)
- **Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation** <2026-07-06>  
  *Muhammad Zain Amin, Kibele Sebnem Yildirim*. [[Paper]](https://arxiv.org/abs/2607.05541v1)
- **KAT-Coder-V2.5 Technical Report** <2026-07-06>  
  *Bo Huang, Fengxiang Li, Hao Xu, Haoyang Huang, Hongyi Fu, Jinhua Hao, Kun Yuan, Minglei Zhang, Pengcheng Xu, Shiyang Liu, Wenhao Zhuang, Yuze Shi, Zongxian Feng, Chao Wang, Cheng He, Chongling Rao, Deyu Cao, Fan Yang, Gang Xiong, Haochen Liu, Jiabao Li, Jian Liang, Jinghui Jia, Jingwen Chang, Jun Du, Junyu Shi, Min Li, Mingqi Wu, Qiang Gao, Shangpeng Yan, Shaotong Qi, Shu Xu, Shuo Zhou, Tiankuo Xu, Tong Zheng, Weilun Zhao, Xiancheng Meng, Xianda Sun, Xiaoyu Jiang, Xunhao Jia, Yao Xia, Yimeng Xu, Yinghan Cui, Yingpeng Chen, Yiwen Ning, Yong Wang, Yuxuan Sun, Zhongsheng Liu, Ming Sun, Cheng Luo, Chen Yang, Han Li, Kun Gai*. [[Paper]](https://arxiv.org/abs/2607.05471v1)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-07-06>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v3)
- **RolloutPipe: Overlapping Pipelined Rollout and Training in Disaggregated On-Policy LLM Reinforcement Learning** <2026-07-05>  
  *Rongjian Chen, Jianmin Hu, Kejiang Ye, Minxian Xu*. [[Paper]](https://arxiv.org/abs/2606.26997v2)
- **A Technical Survey of Reinforcement Learning Techniques for Large Language Models** <2026-07-04>  
  *Saksham Sahai Srivastava, Vaneet Aggarwal*. [[Paper]](https://arxiv.org/abs/2507.04136v2)
- **Understanding Reasoning from Pretraining to Post-Training** <2026-07-17>  
  *Jingyan Shen, Ang Li, Salman Rahman, Yifan Sun, Micah Goldblum, Matus Telgarsky, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2607.16097v1)
- **Atomic Design Transformer: Scaffold-Conditioned 3D Molecule Generation via xTB-Reward Reinforcement Learning** <2026-07-17>  
  *Takao Kotani*. [[Paper]](https://arxiv.org/abs/2607.15918v1)
- **Beyond Entropy: Correctness-Aware Advantage Shaping via Contrastive Policy Optimization** <2026-07-16>  
  *Weiwen Xu, Jia Liu, Hou Pong Chan, Long Li, Deng Cai, Min Chen, Hao Zhang*. [[Paper]](https://arxiv.org/abs/2607.14614v1)
- **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning** <2026-07-16>  
  *Xinyu Tang, Qianggang Cao, Yurou Liu, Yuliang Zhan, Xiaochong Lan, Yifan Li, Yuchen Yan, Han Peng, Zican Dong, Zhenduo Zhang, Tianshu Wang, Xinyu Kong, Zujie Wen, Wayne Xin Zhao, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2607.12395v2)
- **Non-vacuous Generalization Bounds for Reinforcement Learning with Verifiable Rewards** <2026-07-16>  
  *Yuxuan Zhu, Rohan Alur, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2607.14506v1)
- **SIVA-RL: Sensitivity-Invariance Visual Alignment for Multimodal Reinforcement Learning** <2026-07-15>  
  *Cheng Tang, Junzhi Ning, Min Cen, Wei Li, Xinyi Zeng, Pinxian Zeng, Rongbin Li, Qiming Zhu, Yuqiang Li, Junjun He, Yirong Chen, Ming Hu*. [[Paper]](https://arxiv.org/abs/2607.13931v1)
- **Joint On-and-Off Policy Learning for Vision-and-Language Navigation** <2026-07-15>  
  *Qingrong He, Lin Zhao, Kevin Zheng, Liang Lin*. [[Paper]](https://arxiv.org/abs/2607.13461v1)
- **SCOPE-RL: Optimizing Reasoning Paths Before and After Success** <2026-07-15>  
  *Xiaojian Liu, Han Xu, Jianqiang Xia, Zhixuan Li, Ke Xu, Yiwei Dai, Xinran Chen, Changwo Wu, Yuchen Li*. [[Paper]](https://arxiv.org/abs/2607.11506v2)
- **Demystifying On-Policy Distillation: Roles, Pathologies, and Regulations** <2026-07-15>  
  *Rui Wang, Hongru Wang, Yi Chen, Boyang Xue, Tianqing Fang, Wenhao Yu, Kam-Fai Wong*. [[Paper]](https://arxiv.org/abs/2607.13399v1)
- **Verifier-Based Reinforcement Fine-Tuning of Reasoning Models for Thermal Energy Storage Control** <2026-07-14>  
  *Takumi Shioda, Kohei Terashima, Tatsuo Nagai*. [[Paper]](https://arxiv.org/abs/2607.12856v1)
- **A Learning-Rate-Gated Failure of GRPO in a Small Language and Vision-Language Model Web Agent: A Controlled Null and Its Mechanism** <2026-07-14>  
  *Chengguang Gan, Zhixi Cai, Yunhao Liang, Hanjun Wei, Shiwen Ni, Qinghao Zhang*. [[Paper]](https://arxiv.org/abs/2607.12640v1)
- **Pigeonholing: how bad prompts hurt models, causing collapse and mistakes** <2026-07-14>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v2)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-07-13>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v3)
- **SCALECUA: Scaling Computer Use Agents with Verifiable Task Synthesis and Efficient Online RL** <2026-07-13>  
  *Bowen Lv, Xiao Liu, Yanyu Ren, Hanyu Lai, Bohao Jing, Hanchen Zhang, Yanxiao Zhao, Shuntian Yao, Jie Tang, Yuxiao Dong*. [[Paper]](https://arxiv.org/abs/2607.11185v1)
- **When the Reward Suite Is Leaky: A Preregistered Causal Contrast of Natural Verifier False Positives in RLVR** <2026-07-13>  
  *Chuyifei Zhang*. [[Paper]](https://arxiv.org/abs/2607.11022v1)
- **Reinforcement Learning with Verifiable Physics: Post-training LLMs with Continuous Rewards** <2026-07-11>  
  *Pengfei Cai, Utkarsh Utkarsh, Alan Edelman, Christopher Vincent Rackauckas, Rafael Gomez-Bombarelli*. [[Paper]](https://arxiv.org/abs/2607.10474v1)
- **Large Behavior Model: A Promptable Digital Twin of the Retail Customer** <2026-07-10>  
  *Wachiravit Modecrua, Krittin Pachtrachai, Touchapon Kraisingkorn*. [[Paper]](https://arxiv.org/abs/2607.06993v2)
- **Compete Then Collaborate: Frontier AI Teachers Build a Verifiable Curriculum to Improve a Coding Student Beyond Imitation** <2026-07-09>  
  *Miseong Shawn Kim*. [[Paper]](https://arxiv.org/abs/2607.08255v1)
- **HeaPA: Difficulty-Aware Heap Sampling and On-Policy Query Augmentation for LLM Reinforcement Learning** <2026-07-09>  
  *Weiqi Wang, Xin Liu, Binxuan Huang, Hejie Cui, Rongzhi Zhang, Changlong Yu, Shuowei Jin, Jingfeng Yang, Qingyu Yin, Zhengyang Wang, Zheng Li, Yifan Gao, Priyanka Nigam, Bing Yin, Lihong Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.22448v2)
- **Weak-to-Strong Generalization via Direct On-Policy Distillation** <2026-07-08>  
  *Shiyuan Feng, Huan-ang Gao, Haohan Chi, Hanlin Wu, Zhilong Zhang, Zheng Jiang, Bingxiang He, Wei-Ying Ma, Ya-Qin Zhang, Hao Zhou*. [[Paper]](https://arxiv.org/abs/2607.05394v2)
- **Agon: Competitive Cross-Model RL with Implicit Rival Grading of Reasoning** <2026-07-08>  
  *Vladislav Beliaev*. [[Paper]](https://arxiv.org/abs/2607.07690v1)
- **RLVP: Penalize the Path, Reward the Outcome** <2026-07-08>  
  *Bojie Li, Noah Shi*. [[Paper]](https://arxiv.org/abs/2607.07435v1)
- **Selective Left-Shift: Turning Test-Time Compute and Difficulty-based Curation into Training Data for Low-Resource Code Generation** <2026-07-08>  
  *Didula Samaraweera, Anjana Supun, Srinath Perera*. [[Paper]](https://arxiv.org/abs/2607.07748v1)
- **Trading Human Curation for Synthetic Augmentation in RLVR** <2026-07-07>  
  *Akshansh, Leonardo Rosa Rodrigues, Michael Korostelev, Youssef Hassan, Mark E. Whiting*. [[Paper]](https://arxiv.org/abs/2606.03800v2)
- **When Does In-Context Search Help? A Sampling-Complexity Theory of Reflection-Driven Reasoning** <2026-07-07>  
  *Yotam Wolf, Noam Wies, Amnon Shashua*. [[Paper]](https://arxiv.org/abs/2607.06720v1)
- **Strategic Bargaining in Multi-Buyer Markets: Reinforcement Learning from Verifiable Rewards for LLM Negotiations** <2026-07-07>  
  *Shuze Daniel Liu, Claire Chen, Jiabao Sean Xiao, Xin Chen, David Simchi-Levi*. [[Paper]](https://arxiv.org/abs/2607.05863v1)
- **Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation** <2026-07-06>  
  *Muhammad Zain Amin, Kibele Sebnem Yildirim*. [[Paper]](https://arxiv.org/abs/2607.05541v1)
- **KAT-Coder-V2.5 Technical Report** <2026-07-06>  
  *Bo Huang, Fengxiang Li, Hao Xu, Haoyang Huang, Hongyi Fu, Jinhua Hao, Kun Yuan, Minglei Zhang, Pengcheng Xu, Shiyang Liu, Wenhao Zhuang, Yuze Shi, Zongxian Feng, Chao Wang, Cheng He, Chongling Rao, Deyu Cao, Fan Yang, Gang Xiong, Haochen Liu, Jiabao Li, Jian Liang, Jinghui Jia, Jingwen Chang, Jun Du, Junyu Shi, Min Li, Mingqi Wu, Qiang Gao, Shangpeng Yan, Shaotong Qi, Shu Xu, Shuo Zhou, Tiankuo Xu, Tong Zheng, Weilun Zhao, Xiancheng Meng, Xianda Sun, Xiaoyu Jiang, Xunhao Jia, Yao Xia, Yimeng Xu, Yinghan Cui, Yingpeng Chen, Yiwen Ning, Yong Wang, Yuxuan Sun, Zhongsheng Liu, Ming Sun, Cheng Luo, Chen Yang, Han Li, Kun Gai*. [[Paper]](https://arxiv.org/abs/2607.05471v1)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-07-06>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v3)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-07-06>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan, Sophia Ananiadou*. [[Paper]](https://arxiv.org/abs/2606.08728v2)
- **RolloutPipe: Overlapping Pipelined Rollout and Training in Disaggregated On-Policy LLM Reinforcement Learning** <2026-07-05>  
  *Rongjian Chen, Jianmin Hu, Kejiang Ye, Minxian Xu*. [[Paper]](https://arxiv.org/abs/2606.26997v2)
- **A Technical Survey of Reinforcement Learning Techniques for Large Language Models** <2026-07-04>  
  *Saksham Sahai Srivastava, Vaneet Aggarwal*. [[Paper]](https://arxiv.org/abs/2507.04136v2)
- **ELVA: Exploring Ranking-Driven Universal Multimodal Retrieval** <2026-07-04>  
  *Yuhan Liu, Pei Fu, Hang Li, Yukun Qi, Chao Jiang, Jingwen Fu, Zhen Liu, Bin Qin, Zhenbo Luo, Jian Luan, Jingmin Xin*. [[Paper]](https://arxiv.org/abs/2606.20280v2)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-07-04>  
  *Sushant Mehta, Liudas Panavas, Suhaas Garre, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v3)
- **Towards Reliable Local Security Agents: Verifiable Post-Training for Linux Privilege Escalation** <2026-07-03>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v2)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2026-07-03>  
  *Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v4)
- **GR2 Technical Report** <2026-07-03>  
  *Yufei Li, Zaiwei Zhang, Mingfu Liang, Kavosh Asadi, Jay Xu, Jimmy Kim, Chongyang Bai, Jieyi Zhang, Hongye Xie, Prachi Agrawal, Dian Yu, Tianyi Chen, Jean-Pascal Billaud, Garret Buell, Yongkang Zhu, Sachin Patil, Brooke Bian, Zhou Fang, Kevin Huang, Shiva Sudanagunta, Yuzhen Huang, Emma Lu, Chris O'Brien, Yang Song, Lihong Li, Jacob Tao, Zhicheng Zhu, Chao Li, Gaoxiang Liu, Neil Wu, Zhongyin Hu, Li Han, Loki Chen, Ming Lei, Greg Rehm, Siyuan Song, Tianwei Zhang, Li Li, Ketan Singh, Yavuz Yetim, Ilyas Atishev, Satendra Gera, Ashkan Sadeghi, Rachel Yan, Nikko Mizutani, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Shuo Gu, Parish Aggarwal, Senthil Manickavelu, Kaushik Rangadurai, Zhi Hua, Frank Shyu, Ruchit Sharma, Liyuan Li, Shike Mei, Wenlin Chen, Santanu Kolay, Ben Schulte, Deepak Chandra, Yang Song, Sandeep Pandey, Xi Liu, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2606.31984v3)
- **Reinforcement Learning for Evidence-Seeking Diagnostic Reasoning with Large Language Models** <2026-07-03>  
  *Shengyi Hua, Kangzhe Hu, Conghui He, Xiaofan Zhang, Shaoting Zhang*. [[Paper]](https://arxiv.org/abs/2607.02983v1)
- **Incentivizing Vision Language Models to Search for Long Video Question Answering** <2026-07-03>  
  *Harsh Goel, S P Sharan, Sahil Shah, Minkyu Choi, Joungbin An, Kristen Grauman, Sandeep P. Chinchali*. [[Paper]](https://arxiv.org/abs/2607.02959v1)
- **Reward Granularity in RLVR: Comparing Process and Outcome Reward Structures for Mathematical Reasoning in Small Language Models** <2026-07-03>  
  *Anagha Radhakrishna Palandye, Rebecca Glick, Osheen Kaul*. [[Paper]](https://arxiv.org/abs/2607.02869v1)
- **Gradient Regularization Mitigates Reward Hacking in Reinforcement Learning from Human Feedback and Verifiable Rewards** <2026-07-03>  
  *Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.18037v2)
- **Reinforcement Learning for Data-Efficient Code-Switched ASR** <2026-07-02>  
  *Ziwei Ye, Peter Vickers*. [[Paper]](https://arxiv.org/abs/2607.02757v1)
- **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** <2026-07-02>  
  *Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Guanzhi Wang, Dantong Niu, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken Goldberg, Linxi "Jim" Fan*. [[Paper]](https://arxiv.org/abs/2603.22435v2)
- **DecompRL: Solving Harder Problems by Learning Modular Code Generation** <2026-07-02>  
  *Juliette Decugis, Fabian Gloeckle, Francis Bach, Taco Cohen, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.02390v1)
- **Many Voices, One Reward: Multi-Role Rubric Generation for LLM Judging and Reward Modeling** <2026-07-02>  
  *Dazhi Fu, Jiuding Yang, Yiwen Guo, Jicong Fan*. [[Paper]](https://arxiv.org/abs/2607.01830v1)
- **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** <2026-07-01>  
  *Ye Liu, Srijan Bansal, Bo Pang, Yang Li, Zeyu Leo Liu, Yifei Ming, Zixuan Ke, Shafiq Joty, Semih Yavuz*. [[Paper]](https://arxiv.org/abs/2607.01480v1)
- **Beyond Next-Token Prediction: An RLVR Proof of Concept for Tool-Use Agents on Atlassian Workflows** <2026-07-01>  
  *Karthikeya Aditya Vissa, Sankalp Mane, Ananya Mantravadi, Harshit Rajgarhia, Abhishek Mukherji*. [[Paper]](https://arxiv.org/abs/2607.01465v1)
- **Right in the Right Way: LM Training with Verifiable Rewards and Human Demonstrations** <2026-07-01>  
  *Mehul Damani, Isha Puri, Idan Shenfeld, Jacob Andreas*. [[Paper]](https://arxiv.org/abs/2607.01181v1)
- **A Survey of LLM-Driven Penetration Testing: Taxonomy, Co-Evolution, and Open Challenges** <2026-07-01>  
  *Zheyuan He, Jiaxun Dong, Zihao Li, Ting Chen, Gelei Deng, Feng Luo, Jinkun Ji, Yuanlong Cao, Xiapu Luo*. [[Paper]](https://arxiv.org/abs/2607.02605v1)
- **Active-GRPO: Adaptive Imitation and Self-Improving Reasoning for Molecular Optimization** <2026-07-01>  
  *Xuefeng Liu, Mingxuan Cao, Qinan Huang, Thomas Brettin, Rick Stevens, Le Cong*. [[Paper]](https://arxiv.org/abs/2607.00531v1)
- **Large Behavior Model: A Promptable Digital Twin of the Retail Customer** <2026-07-10>  
  *Wachiravit Modecrua, Krittin Pachtrachai, Touchapon Kraisingkorn*. [[Paper]](https://arxiv.org/abs/2607.06993v2)
- **Compete Then Collaborate: Frontier AI Teachers Build a Verifiable Curriculum to Improve a Coding Student Beyond Imitation** <2026-07-09>  
  *Miseong Shawn Kim*. [[Paper]](https://arxiv.org/abs/2607.08255v1)
- **HeaPA: Difficulty-Aware Heap Sampling and On-Policy Query Augmentation for LLM Reinforcement Learning** <2026-07-09>  
  *Weiqi Wang, Xin Liu, Binxuan Huang, Hejie Cui, Rongzhi Zhang, Changlong Yu, Shuowei Jin, Jingfeng Yang, Qingyu Yin, Zhengyang Wang, Zheng Li, Yifan Gao, Priyanka Nigam, Bing Yin, Lihong Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.22448v2)
- **Weak-to-Strong Generalization via Direct On-Policy Distillation** <2026-07-08>  
  *Shiyuan Feng, Huan-ang Gao, Haohan Chi, Hanlin Wu, Zhilong Zhang, Zheng Jiang, Bingxiang He, Wei-Ying Ma, Ya-Qin Zhang, Hao Zhou*. [[Paper]](https://arxiv.org/abs/2607.05394v2)
- **Agon: Competitive Cross-Model RL with Implicit Rival Grading of Reasoning** <2026-07-08>  
  *Vladislav Beliaev*. [[Paper]](https://arxiv.org/abs/2607.07690v1)
- **RLVP: Penalize the Path, Reward the Outcome** <2026-07-08>  
  *Bojie Li, Noah Shi*. [[Paper]](https://arxiv.org/abs/2607.07435v1)
- **Selective Left-Shift: Turning Test-Time Compute and Difficulty-based Curation into Training Data for Low-Resource Code Generation** <2026-07-08>  
  *Didula Samaraweera, Anjana Supun, Srinath Perera*. [[Paper]](https://arxiv.org/abs/2607.07748v1)
- **Trading Human Curation for Synthetic Augmentation in RLVR** <2026-07-07>  
  *Akshansh, Leonardo Rosa Rodrigues, Michael Korostelev, Youssef Hassan, Mark E. Whiting*. [[Paper]](https://arxiv.org/abs/2606.03800v2)
- **When Does In-Context Search Help? A Sampling-Complexity Theory of Reflection-Driven Reasoning** <2026-07-07>  
  *Yotam Wolf, Noam Wies, Amnon Shashua*. [[Paper]](https://arxiv.org/abs/2607.06720v1)
- **Strategic Bargaining in Multi-Buyer Markets: Reinforcement Learning from Verifiable Rewards for LLM Negotiations** <2026-07-07>  
  *Shuze Daniel Liu, Claire Chen, Jiabao Sean Xiao, Xin Chen, David Simchi-Levi*. [[Paper]](https://arxiv.org/abs/2607.05863v1)
- **Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation** <2026-07-06>  
  *Muhammad Zain Amin, Kibele Sebnem Yildirim*. [[Paper]](https://arxiv.org/abs/2607.05541v1)
- **KAT-Coder-V2.5 Technical Report** <2026-07-06>  
  *Bo Huang, Fengxiang Li, Hao Xu, Haoyang Huang, Hongyi Fu, Jinhua Hao, Kun Yuan, Minglei Zhang, Pengcheng Xu, Shiyang Liu, Wenhao Zhuang, Yuze Shi, Zongxian Feng, Chao Wang, Cheng He, Chongling Rao, Deyu Cao, Fan Yang, Gang Xiong, Haochen Liu, Jiabao Li, Jian Liang, Jinghui Jia, Jingwen Chang, Jun Du, Junyu Shi, Min Li, Mingqi Wu, Qiang Gao, Shangpeng Yan, Shaotong Qi, Shu Xu, Shuo Zhou, Tiankuo Xu, Tong Zheng, Weilun Zhao, Xiancheng Meng, Xianda Sun, Xiaoyu Jiang, Xunhao Jia, Yao Xia, Yimeng Xu, Yinghan Cui, Yingpeng Chen, Yiwen Ning, Yong Wang, Yuxuan Sun, Zhongsheng Liu, Ming Sun, Cheng Luo, Chen Yang, Han Li, Kun Gai*. [[Paper]](https://arxiv.org/abs/2607.05471v1)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-07-06>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v3)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-07-06>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan, Sophia Ananiadou*. [[Paper]](https://arxiv.org/abs/2606.08728v2)
- **RolloutPipe: Overlapping Pipelined Rollout and Training in Disaggregated On-Policy LLM Reinforcement Learning** <2026-07-05>  
  *Rongjian Chen, Jianmin Hu, Kejiang Ye, Minxian Xu*. [[Paper]](https://arxiv.org/abs/2606.26997v2)
- **A Technical Survey of Reinforcement Learning Techniques for Large Language Models** <2026-07-04>  
  *Saksham Sahai Srivastava, Vaneet Aggarwal*. [[Paper]](https://arxiv.org/abs/2507.04136v2)
- **ELVA: Exploring Ranking-Driven Universal Multimodal Retrieval** <2026-07-04>  
  *Yuhan Liu, Pei Fu, Hang Li, Yukun Qi, Chao Jiang, Jingwen Fu, Zhen Liu, Bin Qin, Zhenbo Luo, Jian Luan, Jingmin Xin*. [[Paper]](https://arxiv.org/abs/2606.20280v2)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-07-04>  
  *Sushant Mehta, Liudas Panavas, Suhaas Garre, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v3)
- **Towards Reliable Local Security Agents: Verifiable Post-Training for Linux Privilege Escalation** <2026-07-03>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v2)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2026-07-03>  
  *Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v4)
- **GR2 Technical Report** <2026-07-03>  
  *Yufei Li, Zaiwei Zhang, Mingfu Liang, Kavosh Asadi, Jay Xu, Jimmy Kim, Chongyang Bai, Jieyi Zhang, Hongye Xie, Prachi Agrawal, Dian Yu, Tianyi Chen, Jean-Pascal Billaud, Garret Buell, Yongkang Zhu, Sachin Patil, Brooke Bian, Zhou Fang, Kevin Huang, Shiva Sudanagunta, Yuzhen Huang, Emma Lu, Chris O'Brien, Yang Song, Lihong Li, Jacob Tao, Zhicheng Zhu, Chao Li, Gaoxiang Liu, Neil Wu, Zhongyin Hu, Li Han, Loki Chen, Ming Lei, Greg Rehm, Siyuan Song, Tianwei Zhang, Li Li, Ketan Singh, Yavuz Yetim, Ilyas Atishev, Satendra Gera, Ashkan Sadeghi, Rachel Yan, Nikko Mizutani, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Shuo Gu, Parish Aggarwal, Senthil Manickavelu, Kaushik Rangadurai, Zhi Hua, Frank Shyu, Ruchit Sharma, Liyuan Li, Shike Mei, Wenlin Chen, Santanu Kolay, Ben Schulte, Deepak Chandra, Yang Song, Sandeep Pandey, Xi Liu, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2606.31984v3)
- **Reinforcement Learning for Evidence-Seeking Diagnostic Reasoning with Large Language Models** <2026-07-03>  
  *Shengyi Hua, Kangzhe Hu, Conghui He, Xiaofan Zhang, Shaoting Zhang*. [[Paper]](https://arxiv.org/abs/2607.02983v1)
- **Incentivizing Vision Language Models to Search for Long Video Question Answering** <2026-07-03>  
  *Harsh Goel, S P Sharan, Sahil Shah, Minkyu Choi, Joungbin An, Kristen Grauman, Sandeep P. Chinchali*. [[Paper]](https://arxiv.org/abs/2607.02959v1)
- **Reward Granularity in RLVR: Comparing Process and Outcome Reward Structures for Mathematical Reasoning in Small Language Models** <2026-07-03>  
  *Anagha Radhakrishna Palandye, Rebecca Glick, Osheen Kaul*. [[Paper]](https://arxiv.org/abs/2607.02869v1)
- **Gradient Regularization Mitigates Reward Hacking in Reinforcement Learning from Human Feedback and Verifiable Rewards** <2026-07-03>  
  *Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.18037v2)
- **Reinforcement Learning for Data-Efficient Code-Switched ASR** <2026-07-02>  
  *Ziwei Ye, Peter Vickers*. [[Paper]](https://arxiv.org/abs/2607.02757v1)
- **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** <2026-07-02>  
  *Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Guanzhi Wang, Dantong Niu, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken Goldberg, Linxi "Jim" Fan*. [[Paper]](https://arxiv.org/abs/2603.22435v2)
- **DecompRL: Solving Harder Problems by Learning Modular Code Generation** <2026-07-02>  
  *Juliette Decugis, Fabian Gloeckle, Francis Bach, Taco Cohen, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.02390v1)
- **Many Voices, One Reward: Multi-Role Rubric Generation for LLM Judging and Reward Modeling** <2026-07-02>  
  *Dazhi Fu, Jiuding Yang, Yiwen Guo, Jicong Fan*. [[Paper]](https://arxiv.org/abs/2607.01830v1)
- **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** <2026-07-01>  
  *Ye Liu, Srijan Bansal, Bo Pang, Yang Li, Zeyu Leo Liu, Yifei Ming, Zixuan Ke, Shafiq Joty, Semih Yavuz*. [[Paper]](https://arxiv.org/abs/2607.01480v1)
- **Beyond Next-Token Prediction: An RLVR Proof of Concept for Tool-Use Agents on Atlassian Workflows** <2026-07-01>  
  *Karthikeya Aditya Vissa, Sankalp Mane, Ananya Mantravadi, Harshit Rajgarhia, Abhishek Mukherji*. [[Paper]](https://arxiv.org/abs/2607.01465v1)
- **Right in the Right Way: LM Training with Verifiable Rewards and Human Demonstrations** <2026-07-01>  
  *Mehul Damani, Isha Puri, Idan Shenfeld, Jacob Andreas*. [[Paper]](https://arxiv.org/abs/2607.01181v1)
- **A Survey of LLM-Driven Penetration Testing: Taxonomy, Co-Evolution, and Open Challenges** <2026-07-01>  
  *Zheyuan He, Jiaxun Dong, Zihao Li, Ting Chen, Gelei Deng, Feng Luo, Jinkun Ji, Yuanlong Cao, Xiapu Luo*. [[Paper]](https://arxiv.org/abs/2607.02605v1)
- **Active-GRPO: Adaptive Imitation and Self-Improving Reasoning for Molecular Optimization** <2026-07-01>  
  *Xuefeng Liu, Mingxuan Cao, Qinan Huang, Thomas Brettin, Rick Stevens, Le Cong*. [[Paper]](https://arxiv.org/abs/2607.00531v1)
- **Selective Expert Guidance for Effective and Diverse Exploration in Reinforcement Learning of LLMs** <2026-07-01>  
  *Zishang Jiang, Jinyi Han, Tingyun Li, Xinyi Wang, Sihang Jiang, Jiaqing Liang, Zhaoqian Dai, Shuguang Ma, Fei Yu, Yanghua Xiao*. [[Paper]](https://arxiv.org/abs/2510.04140v2)
- **Cornerstones or Stumbling Blocks? Deciphering the Rock Tokens in On-Policy Distillation** <2026-07-01>  
  *Yuxuan Jiang, Runchao Li, Shubhashis Roy Dipta, Dawei Li, Zhao Yang*. [[Paper]](https://arxiv.org/abs/2605.09253v4)
- **Verifiable Rewards for Calibrated Probabilistic Forecasting** <2026-06-30>  
  *Sadanand Singh, Allam Reddy, Manan Chopra*. [[Paper]](https://arxiv.org/abs/2607.00164v1)
- **Geometry-Preserving Orthonormal Initialization for Low-Rank Adaptation in RLVR** <2026-06-30>  
  *Ruijia Zhang, Jiacheng Zhu, Hanqing Zhu, Laixi Shi*. [[Paper]](https://arxiv.org/abs/2606.31813v1)
- **Disentangling Reasoning Logic to Resolve Explicit Knowledge Conflicts** <2026-06-30>  
  *Xianda Zheng, Zijian Huang, Meng-Fen Chiang, Jiamou Liu, Yuan Fang, Michael Witbrock, Kaiqi Zhao*. [[Paper]](https://arxiv.org/abs/2508.01273v3)
- **Think in English, Answer in Korean: Efficient Adaptation of Multilingual Tool-Using Agents** <2026-06-30>  
  *Utsav Garg, Sungjin Hong, Jason Jung, Justin Lee, Shaan Desai, Joon Hee Kim, Anirudh Shrinivason, Edmond Wen, Susie Park*. [[Paper]](https://arxiv.org/abs/2606.31648v1)
- **Which Tokens Matter? Adaptive Token Selection for RLVR with the Relative Surprisal Index** <2026-06-30>  
  *Outongyi Lv, Yanzhao Zheng, Yuanwei Zhang, Zhenghao Huang, Xingjun Wang, Baohua Dong, Hangcheng Zhu, Yingda Chen*. [[Paper]](https://arxiv.org/abs/2606.31575v1)
- **LightOnOCR: A 1B End-to-End Multilingual Vision-Language Model for State-of-the-Art OCR** <2026-06-30>  
  *Said Taghadouini, Adrien Cavaillès, Baptiste Aubertin*. [[Paper]](https://arxiv.org/abs/2601.14251v2)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-06-30>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v3)
- **Efficient and Trainable Language Model Test-Time Scaling via Local Branch Routing** <2026-06-29>  
  *Yutong Yin, Mingyu Jin, Jin Pan, Changyi Yang, Zijie Xia, Dhruv Pai, Shuming Hu, Zhen Zhang, Chenyang Zhao, Jinman Zhao, Wujiang Xu, Raymond Li, Xin Eric Wang, Julian McAuley, Zhaoran Wang*. [[Paper]](https://arxiv.org/abs/2606.25354v2)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-06-29>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v2)
- **Experience Augmented Policy Optimization for LLM Reasoning** <2026-06-29>  
  *Jinda Lu, Kexin Huang, Junkang Wu, Shuo Yang, Jinghan Li, Chiyu Ma, Shaohang Wei, Xiang Wang, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2606.30420v1)
- **From Search to Synthesis: Training LLMs as Zero-Shot Workflow Generators** <2026-06-29>  
  *Gan Luo, Zihan Qin, Bin Dong, Wotao Yin*. [[Paper]](https://arxiv.org/abs/2606.30704v1)
- **Are We Measuring Strategy or Phrasing? The Gap Between Surface- and Approach-Level Diversity in LLM Math Reasoning** <2026-06-29>  
  *Sangmook Lee, Minbeom Kim, Jeonghye Kim, Dohyung Kim, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2606.29985v1)
- **LatentRevise: Learning from Zero-Hit Reasoning** <2026-06-29>  
  *Yiqiu Guo, Xueting Han, Qi Jia, Guangtao Zhai, Jing Bai*. [[Paper]](https://arxiv.org/abs/2606.29938v1)
- **Beyond SFT-to-RL: Pre-alignment via Black-Box On-Policy Distillation for Multimodal RL** <2026-06-29>  
  *Sudong Wang, Weiquan Huang, Xiaomin Yu, Zuhao Yang, Hehai Lin, Keming Wu, Chaojun Xiao, Chen Chen, Wenxuan Wang, Beier Zhu, Yunjian Zhang, Chengwei Qin*. [[Paper]](https://arxiv.org/abs/2604.28123v3)
- **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** <2026-07-02>  
  *Letian Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Guanzhi Wang, Dantong Niu, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken Goldberg, Linxi "Jim" Fan*. [[Paper]](https://arxiv.org/abs/2603.22435v2)
- **DecompRL: Solving Harder Problems by Learning Modular Code Generation** <2026-07-02>  
  *Juliette Decugis, Fabian Gloeckle, Francis Bach, Taco Cohen, Gabriel Synnaeve*. [[Paper]](https://arxiv.org/abs/2607.02390v1)
- **Many Voices, One Reward: Multi-Role Rubric Generation for LLM Judging and Reward Modeling** <2026-07-02>  
  *Dazhi Fu, Jiuding Yang, Yiwen Guo, Jicong Fan*. [[Paper]](https://arxiv.org/abs/2607.01830v1)
- **GR2 Technical Report** <2026-07-01>  
  *Yufei Li, Zaiwei Zhang, Mingfu Liang, Kavosh Asadi, Jay Xu, Jimmy Kim, Chongyang Bai, Jieyi Zhang, Hongye Xie, Prachi Agrawal, Dian Yu, Tianyi Chen, Jean-Pascal Billaud, Garret Buell, YK, Zhu, Sachin Patil, Brooke Bian, Zhou Fang, Kevin Huang, Shiva Sudanagunta, Yuzhen Huang, Emma Lu, Chris O'Brien, Yang Song, Lihong Li, Jacob Tao, Zhicheng Zhu, Chao Li, Gaoxiang Liu, Neil Wu, Li Han, Loki Chen, Ming Lei, Greg Rehm, Siyuan Song, Tianwei Zhang, Li Li, Ketan Singh, Yavuz Yetim, Ilyas Atishev, Satendra Gera, Ashkan Sadeghi, Rachel Yan, Nikko Mizutani, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Shuo Gu, Parish Aggarwal, Kaushik Rangadurai, Zhi Hua, Frank Shyu, Ruchit Sharma, Liyuan Li, Shike Mei, Wenlin Chen, Santanu Kolay, Ben Schulte, Deepak Chandra, Adam, Song, Sandeep Pandey, Xi Liu, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2606.31984v2)
- **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** <2026-07-01>  
  *Ye Liu, Srijan Bansal, Bo Pang, Yang Li, Zeyu Leo Liu, Yifei Ming, Zixuan Ke, Shafiq Joty, Semih Yavuz*. [[Paper]](https://arxiv.org/abs/2607.01480v1)
- **Beyond Next-Token Prediction: An RLVR Proof of Concept for Tool-Use Agents on Atlassian Workflows** <2026-07-01>  
  *Karthikeya Aditya Vissa, Sankalp Mane, Ananya Mantravadi, Harshit Rajgarhia, Abhishek Mukherji*. [[Paper]](https://arxiv.org/abs/2607.01465v1)
- **Right in the Right Way: LM Training with Verifiable Rewards and Human Demonstrations** <2026-07-01>  
  *Mehul Damani, Isha Puri, Idan Shenfeld, Jacob Andreas*. [[Paper]](https://arxiv.org/abs/2607.01181v1)
- **Active-GRPO: Adaptive Imitation and Self-Improving Reasoning for Molecular Optimization** <2026-07-01>  
  *Xuefeng Liu, Mingxuan Cao, Qinan Huang, Thomas Brettin, Rick Stevens, Le Cong*. [[Paper]](https://arxiv.org/abs/2607.00531v1)
- **Selective Expert Guidance for Effective and Diverse Exploration in Reinforcement Learning of LLMs** <2026-07-01>  
  *Zishang Jiang, Jinyi Han, Tingyun Li, Xinyi Wang, Sihang Jiang, Jiaqing Liang, Zhaoqian Dai, Shuguang Ma, Fei Yu, Yanghua Xiao*. [[Paper]](https://arxiv.org/abs/2510.04140v2)
- **Cornerstones or Stumbling Blocks? Deciphering the Rock Tokens in On-Policy Distillation** <2026-07-01>  
  *Yuxuan Jiang, Runchao Li, Shubhashis Roy Dipta, Dawei Li, Zhao Yang*. [[Paper]](https://arxiv.org/abs/2605.09253v4)
- **Verifiable Rewards for Calibrated Probabilistic Forecasting** <2026-06-30>  
  *Sadanand Singh, Allam Reddy, Manan Chopra*. [[Paper]](https://arxiv.org/abs/2607.00164v1)
- **Geometry-Preserving Orthonormal Initialization for Low-Rank Adaptation in RLVR** <2026-06-30>  
  *Ruijia Zhang, Jiacheng Zhu, Hanqing Zhu, Laixi Shi*. [[Paper]](https://arxiv.org/abs/2606.31813v1)
- **Disentangling Reasoning Logic to Resolve Explicit Knowledge Conflicts** <2026-06-30>  
  *Xianda Zheng, Zijian Huang, Meng-Fen Chiang, Jiamou Liu, Yuan Fang, Michael Witbrock, Kaiqi Zhao*. [[Paper]](https://arxiv.org/abs/2508.01273v3)
- **Think in English, Answer in Korean: Efficient Adaptation of Multilingual Tool-Using Agents** <2026-06-30>  
  *Utsav Garg, Sungjin Hong, Jason Jung, Justin Lee, Shaan Desai, Joon Hee Kim, Anirudh Shrinivason, Edmond Wen, Susie Park*. [[Paper]](https://arxiv.org/abs/2606.31648v1)
- **Which Tokens Matter? Adaptive Token Selection for RLVR with the Relative Surprisal Index** <2026-06-30>  
  *Outongyi Lv, Yanzhao Zheng, Yuanwei Zhang, Zhenghao Huang, Xingjun Wang, Baohua Dong, Hangcheng Zhu, Yingda Chen*. [[Paper]](https://arxiv.org/abs/2606.31575v1)
- **LightOnOCR: A 1B End-to-End Multilingual Vision-Language Model for State-of-the-Art OCR** <2026-06-30>  
  *Said Taghadouini, Adrien Cavaillès, Baptiste Aubertin*. [[Paper]](https://arxiv.org/abs/2601.14251v2)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-06-30>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v3)
- **Efficient and Trainable Language Model Test-Time Scaling via Local Branch Routing** <2026-06-29>  
  *Yutong Yin, Mingyu Jin, Jin Pan, Changyi Yang, Zijie Xia, Dhruv Pai, Shuming Hu, Zhen Zhang, Chenyang Zhao, Jinman Zhao, Wujiang Xu, Raymond Li, Xin Eric Wang, Julian McAuley, Zhaoran Wang*. [[Paper]](https://arxiv.org/abs/2606.25354v2)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-06-29>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v2)
- **Experience Augmented Policy Optimization for LLM Reasoning** <2026-06-29>  
  *Jinda Lu, Kexin Huang, Junkang Wu, Shuo Yang, Jinghan Li, Chiyu Ma, Shaohang Wei, Xiang Wang, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2606.30420v1)
- **From Search to Synthesis: Training LLMs as Zero-Shot Workflow Generators** <2026-06-29>  
  *Gan Luo, Zihan Qin, Bin Dong, Wotao Yin*. [[Paper]](https://arxiv.org/abs/2606.30704v1)
- **Are We Measuring Strategy or Phrasing? The Gap Between Surface- and Approach-Level Diversity in LLM Math Reasoning** <2026-06-29>  
  *Sangmook Lee, Minbeom Kim, Jeonghye Kim, Dohyung Kim, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2606.29985v1)
- **LatentRevise: Learning from Zero-Hit Reasoning** <2026-06-29>  
  *Yiqiu Guo, Xueting Han, Qi Jia, Guangtao Zhai, Jing Bai*. [[Paper]](https://arxiv.org/abs/2606.29938v1)
- **Beyond SFT-to-RL: Pre-alignment via Black-Box On-Policy Distillation for Multimodal RL** <2026-06-29>  
  *Sudong Wang, Weiquan Huang, Xiaomin Yu, Zuhao Yang, Hehai Lin, Keming Wu, Chaojun Xiao, Chen Chen, Wenxuan Wang, Beier Zhu, Yunjian Zhang, Chengwei Qin*. [[Paper]](https://arxiv.org/abs/2604.28123v3)
- **Consistency as Inductive Bias: Learning Cross-View Invariance for Robust Multimodal Reasoning** <2026-06-29>  
  *Xin Zou, Haolin Deng, Yibo Yan, Shuliang Liu, Kening Zheng, Zhiwei Jin, Chen Chen, Haonan Lu, Xuming Hu*. [[Paper]](https://arxiv.org/abs/2606.29812v1)
- **On the Emergence of Implicit Curriculum in RLVR Learning Dynamics** <2026-06-29>  
  *Yu Huang, Zixin Wen, Yuejie Chi, Yuting Wei, Aarti Singh, Yingbin Liang, Yuxin Chen*. [[Paper]](https://arxiv.org/abs/2602.14872v3)
- **CaveAgent: Transforming LLMs into Stateful Runtime Operators** <2026-06-29>  
  *Maohao Ran, Zhenglin Wan, Cooper Lin, Yanting Zhang, Hongyu Xin, Hongwei Fan, Yibo Xu, Beier Luo, Yaxin Zhou, Wangbo Zhao, Lijie Yang, Lang Feng, Fuchao Yang, Jingxuan Wu, Yiqiao Huang, Chendong Ma, Yusen Huang, Dailing Jiang, Jianbo Deng, Sirui Han, Yang You, Bo An, Yike Guo, Jun Song*. [[Paper]](https://arxiv.org/abs/2601.01569v4)
- **ZeroCoder: Can LLMs Improve Code Generation Without Ground-Truth Supervision?** <2026-06-28>  
  *Lishui Fan, Mouxiang Chen, Tingwei Zhu, Kui Liu, Xin Xia, Shanping Li, Zhongxin Liu*. [[Paper]](https://arxiv.org/abs/2604.07864v2)
- **BV-Blend: Uncertainty-Weighted Historical Baselines for Stable Critic-Free RL with Verifiable Rewards** <2026-06-27>  
  *Yupeng Chang, Yuan Wu, Yi Chang*. [[Paper]](https://arxiv.org/abs/2606.28707v1)
- **Transferability for General Reasoning: An Automated Curriculum for Multi-Domain RLVR** <2026-06-27>  
  *Yongjin Yang, Jiarui Liu, Yinghui He, Lechen Zhang, Bernhard Schölkopf, Zhijing Jin*. [[Paper]](https://arxiv.org/abs/2606.25178v2)
- **Tandem Reinforcement Learning with Verifiable Rewards** <2026-06-26>  
  *Difan Jiao, Raghav Singhal, Robert West, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2606.28166v1)
- **LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation** <2026-06-26>  
  *Nicolas Baumann, Liam Boyle, Pu Deng, Edoardo Ghignone, Boyang Sun, Marc Pollefeys, Luca Benini, Michele Magno*. [[Paper]](https://arxiv.org/abs/2606.27871v1)
- **PerturbCellRL: Verifier-Guided Reinforcement Learning for Single-Cell Perturbation Prediction** <2026-06-26>  
  *Dongxia Wu, Mingyu Li, Yuhui Zhang, Anurendra Kumar, Emma Lundberg, Serena Yeung-Levy, Emily B. Fox*. [[Paper]](https://arxiv.org/abs/2606.27752v1)
- **Learning to Reason with Curriculum II: Compositional Generalization** <2026-06-26>  
  *Nived Rajaraman, Audrey Huang, Miroslav Dudik, Robert Schapire, Dylan Foster, Akshay Krishnamurthy*. [[Paper]](https://arxiv.org/abs/2606.27721v1)
- **Reinforcement Learning without Ground-Truth Solutions can Improve LLMs** <2026-06-25>  
  *Yingyu Lin, Qiyue Gao, Nikki Lijing Kuang, Xunpeng Huang, Kun Zhou, Tongtong Liang, Zhewei Yao, Yi-An Ma, Yuxiong He*. [[Paper]](https://arxiv.org/abs/2606.27369v1)
- **Learning from the Self-future: On-policy Self-distillation for dLLMs** <2026-06-25>  
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu*. [[Paper]](https://arxiv.org/abs/2606.18195v2)
- **RolloutPipe: Overlapping Pipelined Rollout and Training in Disaggregated On-Policy LLM Reinforcement Learning** <2026-06-25>  
  *Rongjian Chen, Jianmin Hu, Kejiang Ye, Minxian Xu*. [[Paper]](https://arxiv.org/abs/2606.26997v1)
- **GEOALIGN: Geometric Rollout Curation for Robust LLM Reinforcement Learning** <2026-06-25>  
  *Ting Zhou, Zhenqing Ling, Yiyang Zhao, Ying Shen, Daoyuan Chen*. [[Paper]](https://arxiv.org/abs/2606.26917v1)
- **EvoOptiGraph: Weakness-Driven Coevolution via Graph-Based Structural Generation for Optimization Modeling** <2026-06-25>  
  *Qingcan Kang, Mingyang Liu, Xiaojin Fu, Shixiong Kai, Tao Zhong, Mingxuan Yuan*. [[Paper]](https://arxiv.org/abs/2606.26578v1)
- **Spurious Rewards Paradox: Mechanistically Understanding How RLVR Activates Memorization Shortcuts in LLMs** <2026-06-24>  
  *Lecheng Yan, Ruizhe Li, Guanhua Chen, Qing Li, Jiahui Geng, Wenxi Li, Longyue Wang, Chenyang Lyu*. [[Paper]](https://arxiv.org/abs/2601.11061v2)
- **V-Zero: Answer-Label-Free On-Policy Distillation with Contrastive Evidence Gating for Fine-Grained Visual Reasoning** <2026-06-24>  
  *Haoxiang Sun, Zhihang Yi, Langxuan Deng, Yuhao Zhou, Peiqi Jia, Jian Zhao, Li Yuan, Jiancheng Lv, Tao Wang*. [[Paper]](https://arxiv.org/abs/2606.25319v1)
- **Geo-Strat-RL: Learning Geological Event Reasoning from Verifiable Tasks** <2026-06-23>  
  *Lukas Mosser*. [[Paper]](https://arxiv.org/abs/2606.25000v1)
- **ExTra: Exploratory Trajectory Optimization for Language Model Reinforcement Learning** <2026-06-23>  
  *Wenyang Hu, Junxiang Jia, Zhen Shu, Daniel Dahlmeier, See-Kiong Ng, Bryan Kian Hsiang Low*. [[Paper]](https://arxiv.org/abs/2606.24994v1)
- **Pigeonholing: Bad prompts hurt models to collapse and make mistakes** <2026-06-23>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v1)
- **Grounded Chess Reasoning in Language Models via Master Distillation** <2026-06-23>  
  *Zhenwei Tang, Qianfeng Wen, Seth Grief-Albert, Yahya Elgabra, Blair Yang, Honghua Dong, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2603.20510v2)
- **GR2: Generative Reasoning Re-ranker** <2026-06-23>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Wenlin Chen, Santanu Kolay, Sandeep Pandey, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v6)
- **Closing the Loop: Formally Verified Law as a Reward Signal for Self-Improving Legal AI** <2026-06-22>  
  *Armin Heydari, Torben Leowald*. [[Paper]](https://arxiv.org/abs/2606.23913v1)
- **SFT Overtraining Predicts Rank Inversion via Entropy Collapse Under RLVR** <2026-06-22>  
  *Siddharth Aphale, Kelly Liu*. [[Paper]](https://arxiv.org/abs/2606.18487v2)
- **Provable Benefits of RLVR over SFT for Reasoning Models: Learning to Backtrack Efficiently** <2026-06-22>  
  *Stanley Wei, Juno Kim*. [[Paper]](https://arxiv.org/abs/2606.22938v1)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-06-22>  
  *Sushant Mehta, Liudas Panavas, Suhaas Garre, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v2)
- **Tandem Reinforcement Learning with Verifiable Rewards** <2026-06-26>  
  *Difan Jiao, Raghav Singhal, Robert West, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2606.28166v1)
- **LocalNav: Distilling Frontier VLMs and Embodied RL for On-Device Object Goal Navigation** <2026-06-26>  
  *Nicolas Baumann, Liam Boyle, Pu Deng, Edoardo Ghignone, Boyang Sun, Marc Pollefeys, Luca Benini, Michele Magno*. [[Paper]](https://arxiv.org/abs/2606.27871v1)
- **PerturbCellRL: Verifier-Guided Reinforcement Learning for Single-Cell Perturbation Prediction** <2026-06-26>  
  *Dongxia Wu, Mingyu Li, Yuhui Zhang, Anurendra Kumar, Emma Lundberg, Serena Yeung-Levy, Emily B. Fox*. [[Paper]](https://arxiv.org/abs/2606.27752v1)
- **Learning to Reason with Curriculum II: Compositional Generalization** <2026-06-26>  
  *Nived Rajaraman, Audrey Huang, Miroslav Dudik, Robert Schapire, Dylan Foster, Akshay Krishnamurthy*. [[Paper]](https://arxiv.org/abs/2606.27721v1)
- **Reinforcement Learning without Ground-Truth Solutions can Improve LLMs** <2026-06-25>  
  *Yingyu Lin, Qiyue Gao, Nikki Lijing Kuang, Xunpeng Huang, Kun Zhou, Tongtong Liang, Zhewei Yao, Yi-An Ma, Yuxiong He*. [[Paper]](https://arxiv.org/abs/2606.27369v1)
- **Learning from the Self-future: On-policy Self-distillation for dLLMs** <2026-06-25>  
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu*. [[Paper]](https://arxiv.org/abs/2606.18195v2)
- **RolloutPipe: Overlapping Pipelined Rollout and Training in Disaggregated On-Policy LLM Reinforcement Learning** <2026-06-25>  
  *Rongjian Chen, Jianmin Hu, Kejiang Ye, Minxian Xu*. [[Paper]](https://arxiv.org/abs/2606.26997v1)
- **GEOALIGN: Geometric Rollout Curation for Robust LLM Reinforcement Learning** <2026-06-25>  
  *Ting Zhou, Zhenqing Ling, Yiyang Zhao, Ying Shen, Daoyuan Chen*. [[Paper]](https://arxiv.org/abs/2606.26917v1)
- **EvoOptiGraph: Weakness-Driven Coevolution via Graph-Based Structural Generation for Optimization Modeling** <2026-06-25>  
  *Qingcan Kang, Mingyang Liu, Xiaojin Fu, Shixiong Kai, Tao Zhong, Mingxuan Yuan*. [[Paper]](https://arxiv.org/abs/2606.26578v1)
- **Spurious Rewards Paradox: Mechanistically Understanding How RLVR Activates Memorization Shortcuts in LLMs** <2026-06-24>  
  *Lecheng Yan, Ruizhe Li, Guanhua Chen, Qing Li, Jiahui Geng, Wenxi Li, Longyue Wang, Chenyang Lyu*. [[Paper]](https://arxiv.org/abs/2601.11061v2)
- **Efficient and Trainable Language Model Test-Time Scaling via Local Branch Routing** <2026-06-24>  
  *Yutong Yin, Mingyu Jin, Jin Pan, Changyi Yang, Zijie Xia, Dhruv Pai, Shuming Hu, Zhen Zhang, Chenyang Zhao, Jinman Zhao, Wujiang Xu, Raymond Li, Xin Eric Wang, Julian McAuley, Zhaoran Wang*. [[Paper]](https://arxiv.org/abs/2606.25354v1)
- **V-Zero: Answer-Label-Free On-Policy Distillation with Contrastive Evidence Gating for Fine-Grained Visual Reasoning** <2026-06-24>  
  *Haoxiang Sun, Zhihang Yi, Langxuan Deng, Yuhao Zhou, Peiqi Jia, Jian Zhao, Li Yuan, Jiancheng Lv, Tao Wang*. [[Paper]](https://arxiv.org/abs/2606.25319v1)
- **Transferability for General Reasoning: An Automated Curriculum for Multi-Domain RLVR** <2026-06-23>  
  *Yongjin Yang, Jiarui Liu, Yinghui He, Lezhen Zhang, Bernhard Schölkopf, Zhijing Jin*. [[Paper]](https://arxiv.org/abs/2606.25178v1)
- **Geo-Strat-RL: Learning Geological Event Reasoning from Verifiable Tasks** <2026-06-23>  
  *Lukas Mosser*. [[Paper]](https://arxiv.org/abs/2606.25000v1)
- **ExTra: Exploratory Trajectory Optimization for Language Model Reinforcement Learning** <2026-06-23>  
  *Wenyang Hu, Junxiang Jia, Zhen Shu, Daniel Dahlmeier, See-Kiong Ng, Bryan Kian Hsiang Low*. [[Paper]](https://arxiv.org/abs/2606.24994v1)
- **Pigeonholing: Bad prompts hurt models to collapse and make mistakes** <2026-06-23>  
  *Hyunji Nam, Keertana Chidambaram, Dorottya Demszky, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2606.24267v1)
- **Grounded Chess Reasoning in Language Models via Master Distillation** <2026-06-23>  
  *Zhenwei Tang, Qianfeng Wen, Seth Grief-Albert, Yahya Elgabra, Blair Yang, Honghua Dong, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2603.20510v2)
- **GR2: Generative Reasoning Re-ranker** <2026-06-23>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Wenlin Chen, Santanu Kolay, Sandeep Pandey, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v6)
- **Closing the Loop: Formally Verified Law as a Reward Signal for Self-Improving Legal AI** <2026-06-22>  
  *Armin Heydari, Torben Leowald*. [[Paper]](https://arxiv.org/abs/2606.23913v1)
- **SFT Overtraining Predicts Rank Inversion via Entropy Collapse Under RLVR** <2026-06-22>  
  *Siddharth Aphale, Kelly Liu*. [[Paper]](https://arxiv.org/abs/2606.18487v2)
- **Provable Benefits of RLVR over SFT for Reasoning Models: Learning to Backtrack Efficiently** <2026-06-22>  
  *Stanley Wei, Juno Kim*. [[Paper]](https://arxiv.org/abs/2606.22938v1)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-06-22>  
  *Sushant Mehta, Liudas Panavas, Suhaas Garre, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v2)
- **What are Key Factors for Updates in RL for LLM Reasoning?** <2026-06-21>  
  *Peidong Wang, Demi Wang, Xufang Luo, Jiahang Xu, Xiaocui Yang, Shi Feng, Yuqing Yang, Dongsheng Li*. [[Paper]](https://arxiv.org/abs/2606.22570v1)
- **StepPO: Step-Aligned Policy Optimization for Agentic Reinforcement Learning** <2026-06-21>  
  *Daoyu Wang, Qingchuan Li, Mingyue Cheng, Jie Ouyang, Shuo Yu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.18401v4)
- **Curriculum Reinforcement Learning Can Incentivize Reasoning Capacity in LLMs Beyond the Base Model** <2026-06-21>  
  *Pengxiang Cai, Tianchen Fang, Xiaohan Li, Qingyuan Zeng, Guocong Li, Jintai Chen*. [[Paper]](https://arxiv.org/abs/2606.22317v1)
- **L20-Edu-135M: An Auditable Single-GPU Study of Data-Efficient Small Language Modeling** <2026-06-20>  
  *Yin Li*. [[Paper]](https://arxiv.org/abs/2606.22189v1)
- **When Does a Video-Language Model Stop Watching? Reward Strength Controls the Formation and Reversal of Visual Shortcuts in Multimodal RLVR** <2026-06-20>  
  *Zekun Xu*. [[Paper]](https://arxiv.org/abs/2606.22043v1)
- **Mat-Pref: Verifiable-Reward Training Improves Compositional Reasoning in Inorganic Materials** <2026-06-20>  
  *Sarrah R. Mikhail Leung, Taehan Kim, Jeongbin Park*. [[Paper]](https://arxiv.org/abs/2606.21830v1)
- **Discretizing Reward Models** <2026-06-19>  
  *Vijay Viswanathan, Shiqi Wang, Devamanyu Hazarika, Chirag Nagpal, Tongshuang Wu, Graham Neubig, Yuning Mao*. [[Paper]](https://arxiv.org/abs/2606.21795v1)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2026-06-19>  
  *Wai-Chung Kwan, Aryo Pradipta Gema, Joshua Ong Jun Leang, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v3)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-06-19>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v2)
- **When Do Intrinsic Rewards Work for Code Reasoning? A Comprehensive Study** <2026-06-18>  
  *Xiaolong Jin, Xuandong Zhao, Wenbo Guo, Xiangyu Zhang, Dawn Song*. [[Paper]](https://arxiv.org/abs/2606.20881v1)
- **Beyond Reasoning Gains: Mitigating General-Capability Forgetting in Large Reasoning Models** <2026-06-18>  
  *Hoang Phan, Xianjun Yang, Yuanshun Yao, Jingyu Zhang, Shengjie Bi, Xiaocheng Tang, Madian Khabsa, Lijuan Liu, Deren Lei*. [[Paper]](https://arxiv.org/abs/2510.21978v2)
- **ELVA: Exploring Ranking-Driven Universal Multimodal Retrieval** <2026-06-18>  
  *Yuhan Liu, Pei Fu, Hang Li, Yukun Qi, Chao Jiang, Jingwen Fu, Zhen Liu, Bin Qin, Zhenbo Luo, Jian Luan, Jingmin Xin*. [[Paper]](https://arxiv.org/abs/2606.20280v1)
- **Process-Verified Reinforcement Learning for Theorem Proving via Lean** <2026-06-18>  
  *Minsu Kim, Se-Young Yun*. [[Paper]](https://arxiv.org/abs/2606.20068v1)
- **VIMPO: Value-Implicit Policy Optimization for LLMs** <2026-06-18>  
  *Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song, Xuandong Zhao*. [[Paper]](https://arxiv.org/abs/2606.20008v1)
- **Beyond Entropy: Learning from Token-Level Distributional Deviations for LLM Reasoning** <2026-06-18>  
  *Xuanzhi Feng, Zhengyang Li, Zeyu Liu, Haoxi Li, Yuming Jiang, Bing Guo, Jingcai Guo, Jie Zhang, Song Guo*. [[Paper]](https://arxiv.org/abs/2606.19771v1)
- **Rethinking Reward Supervision: Rubric-Conditioned Self-Distillation** <2026-06-17>  
  *Siyi Gu, Jialin Chen, Sophia Zhou, Arman Cohan, Rex Ying*. [[Paper]](https://arxiv.org/abs/2606.19327v1)
- **STARE: Surprisal-Guided Token-Level Advantage Reweighting for Policy Entropy Stability** <2026-06-17>  
  *Haipeng Luo, Qingfeng Sun, Songli Wu, Can Xu, Wenfeng Deng, Han Hu, Yansong Tang*. [[Paper]](https://arxiv.org/abs/2606.19236v1)
- **Mechanism-Guided Selective Unlearning for RLVR-Induced Reasoning** <2026-06-17>  
  *Chenyu Zhou, Qiliang Jiang, Shuning Wu, Xu Zhou*. [[Paper]](https://arxiv.org/abs/2606.19222v1)
- **GraphPO: Graph-based Policy Optimization for Reasoning Models** <2026-06-17>  
  *Yuliang Zhan, Xinyu Tang, Jian Li, Dandan Zheng, Weilong Chai, Jingdong Chen, Jun Zhou, Ge Wu, Wenyue Tang, Hao Sun*. [[Paper]](https://arxiv.org/abs/2606.18954v1)
- **The Art of Interrogation: Consistency Amplifies Factuality in Spatial Reasoning** <2026-06-17>  
  *Theo Uscidda, Marta Tintore Gazulla, Maks Ovsjanikov, Federico Tombari, Leonidas Guibas*. [[Paper]](https://arxiv.org/abs/2606.11918v2)
- **Learning from Own Solutions: Self-Conditioned Credit Assignment for Reinforcement Learning with Verifiable Rewards** <2026-06-17>  
  *Yingyu Shan, Yuhang Guo, Zihao Cheng, Zeming Liu, Xiangrong Zhu, Xinyi Wang, Jiashu Yao, Wei Lin, Hongru Wang, Heyan Huang*. [[Paper]](https://arxiv.org/abs/2606.18810v1)
- **DeFAb: A Verifiable Benchmark for Defeasible Abduction in Foundation Models** <2026-06-17>  
  *Patrick Cooper, Alvaro Velasquez*. [[Paper]](https://arxiv.org/abs/2606.18557v1)
- **Sparsity Curse: Understanding RLVR Model Parameter Space from Model Merging** <2026-06-16>  
  *Chenrui Wu, Zexi Li, Jiajun Bu, Jiangchuan Liu, Haishuai Wang*. [[Paper]](https://arxiv.org/abs/2606.18521v1)
- **Beyond the Sampled Token: Preserving Candidate Support in RLVR** <2026-06-16>  
  *Ruotian Peng, Yi Ren, Zhouliang Yu, Weiyang Liu, Yandong Wen*. [[Paper]](https://arxiv.org/abs/2510.14807v3)
- **Disentangling Perception and Reasoning in Multimodal LLMs via Reward Design** <2026-06-15>  
  *Omar Sharif, Eftekhar Hossain, Nikhil Singh, Patrick Ng*. [[Paper]](https://arxiv.org/abs/2601.00215v2)
- **Rethinking Groups in Critic-Free RLVR** <2026-06-15>  
  *Yihong Wu, Liheng Ma, Lingfeng Xiao, Muzhi Li, Xinyu Wang, Yingxue Zhang, Jian-Yun Nie*. [[Paper]](https://arxiv.org/abs/2606.17250v1)
- **RL-Index: Reinforcement Learning for Retrieval Index Reasoning** <2026-06-15>  
  *Yongjia Lei, Nedim Lipka, Zhisheng Qi, Utkarsh Sahu, Koustava Goswami, Franck Dernoncourt, Ryan A. Rossi, Yu Wang*. [[Paper]](https://arxiv.org/abs/2606.16316v1)
- **A Gradient Perspective on RLVR Stability and Winner Advantage Policy Optimization** <2026-06-15>  
  *Prasanth YSS, Zhichen Ren, Rasa Hosseinzadeh, Ilan Gofman, Yuqi Chen, Zhaoyan Liu, Guangwei Yu, Jesse C. Cresswell, Satya Krishna Gorti*. [[Paper]](https://arxiv.org/abs/2606.16154v1)
- **Beyond Reasoning Gains: Mitigating General-Capability Forgetting in Large Reasoning Models** <2026-06-18>  
  *Hoang Phan, Xianjun Yang, Yuanshun Yao, Jingyu Zhang, Shengjie Bi, Xiaocheng Tang, Madian Khabsa, Lijuan Liu, Deren Lei*. [[Paper]](https://arxiv.org/abs/2510.21978v2)
- **ELVA: Exploring Ranking-Driven Universal Multimodal Retrieval** <2026-06-18>  
  *Yuhan Liu, Pei Fu, Hang Li, Yukun Qi, Chao Jiang, Jingwen Fu, Zhen Liu, Bin Qin, Zhenbo Luo, Jian Luan, Jingmin Xin*. [[Paper]](https://arxiv.org/abs/2606.20280v1)
- **Process-Verified Reinforcement Learning for Theorem Proving via Lean** <2026-06-18>  
  *Minsu Kim, Se-Young Yun*. [[Paper]](https://arxiv.org/abs/2606.20068v1)
- **VIMPO: Value-Implicit Policy Optimization for LLMs** <2026-06-18>  
  *Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song, Xuandong Zhao*. [[Paper]](https://arxiv.org/abs/2606.20008v1)
- **Beyond Entropy: Learning from Token-Level Distributional Deviations for LLM Reasoning** <2026-06-18>  
  *Xuanzhi Feng, Zhengyang Li, Zeyu Liu, Haoxi Li, Yuming Jiang, Bing Guo, Jingcai Guo, Jie Zhang, Song Guo*. [[Paper]](https://arxiv.org/abs/2606.19771v1)
- **Rethinking Reward Supervision: Rubric-Conditioned Self-Distillation** <2026-06-17>  
  *Siyi Gu, Jialin Chen, Sophia Zhou, Arman Cohan, Rex Ying*. [[Paper]](https://arxiv.org/abs/2606.19327v1)
- **STARE: Surprisal-Guided Token-Level Advantage Reweighting for Policy Entropy Stability** <2026-06-17>  
  *Haipeng Luo, Qingfeng Sun, Songli Wu, Can Xu, Wenfeng Deng, Han Hu, Yansong Tang*. [[Paper]](https://arxiv.org/abs/2606.19236v1)
- **Mechanism-Guided Selective Unlearning for RLVR-Induced Reasoning** <2026-06-17>  
  *Chenyu Zhou, Qiliang Jiang, Shuning Wu, Xu Zhou*. [[Paper]](https://arxiv.org/abs/2606.19222v1)
- **GraphPO: Graph-based Policy Optimization for Reasoning Models** <2026-06-17>  
  *Yuliang Zhan, Xinyu Tang, Jian Li, Dandan Zheng, Weilong Chai, Jingdong Chen, Jun Zhou, Ge Wu, Wenyue Tang, Hao Sun*. [[Paper]](https://arxiv.org/abs/2606.18954v1)
- **The Art of Interrogation: Consistency Amplifies Factuality in Spatial Reasoning** <2026-06-17>  
  *Theo Uscidda, Marta Tintore Gazulla, Maks Ovsjanikov, Federico Tombari, Leonidas Guibas*. [[Paper]](https://arxiv.org/abs/2606.11918v2)
- **Learning from Own Solutions: Self-Conditioned Credit Assignment for Reinforcement Learning with Verifiable Rewards** <2026-06-17>  
  *Yingyu Shan, Yuhang Guo, Zihao Cheng, Zeming Liu, Xiangrong Zhu, Xinyi Wang, Jiashu Yao, Wei Lin, Hongru Wang, Heyan Huang*. [[Paper]](https://arxiv.org/abs/2606.18810v1)
- **DeFAb: A Verifiable Benchmark for Defeasible Abduction in Foundation Models** <2026-06-17>  
  *Patrick Cooper, Alvaro Velasquez*. [[Paper]](https://arxiv.org/abs/2606.18557v1)
- **Sparsity Curse: Understanding RLVR Model Parameter Space from Model Merging** <2026-06-16>  
  *Chenrui Wu, Zexi Li, Jiajun Bu, Jiangchuan Liu, Haishuai Wang*. [[Paper]](https://arxiv.org/abs/2606.18521v1)
- **SFT Overtraining Predicts Rank Inversion via Entropy Collapse Under RLVR** <2026-06-16>  
  *Siddharth Aphale, Kelly Liu*. [[Paper]](https://arxiv.org/abs/2606.18487v1)
- **Learning from the Self-future: On-policy Self-distillation for dLLMs** <2026-06-16>  
  *Yifu Luo, Zeyu Chen, Haoyu Wang, Xinhao Hu, Yuxuan Zhang, Zhizhou Sha, Shiwei Liu*. [[Paper]](https://arxiv.org/abs/2606.18195v1)
- **Beyond the Sampled Token: Preserving Candidate Support in RLVR** <2026-06-16>  
  *Ruotian Peng, Yi Ren, Zhouliang Yu, Weiyang Liu, Yandong Wen*. [[Paper]](https://arxiv.org/abs/2510.14807v3)
- **Disentangling Perception and Reasoning in Multimodal LLMs via Reward Design** <2026-06-15>  
  *Omar Sharif, Eftekhar Hossain, Nikhil Singh, Patrick Ng*. [[Paper]](https://arxiv.org/abs/2601.00215v2)
- **Rethinking Groups in Critic-Free RLVR** <2026-06-15>  
  *Yihong Wu, Liheng Ma, Lingfeng Xiao, Muzhi Li, Xinyu Wang, Yingxue Zhang, Jian-Yun Nie*. [[Paper]](https://arxiv.org/abs/2606.17250v1)
- **RL-Index: Reinforcement Learning for Retrieval Index Reasoning** <2026-06-15>  
  *Yongjia Lei, Nedim Lipka, Zhisheng Qi, Utkarsh Sahu, Koustava Goswami, Franck Dernoncourt, Ryan A. Rossi, Yu Wang*. [[Paper]](https://arxiv.org/abs/2606.16316v1)
- **A Gradient Perspective on RLVR Stability and Winner Advantage Policy Optimization** <2026-06-15>  
  *Prasanth YSS, Zhichen Ren, Rasa Hosseinzadeh, Ilan Gofman, Yuqi Chen, Zhaoyan Liu, Guangwei Yu, Jesse C. Cresswell, Satya Krishna Gorti*. [[Paper]](https://arxiv.org/abs/2606.16154v1)
- **STRIDE: Strategic Trajectory Reasoning via Discriminative Estimation for Verifiable Reinforcement Learning** <2026-06-14>  
  *Qinjian Zhao, Zhihao Dou, Dinggen Zhang, Xiangyu Li, Chaoda Song, Zhongwei Wan, Xinpeng Li, Yanyan Zhang, Kaijie Chen, Qingtao Pan, Chengcheng Feng, Zhiqiang Gao, Xiaoyu Xia*. [[Paper]](https://arxiv.org/abs/2606.15866v1)
- **HarmRLVR: Weaponizing Verifiable Rewards for Harmful LLM Alignment** <2026-06-14>  
  *Yuexiao Liu, Lijun Li, Xingjun Wang, Jing Shao*. [[Paper]](https://arxiv.org/abs/2510.15499v2)
- **Localizing Credit at the Divergence: Path-Conditioned Self-Distillation for LLM Reasoning** <2026-06-14>  
  *Yu Li, Shu Hong, Tian Lan*. [[Paper]](https://arxiv.org/abs/2606.15576v1)
- **On the Geometry of On-Policy Distillation** <2026-06-14>  
  *Zhennan Shen, Yanshu Li, Qingyu Yin, Chak Tou Leong, Zhilin Wang, Yanxu Chen, Rongduo Han, Sunbowen Lee, Yi R. Fung*. [[Paper]](https://arxiv.org/abs/2606.07082v3)
- **Understanding Diversity Collapse in RLVR via the Lens of Overtraining** <2026-06-13>  
  *Suqin Yuan, Jinkun Chen, Jiyang Zheng, Muyang Li, Lei Feng, Dadong Wang, Tao Xiang, Tongliang Liu, Bo An*. [[Paper]](https://arxiv.org/abs/2606.15455v1)
- **Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning** <2026-06-12>  
  *NVIDIA, :, Aaron Blakeman, Aaron Thomas, Aastha Jhunjhunwala, Abhibha Gupta, Abhinav Khattar, Adam Rajfer, Adi Renduchintala, Adil Asif, Aditya Vavre, Adriana Flores Miranda, Ahmad Bilal, Aileen Zaman, Ajay Hotchandani, Akanksha Shukla, Akhiad Bercovich, Aleksander Ficek, Alex Gronskiy, Alex Kondratenko, Alex Steiner, Alex Ye, Alexander Bukharin, Alexandre Milesi, Ali Taghibakhshi, Alice Gatti, Alisa Liu, Alok Kumar, Amar Phanishayee, Ameya Sunil Mahabaleshwarkar, Amir Klein, Amit Zuker, Amnon Geifman, Anahita Bhiwandiwalla, Ananth Subramaniam, Andrea Santilli, Andrew Fulks, Andrew McHarg, Andrew Tao, Andrii Skliar, Anjulie Agrusa, Ankur Srivastava, Ankur Verma, Anna Shors, Anna Warno, Antoni-Joan Solergibert I Llaquet, Arham Mehta, Arkadiusz Nowaczynski, Arti Jain, Ashwath Aithal, Ashwin Poojary, Asif Ahamed, Asit Mishra, Asma Kuriparambil Thekkumpate, Atefeh Sohrabizadeh, Avinash Kaur, Avinash Vem, Ayush Dattagupta, Barath Subramaniam Anandan, Bardiya Sadeghi, Ben Lanir, Benedikt Schifferer, Besmira Nushi, Bilal Kartal, Bill Thiede, Bita Darvish Rouhani, Bo Deng, Bob Schatz, Boris Ginsburg, Boxin Wang, Brad Nemire, Brandon Norick, Brian Dang, Brian Westphal, Brian Yu, Brucek Khailany, Bryan Catanzaro, Carlo del Mundo, Caryln Aarish, Chankyu Lee, Chantal Hwang, Charbel Sakr, Charles Wang, Charlie Truong, Chen Cui, Cheng Cheng, Cheng-Ping Hsieh, Chenghao Zhang, Chenhui Deng, Chintan Patel, Chris Alexiuk, Christian Cosgrove, Christian Munley, Christine Harvey, Christopher Parisien, Chunyang Shen, Coco Li, Collin Neale, Cynthia Gao, Cyril Meurillon, Dan Gil, Dan Su, Dan Zhao, Dane Corneil, Daniel Afrimi, Daniel Egert, Daniel Korzekwa, Daniel Lo, Daniel Machlab, Daniel Serebrenik, Daniil Sorokin, Daria Gitman, Daria Levy, Darko Stosic, David Mosallanezhad, David Yu, Davit Karamyan, Deena Donia, Deep Debroy, Deepak Narayanan, Devin O'Kelly, Dheeraj Peri, Dhruv Nathawani, Di, Wu, Dima Rekesh, Divyanshu Kakwani, Donald Plummer, Dong Anh, Dongfeng Yu, Dongfu Jiang, Donnie Kim, Dorrin Poorkay, Duncan Riach, Dusan Stosic, Dustin VanStee, Eavan Meng, Edgar Minasyan, Edward Lin, Eileen Margaret Peters Long, Elad Sarafin, Elad Segal, Elena Lantz, Ellie Evans, Elliott Ning, Eric Chung, Eric Harper, Eric Pham-Hung, Eric Tramel, Eric Yang, Erick Galinkin, Erik Pounds, Erika Goncalves Goncalves, Evan Briones, Evan Wu, Evelina Bakhturina, Evgeny Tsykunov, Ewa Dobrowolska, Faisal Ladhak, Farzan Memarian, Fay Wang, Fei Jia, Felipe Soares, Felipe Vieira Frujeri, Feng Chen, Fengguang Lin, Ferenc Galko, Frank Sun, Frankie Siino, Frida Hou, Gal Hubara Agam, Gal Kaplun, Gantavya Bhatt, Gargi Prasad, Garvit Kulshreshtha, George Armstrong, Gerald Shen, Giulio Borghesi, Gordana Neskovic, Gorkem Batmaz, Grace Lam, Greg Mason, Greg Pauloski, Grigor Nalbandyan, Grzegorz Chlebus, Grzegorz Karch, Guan-Ting Liu, Guoming Zhang, Guyue Huang, Haggai Maron, Haifeng Qian, Haim Elisha, Haoxing Ren, Haran Kumar Shiv Kumar, Haribhau Hud, Harris Nover, Harrison Saturley Hall, Hayate Iso, Helen Ngo, Herbert Hum, Herman Sahota, Hexin Wang, Himanshu Soni, Hovhannes Tamoyan, Hua Li, Huanhuan Chen, Hui Li, Hui Wang, Huy Nguyen, Ian Chiles, Ido Galil, Ido Shahaf, Igor Gitman, Igor Shovkun, Ilya Loshchilov, Ingo Guehring, Itamar Schen, Itay Levy, Itay Neeman, Ivan Moshkov, Izik Golan, Izzy Putterman, Jaemin Choi, Jakub Slowikowski, Jan Kautz, Jane Polak Scowcroft, Jared Casper, Jatin Mitra, Jeffrey Glick, Jenny Chen, Jesse Oliver, Jiacheng Xu, Jiafan Zhu, Jialin Song, Jian Zhang, Jiantao Jiao, Jiaqi Zeng, Jie Lou, Jim King, Jimmy Zhang, Jingquan Wang, Jinhang Choi, Jinju Chu, Joey Conway, Joey Guman, Johan Jatko, Johannes Rausch, John Kamalu, John Roberts, Johnny Greco, Johnny Mensel, Jonah Alben, Jonas Yang, Jonathan Cohen, Jonathan Raiman, Joseph Jennings, Joshua Mabry, Joshua Pierce, Joyjit Daw, Julien Veron Vialard, Junkeun Yi, Jupinder Parmar, Kajal Jain, Kan Zhu, Kari Briski, Katherine Cheung, Katherine Luna, Keith Willowhawk, Keith Wyss, Keshav Santhanam, Kevin Shih, Kezhi Kong, Khanh Nguyen, Khushi Bhardwaj, Kirthi Shankar Sivamani, Konstantinos Krommydas, Krishna C. Puvvada, Krzysztof Pawelec, Kumar Anik, Kyle Keprios, Kylie Day, Lawrence McAfee, Leo Du, Leon Derczynski, Li Ding, Linda Liu, Lingjie Wu, Lior Kadoch, Lizzie Wei, Luis Vega, Luke Robison, Lun Su, Maarten Van Segbroeck, Maciej Jakub Mikulski, Maer Rodrigues de Melo, Magda Sypula, Mahan Fathi, Makesh Narsimhan Sreedhar, Makesh Tarun Chandran, Manoj Kilaru, Maor Ashkenazi, Marc Cuevas, Marc Romeijn, Marcin Chochowski, Mark Cai, Mark Mozolewski, Markus Kliegl, Marta Stepniewska-Dziubinska, Martyna Patelka, Mattei Machczynski, Matvei Novikov, Mauricio Ferrato, Maximilian Golub, Mehrzad Samadi, Melissa Corpuz, Mengru Wang, Mengxi Wu, Meredith Price, Meriem Boubdir, Micah Schaffer, Michael Andersch, Michael Boone, Michael Gschwind, Michael Lightstone, Michael Loh, Michal Bien, Michal Zawalski, Michelle Gill, Miguel Martinez, Mikail Khona, Mike Chrzanowski, Mike Houston, Mingyuan Ma, Minseok Lee, Mohamed Fawzy, Mohammad Dabbah, Mohammad Shoeybi, Mostofa Patwary, Nabin Mulepati, Najeeb Nabwani, Namit Dhameja, Narimane Hennouni, Natalie Hereth, Nathaniel Pinckney, Nave Algarici, Nave Assaf, Netanel Haber, Nicholas Knight, Nick Reamaroon, Nickson Quak, Nidhi Bhatia, Nikhil Desai, Nikolai Ludwig, Nima Tajbakhsh, Ning Xu, Nir Ailon, Nirmal Juluru, Nitin Nitin, Ofri Masad, Oleg Rybakov, Oleksii Hrinchuk, Oleksii Kuchaiev, Olivia Viessmann, Olivier Delalleau, Oluwatobi Olabiyi, Omer Ullman Argov, Omri Puny, Oren Tropp, Pablo Ribalta, Pallab Bhattacharya, Panos Lampropoulos, Parth Mannan, Pasha Shamis, Patrick Legresley, Paul Gibbons, Pavlo Molchanov, Pawel Morkisz, Peter Dykas, Peter Jin, Pierre-Yves Aquilanti, Pinky Xu, Piotr Januszewski, Piotr Laskiewicz, Pooya Jannaty, Prakash Gurumurthy, Pranav Prashant Thombre, Prasoon Varshney, Pritam Gundecha, Przemek Tredak, Puhui Meng, Qiyu Wan, Rabeeh Karimi Mahabadi, Rachel Oberman, Rachit Garg, Radha Sri-Tharan, Rahul Kandu, Rakshit Sanadhya, Ran El-Yaniv, Ran Zilberstein, Rasoul Shafipour, Ray Macalisang, Rayen Tian, Reka Kovacs, Renjie Pi, Rick Izzo, Rima Shahbazyan, Rishabh Garg, Rishi Puri, Rita Fernandes Neves, Ritchie Zhao, Ritika Borkar, Ritu Gala, Riyad Islam, Robert Clark, Robert Hesse, Robert Kirby, Roger Waleffe, Rohit Watve, Roi Koren, Ron Banner, Ruoxi Zhang, Russell J. Hewett, Ryan Prenger, Ryan Stewart, Ryota Egashira, Sadegh Mahdavi, Saee Paliwal, Sagar Singh, Sahil Modi, Salika Dave, Samantha Shinagawa, Samuel Kriman, Sandip Bhaskar, Sangkug Lym, Sanjay Kariyappa, Sanjeev Satheesh, Saran Vikas Murari, Satish Pasumarthi, Saurabh Mishra, Saurav Muralidharan, Scott Hara, Sean Narentharen, Selvaraj Anandaraj, Seonjin Na, Seonmeyong Bak, Seonmyeong Bak, Sepehr Sameni, Seph Mard, Serge Panev, Seth Henneman, Seth Poulos, Shahar Mor, Shantanu Acharya, Shaona Ghosh, Sharath Turuvekere Sreenivas, Sharon Mendelson, Shaun Kotek, Shawn Wang, Shay Aharon, Shaya Gharghabi, Sheng-Chieh Lin, Shi Chen, Shiqing Fan, Shirish Baskaran, Shreya Gopa, Shrimai Prabhumoye, Shubham Pachori, Shubham Toshniwal, Shuoyang Ding, Shwetha Krishnamurthy, Siddharth Singh, Simeng Sun, Sirshak Das, Sivakumar Arayandi Thottakara, Smita Ithape, Somshubra Majumdar, Soumye Singhal, Sri Harsha Singudasu, Sridhar Bhuvanapalli, Srimukh Veccham, Stas Sergienko, Stefania Alborghetti, Stephen Ge, Su Rong, Sugam Dipak Devare, Sukrit Rao, Sumeet Kumar Barua, Sungsoo Ha, Sunny Gai, Suriya Gunasekar, Suseella Panguluri, Suyog Gupta, Sviataslau Hinzburh, Sweta Priyadarshi, Syeda Nahida Akter, Talor Abramovich, Tan Bui, Tanay Varshney, Tatevik Ter-Hovhannisyan, Teodor-Dumitru Ene, Terry Kong, Thanh Do, Tianhe Zhang, Tiffany Moore, Tijmen Blankevoort, Tim Moon, Tiyasa Mitra, Tom Balough, Tomasz Grzegorzek, Tomasz Hliwiak, Tomer Asida, Tomer Bar Natan, Tomer Keren, Tomer Ronen, Tony Salim, Tony Wang, Traian Rebedea, Tugrul Konuk, Twinkle Vashishth, Udi Karpas, Ushnish De, Vahid Noorozi, Venkat Srinivasan, Venmugil Elango, Vibhor Agrawal, Victor Cui, Vijay Korthikanti, Vikas Mehta, Vinay Rao, Virginia Wu, Vitaly Kurin, Vitaly Lavrukhin, Vladimir Anisimov, Vu Pham, Wanli Jiang, Wasi Uddin Ahmad, Wataru Ishihara, Wei Du, Wei Ping, Weiheng Chai, Wenliang Dai, Wesley Helmholz, Will Jennings, Will Zhu, Wojciech Prazuch, Xiaowei Ren, Xiwen Yu, Yan Breek, Yang Chen, Yang Yu, Yangyi Chen, Yaniv Galron, Yashaswi Karnati, Yejin Choi, Yev Meyer, Yi-Fu Wu, Yian Zhang, Ying Lin, Yonatan Geifman, Yonggan Fu, Youngeun Kwon, Yu Yao, Yugi Guvvla, Yuki Huang, Yunsheng Liu, Zach Moshe, Zachary Newell, Zhilin Wang, Zhiyu Li, Zhongbo Zhu, Zhuolin Yang, Zihan Liu, Zijie Yan, Zsolt-Alon Wertheimer*. [[Paper]](https://arxiv.org/abs/2606.15007v1)
- **Dual-Uncertainty Guided Policy Learning for Multimodal Reasoning** <2026-06-12>  
  *Rui Liu, Dian Yu, Tong Zheng, Runpeng Dai, Zongxia Li, Wenhao Yu, Zhenwen Liang, Linfeng Song, Haitao Mi, Pratap Tokekar, Dong Yu*. [[Paper]](https://arxiv.org/abs/2510.01444v3)
- **CORA: Analyzing and bridging thinking-answer gap in Multimodal RLVR via Consistency-Oriented Reasoning Alignment** <2026-06-12>  
  *Jiayue Cao, Zhicong Lu, Xuehan Sun, Wei Jia, Hongling Zheng, Changyuan Tian, Zichuan Lin, Wenqian Lv, Nayu Liu*. [[Paper]](https://arxiv.org/abs/2606.14691v1)
- **Distributional Biases in Post-Training: A Markovian Analysis of Reasoning Trajectories** <2026-06-12>  
  *Dake Bu, Wei Huang, Andi Han, Atsushi Nitanda, Bo Xue, Qingfu Zhang, Hau-San Wong, Taiji Suzuki*. [[Paper]](https://arxiv.org/abs/2511.07368v3)
- **Dense Supervision, Sparse Updates: On the Sparsity and Geometry of On-Policy Distillation** <2026-06-12>  
  *Guo Yu, Wenlin Liu, Yulan Hu, Hao-Xuan Ma, Jun-Peng Jiang, Han-Jia Ye*. [[Paper]](https://arxiv.org/abs/2606.13657v2)
- **3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding** <2026-06-12>  
  *Xiongkun Linghu, Jiangyong Huang, Baoxiong Jia, Siyuan Huang*. [[Paper]](https://arxiv.org/abs/2603.04976v2)
- **ReSum: Synergizing LLM Reasoning and Summarization with Reinforcement Learning** <2026-06-11>  
  *Xucong Wang, Ziyu Ma, Yong Wang, Shidong Yang, Hailang Huang, Renda Li, Pengkun Wang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2606.13316v1)
- **One Token to Fool LLM-as-a-Judge** <2026-06-11>  
  *Yulai Zhao, Haolin Liu, Dian Yu, Sunyuan Kung, Meijia Chen, Haitao Mi, Dong Yu*. [[Paper]](https://arxiv.org/abs/2507.08794v3)
- **Self-Distillation Zero: Self-Revision Turns Binary Rewards into Dense Supervision** <2026-06-11>  
  *Yinghui He, Simran Kaur, Adithya Bhaskar, Yongjin Yang, Jiarui Liu, Narutatsu Ri, Liam Fowl, Abhishek Panigrahi, Danqi Chen, Sanjeev Arora*. [[Paper]](https://arxiv.org/abs/2604.12002v2)
- **PLaID++: A Preference Aligned Language Model for Targeted Inorganic Materials Design** <2026-06-11>  
  *Andy Xu, Rohan Desai, Larry Wang, Ethan Ritz, Gabriel Hope*. [[Paper]](https://arxiv.org/abs/2509.07150v4)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-06-10>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v1)
- **Rubric-Guided Self-Distillation: Post-Training Without Rubric Verifiers** <2026-06-10>  
  *MohammadHossein Rezaei, Anas Mahmoud, Zihao Wang, Utkarsh Tyagi, Advait Gosai, Razvan-Gabriel Dumitru, Aakash Sabharwal, Bing Liu, Yunzhong He*. [[Paper]](https://arxiv.org/abs/2606.12507v1)
- **Beyond Uniform Token-Level Trust Region in LLM Reinforcement Learning** <2026-06-10>  
  *Renjie Mao, Xiangxin Zhou, Lvfang Tao, Yixin Ding, Yu Shi, Yongguang Lin, Yuheng Wu, Honglin Zhu, Qian Qiu, Wenxi Zhu*. [[Paper]](https://arxiv.org/abs/2606.10968v2)
- **PIGEON: VLM-Driven Object Navigation via Points of Interest Selection** <2026-06-10>  
  *Cheng Peng, Zhenzhe Zhang, Xiaobao Wei, Yanhao Zhang, Heng Wang, Pengwei Wang, Zhongyuan Wang, Cheng Chi, Shanghang Zhang, Jing Liu*. [[Paper]](https://arxiv.org/abs/2511.13207v2)
- **TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning** <2026-06-09>  
  *Heming Zou, Qi Wang, Yun Qu, Yuhang Jiang, Lizhou Cai, Yixiu Mao, Ru Peng, Xin Xu, Weijie Liu, Kai Yang, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2606.11119v1)
- **An Industrial-Scale Insurance LLM Achieving Verifiable Domain Mastery and Hallucination Control without Competence Trade-offs** <2026-06-09>  
  *Qian Zhu, Xinnan Guo, Jingjing Huo, Jun Li, Pan Liu, Wenyan Yang, Wanqing Xu, Xuan Lin*. [[Paper]](https://arxiv.org/abs/2603.14463v2)
- **Bittensor Agent Arenas as a Trajectory Primitive: Distilling a Shopping Agent from ShoppingBench Subnet Traces** <2026-06-08>  
  *Shardul Bansal, Seth Schilbe, Jarrod Barnes*. [[Paper]](https://arxiv.org/abs/2606.10064v1)
- **Emergence of Context Characteristics Sensitivity in Large Language Models** <2026-06-08>  
  *Nadya Yuki Wangsajaya, Haeun Yu, Isabelle Augenstein*. [[Paper]](https://arxiv.org/abs/2606.09525v1)
- **CLPO: Curriculum Learning meets Policy Optimization for LLM Reasoning** <2026-06-08>  
  *Shijie Zhang, Zheng Xiao, Shiyu Liu, Guohao Sun, Kevin Zhang, Xiang Guo, Rujun Guo, Shaoyu Liu, Wangxiao Zhao, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2509.25004v2)
- **CapRL++: Unified Reinforcement Learning with Verifiable Rewards for Dense Image and Video Captioning** <2026-06-08>  
  *Penghui Yang, Long Xing, Xiaoyi Dong, Yuhang Zang, Yuhang Cao, Yibin Wang, Yujie Zhou, Jiazi Bu, Jianze Liang, Qidong Huang, Jiaqi Wang, Feng Wu, Dahua Lin*. [[Paper]](https://arxiv.org/abs/2606.09393v1)
- **Reasoning Arena: Trace Tournaments When Verifiable Rewards Fall Short** <2026-06-08>  
  *Han Zhou, Adam X. Yang, Laurence Aitchison, Anna Korhonen, Albert Q. Jiang*. [[Paper]](https://arxiv.org/abs/2606.09380v1)
- **Capability-Aligned Hierarchical Learning for Tool-Augmented LLMs** <2026-06-08>  
  *Haotong Yang, Ting Long, Yi Chang*. [[Paper]](https://arxiv.org/abs/2606.09371v1)
- **CUA-Gym: Scaling Verifiable Training Environments and Tasks for Computer-Use Agents** <2026-06-08>  
  *Bowen Wang, Dunjie Lu, Junli Wang, Tianyi Bai, Shixuan Liu, Zhipeng Zhang, Haiquan Wang, Hao Hu, Tianbao Xie, Shuai Bai, Dayiheng Liu, Que Shen, Junyang Lin, Tao Yu*. [[Paper]](https://arxiv.org/abs/2605.25624v2)
- **A Regret Minimization Framework on Preference Learning in Large Language Models** <2026-06-08>  
  *Suhwan Kim, Taehyun Cho, Geon-Hyeong Kim, Yu Jin Kim, Youngsoo Jang, Moontae Lee, Jungwoo Lee*. [[Paper]](https://arxiv.org/abs/2606.09124v1)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-06-08>  
  *Sushant Mehta, Liudas Panavas, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v1)
- **CORA: Analyzing and bridging thinking-answer gap in Multimodal RLVR via Consistency-Oriented Reasoning Alignment** <2026-06-12>  
  *Jiayue Cao, Zhicong Lu, Xuehan Sun, Wei Jia, Hongling Zheng, Changyuan Tian, Zichuan Lin, Wenqian Lv, Nayu Liu*. [[Paper]](https://arxiv.org/abs/2606.14691v1)
- **Distributional Biases in Post-Training: A Markovian Analysis of Reasoning Trajectories** <2026-06-12>  
  *Dake Bu, Wei Huang, Andi Han, Atsushi Nitanda, Bo Xue, Qingfu Zhang, Hau-San Wong, Taiji Suzuki*. [[Paper]](https://arxiv.org/abs/2511.07368v3)
- **Dense Supervision, Sparse Updates: On the Sparsity and Geometry of On-Policy Distillation** <2026-06-12>  
  *Guo Yu, Wenlin Liu, Yulan Hu, Hao-Xuan Ma, Jun-Peng Jiang, Han-Jia Ye*. [[Paper]](https://arxiv.org/abs/2606.13657v2)
- **3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding** <2026-06-12>  
  *Xiongkun Linghu, Jiangyong Huang, Baoxiong Jia, Siyuan Huang*. [[Paper]](https://arxiv.org/abs/2603.04976v2)
- **ReSum: Synergizing LLM Reasoning and Summarization with Reinforcement Learning** <2026-06-11>  
  *Xucong Wang, Ziyu Ma, Yong Wang, Shidong Yang, Hailang Huang, Renda Li, Pengkun Wang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2606.13316v1)
- **One Token to Fool LLM-as-a-Judge** <2026-06-11>  
  *Yulai Zhao, Haolin Liu, Dian Yu, Sunyuan Kung, Meijia Chen, Haitao Mi, Dong Yu*. [[Paper]](https://arxiv.org/abs/2507.08794v3)
- **Self-Distillation Zero: Self-Revision Turns Binary Rewards into Dense Supervision** <2026-06-11>  
  *Yinghui He, Simran Kaur, Adithya Bhaskar, Yongjin Yang, Jiarui Liu, Narutatsu Ri, Liam Fowl, Abhishek Panigrahi, Danqi Chen, Sanjeev Arora*. [[Paper]](https://arxiv.org/abs/2604.12002v2)
- **PLaID++: A Preference Aligned Language Model for Targeted Inorganic Materials Design** <2026-06-11>  
  *Andy Xu, Rohan Desai, Larry Wang, Ethan Ritz, Gabriel Hope*. [[Paper]](https://arxiv.org/abs/2509.07150v4)
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** <2026-06-10>  
  *Tianyu Ding, Jianhong Xin, Juan Pablo De la Cruz Weinstein*. [[Paper]](https://arxiv.org/abs/2606.12634v1)
- **Rubric-Guided Self-Distillation: Post-Training Without Rubric Verifiers** <2026-06-10>  
  *MohammadHossein Rezaei, Anas Mahmoud, Zihao Wang, Utkarsh Tyagi, Advait Gosai, Razvan-Gabriel Dumitru, Aakash Sabharwal, Bing Liu, Yunzhong He*. [[Paper]](https://arxiv.org/abs/2606.12507v1)
- **Beyond Uniform Token-Level Trust Region in LLM Reinforcement Learning** <2026-06-10>  
  *Renjie Mao, Xiangxin Zhou, Lvfang Tao, Yixin Ding, Yu Shi, Yongguang Lin, Yuheng Wu, Honglin Zhu, Qian Qiu, Wenxi Zhu*. [[Paper]](https://arxiv.org/abs/2606.10968v2)
- **The Art of Interrogation: Consistency Amplifies Factuality in Spatial Reasoning** <2026-06-10>  
  *Theo Uscidda, Marta Tintore Gazulla, Maks Ovsjanikov, Federico Tombari, Leonidas Guibas*. [[Paper]](https://arxiv.org/abs/2606.11918v1)
- **PIGEON: VLM-Driven Object Navigation via Points of Interest Selection** <2026-06-10>  
  *Cheng Peng, Zhenzhe Zhang, Xiaobao Wei, Yanhao Zhang, Heng Wang, Pengwei Wang, Zhongyuan Wang, Cheng Chi, Shanghang Zhang, Jing Liu*. [[Paper]](https://arxiv.org/abs/2511.13207v2)
- **On the Geometry of On-Policy Distillation** <2026-06-10>  
  *Zhennan Shen, Yanshu Li, Qingyu Yin, Chak Tou Leong, Zhilin Wang, Yanxu Chen, Rongduo Han, Sunbowen Lee, Yi R. Fung*. [[Paper]](https://arxiv.org/abs/2606.07082v2)
- **TRACE: A Unified Rollout Budget Allocation Framework for Efficient Agentic Reinforcement Learning** <2026-06-09>  
  *Heming Zou, Qi Wang, Yun Qu, Yuhang Jiang, Lizhou Cai, Yixiu Mao, Ru Peng, Xin Xu, Weijie Liu, Kai Yang, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2606.11119v1)
- **An Industrial-Scale Insurance LLM Achieving Verifiable Domain Mastery and Hallucination Control without Competence Trade-offs** <2026-06-09>  
  *Qian Zhu, Xinnan Guo, Jingjing Huo, Jun Li, Pan Liu, Wenyan Yang, Wanqing Xu, Xuan Lin*. [[Paper]](https://arxiv.org/abs/2603.14463v2)
- **Bittensor Agent Arenas as a Trajectory Primitive: Distilling a Shopping Agent from ShoppingBench Subnet Traces** <2026-06-08>  
  *Shardul Bansal, Seth Schilbe, Jarrod Barnes*. [[Paper]](https://arxiv.org/abs/2606.10064v1)
- **Emergence of Context Characteristics Sensitivity in Large Language Models** <2026-06-08>  
  *Nadya Yuki Wangsajaya, Haeun Yu, Isabelle Augenstein*. [[Paper]](https://arxiv.org/abs/2606.09525v1)
- **CLPO: Curriculum Learning meets Policy Optimization for LLM Reasoning** <2026-06-08>  
  *Shijie Zhang, Zheng Xiao, Shiyu Liu, Guohao Sun, Kevin Zhang, Xiang Guo, Rujun Guo, Shaoyu Liu, Wangxiao Zhao, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2509.25004v2)
- **CapRL++: Unified Reinforcement Learning with Verifiable Rewards for Dense Image and Video Captioning** <2026-06-08>  
  *Penghui Yang, Long Xing, Xiaoyi Dong, Yuhang Zang, Yuhang Cao, Yibin Wang, Yujie Zhou, Jiazi Bu, Jianze Liang, Qidong Huang, Jiaqi Wang, Feng Wu, Dahua Lin*. [[Paper]](https://arxiv.org/abs/2606.09393v1)
- **Reasoning Arena: Trace Tournaments When Verifiable Rewards Fall Short** <2026-06-08>  
  *Han Zhou, Adam X. Yang, Laurence Aitchison, Anna Korhonen, Albert Q. Jiang*. [[Paper]](https://arxiv.org/abs/2606.09380v1)
- **Capability-Aligned Hierarchical Learning for Tool-Augmented LLMs** <2026-06-08>  
  *Haotong Yang, Ting Long, Yi Chang*. [[Paper]](https://arxiv.org/abs/2606.09371v1)
- **CUA-Gym: Scaling Verifiable Training Environments and Tasks for Computer-Use Agents** <2026-06-08>  
  *Bowen Wang, Dunjie Lu, Junli Wang, Tianyi Bai, Shixuan Liu, Zhipeng Zhang, Haiquan Wang, Hao Hu, Tianbao Xie, Shuai Bai, Dayiheng Liu, Que Shen, Junyang Lin, Tao Yu*. [[Paper]](https://arxiv.org/abs/2605.25624v2)
- **A Regret Minimization Framework on Preference Learning in Large Language Models** <2026-06-08>  
  *Suhwan Kim, Taehyun Cho, Geon-Hyeong Kim, Yu Jin Kim, Youngsoo Jang, Moontae Lee, Jungwoo Lee*. [[Paper]](https://arxiv.org/abs/2606.09124v1)
- **ComplexConstraints and Beyond: Expert Rubrics for RLVR** <2026-06-08>  
  *Sushant Mehta, Liudas Panavas, Edwin Chen*. [[Paper]](https://arxiv.org/abs/2606.09118v1)
- **Correct Is Not Enough: Training Reasoning Planners with Executor-Grounded Rewards** <2026-06-08>  
  *Tianyang Han, Hengyu Shi, Junjie Hu, Xu Yang, Zhiling Wang, Junhao Su*. [[Paper]](https://arxiv.org/abs/2605.03862v4)
- **A Pre-Registered Causal Partition of Self-Consistency Elicitation and Reward Design in RLVR** <2026-06-08>  
  *Yuze Gao*. [[Paper]](https://arxiv.org/abs/2606.05932v2)
- **Stabilizing On-Policy Distillation for MLLM Reasoning with Global Normalization** <2026-06-08>  
  *Dongze Hao, Zhiwei Jin, Chen Chen, Haonan Lu*. [[Paper]](https://arxiv.org/abs/2606.09091v1)
- **INFUSER: Influence-Guided Self-Evolution Improves Reasoning** <2026-06-08>  
  *Siyu Chen, Miao Lu, Beining Wu, Heejune Sheen, Fengzhuo Zhang, Shuangning Li, Zhiyuan Li, Jose Blanchet, Tianhao Wang, Zhuoran Yang*. [[Paper]](https://arxiv.org/abs/2606.09052v1)
- **Graph-GRPO: Training Graph Flow Models with Reinforcement Learning** <2026-06-08>  
  *Baoheng Zhu, Deyu Bo, Delvin Ce Zhang, Xiao Wang*. [[Paper]](https://arxiv.org/abs/2603.10395v2)
- **Generative Reasoning Re-ranker** <2026-06-07>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Wenlin Chen, Santanu Kolay, Sandeep Pandey, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v5)
- **sGPO: Trading Inference FLOPs for Training Efficiency in RLVR** <2026-06-07>  
  *Shivchander Sudalairaj, Kai Xu, Akash Srivastava, Giorgio Giannone*. [[Paper]](https://arxiv.org/abs/2606.08854v1)
- **Momentum for Reasoning: Dense Intrinsic Signals in Policy Optimization** <2026-06-07>  
  *Hao Chen, Zhanming Shen, Liyao Li, Yanyu Chen, Xuhang Zhu, Xiaomeng Hu, Qi Zhang, Ru Peng, Xiaoyu Shen, Haobo Wang, Junbo Zhao*. [[Paper]](https://arxiv.org/abs/2606.08815v1)
- **Artificial Intelligence for Mathematical Reasoning: An Integrated Survey of Language Models, Neuro-symbolic Systems, and Verified Discovery** <2026-06-07>  
  *Syed Rifat Raiyan, Mohsinul Kabir, Hasan Mahmud, Md Kamrul Hasan*. [[Paper]](https://arxiv.org/abs/2606.08728v1)
- **PRPO: Perception-Reinforced Policy Optimization via Token-Level Dynamic Advantage Reshaping** <2026-06-07>  
  *Qiming Li, Tianlun Li, Xiaolong Cheng, Hangyu Li, Ruiyan Gong, Kangning Niu, Kaitao Jiang, Mu Xu*. [[Paper]](https://arxiv.org/abs/2606.08708v1)
- **Towards Long-Horizon Vessel Trajectory and Destination Forecasting with Reasoning Large Language Models** <2026-06-07>  
  *Hongwei Wang, Miao Zhou, Fengde Wang, Yuting Wang, Jiewen Yu, Jun-Yan He, Bohao Qu, Wanbing Zhang, Xiuju Fu, Qing Guo, Zipei Fan, Yingying Xing, Yi Yuan*. [[Paper]](https://arxiv.org/abs/2606.08633v1)
- **Ishigaki-IDS: An Open-Weight Verifier-Aware Model for Information Delivery Specification Drafting in Building Information Modeling** <2026-06-07>  
  *Ryo Kanazawa, Koyo Hidaka, Teppei Miyamoto, Takayuki Kato, Tomoki Ando, Chenguang Wang, Dayuan Jiang, Naofumi Fujita, Shuhei Saitoh, Atomu Kondo, Koki Arakawa, Daiho Nishioka*. [[Paper]](https://arxiv.org/abs/2606.08545v1)
- **PAEC: Position-Aware Entropy Calibration for LLM Reasoning in RLVR** <2026-06-07>  
  *Shumeng Yang, Yisu Liu, Jiayi Zheng, Zhaohui Yang, Linjing Li*. [[Paper]](https://arxiv.org/abs/2606.08543v1)
- **Sparrow: Sparse Rollout for Stable and Efficient Long-context RL of Large Language Models** <2026-06-07>  
  *Yang Zhou, Ranajoy Sadhukhan, Zhaofeng Sun, Zhuoming Chen, Souvik Kundu, Saket Dingliwal, Sai Muralidhar Jayanthi, Aram Galstyan, Haizhong Zheng, Beidi Chen*. [[Paper]](https://arxiv.org/abs/2606.08446v1)
- **CATPO: Critique-Augmented Tree Policy Optimization** <2026-06-06>  
  *Ayush Singh, Umang Goyal, Ankur Dahiya*. [[Paper]](https://arxiv.org/abs/2606.08346v1)
- **RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments** <2026-06-06>  
  *Zhiyuan Zeng, Hamish Ivison, Yiping Wang, Lifan Yuan, Shuyue Stella Li, Zhuorui Ye, Siting Li, Jacqueline He, Runlong Zhou, Tong Chen, Chenyang Zhao, Yulia Tsvetkov, Simon Shaolei Du, Natasha Jaques, Hao Peng, Pang Wei Koh, Hannaneh Hajishirzi*. [[Paper]](https://arxiv.org/abs/2511.07317v2)
- **ConSteer-RL: Steering Reasoning Capabilities in Large Language Models via Confidence-Aware Reinforcement Learning** <2026-06-06>  
  *Qing Miao, Yiming Zhao, Jing Yang, Chenxi Liu, Yuehai Chen, Yuewen Liu, Shaoyi Du, Badong Chen*. [[Paper]](https://arxiv.org/abs/2606.08088v1)
- **DyCo-RL: Dynamic Cross-Modal Coordination for Visual Reasoning** <2026-06-06>  
  *Hangui Lin, Yan Shu, Zhengyang Liang, Chi Liu, Xiangrui Liu, Minghao Qin, Teng Long, Zheng Liu, Nicu Sebe*. [[Paper]](https://arxiv.org/abs/2606.08035v1)
- **Customer-Agent: Overcoming Context Limitations in Ultra-Long Shopping Trajectories via Tool-Augmented Agents and RLVR** <2026-06-06>  
  *Hongye Liu, Rongmei Lin, Anurag Kashyap, Hejie Cui, Ricardo Henao, Besnik Fetahu, Bing Yin*. [[Paper]](https://arxiv.org/abs/2606.07995v1)
- **Reinforcement Learning from Rich Feedback with Distributional DAgger** <2026-06-05>  
  *Rishabh Agrawal, Jacob Fein-Ashley, Paria Rashidinejad*. [[Paper]](https://arxiv.org/abs/2606.05152v2)
- **CORE: Contrastive Reflection Enables Rapid Improvements in Reasoning** <2026-06-05>  
  *Linas Nasvytis, Simon Jerome Han, Ben Prystawski, Satchel Grant, Noah D. Goodman, Judith E. Fan*. [[Paper]](https://arxiv.org/abs/2605.28742v2)
- **Teaching the Way, Not the Answer: Privileged Tutoring Distillation for Multimodal Policy Optimization** <2026-06-05>  
  *Shizhe Xiang, Ke An, Wenlong Yu, Yue Liu, Jian Luan, Pei Fu, Qilong Wang*. [[Paper]](https://arxiv.org/abs/2606.07000v1)
- **Leveraging Error Diversity in Group Rollouts for Reinforcement Learning** <2026-06-05>  
  *Wenpu Liu, Yuqi Xu, Weichu Xie, Yongfu Zhu, Shuai Dong, Ziyue Wang, Wenqi Shao, Xiaoying Zhang, Tong Yang, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2605.17333v2)
- **StepPO: Step-Aligned Policy Optimization for Agentic Reinforcement Learning** <2026-06-05>  
  *Daoyu Wang, Qingchuan Li, Mingyue Cheng, Jie Ouyang, Shuo Yu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.18401v3)
- **On Advantage Estimates for Max@K Policy Gradients** <2026-06-04>  
  *Shota Takashiro, Soichiro Nishimori, Paavo Parmas, Yongmin Kim, Kohsei Matsutani, Gouki Minegishi, Yusuke Iwasawa, Takeshi Kojima, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2606.06080v1)
- **Reinforcement Learning from Rich Feedback with Distributional DAgger** <2026-06-05>  
  *Rishabh Agrawal, Jacob Fein-Ashley, Paria Rashidinejad*. [[Paper]](https://arxiv.org/abs/2606.05152v2)
- **CORE: Contrastive Reflection Enables Rapid Improvements in Reasoning** <2026-06-05>  
  *Linas Nasvytis, Simon Jerome Han, Ben Prystawski, Satchel Grant, Noah D. Goodman, Judith E. Fan*. [[Paper]](https://arxiv.org/abs/2605.28742v2)
- **On the Geometry of On-Policy Distillation** <2026-06-05>  
  *Zhennan Shen, Yanshu Li, Qingyu Yin, Chak Tou Leong, Zhilin Wang, Yanxu Chen, Rongduo Han, Sunbowen Lee, Yi R. Fung*. [[Paper]](https://arxiv.org/abs/2606.07082v1)
- **Teaching the Way, Not the Answer: Privileged Tutoring Distillation for Multimodal Policy Optimization** <2026-06-05>  
  *Shizhe Xiang, Ke An, Wenlong Yu, Yue Liu, Jian Luan, Pei Fu, Qilong Wang*. [[Paper]](https://arxiv.org/abs/2606.07000v1)
- **Leveraging Error Diversity in Group Rollouts for Reinforcement Learning** <2026-06-05>  
  *Wenpu Liu, Yuqi Xu, Weichu Xie, Yongfu Zhu, Shuai Dong, Ziyue Wang, Wenqi Shao, Xiaoying Zhang, Tong Yang, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2605.17333v2)
- **StepPO: Step-Aligned Policy Optimization for Agentic Reinforcement Learning** <2026-06-05>  
  *Daoyu Wang, Qingchuan Li, Mingyue Cheng, Jie Ouyang, Shuo Yu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.18401v3)
- **On Advantage Estimates for Max@K Policy Gradients** <2026-06-04>  
  *Shota Takashiro, Soichiro Nishimori, Paavo Parmas, Yongmin Kim, Kohsei Matsutani, Gouki Minegishi, Yusuke Iwasawa, Takeshi Kojima, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2606.06080v1)
- **MDP-GRPO: Stabilized Group Relative Policy Optimization for Multi-Constraint Instruction Following** <2026-06-04>  
  *Mohammad Mahdi Salmani-Zarchi, Zahra Rahimi, Heshaam Faili, Mohammad Javad Dousti*. [[Paper]](https://arxiv.org/abs/2606.06058v1)
- **A Pre-Registered Causal Partition of Self-Consistency Elicitation and Reward Design in RLVR** <2026-06-04>  
  *Yuze Gao*. [[Paper]](https://arxiv.org/abs/2606.05932v1)
- **SALT: When More Rollouts Don't Help in Group-Based Policy Optimization and How to Make Them Matter** <2026-06-04>  
  *Powei Chang, Jinpeng Zhang, Chaoqun Sun, MiniWell Tsao, Lianrui Li, Jianxiang Xiang, Chenyu Wang, Yukang Gao, Dongying Kong*. [[Paper]](https://arxiv.org/abs/2606.05800v1)
- **SUPERNOVA: Eliciting General Reasoning in LLMs with Reinforcement Learning on Natural Instructions** <2026-06-04>  
  *Ashima Suvarna, Kendrick Phan, Mehrab Beikzadeh, Hritik Bansal, Saadia Gabriel*. [[Paper]](https://arxiv.org/abs/2604.08477v2)
- **Learning Self-Correction in Vision-Language Models via Rollout Augmentation** <2026-06-04>  
  *Yi Ding, Ziliang Qiu, Bolian Li, Ruqi Zhang*. [[Paper]](https://arxiv.org/abs/2602.08503v2)
- **Rollout-Level Advantage-Prioritized Experience Replay for GRPO** <2026-06-04>  
  *Gyeongtae Yoo, Sanghyeok Park, Soohyuk Jang, Ik-hwan Kim, Sungroh Yoon*. [[Paper]](https://arxiv.org/abs/2606.04560v2)
- **Selective-Advantage Entropy-Adaptive Horizon GRPO: Asymmetric Token-Level Discounting for Efficient Reinforcement Learning of Language Models** <2026-06-03>  
  *Chirag Chawla, Rohan Charudatt Salvi, Madhav S. Baidya*. [[Paper]](https://arxiv.org/abs/2606.05434v1)
- **Policy-Conditioned Counterfactual Credit for Verifiable Reinforcement Learning of Long-Horizon Language Agents** <2026-06-03>  
  *Renwei Meng*. [[Paper]](https://arxiv.org/abs/2606.05263v1)
- **GRAIL: Gradient-Reweighted Advantages for Reinforcement Learning with Verifiable Rewards** <2026-06-03>  
  *Tej Deep Pala, Vernon Toh, Soujanya Poria*. [[Paper]](https://arxiv.org/abs/2606.04889v1)
- **Entropy Is Not Enough: Unlocking Effective Reinforcement Learning for Visual Reasoning via Vision-Anchored Token Selection** <2026-06-03>  
  *Senjie Jin, Peixin Wang, Boyang Liu, Xiaoran Fan, Shuo Li, Zhiheng Xi, Jiazheng Zhang, Yuhao Zhou, Tao Gui, Qi Zhang, Xuanjing Huang*. [[Paper]](https://arxiv.org/abs/2606.03937v2)
- **Aryabhata 2: Scaling Reinforcement Learning for Advanced STEM Reasoning** <2026-06-03>  
  *Ritvik Rastogi, Vishal Singh, Tejas Chaudhari, Sandeep Varma*. [[Paper]](https://arxiv.org/abs/2605.28829v2)
- **GeoMin: Data-Efficient Semi-Supervised RLVR via Geometric Distribution Modeling** <2026-06-03>  
  *Guangcheng Zhu, Shenzhi Yang, Haobo Wang, Xing Zheng, Yingfan MA, Xuening Feng, Zhongqi Chen, Kai Tang, Zhengqing Zang, Bowen Song, Weiqiang Wang, Gang Chen*. [[Paper]](https://arxiv.org/abs/2606.04516v1)
- **Smart Picks in the Dark: Towards Efficient RLVR for Reasoning via Tracing Metacognitive Pivots** <2026-06-03>  
  *Guangcheng Zhu, Shenzhi Yang, Haobo Wang, Xing Zheng, Yingfan MA, Xuening Feng, Zhongqi Chen, Bowen Song, Weiqiang Wang, Gang Chen*. [[Paper]](https://arxiv.org/abs/2606.04503v1)
- **Beyond Correctness: Rewarding Faithful Reasoning in Retrieval-Augmented Generation** <2026-06-03>  
  *Zhichao Xu, Zongyu Wu, Yun Zhou, Aosong Feng, Kang Zhou, Sangmin Woo, Kiran Ramnath, Yijun Tian, Xuan Qi, Weikang Qiu, Lin Lee Cheong, Haibo Ding*. [[Paper]](https://arxiv.org/abs/2510.13272v3)
- **Policy Improvement Reinforcement Learning** <2026-06-03>  
  *Huaiyang Wang, Xiaojie Li, Deqing Wang, Haoyi Zhou, Zixuan Huang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2604.00860v3)
- **Good Reasoning Makes Good Demonstrations: Implicit Reasoning Quality Supervision via In-Context Reinforcement Learning** <2026-06-03>  
  *Tiehua Mei, Minxuan Lv, Leiyu Pan, Zhenpeng Su, Hongru Hou, Hengrui Chen, Ao Xu, Deqing Yang*. [[Paper]](https://arxiv.org/abs/2603.09803v2)
- **Efficiently Aligning Language Models with Online Natural Language Feedback** <2026-06-02>  
  *Christine Ye, Joe Benton*. [[Paper]](https://arxiv.org/abs/2605.04356v2)
- **QUBRIC: Co-Designing Queries and Rubrics for RL Beyond Verifiable Rewards** <2026-06-02>  
  *Rongzhi Zhang, Rui Feng, Zhihan Zhang, Jingfeng Yang, Qingyu Yin, Xin Liu, Zixuan Zhang, Priyanka Nigam, Bing Yin, Tuo Zhao, Chao Zhang*. [[Paper]](https://arxiv.org/abs/2606.03968v1)
- **Trading Human Curation for Synthetic Augmentation in RLVR** <2026-06-02>  
  *Akshansh, Leonardo Rosa Rodrigues, Michael Korostelev, Youssef Hassan, Mark E. Whiting*. [[Paper]](https://arxiv.org/abs/2606.03800v1)
- **Exploiting Verification-Generation Gap: Test-Time Reinforcement Learning with Confidence-Conditioned Verification** <2026-06-02>  
  *Jiahui Li, Jianfeng Shan, Wenpei Chen, Shunyu Wu, Jian Lou, Wenjie Feng, Dan Li, See-Kiong Ng*. [[Paper]](https://arxiv.org/abs/2606.03608v1)
- **Eliciting Complex Spatial Reasoning in MLLMs through Wide-Baseline Matching** <2026-06-02>  
  *Hao Zhong, Muzhi Zhu, Shenyan Zeng, Anzhou Li, Cong Chen, Hua Geng, Duochao Shi, Wentao Ye, Tao Lin, Hao Chen, Chunhua Shen*. [[Paper]](https://arxiv.org/abs/2606.03577v1)
- **ThoughtFold: Folding Reasoning Chains via Introspective Preference Learning** <2026-06-02>  
  *Ziyan Liu, Xueda Shen, Yuzhe Gu, Songyang Gao, Kuikun Liu, Guangran Cheng, Chengqi Lyu, Dahua Lin, Wenwei Zhang, Kai Chen*. [[Paper]](https://arxiv.org/abs/2606.03503v1)
- **Breaking the Self-Confirming Loop: Diagnosing and Mitigating Systemic Reward Bias in Self-Rewarding RL** <2026-06-02>  
  *Chuyi Tan, Peiwen Yuan, Xinglin Wang, Yiwei Li, Shaoxiong Feng, Yueqi Zhang, Jiayi Shi, Ji Zhang, Boyuan Pan, Yao Hu, Kan Li*. [[Paper]](https://arxiv.org/abs/2510.08977v2)
- **UR$^2$: Unify RAG and Reasoning through Reinforcement Learning** <2026-06-02>  
  *Weitao Li, Boran Xiang, Xiaolong Wang, Zhinan Gou, Weizhi Ma, Yang Liu*. [[Paper]](https://arxiv.org/abs/2508.06165v5)
- **Right Makes Might: Aligning Verified Hidden States Empowers RL Reasoning** <2026-06-02>  
  *Ziyue Wang, Aomufei Yuan, Yongfu Zhu, Shuai Dong, Wenpu Liu, Yiran Yao, Weichu Xie, Yuqi Xu, Caoyuan Ma, Wenqi Shao, Xiaoying Zhang, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2606.03234v1)
- **Learning to Solve, Forgetting to Retain: Correct-Set Turnover in RLVR** <2026-06-02>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Peng Fu, Zheng Lin*. [[Paper]](https://arxiv.org/abs/2606.03087v1)
- **Self-Distilled Policy Gradient** <2026-06-02>  
  *Yifeng Liu, Shiyuan Zhang, Yifan Zhang, Quanquan Gu*. [[Paper]](https://arxiv.org/abs/2606.04036v1)
- **Hint-Guided Diversified Policy Optimization for LLM Reasoning** <2026-06-02>  
  *Zhiyu Cao, Kaixin Wu, Mingjie Zhong, Peifeng Li, Xiaobo Li, Can Ye, Qiaoming Zhu*. [[Paper]](https://arxiv.org/abs/2606.03021v1)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-06-01>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v3)
- **Are Full Rollouts Necessary for On-Policy Distillation?** <2026-06-01>  
  *Yaocheng Zhang, Jiajun Chai, Yuqian Fu, Songjun Tu, Xiaohan Wang, Wei Lin, Guojun Yin, Qichao Zhang, Yuanheng Zhu, Dongbin Zhao*. [[Paper]](https://arxiv.org/abs/2605.31490v2)
- **SafeMCP: Proactive Power Regulation for LLM Agent Defense via Environment-Grounded Look-Ahead Reasoning** <2026-06-01>  
  *Lichao Wang, Zhaoxing Ren, Tianzhuo Yang, Jiaming Ji, Chi Harold Liu, Yaodong Yang, Juntao Dai*. [[Paper]](https://arxiv.org/abs/2606.01991v1)
- **Learning Query-Specific Rubrics from Human Preferences for DeepResearch Report Generation** <2026-06-01>  
  *Changze Lv, Jie Zhou, Wentao Zhao, Jingwen Xu, Shihan Dou, Zisu Huang, Muzhao Tian, Xiaohua Wang, Yang Liu, Pluto Zhou, Tao Gui, Le Tian, Xiao Zhou, Xiaoqing Zheng, Xuanjing Huang, Jie Zhou*. [[Paper]](https://arxiv.org/abs/2602.03619v2)
- **CAPF: Guiding Search-Agent Rollouts with Credit-Attenuated Privileged Feedback** <2026-06-01>  
  *Bin Chen, Xinye Liao, Yiming Liu, Xin Liao, Chonghan Liu*. [[Paper]](https://arxiv.org/abs/2606.01830v1)
- **"I've Seen How This Goes": Characterizing Diversity via Progressive Conditional Surprise** <2026-06-01>  
  *Matthew Khoriaty, David Williams-King, Shi Feng*. [[Paper]](https://arxiv.org/abs/2606.01811v1)
- **Step-Audio-R1.5 Technical Report** <2026-05-31>  
  *Yuxin Zhang, Xiangyu Tony Zhang, Daijiao Liu, Fei Tian, Yayue Deng, Jun Chen, Qingjian Lin, Haoyang Zhang, Yuxin Li, Jinglan Gong, Yechang Huang, Liang Zhao, Chengyuan Yao, Hexin Liu, Eng Siong Chng, Xuerui Yang, Gang Yu, Xiangyu Zhang, Daxin Jiang*. [[Paper]](https://arxiv.org/abs/2604.25719v2)
- **RLVR without Ineffective Samples: Group Prioritized Off-Policy Optimization for LLM Reasoning** <2026-05-31>  
  *Yixiu Mao, Yun Qu, Qi Wang, Heming Zou, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2606.01281v1)
- **Before the Model Learns the Bug:Fuzzing RLVR Verifiers** <2026-05-31>  
  *Jaideep Ray*. [[Paper]](https://arxiv.org/abs/2606.01066v1)
- **Enhancing LLM Metacognition via Cognitive Pairwise Training** <2026-05-30>  
  *Weitao Li, Hao Zhou, Xuanyu Lei, Fandong Meng, Yuanhang Liu, Jingyi Ren, Ante Wang, Xiaolong Wang, Yuanchi Zhang, Fuwen Luo, Guangwen Yang, Lin Gan, Weizhi Ma, Yang Liu*. [[Paper]](https://arxiv.org/abs/2606.00869v1)
- **Advantage Collapse in Group Relative Policy Optimization: Diagnosis and Mitigation** <2026-05-30>  
  *Xixiang He, Qiyao Sun, Ao Cheng, Xingming Li, Xuanyu Ji, Hailun Lu, Runke Huang, Qingyong Hu*. [[Paper]](https://arxiv.org/abs/2605.21125v2)
- **Internalize the Temperature: On-Policy Self-Distillation as Policy Reheater for Reinforcement Learning** <2026-05-30>  
  *Xuewei Yang, Jiachen Yu, Jie Wu, Shaoning Sun, Junjie Wang, Yujiu Yang*. [[Paper]](https://arxiv.org/abs/2606.00755v1)
- **MulFeRL: Enhancing Reinforcement Learning with Verbal Feedback in a Multi-turn Loop** <2026-05-30>  
  *Xuancheng Li, Haitao Li, Yujia Zhou, YiqunLiu, Qingyao Ai*. [[Paper]](https://arxiv.org/abs/2601.22900v2)
- **Revisiting Reinforcement Learning with Verifiable Rewards from a Contrastive Perspective** <2026-05-30>  
  *Feng Zhang, Xinhong Ma, Ziqiang Dong, Xi Leng, Jianfei Zhao, Xin Sun, Yang Yang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2605.12969v3)
- **Beyond Two-Stage Training: Cooperative SFT and RL for LLM Reasoning** <2026-05-30>  
  *Liang Chen, Xueting Han, Li Shen, Jing Bai, Kam-Fai Wong*. [[Paper]](https://arxiv.org/abs/2509.06948v3)
- **LongTraceRL: Learning Long-Context Reasoning from Search Agent Trajectories with Rubric Rewards** <2026-05-29>  
  *Nianyi Lin, Jiajie Zhang, Lei Hou, Juanzi Li*. [[Paper]](https://arxiv.org/abs/2605.31584v1)
- **Are Full Rollouts Necessary for On-Policy Distillation?** <2026-05-29>  
  *Yaocheng Zhang, Jiajun Chai, Songjun Tu, Yuqian Fu, Xiaohan Wang, Wei Lin, Guojun Yin, Qichao Zhang, Yuanheng Zhu, Dongbin Zhao*. [[Paper]](https://arxiv.org/abs/2605.31490v1)
- **Unlocking Fine-Grained Translation Quality Estimation in LRMs through Synergistically Evolving Implicit and Explicit Reasoning** <2026-05-29>  
  *Renfei Dang, Xinye Wang, Zhejian Lai, Weilu Xu, Shimin Tao, Daimeng Wei, Min Zhang, Shujian Huang*. [[Paper]](https://arxiv.org/abs/2605.31378v1)
- **Mellum2 Technical Report** <2026-05-29>  
  *Marko Kojic, Ivan Bondyrev, Aral de Moor, Joseph Shtok, Petr Borovlev, Kseniia Lysaniuk, Madeeswaran Kannan, Ivan Dolgov, Nikita Pavlichenko*. [[Paper]](https://arxiv.org/abs/2605.31268v1)
- **EchoRL: Reinforcement Learning via Rollout Echoing** <2026-05-29>  
  *Jinhe Bi, Aniri, Minglai Yang, Xingcheng Zhou, Wenke Huang, Sikuan Yan, Yujun Wang, Zixuan Cao, Michael Färber, Xun Xiao, Volker Tresp, Yunpu Ma*. [[Paper]](https://arxiv.org/abs/2605.31228v1)
- **Combinatorial Synthesis: Scaling Code RLVR via Atomic Decomposition and Recombination** <2026-05-29>  
  *Jiasheng Zheng, Boxi Cao, Boxi Yu, Yuzhong Zhang, Jialun Cao, Yaojie Lu, Hongyu Lin, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2605.31058v1)
- **Annealed Softmax Greedy in Many-Armed Bayesian Bandits** <2026-05-29>  
  *William Overman, Mohsen Bayati*. [[Paper]](https://arxiv.org/abs/2605.31034v1)
- **Automating Formal Verification with Reinforcement Learning and Recursive Inference** <2026-05-29>  
  *Max Tan*. [[Paper]](https://arxiv.org/abs/2605.30914v1)
- **Attend to Evidence: Evidence-Anchored Spatial Attention Supervision for Multimodal RLVR** <2026-05-29>  
  *Ruina Hu, Chen Wang, Lai Wei, Jionghao Bai, Bin Yu, Weiran Huang, Kai Wang, Yue Wang*. [[Paper]](https://arxiv.org/abs/2605.30912v1)
- **Distilling LLM Feedback for Lean Theorem Proving** <2026-05-29>  
  *Gaetan Narozniak, Gérard Biau, Rémi Munos, Ahmad Rammal, Pierre Marion*. [[Paper]](https://arxiv.org/abs/2605.30861v1)
- **Improving Small Language Models for Code Generation with Reinforcement Learning from Verification Feedback** <2026-05-28>  
  *Egor Skopin, Evgeny Kotelnikov*. [[Paper]](https://arxiv.org/abs/2605.30478v1)
- **Reinforcement Learning with Robust Rubric Rewards** <2026-05-28>  
  *Ya-Qi Yu, Hao Wang, Fangyu Hong, Xiangyang Qu, Gaojie Wu, Qiaoyu Luo, Nuo Xu, Huixin Wang, Wuheng Xu, Yongxin Liao, Zihao Chen, Haonan Li, Ziming Li, Dezhi Peng, Minghui Liao, Jihao Wu, Haoyu Ren, Dandan Tu*. [[Paper]](https://arxiv.org/abs/2605.30244v1)
- **HPO: Hysteretic Policy Optimization for Stable and Efficient Training under Sparse-Reward Regime** <2026-05-28>  
  *Mohamed Sana, Nicola Piovesan, Antonio De Domenico, Fadhel Ayed, Haozhe Zhang*. [[Paper]](https://arxiv.org/abs/2605.30201v1)
- **RL2ML: Finite-Rollout Surrogate Objectives from Reinforcement Learning to Maximum Likelihood** <2026-05-28>  
  *Yifu Zheng*. [[Paper]](https://arxiv.org/abs/2605.30154v1)
- **EAPO: Enhancing Policy Optimization with On-Demand Expert Assistance** <2026-05-28>  
  *Siyao Song, Cong Ma, Zhihao Cheng, Shiye Lei, Minghao Li, Ying Zeng, Huaixiao Tou, Kai Jia*. [[Paper]](https://arxiv.org/abs/2509.23730v2)
- **Teacher-Guided Policy Optimization for On-Policy Reasoning Distillation under Large Policy Divergence** <2026-05-28>  
  *Xinyu Liu, Kechen Jiao, Chunyang Xiao, Runsong Zhao, Junhao Ruan, Bei Li, Jiahao Liu, Qifan Wang, Xin Chen, Jingang Wang, Chenglong Wang, Tong Xiao, JingBo Zhu*. [[Paper]](https://arxiv.org/abs/2605.13230v2)
- **Beyond Normalization: Rethinking the Partition Function as a Difficulty Scheduler for RLVR** <2026-05-28>  
  *Dohyung Kim, Minbeom Kim, Jeonghye Kim, Sangmook Lee, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2602.12642v2)
- **Rethinking Post-Training Recipes for Multimodal Time-Series Forecasting** <2026-05-28>  
  *Haoxin Liu, Yichen Zhou, Rajat Sen, B. Aditya Prakash, Abhimanyu Das*. [[Paper]](https://arxiv.org/abs/2605.29401v1)
- **When RL Suppresses Its Own Vocabulary: Recovering Reasoning Diversity in Puzzle-to-Math Transfer** <2026-05-28>  
  *Mayug Maniparambil, Arjun Karuvally, Terrence Sejnowski, Fergal Reid*. [[Paper]](https://arxiv.org/abs/2605.29190v1)
- **Label-Free Reinforcement Learning via Cross-Model Entropy** <2026-05-27>  
  *Matt Gorbett, Hossein Shirazi*. [[Paper]](https://arxiv.org/abs/2605.29009v1)
- **CORE: Contrastive Reflection Enables Rapid Improvements in Reasoning** <2026-05-27>  
  *Linas Nasvytis, Simon Jerome Han, Ben Prystawski, Satchel Grant, Noah D. Goodman, Judith E. Fan*. [[Paper]](https://arxiv.org/abs/2605.28742v1)
- **EAGer: Entropy-Aware GEneRation for Adaptive Inference-Time Scaling** <2026-05-27>  
  *Daniel Scalena, Leonidas Zotos, Elisabetta Fersini, Malvina Nissim, Ahmet Üstün*. [[Paper]](https://arxiv.org/abs/2510.11170v2)
- **Single-Rollout Hidden-State Dynamics for Training-Free RLVR Data Selection** <2026-05-27>  
  *Jianghao Wu, Jianfei Cai, Weiqiang Wang, Jin Ye, Daniel F. Schmidt, Yasmeen George*. [[Paper]](https://arxiv.org/abs/2605.28631v1)
- **Soft-SVeRL: Self-Verified Reinforcement Learning with Soft Rewards** <2026-05-27>  
  *Saurabh Dash, Pierre Clavier, John Dang, Matthias Galle, Marzieh Fadaee, Ahmet Üstün, Beyza Ermis*. [[Paper]](https://arxiv.org/abs/2605.28561v1)
- **The Cases LJP Never Sees: Prosecution Decision Prediction for More Complete Criminal Liability Assessment** <2026-05-27>  
  *Junyu Lu, Qi Wei, Peishuo Zheng, Jie Zhang, Hui Huang, Qianru Wang, Chuan Xiao, Jianbin Qin, Shuyuan Zheng*. [[Paper]](https://arxiv.org/abs/2605.28464v1)
- **Verifiable Process Rewards for Agentic Reasoning** <2026-05-27>  
  *Huining Yuan, Zelai Xu, Huaijie Wang, Xiangmin Yi, Jiaxuan Gao, Xiao-Ping Zhang, Yu Wang, Chao Yu, Yi Wu*. [[Paper]](https://arxiv.org/abs/2605.10325v2)
- **Mechanistically Interpreting the Role of Sample Difficulty in RLVR for LLMs** <2026-05-27>  
  *Yue Cheng, Jiajun Zhang, Xiaohui Gao, Weiwei Xing, Zheng Wang, Zhanxing Zhu*. [[Paper]](https://arxiv.org/abs/2605.28388v1)
- **Where Rollouts Begin: Low-Load, High-Leverage First-Token Diversification for RLVR** <2026-05-27>  
  *Soeun Kim, Albert No*. [[Paper]](https://arxiv.org/abs/2605.28295v1)
- **IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage** <2026-05-27>  
  *Yuhan Li, Mingxu Zhang, Dazhong Shen, Ying Sun*. [[Paper]](https://arxiv.org/abs/2605.28247v1)
- **Joint Training of Multi-Token Prediction in Reinforcement Learning via Optimal Coefficient Calibration** <2026-05-27>  
  *Zili Wang, Jiajun Chai, Lin Chen, Xiaohan Wang, Shiming Xiang, Guojun Yin*. [[Paper]](https://arxiv.org/abs/2605.28184v1)
- **ZipRL: Adaptive Multi-Turn Context Compression with Hindsight Response Replay** <2026-05-27>  
  *Zhexin Hu, Li Wang, Xiaohan Wang, Jiajun Chai, Xiaojun Guo, Wei Lin, Guojun Yin*. [[Paper]](https://arxiv.org/abs/2605.28069v1)
- **RL Squeezes, SFT Expands: A Comparative Study of Reasoning LLMs** <2026-05-27>  
  *Kohsei Matsutani, Shota Takashiro, Gouki Minegishi, Takeshi Kojima, Yusuke Iwasawa, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2509.21128v2)
- **VCap: Hypergeometric Rewards for Weak-to-Strong Visual Captioning** <2026-05-27>  
  *Xingyu Lu, Jinpeng Wang, Yi-Fan Zhang, Yankai Yang, Yancheng Long, Yiyang Fan, Xuanyu Zheng, Haonan Fan, Kaiyu Jiang, Tianke Zhang, Changyi Liu, Bin Wen, Fan Yang, Tingting Gao, Han Li, Chun Yuan*. [[Paper]](https://arxiv.org/abs/2605.28023v1)
- **Beyond pass@k: Redundancy-Aware RLVR for Multi-Sample Code Generation** <2026-05-27>  
  *Le Bronnec Florian, Alexandre Verine, Rio Yokota, Benjamin Negrevergne*. [[Paper]](https://arxiv.org/abs/2605.28022v1)
- **Zipping the Thought: When and How Compressed Reasoning Data Works in LLM Post-Training** <2026-05-27>  
  *Kohsei Matsutani, Gouki Minegishi, Takeshi Kojima, Yusuke Iwasawa, Yutaka Matsuo*. [[Paper]](https://arxiv.org/abs/2605.28008v1)
- **OGER: A Robust Offline-Guided Exploration Reward for Hybrid Reinforcement Learning** <2026-05-27>  
  *Xinyu Ma, Mingzhou Xu, Xuebo Liu, Chang Jin, Qiang Wang, Derek F. Wong, Min Zhang*. [[Paper]](https://arxiv.org/abs/2604.18530v2)
- **GeneralThinker: Domain-General Reasoning through Likelihood-Guided Answer-Conditioned Optimization** <2026-05-27>  
  *Shengmin Piao, Sanghyun Park*. [[Paper]](https://arxiv.org/abs/2605.27934v1)
- **Narrative Flattening: How Post-Training Compresses Thematic, Affective, and Stylistic Variation in LLM Fiction** <2026-05-27>  
  *Zehan Li, Yutong Zhu, Siyang Wu, Honglin Bao, James A. Evans*. [[Paper]](https://arxiv.org/abs/2605.27878v1)
- **Decoupling Reasoning and Confidence: Resurrecting Calibration in Reinforcement Learning from Verifiable Rewards** <2026-05-27>  
  *Zhengzhao Ma, Xueru Wen, Boxi Cao, Yaojie Lu, Hongyu Lin, Jinglin Yang, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.09117v3)
- **Quantifying Empirical Compute-Supervision Tradeoffs in RLVR** <2026-05-27>  
  *Ryo Mitsuhashi, Patrick Chen, Isabelle Tseng, Jasin Cekinmez, Addison J. Wu*. [[Paper]](https://arxiv.org/abs/2605.25252v2)
- **EAPO: Entropy-Driven Adaptive Positive-Negative Sample Weighting for Policy Optimization in Open-Ended QA** <2026-05-27>  
  *Yunsheng Zeng, Gen Li, Yuwei Miao, Xiandong Li, Yujin Wang, Siyu Chen, Luning Wang, Yunhao Qiao, Junfeng Wang, Jianwei Lv, Bo Yuan*. [[Paper]](https://arxiv.org/abs/2605.27846v1)
- **Playing with Words, Improving with Rewards: Training Language Models for Creative Association** <2026-05-27>  
  *Vijeta Deshpande, Namrata Shivagunde, Sherin Muckatira, Hadrien Glaude, Mikhail Gronas, Claire Stevenson, Roger Beaty, Anna Rumshisky*. [[Paper]](https://arxiv.org/abs/2605.27832v1)
- **AdvJudge-Zero: Binary Decision Flips in LLM-as-a-Judge via Adversarial Control Tokens** <2026-05-26>  
  *Tung-Ling Li, Yuhao Wu, Hongliang Liu*. [[Paper]](https://arxiv.org/abs/2512.17375v2)
- **The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes** <2026-05-26>  
  *Mohammad Taufeeque, Stefan Heimersheim, Adam Gleave, Chris Cundy*. [[Paper]](https://arxiv.org/abs/2602.15515v2)
- **SOLE-R1: Video-Language Reasoning as the Sole Reward for On-Robot Reinforcement Learning** <2026-05-26>  
  *Philip Schroeder, Thomas Weng, Karl Schmeckpeper, Eric Rosen, Stephen Hart, Ondrej Biza*. [[Paper]](https://arxiv.org/abs/2603.28730v2)
- **Credit Assignment with Resets in Language Model Reasoning** <2026-05-26>  
  *Ankur Samanta, Akshayaa Magesh, Ayush Jain, Youliang Yu, Daniel Jiang, Kavosh Asadi, Kaveh Hassani, Paul Sajda, Jalaj Bhandari, Yonathan Efroni*. [[Paper]](https://arxiv.org/abs/2605.25507v2)
- **BASIS: Batchwise Advantage Estimation from Single-Rollout Information Sharing for LLM Reasoning** <2026-05-26>  
  *Shijin Gong, Erhan Xu, Kai Ye, Francesco Quinzan, Giulia Livieri, Chengchun Shi*. [[Paper]](https://arxiv.org/abs/2605.27293v1)
- **Beyond Binary: Turning Partial Success into Dense Verifiable Rewards for Reinforcement Learning in Code Generation** <2026-05-26>  
  *Longwen Wang, Yirui Liu, Xuan'er Wu, Xiaohui Hu, Yuankai Fan, Kaidong Yu, Qizhen Weng, Wei Xi, Xuelong Li*. [[Paper]](https://arxiv.org/abs/2601.03525v3)
- **RLVR Datasets and Where to Find Them: Tracing Data Lineage for Better Training Data** <2026-05-26>  
  *Hsiu-Yuan Huang, Weijie Liu, Chenming Tang, Sanwoo Lee, Kai Yang, Yangkun Chen, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2605.26971v1)
- **Reasoning Depth and Environment Complexity: A Controlled Study of RLVR Data Allocation across Logical Reasoning Tasks** <2026-05-26>  
  *Yihua Zhu, Qianying Liu, Fei Cheng, Jiaxin Wang, Akiko Aizawa, Sadao Kurohashi, Hidetoshi Shimodaira*. [[Paper]](https://arxiv.org/abs/2605.26934v1)
- **VI-CuRL: Stabilizing Verifier-Independent RL Reasoning via Confidence-Guided Variance Reduction** <2026-05-22>  
  *Xin-Qiang Cai, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.12579v2)
- **Reinforcement Learning with Verifiable yet Noisy Rewards under Imperfect Verifiers** <2026-05-22>  
  *Xin-Qiang Cai, Wei Wang, Feng Liu, Tongliang Liu, Gang Niu, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2510.00915v4)
- **CoSPlay: Cooperative Self-Play at Test-Time with Self-Generated Code and Unit Test** <2026-05-22>  
  *Zhangyi Hu, Chenhui Liu, Tian Huang, Jindong Li, Yang Yang, Jiemin Wu, Zining Zhong, Menglin Yang, Yutao Yue*. [[Paper]](https://arxiv.org/abs/2605.23491v1)
- **Metacognition as Reward: Reinforcing LLM Reasoning via Knowledge and Regulation Signals** <2026-05-22>  
  *Sirui Chen, Lei Xu, Yuying Zhao, Yutian Chen, Yu Wang, Beier Zhu, Hanwang Zhang, Shengjie Zhao, Chaochao Lu*. [[Paper]](https://arxiv.org/abs/2605.23384v1)
- **Visually-Guided Policy Optimization for Multimodal Reasoning** <2026-05-22>  
  *Zengbin Wang, Feng Xiong, Liang Lin, Xuecai Hu, Yong Wang, Yanlin Wang, Man Zhang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2604.09349v2)
- **VISD: Enhancing Video Reasoning via Structured Self-Distillation** <2026-05-22>  
  *Hao Lin, Kunyang Lv, Xu Jiang, Jingqi Tian, Zhongjing Du, Jiayu Ding, Qiaoman Zhang, Hongbo Jin*. [[Paper]](https://arxiv.org/abs/2605.06094v4)
- **OPPO: Bayesian Value Recursion for Token-Level Credit Assignment in LLM Reasoning** <2026-05-22>  
  *Yu Li, Rui Miao, Tian Lan, Zhengling Qi*. [[Paper]](https://arxiv.org/abs/2605.21851v2)
- **Clipping Bottleneck: Stabilizing RLVR via Stochastic Recovery of Near-Boundary Signals** <2026-05-21>  
  *Shuo Yang, Jinda Lu, Chiyu Ma, Kexin Huang, Haoming Meng, Qihui Zhang, Yuyang Liu, Bolin Ding, Guoyin Wang, Li Yuan, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2605.22703v1)
- **Two is better than one: A Collapse-free Multi-Reward RLIF Training Framework** <2026-05-21>  
  *Shourov Joarder, Diganta Sikdar, Ahsan Habib Akash, Binod Bhattarai, Prashnna Gyawali*. [[Paper]](https://arxiv.org/abs/2605.22620v1)
- **Tailoring Teaching to Aptitude: Direction-Adaptive Self-Distillation for LLM Reasoning** <2026-05-21>  
  *Hongbin Zhang, Chaozheng Wang, Kehai Chen, Youcheng Pan, Yang Xiang, Jinpeng Wang, Min Zhang*. [[Paper]](https://arxiv.org/abs/2605.22263v1)
- **Linear Dynamics in the RLVR Training of Large Language Models** <2026-05-21>  
  *Tianle Wang, Jiayu Liu, Zhongyuan Wu, Shenghao Jin, Wei Chen, Hao Xu, Ning Miao*. [[Paper]](https://arxiv.org/abs/2601.04537v3)
- **One-Way Policy Optimization for Self-Evolving LLMs** <2026-05-21>  
  *Shuo Yang, Jinda Lu, Kexin Huang, Chiyu Ma, Shaohang Wei, Yuyang Liu, Guoyin Wang, Jingren Zhou, Li Yuan*. [[Paper]](https://arxiv.org/abs/2605.22156v1)
- **From Reasoning Chains to Verifiable Subproblems: Curriculum Reinforcement Learning Enables Credit Assignment for LLM Reasoning** <2026-05-21>  
  *Xitai Jiang, Zihan Tang, Wenze Lin, Yang Yue, Shenzhi Wang, Gao Huang*. [[Paper]](https://arxiv.org/abs/2605.22074v1)
- **Faithful-MR1: Faithful Multimodal Reasoning via Anchoring and Reinforcing Visual Attention** <2026-05-21>  
  *Changyuan Tian, Zhicong Lu, Huaxing Liu, Xiang Wang, Shuai Li, Yu Chen, Wenqian Lv, Zichuan Lin, Juncheng Diao, Deheng Ye*. [[Paper]](https://arxiv.org/abs/2605.22072v1)
- **Heterogeneous Agent Collaborative Reinforcement Learning** <2026-05-21>  
  *Zhixia Zhang, Zixuan Huang, Gongxun Li, Huaiyang Wang, Chengyi Yuan, Xin Xia, Deqing Wang, Fuzhen Zhuang, Shuai Ma, Ning Ding, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2603.02604v2)
- **General Preference Reinforcement Learning** <2026-05-21>  
  *Muhammad Umer, Muhammad Ahmed Mohsin, Ahsan Bilal, Arslan Chaudhry, Andreas Haupt, Sanmi Koyejo, Emily Fox, John M. Cioffi*. [[Paper]](https://arxiv.org/abs/2605.18721v3)
- **Reinforced Preference Optimization for Reasoning-Augmented Recommendations** <2026-05-21>  
  *Jingtong Gao, Zeyu Song, Chi Lu, Xiaopeng Li, Derong Xu, Maolin Wang, Peng Jiang, Kun Gai, Qingpeng Cai, Xiangyu Zhao*. [[Paper]](https://arxiv.org/abs/2605.21967v1)
- **Calibrating LLMs with Semantic-level Reward** <2026-05-20>  
  *Fengfei Yu, Ruijia Niu, Dongxia Wu, Yian Ma, Rose Yu*. [[Paper]](https://arxiv.org/abs/2605.15588v2)
- **You Only Need Minimal RLVR Training: Extrapolating LLMs via Rank-1 Trajectories** <2026-05-20>  
  *Zhepei Wei, Xinyu Zhu, Wei-Lin Chen, Chengsong Huang, Jiaxin Huang, Yu Meng*. [[Paper]](https://arxiv.org/abs/2605.21468v1)
- **DelTA: Discriminative Token Credit Assignment for Reinforcement Learning from Verifiable Rewards** <2026-05-20>  
  *Kaiyi Zhang, Wei Wu, Yankai Lin*. [[Paper]](https://arxiv.org/abs/2605.21467v1)
- **TimeSRL: Generalizable Time-Series Behavioral Modeling via Semantic RL-Tuned LLMs -- A Case Study in Mental Health** <2026-05-20>  
  *Yuang Fan, Lilin Xu, Millie Wu, Jingping Nie, Qingyu Chen, Yuzhe Yang, Zhuo Zhang, Xin Liu, Subigya Nepal, Xiaofan Jiang, Xuhai "Orson" Xu*. [[Paper]](https://arxiv.org/abs/2605.21295v1)
- **How Much Online RL is Enough? Informative Rollouts for Offline Preference Optimization in RLVR** <2026-05-20>  
  *Richa Verma, Balaraman Ravindran*. [[Paper]](https://arxiv.org/abs/2605.21266v1)
- **LamPO: A Lambda Style Policy Optimization for Reasoning Language Models** <2026-05-20>  
  *Zhe Yuan, Yipeng Zhou, Jinghan Li, Xinyuan Chen, Bowen Deng, Zhiqian Chen, Liang Zhao*. [[Paper]](https://arxiv.org/abs/2605.21235v1)
- **Advantage Collapse in Group Relative Policy Optimization: Diagnosis and Mitigation** <2026-05-20>  
  *Xixiang He, Qiyao Sun, Ao Cheng, Xingming Li, Xuanyu Ji, Hailun Lu, Runke Huang, Qingyong Hu*. [[Paper]](https://arxiv.org/abs/2605.21125v1)
- **Listwise Policy Optimization: Group-based RLVR as Target-Projection on the LLM Response Simplex** <2026-05-20>  
  *Yun Qu, Qi Wang, Yixiu Mao, Heming Zou, Yuhang Jiang, Yingyue Li, Wutong Xu, Lizhou Cai, Weijie Liu, Clive Bai, Kai Yang, Yangkun Chen, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2605.06139v2)
- **Multi-Step Likelihood-Ratio Correction for Reinforcement Learning with Verifiable Rewards** <2026-05-20>  
  *Deokgyu Yoon, Hyungkyu Kang, Joongkyu Lee, Byeongchan Kim, Gyungin Shin, Sungrae Park, Min-hwan Oh*. [[Paper]](https://arxiv.org/abs/2605.20865v1)
- **PlexRL: Cluster-Level Orchestration of Serviceized LLM Execution for RLVR** <2026-05-20>  
  *Yiqi Zhang, Fangzheng Jiao, Tian Tang, Boyu Tian, Hangyu Wang, Qiaoling Chen, Guoteng Wang, Zhen Jiang, Peng Sun, Ping Zhang, Xiaohe Hu, Ziming Liu, Menghao Zhang, Yanmin Jia, Yang You, Siyuan Feng*. [[Paper]](https://arxiv.org/abs/2605.20863v1)
- **Bayesian Preference Learning for Test-Time Steerable Reward Models** <2026-05-20>  
  *Jiwoo Hong, Shao Tang, Zhipeng Wang*. [[Paper]](https://arxiv.org/abs/2602.08819v2)
- **Complementing reinforcement learning with SFT through logit averaging in the post training of LLMs** <2026-05-19>  
  *Xingwei Gan, Ying Zhu*. [[Paper]](https://arxiv.org/abs/2605.20555v1)
- **Not Every Rubric Teaches Equally: Policy-Aware Rubric Rewards for RLVR** <2026-05-19>  
  *Utkarsh Tyagi, Xingang Guo, MohammadHossein Rezaei, Daniel George, Anas Mahmoud, Jackson Lee, Bing Liu, Yunzhong He*. [[Paper]](https://arxiv.org/abs/2605.20164v1)
- **Rewarding Beliefs, Not Actions: Consistency-Guided Credit Assignment for Long-Horizon Agents** <2026-05-19>  
  *Wenjie Tang, Minne Li, Sijie Huang, Liquan Xiao, Yuan Zhou*. [[Paper]](https://arxiv.org/abs/2605.20061v1)
- **GeoX: Mastering Geospatial Reasoning Through Self-Play and Verifiable Rewards** <2026-05-19>  
  *Kyeongjin Ahn, Seungeon Lee, Krishna P. Gummadi, Meeyoung Cha*. [[Paper]](https://arxiv.org/abs/2605.20006v1)
- **Noise-corrected GRPO: From Noisy Rewards to Unbiased Gradients** <2026-05-19>  
  *Omar El Mansouri, Fathinah Asma Izzati, Mohamed El Amine Seddik, Salem Lahlou*. [[Paper]](https://arxiv.org/abs/2510.18924v3)
- **GoLongRL: Capability-Oriented Long Context Reinforcement Learning with Multitask Alignment** <2026-05-19>  
  *Minxuan Lv, Tiehua Mei, Tanlong Du, Junmin Chen, Zhenpeng Su, Ziyang Chen, Ziqi Wang, Zhennan Wu, Ruotong Pan, jian Liang, Ruiming Tang, Han Li*. [[Paper]](https://arxiv.org/abs/2605.19577v1)
- **Search Self-play: Pushing the Frontier of Agent Capability without Supervision** <2026-05-19>  
  *Hongliang Lu, Yuhang Wen, Pengyu Cheng, Ruijin Ding, Jiaqi Guo, Haotian Xu, Chutian Wang, Haonan Chen, Xiaoxi Jiang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2510.18821v3)
- **CEPO: RLVR Self-Distillation using Contrastive Evidence Policy Optimization** <2026-05-19>  
  *Ahmed Heakl, Abdelrahman M. Shaker, Youssef Mohamed, Rania Elbadry, Omar Fetouh, Fahad Shahbaz Khan, Salman Khan*. [[Paper]](https://arxiv.org/abs/2605.19436v1)
- **When to Stop Reusing: Dynamic Gradient Gating for Sample-Efficient RLVR** <2026-05-19>  
  *Yuchun Miao, Sen Zhang, Yuqi Zhang, Yaorui Shi, Qi Gu, Xunliang Cai, Lefei Zhang*. [[Paper]](https://arxiv.org/abs/2605.19425v1)
- **Rethinking Muon Beyond Pretraining: Spectral Failures and High-Pass Remedies for VLA and RLVR** <2026-05-19>  
  *Chongyu Fan, Gaowen Liu, Mingyi Hong, Ramana Rao Kompella, Sijia Liu*. [[Paper]](https://arxiv.org/abs/2605.19282v1)
- **Transformation-Augmented GRPO for Enhancing Exploration in Reasoning of Large Language Models** <2026-05-19>  
  *Khiem Le, Phuc Nguyen, Youssef Mroueh, Chi-Heng Lin, Shangqian Gao, Ting Hua, Nitesh V. Chawla*. [[Paper]](https://arxiv.org/abs/2601.22478v5)
- **Conformal Selective Acting: Anytime-Valid Risk Control for RLVR-Trained LLMs** <2026-05-18>  
  *Hamed Khosravi, Xiaoming Huo*. [[Paper]](https://arxiv.org/abs/2605.20270v1)
- **WARC-Bench: Web Archive Based Benchmark for GUI Subtask Executions** <2026-05-18>  
  *Sanjari Srivastava, Gang Li, Cheng Chang, Rishu Garg, Manpreet Kaur, Charlene Y. Lee, Yuezhang Li, Yining Mao, Ignacio Cases, Yanan Xie, Peng Qi*. [[Paper]](https://arxiv.org/abs/2510.09872v2)
- **Learning from Language Feedback via Variational Policy Distillation** <2026-05-18>  
  *Yang Li, Erik Nijkamp, Semih Yavuz, Shafiq Joty*. [[Paper]](https://arxiv.org/abs/2605.15113v2)
- **AMR-SD: Asymmetric Meta-Reflective Self-Distillation for Token-Level Credit Assignment** <2026-05-18>  
  *Zhenlin Wei, Pu Jian, Yingzhuo Deng, Xiaohan Wang, Jiajun Chai, Zhexin Hu, Wei Lin, Shanbin Zhang, Guojun Yin*. [[Paper]](https://arxiv.org/abs/2605.18529v1)
- **Knowledge-to-Verification: Exploring RLVR for LLMs in Knowledge-Intensive Domains** <2026-05-18>  
  *Zhonghang Yuan, Zhefan Wang, Fang Hu, Zihong Chen, Jinzhe Li, Gang Li, Jie Ying, Huanjun Kong, Songyang Zhang, Nanqing Dong*. [[Paper]](https://arxiv.org/abs/2605.18261v1)
- **Pairwise Preference Reward and Group-Based Diversity Enhancement for Superior Open-Ended Generation** <2026-05-18>  
  *Guining Cao, Jiaxin Peng, Chu Zeng, Yu Zhao, Shuangyong Song, Yongxiang*. [[Paper]](https://arxiv.org/abs/2605.18191v1)
- **Breaking $\textit{Winner-Takes-All}$: Cooperative Policy Optimization Improves Diverse LLM Reasoning** <2026-05-18>  
  *Haoxuan Chen, Tianming Liang, Wei-Shi Zheng, Jian-Fang Hu*. [[Paper]](https://arxiv.org/abs/2605.11461v2)
- **Revisiting Reinforcement Learning with Verifiable Rewards from a Contrastive Perspective** <2026-05-18>  
  *Feng Zhang, Xinhong Ma, Ziqiang Dong, Xi Leng, Jianfei Zhao, Xin Sun, Yang Yang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2605.12969v2)
- **HydroAgent: Closing the Gap Between Frontier LLMs and Human Experts in Hydrologic Model Calibration via Simulator-Grounded RL** <2026-05-18>  
  *Zhi Li, Songkun Yan, Jie Cao, Mofan Zhang, Anjiang Wei, Jinwoong Yoo, Yang Hong*. [[Paper]](https://arxiv.org/abs/2605.17792v1)
- **Learning from Self-Debate: Preparing Reasoning Models for Multi-Agent Debate** <2026-05-17>  
  *Chenxi Liu, Yanshuo Chen, Ruibo Chen, Tianyi Xiong, Tong Zheng, Heng Huang*. [[Paper]](https://arxiv.org/abs/2601.22297v2)
- **SAPO: Step-Aligned Policy Optimization for Reasoning-Based Generative Recommendation** <2026-05-17>  
  *Zaiyi Zheng, Guanghui Min, Yaochen Zhu, Liang Wu, Liangjie Hong, Chen Chen, Jundong Li*. [[Paper]](https://arxiv.org/abs/2605.17648v1)
- **From Synthetic to Real: Toward Identity-Consistent Makeup Transfer with Synthetic and Real Data** <2026-05-08>  
  *Yue Yu, Jiayu Wang, Jiajia Shi, Jingjing Chen, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2605.07861v1)
- **Gradient Starvation in Binary-Reward GRPO: Why Group-Mean Centering Fails and Why the Simplest Fix Works** <2026-05-08>  
  *Wenhua Nie, Jianan Wu, Junlin Liu, Ziwei Li, Zheng Lin, Zhang Zijian, Yilong Fan, Haoran Zheng, Jyh-Shing Roger Jang*. [[Paper]](https://arxiv.org/abs/2605.07689v1)
- **VISD: Enhancing Video Reasoning via Structured Self-Distillation** <2026-05-08>  
  *Hao Lin, Kunyang Lv, Xu Jiang, Jingqi Tian, Zhongjing Du, Jiayu Ding, Qiaoman Zhang, Hongbo Jin*. [[Paper]](https://arxiv.org/abs/2605.06094v2)
- **ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning** <2026-05-08>  
  *Zihan Lin, Xiaohan Wang, Jie Cao, Jiajun Chai, Li Wang, Xiaodong Lu, Wei Lin, Ran He, Guojun Yin*. [[Paper]](https://arxiv.org/abs/2605.00380v2)
- **Your Language Model is Its Own Critic: Reinforcement Learning with Value Estimation from Actor's Internal States** <2026-05-08>  
  *Yunho Choi, Jongwon Lim, Woojin Ahn, Minjae Oh, Jeonghoon Shim, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2605.07579v1)
- **Multi-Modal Multi-Agent Reinforcement Learning for Radiology Report Generation** <2026-05-08>  
  *Kaito Baba, Risa Kishikawa, Satoshi Kodera*. [[Paper]](https://arxiv.org/abs/2603.16876v2)
- **Flexible Entropy Control in RLVR with a Gradient-Preserving Perspective** <2026-05-08>  
  *Kun Chen, Peng Shi, Fanfan Liu, Haibo Qiu, Zhixiong Zeng, Siqi Yang, Wenji Mao*. [[Paper]](https://arxiv.org/abs/2602.09782v2)
- **Rethinking Importance Sampling in LLM Policy Optimization: A Cumulative Token Perspective** <2026-05-08>  
  *Yuheng Zhang, Chenlu Ye, Shuowei Jin, Changlong Yu, Wei Xiong, Saurabh Sahu, Nan Jiang*. [[Paper]](https://arxiv.org/abs/2605.07331v1)
- **Implicit Compression Regularization: Concise Reasoning via Internal Shorter Distributions in RL Post-Training** <2026-05-08>  
  *Chen Wang, Hexuan Deng, Yining Zhang, Yuchen Zhang, Jionghao Bai, Zhaochun Li, Ge Lan, Yue Wang*. [[Paper]](https://arxiv.org/abs/2605.07316v1)
- **Structured Role-Aware Policy Optimization for Multimodal Reasoning** <2026-05-08>  
  *Bingqing Jiang, Difan Zou*. [[Paper]](https://arxiv.org/abs/2605.07274v1)
- **OASES: Outcome-Aligned Search-Evaluation Co-Training for Agentic Search** <2026-05-08>  
  *Erhan Zhang, Yiqun Chen, Zechun Niu, Wei Yang, Xiaochi Wei, Yan Gao, Yi Wu, Yao Hu, Jiaxin Mao*. [[Paper]](https://arxiv.org/abs/2604.03675v2)
- **Adaptive Negative Reinforcement for LLM Reasoning:Dynamically Balancing Correction and Diversity in RLVR** <2026-05-08>  
  *Yash Ingle, Jaival Chauhan, Ankit Yadav, Sudhakar Mishra*. [[Paper]](https://arxiv.org/abs/2605.07137v1)
- **Where to Spend Rollouts: Hit-Utility Optimal Rollout Allocation for Group-Based RLVR** <2026-05-08>  
  *Tao Wang, Shuo Li, Yan Sun, Dongsheng Ding, Edgar Dobriban*. [[Paper]](https://arxiv.org/abs/2605.07114v1)
- **Dr. Post-Training: A Data Regularization Perspective on LLM Post-Training** <2026-05-08>  
  *Pingbang Hu, Xueshen Liu, Z. Morley Mao, Jiaqi W. Ma*. [[Paper]](https://arxiv.org/abs/2605.07063v1)
- **Minerva: Reinforcement Learning with Verifiable Rewards for Cyber Threat Intelligence LLMs** <2026-05-07>  
  *Md Tanvirul Alam, Aritran Piplai, Ionut Cardei, Nidhi Rastogi, Peter J Worth*. [[Paper]](https://arxiv.org/abs/2602.00513v3)
- **Beyond Negative Rollouts: Positive-Only Policy Optimization with Implicit Negative Gradients** <2026-05-07>  
  *Mingwei Xu, Hao Fang*. [[Paper]](https://arxiv.org/abs/2605.06650v1)
- **On the optimization dynamics of RLVR: Gradient gap and step size thresholds** <2026-05-07>  
  *Joe Suk, Yaqi Duan*. [[Paper]](https://arxiv.org/abs/2510.08539v4)
- **How Fast Should a Model Commit to Supervision? Training Reasoning Models on the Tsallis Loss Continuum** <2026-05-07>  
  *Chu-Cheng Lin, Eugene Ie*. [[Paper]](https://arxiv.org/abs/2604.25907v2)
- **On the Implicit Reward Overfitting and the Low-rank Dynamics in RLVR** <2026-05-07>  
  *Hao Ye, Jisheng Dang, Junfeng Fang, Bimei Wang, Yizhou Zhang, Ning Lv, Wencan Zhang, Hong Peng, Bin Hu, Tat-Seng Chua*. [[Paper]](https://arxiv.org/abs/2605.06523v1)
- **P^2O: Joint Policy and Prompt Optimization** <2026-05-07>  
  *Xinyu Lu, Kaiqi Zhang, Jinglin Yang, Boxi Cao, Yaojie Lu, Hongyu Lin, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.21877v3)
- **Teaching Thinking Models to Reason with Tools: A Full-Pipeline Recipe for Tool-Integrated Reasoning** <2026-05-07>  
  *Qianjia Cheng, Yuchen Zhang, Zhilin Wang, Yuxin Zuo, Shunkai Zhang, Yuchen Fan, Yu Qiao, Bowen Zhou, Ning Ding, Yu Cheng, Yun Luo, Ganqu Cui*. [[Paper]](https://arxiv.org/abs/2605.06326v1)
- **OPSD Compresses What RLVR Teaches: A Post-RL Compaction Stage for Reasoning Models** <2026-05-07>  
  *Jaehoon Kim, Dongha Lee*. [[Paper]](https://arxiv.org/abs/2605.06188v1)
- **Listwise Policy Optimization: Group-based RLVR as Target-Projection on the LLM Response Simplex** <2026-05-07>  
  *Yun Qu, Qi Wang, Yixiu Mao, Heming Zou, Yuhang Jiang, Yingyue Li, Wutong Xu, Lizhou Cai, Weijie Liu, Clive Bai, Kai Yang, Yangkun Chen, Saiyong Yang, Xiangyang Ji*. [[Paper]](https://arxiv.org/abs/2605.06139v1)
- **Schedule-and-Calibrate: Utility-Guided Multi-Task Reinforcement Learning for Code LLMs** <2026-05-07>  
  *Yujia Chen, Yang Ye, Xiao Chu, Yuchi Ma, Cuiyun Gao*. [[Paper]](https://arxiv.org/abs/2605.06111v1)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2026-05-07>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v3)
- **Beyond Uniform Credit Assignment: Selective Eligibility Traces for RLVR** <2026-05-07>  
  *Chaoli Mou, Zhan Zhuang, Xinning Chen, Yu Zhang*. [[Paper]](https://arxiv.org/abs/2605.05965v1)
- **Reinforced Informativeness Optimization for Long-Form Retrieval-Augmented Generation** <2026-05-07>  
  *Yuhao Wang, Ruiyang Ren, Yucheng Wang, Wayne Xin Zhao, Jing Liu, Hua Wu, Haifeng Wang*. [[Paper]](https://arxiv.org/abs/2505.20825v2)
- **Alternating Reinforcement Learning with Contextual Rubric Rewards: Beyond the Scalarization Strategy** <2026-05-07>  
  *Guangchen Lan, Lian Xiong, Xin Zhou, Hejie Cui, Yuwei Zhang, Mao Li, Zhenyu Shi, Besnik Fetahu, Lihong Li, Xian Li*. [[Paper]](https://arxiv.org/abs/2603.15646v2)
- **Correct Is Not Enough: Training Reasoning Planners with Executor-Grounded Rewards** <2026-05-07>  
  *Tianyang Han, Hengyu Shi, Junjie Hu, Xu Yang, Zhiling Wang, Junhao Su*. [[Paper]](https://arxiv.org/abs/2605.03862v3)
- **AGPO: Asymmetric Group Policy Optimization for Verifiable Reasoning and Search Ads Relevance at JD** <2026-05-07>  
  *Yang Xu, Kun Yao, Yiming Deng, Zheng Fang, Kai Ming Ting, Ming Pang*. [[Paper]](https://arxiv.org/abs/2605.05826v1)
- **Adapt to Thrive! Adaptive Power-Mean Policy Optimization for Improved LLM Reasoning** <2026-05-07>  
  *Yiming Huang, Zhenbo Shi, Shuzheng Gao, Cuiyun Gao, Peiyi Han, Chuanyi Liu*. [[Paper]](https://arxiv.org/abs/2605.04066v2)
- **Boosting Reasoning in Large Multimodal Models via Activation Replay** <2026-05-07>  
  *Yun Xing, Xiaobin Hu, Qingdong He, Jiangning Zhang, Shuicheng Yan, Shijian Lu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2511.19972v3)
- **Emergent Slow Thinking in LLMs as Inverse Tree Freezing** <2026-05-07>  
  *Sihan Hu, Xiansheng Cai, Yuan Huang, Zhiyuan Yao, Linfeng Zhang, Pan Zhang, Youjin Deng, Kun Chen*. [[Paper]](https://arxiv.org/abs/2509.23629v3)
- **Nonsense Helps: Prompt Space Perturbation Broadens Reasoning Exploration** <2026-05-07>  
  *Langlin Huang, Chengsong Huang, Jinyuan Li, Donghong Cai, Yuyi Yang, Jiaxin Huang*. [[Paper]](https://arxiv.org/abs/2605.05566v1)
- **SPARK: Self-Play with Asymmetric Reward from Knowledge Graphs** <2026-05-07>  
  *Hyobin Park, Taeseop Kim, Dong-Geol Choi*. [[Paper]](https://arxiv.org/abs/2605.05546v1)
- **EP-GRPO: Entropy-Progress Aligned Group Relative Policy Optimization with Implicit Process Guidance** <2026-05-06>  
  *Song Yu, Li Li, Wenwen Zhao, Zhisheng Yang*. [[Paper]](https://arxiv.org/abs/2605.04960v1)
- **Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning** <2026-05-06>  
  *Weiqin Wang, Yile Wang, Kehao Chen, Hui Huang*. [[Paper]](https://arxiv.org/abs/2512.15146v4)
- **Beyond Variance: Prompt-Efficient RLVR via Rare-Event Amplification and Bidirectional Pairing** <2026-05-06>  
  *Yujuan Pang, Jiaxin Li, Xin Sheng, Ran Peng, Yong Ma*. [[Paper]](https://arxiv.org/abs/2602.03452v2)
- **The Implicit Curriculum: Learning Dynamics in RL with Verifiable Rewards** <2026-05-06>  
  *Yu Huang, Zixin Wen, Yuejie Chi, Yuting Wei, Aarti Singh, Yingbin Liang, Yuxin Chen*. [[Paper]](https://arxiv.org/abs/2602.14872v2)
- **Efficiently Aligning Language Models with Online Natural Language Feedback** <2026-05-05>  
  *Christine Ye, Joe Benton*. [[Paper]](https://arxiv.org/abs/2605.04356v1)
- **Reference-Sampled Boltzmann Projection for KL-Regularized RLVR: Target-Matched Weighted SFT, Finite One-Shot Gaps, and Policy Mirror Descent** <2026-05-04>  
  *Yao Shu, Chenxing Wei, Hongbin Lin, Shuang Qiu, Hui Xiong*. [[Paper]](https://arxiv.org/abs/2605.02469v1)
- **Think2SQL: Reinforce LLM Reasoning Capabilities for Text2SQL** <2026-05-04>  
  *Simone Papicchio, Simone Rossi, Luca Cagliero, Paolo Papotti*. [[Paper]](https://arxiv.org/abs/2504.15077v5)
- **Enhancing Multimodal In-Context Learning via Inductive-Deductive Reasoning** <2026-05-04>  
  *Haoyu Wang, Haonan Wang, Yuyan Chen, Jun Chen, Gang Liu, Qian Wang, Jiahong Yan, Yanghua Xiao*. [[Paper]](https://arxiv.org/abs/2605.02378v1)
- **Binary Rewards and Reinforcement Learning: Fundamental Challenges** <2026-05-04>  
  *Marc Dymetman*. [[Paper]](https://arxiv.org/abs/2605.02375v1)
- **CastFlow: Learning Role-Specialized Agentic Workflows for Time Series Forecasting** <2026-05-04>  
  *Bokai Pan, Mingyue Cheng, Zhiding Liu, Shuo Yu, Xiaoyu Tao, Yuchong Wu, Qi Liu, Defu Lian, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.27840v2)
- **Selector-Guided Autonomous Curriculum for One-Shot Reinforcement Learning from Verifiable Rewards** <2026-05-03>  
  *Rudray Dave, Vedang Dubey, Smit Deoghare, Sudhakar Mishra*. [[Paper]](https://arxiv.org/abs/2605.01823v1)
- **MIRL: Mutual Information-Guided Reinforcement Learning for Vision-Language Models** <2026-05-02>  
  *Yin Zhang, Jiaxuan Zhao, Zonghan Wu, Zengxiang Li, Junfeng Fang, Kun Wang, Qingsong Wen, Yilei Shao*. [[Paper]](https://arxiv.org/abs/2605.01520v1)
- **Resource-Efficient Reinforcement for Reasoning Large Language Models via Dynamic One-Shot Policy Refinement** <2026-05-02>  
  *Yunjian Zhang, Sudong Wang, Yang Li, Peiran Xu, Conghao Zhou, Xiaoyue Ma, Jianing Li, Yao Zhu*. [[Paper]](https://arxiv.org/abs/2602.00815v2)
- **Beyond SFT-to-RL: Pre-alignment via Black-Box On-Policy Distillation for Multimodal RL** <2026-05-01>  
  *Sudong Wang, Weiquan Huang, Xiaomin Yu, Zuhao Yang, Hehai Lin, Keming Wu, Chaojun Xiao, Chen Chen, Wenxuan Wang, Beier Zhu, Yunjian Zhang, Chengwei Qin*. [[Paper]](https://arxiv.org/abs/2604.28123v2)
- **Decouple before Integration: Test-time Synthesis of SFT and RLVR Task Vectors** <2026-05-01>  
  *Chaohao Yuan, Chenghao Xiao, Yu Rong, Hong Cheng, Long-Kai Huang*. [[Paper]](https://arxiv.org/abs/2605.00610v1)
- **Decouple before Integration: Test-time Synthesis of SFT and RLVR Task Vectors** <2026-05-01>  
  *Chaohao Yuan, Chenghao Xiao, Yu Rong, Hong Cheng, Long-Kai Huang*. [[Paper]](https://arxiv.org/abs/2605.00610v1)
- **Reward Modeling from Natural Language Human Feedback** <2026-05-01>  
  *Zongqi Wang, Rui Wang, Yuchuan Wu, Yiyao Yu, Pinyi Zhang, Shaoning Sun, Yujiu Yang, Yongbin Li*. [[Paper]](https://arxiv.org/abs/2601.07349v3)
- **ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning** <2026-05-01>  
  *Zihan Lin, Xiaohan Wang, Jie Cao, Jiajun Chai, Li Wang, Xiaodong Lu, Wei Lin, Ran He, Guojun Yin*. [[Paper]](https://arxiv.org/abs/2605.00380v1)
- **Uniform-Correct Policy Optimization: Breaking RLVR's Indifference to Diversity** <2026-05-01>  
  *Anamika Lochab, Bolian Li, Ruqi Zhang*. [[Paper]](https://arxiv.org/abs/2605.00365v1)
- **Unlocking Zero-Shot Geospatial Reasoning via Indirect Rewards** <2026-04-30>  
  *Chenhui Xu, Fuxun Yu, Michael J. Bianco, Jacob Kovarskiy, Raphael Tang, Qi Zhang, Zirui Xu, Will LeVine, Brandon Dubbs, Heming Liao, Cassandra Burgess, Suvam Bag, Jay Patravali, Rupanjali Kukal, Mikael Figueroa, Rishi Madhok, Nikolaos Karianakis, Jinjun Xiong*. [[Paper]](https://arxiv.org/abs/2510.00072v2)
- **Reinforcement Learning for LLM Post-Training: A Survey** <2026-04-30>  
  *Zhichao Wang, Kiran Ramnath, Bin Bi, Shiva Kumar Pentyala, Sougata Chaudhuri, Shubham Mehrotra, Zixu, Zhu, Xiang-Bo Mao, Sitaram Asur, Na, Cheng*. [[Paper]](https://arxiv.org/abs/2407.16216v3)
- **PRISM: Pre-alignment via Black-box On-policy Distillation for Multimodal Reinforcement Learning** <2026-04-30>  
  *Sudong Wang, Weiquan Huang, Xiaomin Yu, Zuhao Yang, Hehai Lin, Keming Wu, Chaojun Xiao, Chen Chen, Wenxuan Wang, Beier Zhu, Yunjian Zhang, Chengwei Qin*. [[Paper]](https://arxiv.org/abs/2604.28123v1)
- **CastFlow: Learning Role-Specialized Agentic Workflows for Time Series Forecasting** <2026-04-30>  
  *Bokai Pan, Mingyue Cheng, Zhiding Liu, Shuo Yu, Xiaoyu Tao, Yuchong Wu, Qi Liu, Defu Lian, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.27840v1)
- **Decoupling Reasoning and Confidence: Resurrecting Calibration in Reinforcement Learning from Verifiable Rewards** <2026-04-30>  
  *Zhengzhao Ma, Xueru Wen, Boxi Cao, Yaojie Lu, Hongyu Lin, Jinglin Yang, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.09117v2)
- **ScaleBox: Enabling High-Fidelity and Scalable Code Verification for Large Language Models** <2026-04-30>  
  *Jiasheng Zheng, Xin Zheng, Boxi Cao, Pengbo Wang, Zhengzhao Ma, Qiming Zhu, Jiazhen Jiang, Yaojie Lu, Hongyu Lin, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2604.27467v1)
- **Mitigating Lost in Multi-turn Conversation via Curriculum RL with Verifiable Accuracy and Abstention Rewards** <2026-04-29>  
  *Ming Li, Pei Chen, Zhenhao Zhang, Tao Yang, Xinyang Zhang, Han Li, Tianyu Cao, Ming Zeng, Zhuofeng Wu, Meng Jiang, Huasheng Li, Lihong Li, Bing Yin*. [[Paper]](https://arxiv.org/abs/2510.18731v3)
- **Co-Evolving Policy Distillation** <2026-04-29>  
  *Naibin Gu, Chenxu Yang, Qingyi Si, Chuanyu Qin, Dingyu Yao, Peng Fu, Zheng Lin, Weiping Wang, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2604.27083v1)
- **PAINT: Partial-Solution Adaptive Interpolated Training for Self-Distilled Reasoners** <2026-04-29>  
  *Zhiquan Tan, Yinrong Hong*. [[Paper]](https://arxiv.org/abs/2604.26573v1)
- **Rethinking Entropy Interventions in RLVR: An Entropy Change Perspective** <2026-04-29>  
  *Zhezheng Hao, Hong Wang, Haoyang Liu, Jian Luo, Jiarui Yu, Hande Dong, Qiang Lin, Can Wang, Jiawei Chen*. [[Paper]](https://arxiv.org/abs/2510.10150v4)
- **How Fast Should a Model Commit to Supervision? Training Reasoning Models on the Tsallis Loss Continuum** <2026-04-28>  
  *Chu-Cheng Lin, Eugene Ie*. [[Paper]](https://arxiv.org/abs/2604.25907v1)
- **When Errors Can Be Beneficial: A Categorization of Imperfect Rewards for Policy Gradient** <2026-04-28>  
  *Shuning Shang, Hubert Strauss, Stanley Wei, Sanjeev Arora, Noam Razin*. [[Paper]](https://arxiv.org/abs/2604.25872v1)
- **Step-Audio-R1.5 Technical Report** <2026-04-28>  
  *Yuxin Zhang, Xiangyu Tony Zhang, Daijiao Liu, Fei Tian, Yayue Deng, Jun Chen, Qingjian Lin, Haoyang Zhang, Yuxin Li, Jinglan Gong, Yechang Huang, Liang Zhao, Chengyuan Yao, Hexin Liu, Eng Siong Chng, Xuerui Yang, Gang Yu, Xiangyu Zhang, Daxin Jiang*. [[Paper]](https://arxiv.org/abs/2604.25719v1)
- **Policy Improvement Reinforcement Learning** <2026-04-28>  
  *Huaiyang Wang, Xiaojie Li, Deqing Wang, Haoyi Zhou, Zixuan Huang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2604.00860v2)
- **AdaTooler-V: Adaptive Tool-Use for Images and Videos** <2026-04-28>  
  *Chaoyang Wang, Kaituo Feng, Dongyang Chen, Zhongyu Wang, Zhixun Li, Sicheng Gao, Meng Meng, Xu Zhou, Manyuan Zhang, Yuzhang Shang, Xiangyu Yue*. [[Paper]](https://arxiv.org/abs/2512.16918v3)
- **JURY-RL: Votes Propose, Proofs Dispose for Label-Free RLVR** <2026-04-28>  
  *Xinjie Chen, Biao Fu, Jing Wu, Guoxin Chen, Xinggao Liu, Dayiheng Liu, Minpeng Liao*. [[Paper]](https://arxiv.org/abs/2604.25419v1)
- **Scheduling Your LLM Reinforcement Learning with Reasoning Trees** <2026-04-27>  
  *Hong Wang, Zhezheng Hao, Jian Luo, Chenxing Wei, Yao Shu, Lei Liu, Qiang Lin, Hande Dong, Jiawei Chen*. [[Paper]](https://arxiv.org/abs/2510.24832v2)
- **Improving Vision-language Models with Perception-centric Process Reward Models** <2026-04-27>  
  *Yingqian Min, Kun Zhou, Yifan Li, Yuhuan Wu, Han Peng, Yifan Du, Wayne Xin Zhao, Min Yang, Ji-Rong Wen*. [[Paper]](https://arxiv.org/abs/2604.24583v1)
- **V-GRPO: Online Reinforcement Learning for Denoising Generative Models Is Easier than You Think** <2026-04-25>  
  *Bingda Tang, Yuhui Zhang, Xiaohan Wang, Jiayuan Mao, Ludwig Schmidt, Serena Yeung-Levy*. [[Paper]](https://arxiv.org/abs/2604.23380v1)
- **Hidden States Know Where Reasoning Diverges: Credit Assignment via Span-Level Wasserstein Distance** <2026-04-25>  
  *Xinzhu Chen, Wei He, Huichuan Fan, Wenzhe Niu, Zhongxiang Sun, Xuanru Wang, Jiuchong Gao, Jinghua Hao, Renqing He, Weijie Yu*. [[Paper]](https://arxiv.org/abs/2604.23318v1)
- **LearnAlign: Data Selection for LLM Reinforcement Learning with Improved Gradient Alignment** <2026-04-25>  
  *Shipeng Li, Zhiqin Yang, Shikun Li, Xiaobo Xia, Hengyu Liu, Xinghua Zhang, Gaode Chen, Dong Fang, Ying Tai, Zhe Peng*. [[Paper]](https://arxiv.org/abs/2506.11480v4)
- **DeepImagine: Learning Biomedical Reasoning via Successive Counterfactual Imagining** <2026-04-24>  
  *Youze Zheng, Jianyou Wang, Yuhan Chen, Matthew Feng, Longtian Bao, Hanyuan Zhang, Maxim Khan, Aditya K. Sehgal, Christopher D. Rosin, Umber Dube, Ramamohan Paturi*. [[Paper]](https://arxiv.org/abs/2604.23054v1)
- **UR$^2$: Unify RAG and Reasoning through Reinforcement Learning** <2026-04-24>  
  *Weitao Li, Boran Xiang, Xiaolong Wang, Zhinan Gou, Weizhi Ma, Yang Liu*. [[Paper]](https://arxiv.org/abs/2508.06165v4)
- **TexOCR: Advancing Document OCR Models for Compilable Page-to-LaTeX Reconstruction** <2026-04-24>  
  *Chengye Wang, Lin Fu, Zexi Kuang, Yilun Zhao*. [[Paper]](https://arxiv.org/abs/2604.22880v1)
- **Outcome Rewards Do Not Guarantee Verifiable or Causally Important Reasoning** <2026-04-23>  
  *Qinan Yu, Alexa Tartaglini, Peter Hase, Carlos Guestrin, Christopher Potts*. [[Paper]](https://arxiv.org/abs/2604.22074v1)
- **How to Allocate, How to Learn? Dynamic Rollout Allocation and Advantage Modulation for Policy Optimization** <2026-04-23>  
  *Yangyi Fang, Jiaye Lin, Xiaoliang Fu, Cong Qin, Haolin Shi, Chaowen Hu, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.19208v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-04-23>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v3)
- **Navigating the Clutter: Waypoint-Based Bi-Level Planning for Multi-Robot Systems** <2026-04-22>  
  *Jiabao Ji, Yongchao Chen, Yang Zhang, Ramana Rao Kompella, Chuchu Fan, Gaowen Liu, Shiyu Chang*. [[Paper]](https://arxiv.org/abs/2604.21138v1)
- **V-tableR1: Process-Supervised Multimodal Table Reasoning with Critic-Guided Policy Optimization** <2026-04-22>  
  *Yubo Jiang, Yitong An, Xin Yang, Abudukelimu Wuerkaixi, Xuxin Cheng, Fengying Xie, Zhiguo Jiang, Cao Liu, Ke Zeng, Haopeng Zhang*. [[Paper]](https://arxiv.org/abs/2604.20755v1)
- **Near-Future Policy Optimization** <2026-04-22>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Dingyu Yao, Zheng Lin, Peng Fu, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2604.20733v1)
- **SSL-R1: Self-Supervised Visual Reinforcement Post-Training for Multimodal Large Language Models** <2026-04-22>  
  *Jiahao Xie, Alessio Tonioni, Nathalie Rauschmayr, Federico Tombari, Bernt Schiele*. [[Paper]](https://arxiv.org/abs/2604.20705v1)
- **GRPO-VPS: Enhancing Group Relative Policy Optimization with Verifiable Process Supervision for Effective Reasoning** <2026-04-22>  
  *Jingyi Wang, Lei Zhu, Tengjin Weng, Song-Li Wu, Haochen Tan, Jierun Chen, Chaofan Tao, Haoli Bai, Lu Hou, Lifeng Shang, Xiao-Ping Zhang*. [[Paper]](https://arxiv.org/abs/2604.20659v1)
- **CodeRL+: Improving Code Generation via Reinforcement with Execution Semantics Alignment** <2026-04-22>  
  *Xue Jiang, Yihong Dong, Mengyang Liu, Hongyi Deng, Tian Wang, Yongding Tao, Rongyu Cao, Binhua Li, Zhi Jin, Wenpin Jiao, Fei Huang, Yongbin Li, Ge Li*. [[Paper]](https://arxiv.org/abs/2510.18471v2)
- **Composition-RL: Compose Your Verifiable Prompts for Reinforcement Learning of Large Language Models** <2026-04-22>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Yangkun Chen, Weijie Liu, Hao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2602.12036v2)
- **Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning** <2026-04-22>  
  *Weiqin Wang, Yile Wang, Kehao Chen, Hui Huang*. [[Paper]](https://arxiv.org/abs/2512.15146v3)
- **Not All Rollouts are Useful: Down-Sampling Rollouts in LLM Reinforcement Learning** <2026-04-22>  
  *Yixuan Even Xu, Yash Savani, Fei Fang, J. Zico Kolter*. [[Paper]](https://arxiv.org/abs/2504.13818v5)
- **Rethinking Reinforcement Fine-Tuning in LVLM: Convergence, Reward Decomposition, and Generalization** <2026-04-21>  
  *Carter Adams, Rafael Oliveira, Gabriel Almeida, Sofia Torres*. [[Paper]](https://arxiv.org/abs/2604.19857v1)
- **AeSlides: Incentivizing Aesthetic Layout in LLM-Based Slide Generation via Verifiable Rewards** <2026-04-21>  
  *Yiming Pan, Chengwei Hu, Xuancheng Huang, Can Huang, Mingming Zhao, Yuean Bi, Xiaohan Zhang, Aohan Zeng, Linmei Hu*. [[Paper]](https://arxiv.org/abs/2604.22840v1)
- **Prioritizing the Best: Incentivizing Reliable Multimodal Reasoning by Rewarding Beyond Answer Correctness** <2026-04-20>  
  *Mengzhao Jia, Zhihan Zhang, Meng Jiang*. [[Paper]](https://arxiv.org/abs/2604.18892v1)
- **When and What to Ask: AskBench and Rubric-Guided RLVR for LLM Clarification** <2026-04-20>  
  *Jiale Zhao, Ke Fang, Lu Cheng*. [[Paper]](https://arxiv.org/abs/2602.11199v2)
- **When Can LLMs Learn to Reason with Weak Supervision?** <2026-04-20>  
  *Salman Rahman, Jingyan Shen, Anna Mordvina, Hamid Palangi, Saadia Gabriel, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2604.18574v1)
- **OGER: A Robust Offline-Guided Exploration Reward for Hybrid Reinforcement Learning** <2026-04-20>  
  *Xinyu Ma, Mingzhou Xu, Xuebo Liu, Chang Jin, Qiang Wang, Derek F. Wong, Min Zhang*. [[Paper]](https://arxiv.org/abs/2604.18530v1)
- **SEARL: Joint Optimization of Policy and Tool Graph Memory for Self-Evolving Agents** <2026-04-20>  
  *Xinshun Feng, Xinhao Song, Lijun Li, Gongshen Liu, Jing Shao*. [[Paper]](https://arxiv.org/abs/2604.07791v3)
- **Different Paths to Harmful Compliance: Behavioral Side Effects and Mechanistic Divergence Across LLM Jailbreaks** <2026-04-20>  
  *Md Rysul Kabir, Zoran Tiganj*. [[Paper]](https://arxiv.org/abs/2604.18510v1)
- **StepPO: Step-Aligned Policy Optimization for Agentic Reinforcement Learning** <2026-04-20>  
  *Daoyu Wang, Qingchuan Li, Mingyue Cheng, Jie Ouyang, Shuo Yu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.18401v1)
- **Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes** <2026-04-20>  
  *Justin Bauer, Thomas Walshe, Derek Pham, Harit Vishwakarma, Armin Parchami, Frederic Sala, Paroma Varma*. [[Paper]](https://arxiv.org/abs/2604.18381v1)
- **UR$^2$: Unify RAG and Reasoning through Reinforcement Learning** <2026-04-24>  
  *Weitao Li, Boran Xiang, Xiaolong Wang, Zhinan Gou, Weizhi Ma, Yang Liu*. [[Paper]](https://arxiv.org/abs/2508.06165v4)
- **Outcome Rewards Do Not Guarantee Verifiable or Causally Important Reasoning** <2026-04-23>  
  *Qinan Yu, Alexa Tartaglini, Peter Hase, Carlos Guestrin, Christopher Potts*. [[Paper]](https://arxiv.org/abs/2604.22074v1)
- **How to Allocate, How to Learn? Dynamic Rollout Allocation and Advantage Modulation for Policy Optimization** <2026-04-23>  
  *Yangyi Fang, Jiaye Lin, Xiaoliang Fu, Cong Qin, Haolin Shi, Chaowen Hu, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.19208v2)
- **Mitigating Lost in Multi-turn Conversation via Curriculum RL with Verifiable Accuracy and Abstention Rewards** <2026-04-23>  
  *Ming Li*. [[Paper]](https://arxiv.org/abs/2510.18731v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-04-23>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v3)
- **Navigating the Clutter: Waypoint-Based Bi-Level Planning for Multi-Robot Systems** <2026-04-22>  
  *Jiabao Ji, Yongchao Chen, Yang Zhang, Ramana Rao Kompella, Chuchu Fan, Gaowen Liu, Shiyu Chang*. [[Paper]](https://arxiv.org/abs/2604.21138v1)
- **V-tableR1: Process-Supervised Multimodal Table Reasoning with Critic-Guided Policy Optimization** <2026-04-22>  
  *Yubo Jiang, Yitong An, Xin Yang, Abudukelimu Wuerkaixi, Xuxin Cheng, Fengying Xie, Zhiguo Jiang, Cao Liu, Ke Zeng, Haopeng Zhang*. [[Paper]](https://arxiv.org/abs/2604.20755v1)
- **Near-Future Policy Optimization** <2026-04-22>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Dingyu Yao, Zheng Lin, Peng Fu, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2604.20733v1)
- **SSL-R1: Self-Supervised Visual Reinforcement Post-Training for Multimodal Large Language Models** <2026-04-22>  
  *Jiahao Xie, Alessio Tonioni, Nathalie Rauschmayr, Federico Tombari, Bernt Schiele*. [[Paper]](https://arxiv.org/abs/2604.20705v1)
- **GRPO-VPS: Enhancing Group Relative Policy Optimization with Verifiable Process Supervision for Effective Reasoning** <2026-04-22>  
  *Jingyi Wang, Lei Zhu, Tengjin Weng, Song-Li Wu, Haochen Tan, Jierun Chen, Chaofan Tao, Haoli Bai, Lu Hou, Lifeng Shang, Xiao-Ping Zhang*. [[Paper]](https://arxiv.org/abs/2604.20659v1)
- **CodeRL+: Improving Code Generation via Reinforcement with Execution Semantics Alignment** <2026-04-22>  
  *Xue Jiang, Yihong Dong, Mengyang Liu, Hongyi Deng, Tian Wang, Yongding Tao, Rongyu Cao, Binhua Li, Zhi Jin, Wenpin Jiao, Fei Huang, Yongbin Li, Ge Li*. [[Paper]](https://arxiv.org/abs/2510.18471v2)
- **Composition-RL: Compose Your Verifiable Prompts for Reinforcement Learning of Large Language Models** <2026-04-22>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Yangkun Chen, Weijie Liu, Hao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2602.12036v2)
- **Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning** <2026-04-22>  
  *Weiqin Wang, Yile Wang, Kehao Chen, Hui Huang*. [[Paper]](https://arxiv.org/abs/2512.15146v3)
- **Not All Rollouts are Useful: Down-Sampling Rollouts in LLM Reinforcement Learning** <2026-04-22>  
  *Yixuan Even Xu, Yash Savani, Fei Fang, J. Zico Kolter*. [[Paper]](https://arxiv.org/abs/2504.13818v5)
- **Rethinking Reinforcement Fine-Tuning in LVLM: Convergence, Reward Decomposition, and Generalization** <2026-04-21>  
  *Carter Adams, Rafael Oliveira, Gabriel Almeida, Sofia Torres*. [[Paper]](https://arxiv.org/abs/2604.19857v1)
- **Prioritizing the Best: Incentivizing Reliable Multimodal Reasoning by Rewarding Beyond Answer Correctness** <2026-04-20>  
  *Mengzhao Jia, Zhihan Zhang, Meng Jiang*. [[Paper]](https://arxiv.org/abs/2604.18892v1)
- **When and What to Ask: AskBench and Rubric-Guided RLVR for LLM Clarification** <2026-04-20>  
  *Jiale Zhao, Ke Fang, Lu Cheng*. [[Paper]](https://arxiv.org/abs/2602.11199v2)
- **When Can LLMs Learn to Reason with Weak Supervision?** <2026-04-20>  
  *Salman Rahman, Jingyan Shen, Anna Mordvina, Hamid Palangi, Saadia Gabriel, Pavel Izmailov*. [[Paper]](https://arxiv.org/abs/2604.18574v1)
- **OGER: A Robust Offline-Guided Exploration Reward for Hybrid Reinforcement Learning** <2026-04-20>  
  *Xinyu Ma, Mingzhou Xu, Xuebo Liu, Chang Jin, Qiang Wang, Derek F. Wong, Min Zhang*. [[Paper]](https://arxiv.org/abs/2604.18530v1)
- **SEARL: Joint Optimization of Policy and Tool Graph Memory for Self-Evolving Agents** <2026-04-20>  
  *Xinshun Feng, Xinhao Song, Lijun Li, Gongshen Liu, Jing Shao*. [[Paper]](https://arxiv.org/abs/2604.07791v3)
- **Different Paths to Harmful Compliance: Behavioral Side Effects and Mechanistic Divergence Across LLM Jailbreaks** <2026-04-20>  
  *Md Rysul Kabir, Zoran Tiganj*. [[Paper]](https://arxiv.org/abs/2604.18510v1)
- **StepPO: Step-Aligned Policy Optimization for Agentic Reinforcement Learning** <2026-04-20>  
  *Daoyu Wang, Qingchuan Li, Mingyue Cheng, Jie Ouyang, Shuo Yu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.18401v1)
- **Learning from Less: Measuring the Effectiveness of RLVR in Low Data and Compute Regimes** <2026-04-20>  
  *Justin Bauer, Thomas Walshe, Derek Pham, Harit Vishwakarma, Armin Parchami, Frederic Sala, Paroma Varma*. [[Paper]](https://arxiv.org/abs/2604.18381v1)
- **GeometryZero: Advancing Geometry Solving via Group Contrastive Policy Optimization** <2026-04-20>  
  *Yikun Wang, Yibin Wang, Dianyi Wang, Zimian Peng, Qipeng Guo, Dacheng Tao, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2506.07160v3)
- **QuantumQA: Enhancing Scientific Reasoning via Physics-Consistent Dataset and Verification-Aware Reinforcement Learning** <2026-04-20>  
  *Songxin Qu, Tai-Ping Sun, Yun-Jie Wang, Huan-Yu Liu, Cheng Xue, Xiao-Fan Xu, Han Fang, Yang Yang, Yu-Chun Wu, Guo-Ping Guo, Zhao-Yun Chen*. [[Paper]](https://arxiv.org/abs/2604.18176v1)
- **Reinforced Efficient Reasoning via Semantically Diverse Exploration** <2026-04-20>  
  *Ziqi Zhao, Zhaochun Ren, Jiahong Zou, Liu Yang, Zhiwei Xu, Xuri Ge, Zhumin Chen, Xinyu Ma, Daiting Shi, Shuaiqiang Wang, Dawei Yin, Xin Xin*. [[Paper]](https://arxiv.org/abs/2601.05053v2)
- **Semantic-Space Exploration and Exploitation in RLVR for LLM Reasoning** <2026-04-20>  
  *Fanding Huang, Guanbo Huang, Xiao Fan, Yi He, Xiao Liang, Xiao Chen, Qinting Jiang, Faisal Nadeem Khan, Jingyan Jiang, Zhi Wang*. [[Paper]](https://arxiv.org/abs/2509.23808v5)
- **Learning to Extract Rational Evidence via Reinforcement Learning for Retrieval-Augmented Generation** <2026-04-20>  
  *Xinping Zhao, Shouzheng Huang, Yan Zhong, Xinshuo Hu, Meishan Zhang, Baotian Hu, Min Zhang*. [[Paper]](https://arxiv.org/abs/2507.15586v7)
- **EvoCoT: Overcoming the Exploration Bottleneck in Reinforcement Learning** <2026-04-20>  
  *Huanyu Liu, Jia Li, Yihong Dong, Chang Yu, Taozhi Chen, Lecheng Wang, Yongding Tao, Bin Gu, Ge Li*. [[Paper]](https://arxiv.org/abs/2508.07809v5)
- **HEALing Entropy Collapse: Enhancing Exploration in Few-Shot RLVR via Hybrid-Domain Entropy Dynamics Alignment** <2026-04-20>  
  *Zhanyu Liu, Qingguo Hu, Ante Wang, Chenqing Liu, Zhishang Xiang, Hui Li, Delai Qiu, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2604.17928v1)
- **Less Noise, More Voice: Reinforcement Learning for Reasoning via Instruction Purification** <2026-04-20>  
  *Yiju Guo, Tianyi Hu, Zexu Sun, Yankai Lin*. [[Paper]](https://arxiv.org/abs/2601.21244v3)
- **Countdown-Code: A Testbed for Studying The Emergence and Generalization of Reward Hacking in RLVR** <2026-04-19>  
  *Muhammad Khalifa, Zohaib Khan, Omer Tafveez, Hao Peng, Lu Wang*. [[Paper]](https://arxiv.org/abs/2603.07084v2)
- **Revisiting Entropy in Reinforcement Learning for Large Reasoning Models** <2026-04-19>  
  *Renren Jin, Pengzhi Gao, Yuqi Ren, Zhuowen Han, Tongxuan Zhang, Wuwei Huang, Wei Liu, Jian Luan, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2511.05993v3)
- **From $\log π$ to $π$: Taming Divergence in Soft Clipping via Bilateral Decoupled Decay of Probability Gradient Weight** <2026-04-19>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Chaowen Hu, Cong Qin, Zekai Shao, Binbin Zheng, Lu Pan, Ke Zeng*. [[Paper]](https://arxiv.org/abs/2603.14389v2)
- **Writing-RL: Advancing Long-form Writing via Adaptive Curriculum Reinforcement Learning** <2026-04-19>  
  *Xuanyu Lei, Chenliang Li, Yuning Wu, Kaiming Liu, Weizhou Shen, Peng Li, Ming Yan, Fei Huang, Ya-Qin Zhang, Yang Liu*. [[Paper]](https://arxiv.org/abs/2506.05760v2)
- **GanitLLM: Difficulty-Aware Bengali Mathematical Reasoning through Curriculum-GRPO** <2026-04-19>  
  *Shubhashis Roy Dipta, Khairul Mahbub, Nadia Najjar*. [[Paper]](https://arxiv.org/abs/2601.06767v3)
- **AutoRubric: Rubric-Based Generative Rewards for Faithful Multimodal Reasoning** <2026-04-18>  
  *Mengzhao Jia, Zhihan Zhang, Ignacio Cases, Zheyuan Liu, Meng Jiang, Peng Qi*. [[Paper]](https://arxiv.org/abs/2510.14738v2)
- **MASPO: Unifying Gradient Utilization, Probability Mass, and Signal Reliability for Robust and Sample-Efficient LLM Reasoning** <2026-04-18>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Binbin Zheng, Chaowen Hu, Zekai Shao, Cong Qin, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.17550v3)
- **Abstain-R1: Calibrated Abstention and Post-Refusal Clarification via Verifiable RL** <2026-04-18>  
  *Skylar Zhai, Jingcheng Liang, Dongyeop Kang*. [[Paper]](https://arxiv.org/abs/2604.17073v1)
- **MCPO: Mastery-Consolidated Policy Optimization for Large Reasoning Models** <2026-04-18>  
  *Zhaokang Liao, Yingguo Gao, Yi Yang, Yongheng Hu, Jingting Ding*. [[Paper]](https://arxiv.org/abs/2604.16972v1)
- **EasyVideoR1: Easier RL for Video Understanding** <2026-04-18>  
  *Chuanyu Qin, Chenxu Yang, Qingyi Si, Naibin Gu, Dingyu Yao, Zheng Lin, Peng Fu, Nan Duan, Jiaqi Wang*. [[Paper]](https://arxiv.org/abs/2604.16893v1)
- **Incentivizing Parametric Knowledge via Reinforcement Learning with Verifiable Rewards for Cross-Cultural Entity Translation** <2026-04-18>  
  *Jiang Zhou, Xiaohu Zhao, Xinwei Wu, Tianyu Dong, Hao Wang, Yangyang Liu, Heng Liu, Linlong Xu, Longyue Wang, Weihua Luo, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2604.16881v1)
- **Detecting and Suppressing Reward Hacking with Gradient Fingerprints** <2026-04-17>  
  *Songtao Wang, Quang Hieu Pham, Fangcong Yin, Xinpeng Wang, Jocelyn Qiaochu Chen, Greg Durrett, Xi Ye*. [[Paper]](https://arxiv.org/abs/2604.16242v1)
- **ATTNPO: Attention-Guided Process Supervision for Efficient Reasoning** <2026-04-17>  
  *Shuaiyi Nie, Siyu Ding, Wenyuan Zhang, Linhao Yu, Tianmeng Yang, Yao Chen, Weichong Yin, Yu Sun, Hua Wu, Tingwen Liu*. [[Paper]](https://arxiv.org/abs/2602.09953v2)
- **Revisiting Entropy Regularization: Adaptive Coefficient Unlocks Its Potential for LLM Reinforcement Learning** <2026-04-17>  
  *Xiaoyun Zhang, Xiaojian Yuan, Di Huang, Wang You, Chen Hu, Jingqing Ruan, Ai Jian, Kejiang Chen, Xing Hu*. [[Paper]](https://arxiv.org/abs/2510.10959v3)
- **Self-Aligned Reward: Towards Effective and Efficient Reasoners** <2026-04-16>  
  *Peixuan Han, Adit Krishnan, Gerald Friedland, Jiaxuan You, Chris Kong*. [[Paper]](https://arxiv.org/abs/2509.05489v2)
- **LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking** <2026-04-16>  
  *Lukas Helff, Quentin Delfosse, David Steinmann, Ruben Härle, Hikaru Shindo, Patrick Schramowski, Wolfgang Stammer, Kristian Kersting, Felix Friedrich*. [[Paper]](https://arxiv.org/abs/2604.15149v1)
- **Unlocking Exploration in RLVR: Uncertainty-aware Advantage Shaping for Deeper Reasoning** <2026-04-16>  
  *Can Xie, Ruotong Pan, Xiangyu Wu, Yunfei Zhang, Jiayi Fu, Tingting Gao, Guorui Zhou*. [[Paper]](https://arxiv.org/abs/2510.10649v2)
- **Geoparsing: Diagram Parsing for Plane and Solid Geometry with a Unified Formal Language** <2026-04-16>  
  *Peijie Wang, Ming-Liang Zhang, Jun Cao, Chao Deng, Dekang Ran, Hongda Sun, Pi Bu, Xuan Zhang, Yingyao Wang, Jun Song, Bo Zheng, Fei Yin, Cheng-Lin Liu*. [[Paper]](https://arxiv.org/abs/2604.11600v2)
- **Do Not Step Into the Same River Twice: Learning to Reason from Trial and Error** <2026-04-16>  
  *Chenming Tang, Hsiu-Yuan Huang, Weijie Liu, Clive Bai, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2510.26109v4)
- **SSPO: Subsentence-level Policy Optimization** <2026-04-10>  
  *Kun Yang, Zikang chen, Yanmeng Wang, Zhigen Li, Ning Cheng, Shaojun Wang, Jing Xiao*. [[Paper]](https://arxiv.org/abs/2511.04256v2)
- **Visually-Guided Policy Optimization for Multimodal Reasoning** <2026-04-10>  
  *Zengbin Wang, Feng Xiong, Liang Lin, Xuecai Hu, Yong Wang, Yanlin Wang, Man Zhang, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2604.09349v1)
- **ActFER: Agentic Facial Expression Recognition via Active Tool-Augmented Visual Reasoning** <2026-04-10>  
  *Shifeng Liu, Zhengye Zhang, Sirui Zhao, Xinglong Mao, Zhehan Kan, Zhixiang Wei, Shiwei Wu, Chaoyou Fu, Tong Xu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2604.08990v1)
- **PerMix-RLVR: Preserving Persona Expressivity under Verifiable-Reward Alignment** <2026-04-10>  
  *Jihwan Oh, Soowon Oh, Murad Aghazada, Minchan Jeong, Sungnyun Kim, Se-Young Yun*. [[Paper]](https://arxiv.org/abs/2604.08986v1)
- **Skip-Connected Policy Optimization for Implicit Advantage** <2026-04-09>  
  *Fengwei Teng, Jinyi Bai, Xinhao Yao, Demi Ruohan Wang, Jiahao Zhao, Zhijiang Guo*. [[Paper]](https://arxiv.org/abs/2604.08690v1)
- **SUPERNOVA: Eliciting General Reasoning in LLMs with Reinforcement Learning on Natural Instructions** <2026-04-09>  
  *Ashima Suvarna, Kendrick Phan, Mehrab Beikzadeh, Hritik Bansal, Saadia Gabriel*. [[Paper]](https://arxiv.org/abs/2604.08477v1)
- **Faithful GRPO: Improving Visual Spatial Reasoning in Multimodal Language Models via Constrained Policy Optimization** <2026-04-09>  
  *Sai Srinivas Kancheti, Aditya Kanade, Rohit Sinha, Vineeth N Balasubramanian, Tanuja Ganu*. [[Paper]](https://arxiv.org/abs/2604.08476v1)
- **TTVS: Boosting Self-Exploring Reinforcement Learning via Test-time Variational Synthesis** <2026-04-09>  
  *Sikai Bai, Haoxi Li, Jie Zhang, Yongjiang Liu, Song Guo*. [[Paper]](https://arxiv.org/abs/2604.08468v1)
- **Fundus-R1: Training a Fundus-Reading MLLM with Knowledge-Aware Reasoning on Public Data** <2026-04-09>  
  *Yuchuan Deng, Qijie Wei, Kaiheng Qian, Jiazhen Liu, Zijie Xin, Bangxiang Lan, Jingyu Liu, Jianfeng Dong, Xirong Li*. [[Paper]](https://arxiv.org/abs/2604.08322v1)
- **Seeing with You: Perception-Reasoning Coevolution for Multimodal Reasoning** <2026-04-09>  
  *Ziqi Miao, Haonan Jia, Lijun Li, Chen Qian, Yuan Xiong, Wenting Yan, Jing Shao*. [[Paper]](https://arxiv.org/abs/2603.28618v2)
- **ZeroCoder: Can LLMs Improve Code Generation Without Ground-Truth Supervision?** <2026-04-09>  
  *Lishui Fan, Mouxiang Chen, Tingwei Zhu, Kui Liu, Xin Xia, Shanping Li, Zhongxin Liu*. [[Paper]](https://arxiv.org/abs/2604.07864v1)
- **SEARL: Joint Optimization of Policy and Tool Graph Memory for Self-Evolving Agents** <2026-04-09>  
  *Xinshun Feng, Xinhao Song, Lijun Li, Gongshen Liu, Jing Shao*. [[Paper]](https://arxiv.org/abs/2604.07791v1)
- **Mitigating Distribution Sharpening in Math RLVR via Distribution-Aligned Hint Synthesis and Backward Hint Annealing** <2026-04-09>  
  *Pei-Xi Xie, Che-Yu Lin, Cheng-Lin Yang*. [[Paper]](https://arxiv.org/abs/2604.07747v1)
- **An Imperfect Verifier is Good Enough: Learning with Noisy Rewards** <2026-04-09>  
  *Andreas Plesner, Francisco Guzmán, Anish Athalye*. [[Paper]](https://arxiv.org/abs/2604.07666v1)
- **Gym-V: A Unified Vision Environment System for Agentic Vision Research** <2026-04-08>  
  *Fanqing Meng, Lingxiao Du, Jiawei Gu, Jiaqi Liao, Linjie Li, Zijian Wu, Xiangyan Liu, Ziqi Zhao, Mengkang Hu, Zichen Liu, Jiaheng Zhang, Michael Qizhe Shieh*. [[Paper]](https://arxiv.org/abs/2603.15432v3)
- **Not All Tokens See Equally: Perception-Grounded Policy Optimization for Large Vision-Language Models** <2026-04-08>  
  *Zekai Ye, Qiming Li, Xiaocheng Feng, Ruihan Chen, Ziming Li, Haoyu Ren, Kun Chen, Dandan Tu, Bing Qin*. [[Paper]](https://arxiv.org/abs/2604.01840v2)
- **Self-Distilled RLVR** <2026-04-08>  
  *Chenxu Yang, Chuanyu Qin, Qingyi Si, Minghui Chen, Naibin Gu, Dingyu Yao, Zheng Lin, Weiping Wang, Jiaqi Wang, Nan Duan*. [[Paper]](https://arxiv.org/abs/2604.03128v2)
- **GIFT: Group-Relative Implicit Fine-Tuning Integrates GRPO with DPO and UNA** <2026-04-08>  
  *Zhichao Wang*. [[Paper]](https://arxiv.org/abs/2510.23868v4)
- **Reinforcement Learning for LLM Post-Training: A Survey** <2026-04-08>  
  *Zhichao Wang, Kiran Ramnath, Bin Bi, Shiva Kumar Pentyala, Sougata Chaudhuri, Shubham Mehrotra, Zixu, Zhu, Xiang-Bo Mao, Sitaram Asur, Na, Cheng*. [[Paper]](https://arxiv.org/abs/2407.16216v2)
- **Rectifying LLM Thought from Lens of Optimization** <2026-04-07>  
  *Junnan Liu, Hongwei Liu, Songyang Zhang, Kai Chen*. [[Paper]](https://arxiv.org/abs/2512.01925v2)
- **Target Policy Optimization** <2026-04-07>  
  *Jean Kaddour*. [[Paper]](https://arxiv.org/abs/2604.06159v1)
- **DeepSearch: Overcome the Bottleneck of Reinforcement Learning with Verifiable Rewards via Monte Carlo Tree Search** <2026-04-06>  
  *Fang Wu, Weihao Xuan, Heli Qi, Ximing Lu, Aaron Tu, Li Erran Li, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2509.25454v4)
- **ThinkTwice: Jointly Optimizing Large Language Models for Reasoning and Self-Refinement** <2026-04-06>  
  *Difan Jiao, Qianfeng Wen, Blair Yang, Zhenwei Tang, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2604.01591v2)
- **Rethinking Exploration in RLVR: From Entropy Regularization to Refinement via Bidirectional Entropy Modulation** <2026-04-06>  
  *Hengrui Gu, Xiaotian Han, Yujing Bian, Kaixiong Zhou*. [[Paper]](https://arxiv.org/abs/2604.04894v1)
- **A Model Can Help Itself: Reward-Free Self-Training for LLM Reasoning** <2026-04-06>  
  *Mengqi Li, Lei Zhao, Anthony Man-Cho So, Ruoyu Sun, Xiao Li*. [[Paper]](https://arxiv.org/abs/2510.18814v2)
- **Cog-DRIFT: Exploration on Adaptively Reformulated Instances Enables Learning from Hard Reasoning Problems** <2026-04-06>  
  *Justin Chih-Yao Chen, Archiki Prasad, Zaid Khan, Joykirat Singh, Runchu Tian, Elias Stengel-Eskin, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2604.04767v1)
- **Depth-Breadth Synergy in RLVR: Unlocking LLM Reasoning Gains with Adaptive Exploration** <2026-04-06>  
  *Zhicheng Yang, Zhijiang Guo, Yinya Huang, Yongxin Wang, Dongchun Xie, Hanhui Li, Yiwei Wang, Xiaodan Liang, Jing Tang*. [[Paper]](https://arxiv.org/abs/2508.13755v7)
- **SPHINX: A Synthetic Environment for Visual Perception and Reasoning** <2026-04-05>  
  *Md Tanvirul Alam, Saksham Aggarwal, Justin Yang Chae, Nidhi Rastogi*. [[Paper]](https://arxiv.org/abs/2511.20814v2)
- **Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning** <2026-04-05>  
  *Bowen Liu, Zhi Wu, Runquan Xie, Zhanhui Kang, Jia Li*. [[Paper]](https://arxiv.org/abs/2602.13218v2)
- **Can LLMs Learn to Reason Robustly under Noisy Supervision?** <2026-04-05>  
  *Shenzhi Yang, Guangcheng Zhu, Bowen Song, Sharon Li, Haobo Wang, Xing Zheng, Yingfan Ma, Zhongqi Chen, Weiqiang Wang, Gang Chen*. [[Paper]](https://arxiv.org/abs/2604.03993v1)
- **Hindsight-Anchored Policy Optimization: Turning Failure into Feedback in Sparse Reward Settings** <2026-04-04>  
  *Yuning Wu, Ke Wang, Devin Chen, Kai Wei*. [[Paper]](https://arxiv.org/abs/2603.11321v2)
- **Apriel-1.5-OpenReasoner: RL Post-Training for General-Purpose and Efficient Reasoning** <2026-04-03>  
  *Rafael Pardinas, Ehsan Kamalloo, David Vazquez, Alexandre Drouin*. [[Paper]](https://arxiv.org/abs/2604.02007v2)
- **ERPO: Token-Level Entropy-Regulated Policy Optimization for Large Reasoning Models** <2026-04-03>  
  *Song Yu, Li Li, Wenwen Zhao, Zhisheng Yang*. [[Paper]](https://arxiv.org/abs/2603.28204v2)
- **Reinforcement Learning-based Knowledge Distillation with LLM-as-a-Judge** <2026-04-03>  
  *Yiyang Shen, Lifu Tu, Weiran Wang*. [[Paper]](https://arxiv.org/abs/2604.02621v1)
- **Future Policy Approximation for Offline Reinforcement Learning Improves Mathematical Reasoning** <2026-04-03>  
  *Minjae Oh, Yunho Choi, Dongmin Choi, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2509.19893v2)
- **Reinforcement Learning from Human Feedback: A Statistical Perspective** <2026-04-02>  
  *Pangpang Liu, Chengchun Shi, Will Wei Sun*. [[Paper]](https://arxiv.org/abs/2604.02507v1)
- **Unifying Group-Relative and Self-Distillation Policy Optimization via Sample Routing** <2026-04-02>  
  *Gengsheng Li, Tianyu Yang, Junfeng Fang, Mingyang Song, Mao Zheng, Haiyun Guo, Dan Zhang, Jinqiao Wang, Tat-Seng Chua*. [[Paper]](https://arxiv.org/abs/2604.02288v1)
- **Policy Improvement Reinforcement Learning** <2026-04-01>  
  *Huaiyang Wang, Xiaojie Li, Deqing Wang, Haoyi Zhou, Zixuan Huang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2604.00860v1)
- **RefineRL: Advancing Competitive Programming with Self-Refinement Reinforcement Learning** <2026-04-01>  
  *Shaopeng Fu, Xingxing Zhang, Li Dong, Di Wang, Furu Wei*. [[Paper]](https://arxiv.org/abs/2604.00790v1)
- **Learning to Hint for Reinforcement Learning** <2026-04-01>  
  *Yu Xia, Canwen Xu, Zhewei Yao, Julian McAuley, Yuxiong He*. [[Paper]](https://arxiv.org/abs/2604.00698v1)
- **Execution-Verified Reinforcement Learning for Optimization Modeling** <2026-04-01>  
  *Runda Guan, Xiangqing Shen, Jiajun Zhang, Yifan Zhang, Jian Cheng, Rui Xia*. [[Paper]](https://arxiv.org/abs/2604.00442v1)
- **Replacing Multi-Step Assembly of Data Preparation Pipelines with One-Step LLM Pipeline Generation for Table QA** <2026-04-01>  
  *Fengyu Li, Junhao Zhu, Kaishi Song, Lu Chen, Zhongming Yao, Tianyi Li, Christian S. Jensen*. [[Paper]](https://arxiv.org/abs/2602.22721v2)
- **Reinforced Reasoning for End-to-End Retrosynthetic Planning** <2026-03-31>  
  *Chenyang Zuo, Siqi Fan, Yizhen Luo, Zaiqing Nie*. [[Paper]](https://arxiv.org/abs/2603.29723v1)
- **Towards Policy-Adaptive Image Guardrail: Benchmark and Method** <2026-03-31>  
  *Caiyong Piao, Zhiyuan Yan, Haoming Xu, Yunzhen Zhao, Kaiqing Lin, Feiyang Xu, Shuigeng Zhou*. [[Paper]](https://arxiv.org/abs/2603.01228v2)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-03-31>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v2)
- **ReViSQL: Achieving Human-Level Text-to-SQL** <2026-03-30>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v2)
- **SOLE-R1: Video-Language Reasoning as the Sole Reward for On-Robot Reinforcement Learning** <2026-03-30>  
  *Philip Schroeder, Thomas Weng, Karl Schmeckpeper, Eric Rosen, Stephen Hart, Ondrej Biza*. [[Paper]](https://arxiv.org/abs/2603.28730v1)
- **Unveiling Implicit Advantage Symmetry: Why GRPO Struggles with Exploration and Difficulty Adaptation** <2026-03-30>  
  *Zhiqi Yu, Zhangquan Chen, Mengting Liu, Heye Zhang, Liangqiong Qu*. [[Paper]](https://arxiv.org/abs/2602.05548v3)
- **SARL: Label-Free Reinforcement Learning by Rewarding Reasoning Topology** <2026-03-30>  
  *Yifan Wang, Bolian Li, David Cho, Ruqi Zhang, Fanping Sui, Ananth Grama*. [[Paper]](https://arxiv.org/abs/2603.27977v1)
- **Wan-R1: Verifiable-Reinforcement Learning for Video Reasoning** <2026-03-29>  
  *Ming Liu, Yunbei Zhang, Shilong Liu, Liwen Wang, Wensheng Zhang*. [[Paper]](https://arxiv.org/abs/2603.27866v1)
- **Self-Distilled RLVR** <2026-04-03>  
  *Chenxu Yang, Chuanyu Qin, Qingyi Si, Minghui Chen, Naibin Gu, Dingyu Yao, Zheng Lin, Weiping Wang, Jiaqi Wang, Nan Duan*. [[Paper]](https://arxiv.org/abs/2604.03128v1)
- **ERPO: Token-Level Entropy-Regulated Policy Optimization for Large Reasoning Models** <2026-04-03>  
  *Song Yu, Li Li, Wenwen Zhao, Zhisheng Yang*. [[Paper]](https://arxiv.org/abs/2603.28204v2)
- **Reinforcement Learning-based Knowledge Distillation with LLM-as-a-Judge** <2026-04-03>  
  *Yiyang Shen, Lifu Tu, Weiran Wang*. [[Paper]](https://arxiv.org/abs/2604.02621v1)
- **Future Policy Approximation for Offline Reinforcement Learning Improves Mathematical Reasoning** <2026-04-03>  
  *Minjae Oh, Yunho Choi, Dongmin Choi, Yohan Jo*. [[Paper]](https://arxiv.org/abs/2509.19893v2)
- **Reinforcement Learning from Human Feedback: A Statistical Perspective** <2026-04-02>  
  *Pangpang Liu, Chengchun Shi, Will Wei Sun*. [[Paper]](https://arxiv.org/abs/2604.02507v1)
- **Unifying Group-Relative and Self-Distillation Policy Optimization via Sample Routing** <2026-04-02>  
  *Gengsheng Li, Tianyu Yang, Junfeng Fang, Mingyang Song, Mao Zheng, Haiyun Guo, Dan Zhang, Jinqiao Wang, Tat-Seng Chua*. [[Paper]](https://arxiv.org/abs/2604.02288v1)
- **Apriel-Reasoner: RL Post-Training for General-Purpose and Efficient Reasoning** <2026-04-02>  
  *Rafael Pardinas, Ehsan Kamalloo, David Vazquez, Alexandre Drouin*. [[Paper]](https://arxiv.org/abs/2604.02007v1)
- **Not All Tokens See Equally: Perception-Grounded Policy Optimization for Large Vision-Language Models** <2026-04-02>  
  *Zekai Ye, Qiming Li, Xiaocheng Feng, Ruihan Chen, Ziming Li, Haoyu Ren, Kun Chen, Dandan Tu, Bing Qin*. [[Paper]](https://arxiv.org/abs/2604.01840v1)
- **ThinkTwice: Jointly Optimizing Large Language Models for Reasoning and Self-Refinement** <2026-04-02>  
  *Difan Jiao, Qianfeng Wen, Blair Yang, Zhenwei Tang, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2604.01591v1)
- **Policy Improvement Reinforcement Learning** <2026-04-01>  
  *Huaiyang Wang, Xiaojie Li, Deqing Wang, Haoyi Zhou, Zixuan Huang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2604.00860v1)
- **RefineRL: Advancing Competitive Programming with Self-Refinement Reinforcement Learning** <2026-04-01>  
  *Shaopeng Fu, Xingxing Zhang, Li Dong, Di Wang, Furu Wei*. [[Paper]](https://arxiv.org/abs/2604.00790v1)
- **Learning to Hint for Reinforcement Learning** <2026-04-01>  
  *Yu Xia, Canwen Xu, Zhewei Yao, Julian McAuley, Yuxiong He*. [[Paper]](https://arxiv.org/abs/2604.00698v1)
- **Execution-Verified Reinforcement Learning for Optimization Modeling** <2026-04-01>  
  *Runda Guan, Xiangqing Shen, Jiajun Zhang, Yifan Zhang, Jian Cheng, Rui Xia*. [[Paper]](https://arxiv.org/abs/2604.00442v1)
- **Replacing Multi-Step Assembly of Data Preparation Pipelines with One-Step LLM Pipeline Generation for Table QA** <2026-04-01>  
  *Fengyu Li, Junhao Zhu, Kaishi Song, Lu Chen, Zhongming Yao, Tianyi Li, Christian S. Jensen*. [[Paper]](https://arxiv.org/abs/2602.22721v2)
- **Reinforced Reasoning for End-to-End Retrosynthetic Planning** <2026-03-31>  
  *Chenyang Zuo, Siqi Fan, Yizhen Luo, Zaiqing Nie*. [[Paper]](https://arxiv.org/abs/2603.29723v1)
- **Towards Policy-Adaptive Image Guardrail: Benchmark and Method** <2026-03-31>  
  *Caiyong Piao, Zhiyuan Yan, Haoming Xu, Yunzhen Zhao, Kaiqing Lin, Feiyang Xu, Shuigeng Zhou*. [[Paper]](https://arxiv.org/abs/2603.01228v2)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-03-31>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v2)
- **ReViSQL: Achieving Human-Level Text-to-SQL** <2026-03-30>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v2)
- **SOLE-R1: Video-Language Reasoning as the Sole Reward for On-Robot Reinforcement Learning** <2026-03-30>  
  *Philip Schroeder, Thomas Weng, Karl Schmeckpeper, Eric Rosen, Stephen Hart, Ondrej Biza*. [[Paper]](https://arxiv.org/abs/2603.28730v1)
- **Seeing with You: Perception-Reasoning Coevolution for Multimodal Reasoning** <2026-03-30>  
  *Ziqi Miao, Haonan Jia, Lijun Li, Chen Qian, Yuan Xiong, Wenting Yan, Jing Shao*. [[Paper]](https://arxiv.org/abs/2603.28618v1)
- **Unveiling Implicit Advantage Symmetry: Why GRPO Struggles with Exploration and Difficulty Adaptation** <2026-03-30>  
  *Zhiqi Yu, Zhangquan Chen, Mengting Liu, Heye Zhang, Liangqiong Qu*. [[Paper]](https://arxiv.org/abs/2602.05548v3)
- **SARL: Label-Free Reinforcement Learning by Rewarding Reasoning Topology** <2026-03-30>  
  *Yifan Wang, Bolian Li, David Cho, Ruqi Zhang, Fanping Sui, Ananth Grama*. [[Paper]](https://arxiv.org/abs/2603.27977v1)
- **Wan-R1: Verifiable-Reinforcement Learning for Video Reasoning** <2026-03-29>  
  *Ming Liu, Yunbei Zhang, Shilong Liu, Liwen Wang, Wensheng Zhang*. [[Paper]](https://arxiv.org/abs/2603.27866v1)
- **Bridging Visual Representation and Reinforcement Learning from Verifiable Rewards in Large Vision-Language Models** <2026-03-28>  
  *Yuhang Han, Yuyang Wu, Zhengbo Jiao, Yiyu Wang, Xuyang Liu, Shaobo Wang, Hanlin Xu, Xuming Hu, Linfeng Zhang*. [[Paper]](https://arxiv.org/abs/2603.27375v1)
- **Incentivizing Temporal-Awareness in Egocentric Video Understanding Models** <2026-03-28>  
  *Zhiyang Xu, Tian Qin, Bowen Jin, Zhengfeng Lai, Meng Cao, Lifu Huang, Peng Zhang*. [[Paper]](https://arxiv.org/abs/2603.27184v1)
- **From Exploration to Exploitation: A Two-Stage Entropy RLVR Approach for Noise-Tolerant MLLM Training** <2026-03-28>  
  *Donglai Xu, Hongzheng Yang, Yuzhi Zhao, Pingping Zhang, Jinpeng Chen, Wenao Ma, Zhijian Hou, Mengyang Wu, Xiaolei Li, Senkang Hu, Ziyi Guan, Jason Chun Lok Li, Lai Man Po*. [[Paper]](https://arxiv.org/abs/2511.07738v2)
- **Beyond Where to Look: Trajectory-Guided Reinforcement Learning for Multimodal RLVR** <2026-03-27>  
  *Jinda Lu, Junkang Wu, Jinghan Li, Kexin Huang, Shuo Yang, Mingzhu Chen, Jiancan Wu, Kuien Liu, Xiang Wang*. [[Paper]](https://arxiv.org/abs/2603.26126v1)
- **Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models** <2026-03-27>  
  *Boxin Wang, Chankyu Lee, Nayeon Lee, Sheng-Chieh Lin, Wenliang Dai, Yang Chen, Yangyi Chen, Zhuolin Yang, Zihan Liu, Mohammad Shoeybi, Bryan Catanzaro, Wei Ping*. [[Paper]](https://arxiv.org/abs/2512.13607v2)
- **Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning** <2026-03-26>  
  *Yunxin Sun, Abulhair Saparov*. [[Paper]](https://arxiv.org/abs/2509.03345v2)
- **P^2O: Joint Policy and Prompt Optimization** <2026-03-26>  
  *Xinyu Lu, Kaiqi Zhang, Jinglin Yang, Boxi Cao, Yaojie Lu, Hongyu Lin, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.21877v2)
- **TimeLens: Rethinking Video Temporal Grounding with Multimodal LLMs** <2026-03-26>  
  *Jun Zhang, Teng Wang, Yuying Ge, Yixiao Ge, Xinhao Li, Ying Shan, Limin Wang*. [[Paper]](https://arxiv.org/abs/2512.14698v2)
- **MSRL: Scaling Generative Multimodal Reward Modeling via Multi-Stage Reinforcement Learning** <2026-03-26>  
  *Chenglong Wang, Yifu Huo, Yang Gan, Qiaozhi He, Qi Meng, Bei Li, Yan Wang, Junfu Liu, Tianhua Zhou, Jingbo Zhu, Tong Xiao*. [[Paper]](https://arxiv.org/abs/2603.25108v1)
- **Bridging Perception and Reasoning: Token Reweighting for RLVR in Multimodal LLMs** <2026-03-26>  
  *Jinda Lu, Junkang Wu, Jinghan Li, Kexin Huang, Shuo Yang, Guoyin Wang, Jiancan Wu, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2603.25077v1)
- **Prune as You Generate: Online Rollout Pruning for Faster and Better RLVR** <2026-03-25>  
  *Haobo Xu, Sirui Chen, Ruizhong Qiu, Yuchen Yan, Chen Luo, Monica Cheng, Jingrui He, Hanghang Tong*. [[Paper]](https://arxiv.org/abs/2603.24840v1)
- **Towards Effective Experiential Learning: Dual Guidance for Utilization and Internalization** <2026-03-25>  
  *Fei Bai, Zhipeng Chen, Chuan Hao, Ming Yang, Ran Tao, Bryan Dai, Wayne Xin Zhao, Jian Yang, Hongteng Xu*. [[Paper]](https://arxiv.org/abs/2603.24093v1)
- **Rethinking Token-Level Policy Optimization for Multimodal Chain-of-Thought** <2026-03-24>  
  *Yunheng Li, Hangyi Kuang, Hengrui Zhang, Jiangxia Cao, Zhaojie Liu, Qibin Hou, Ming-Ming Cheng*. [[Paper]](https://arxiv.org/abs/2603.22847v1)
- **Sparse but Critical: A Token-Level Analysis of Distributional Shifts in RLVR Fine-Tuning of LLMs** <2026-03-23>  
  *Haoming Meng, Kexin Huang, Shaohang Wei, Chiyu Ma, Shuo Yang, Xue Wang, Guoyin Wang, Bolin Ding, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2603.22446v1)
- **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** <2026-03-23>  
  *Max Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Guanzhi Wang, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken Goldberg, Linxi "Jim" Fan*. [[Paper]](https://arxiv.org/abs/2603.22435v1)
- **SpatialReward: Verifiable Spatial Reward Modeling for Fine-Grained Spatial Consistency in Text-to-Image Generation** <2026-03-23>  
  *Sashuai Zhou, Qiang Zhou, Junpeng Ma, Yue Cao, Ruofan Hu, Ziang Zhang, Xiaoda Yang, Zhibin Wang, Jun Song, Cheng Yu, Bo Zheng, Zhou Zhao*. [[Paper]](https://arxiv.org/abs/2603.22228v1)
- **Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment** <2026-03-23>  
  *Aleksander Boruch-Gruszecki, Yangtian Zi, Zixuan Wu, Tejas Oberoi, Carolyn Jane Anderson, Joydeep Biswas, Arjun Guha*. [[Paper]](https://arxiv.org/abs/2508.04865v3)
- **On the Direction of RLVR Updates for LLM Reasoning: Identification and Exploitation** <2026-03-23>  
  *Kexin Huang, Haoming Meng, Junkang Wu, Jinda Lu, Chiyu Ma, Ziqian Chen, Xue Wang, Bolin Ding, Jiancan Wu, Xiang Wang, Xiangnan He, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2603.22117v1)
- **Native Reasoning Models: Training Language Models to Reason on Unverifiable Data** <2026-03-23>  
  *Yuanfu Wang, Zhixuan Liu, Xiangtian Li, Chaochao Lu, Chao Yang*. [[Paper]](https://arxiv.org/abs/2602.11549v2)
- **Learning to Reason without External Rewards** <2026-03-23>  
  *Xuandong Zhao, Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song*. [[Paper]](https://arxiv.org/abs/2505.19590v4)
- **Prompt replay: speeding up grpo with on-policy reuse of high-signal prompts** <2026-03-22>  
  *Andrei Baroian, Rutger Berger*. [[Paper]](https://arxiv.org/abs/2603.21177v1)
- **WIST: Web-Grounded Iterative Self-Play Tree for Domain-Targeted Reasoning Improvement** <2026-03-22>  
  *Fangyuan Li, Pengfei Li, Shijie Wang, Junqi Gao, Jianxing Liu, Biqing Qi, Yuqiang Li*. [[Paper]](https://arxiv.org/abs/2603.22352v1)
- **Advantage Shaping as Surrogate Reward Maximization: Unifying Pass@K Policy Gradients** <2026-03-21>  
  *Christos Thrampoulidis, Sadegh Mahdavi, Wenlong Deng*. [[Paper]](https://arxiv.org/abs/2510.23049v3)
- **RLVR Training of LLMs Does Not Improve Thinking Ability for General QA: Evaluation Method and a Simple Solution** <2026-03-21>  
  *Kaiyuan Li, Jing-Cheng Pang, Yang Yu*. [[Paper]](https://arxiv.org/abs/2603.20799v1)
- **Grounded Chess Reasoning in Language Models via Master Distillation** <2026-03-20>  
  *Zhenwei Tang, Qianfeng Wen, Seth Grief-Albert, Yahya Elgabra, Blair Yang, Honghua Dong, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2603.20510v1)
- **Think and Answer ME: Benchmarking and Exploring Multi-Entity Reasoning Grounding in Remote Sensing** <2026-03-20>  
  *Shuchang Lyu, Haiquan Wen, Guangliang Cheng, Meng Li, Zheng Zhou, You Zhou, Dingding Yao, Zhenwei Shi*. [[Paper]](https://arxiv.org/abs/2603.12788v2)
- **ReLaX: Reasoning with Latent Exploration for Large Reasoning Models** <2026-03-20>  
  *Shimin Zhang, Xianwei Chen, Yufan Shen, Ziyuan Ye, Jibin Wu*. [[Paper]](https://arxiv.org/abs/2512.07558v2)
- **Beyond Where to Look: Trajectory-Guided Reinforcement Learning for Multimodal RLVR** <2026-03-27>  
  *Jinda Lu, Junkang Wu, Jinghan Li, Kexin Huang, Shuo Yang, Mingzhu Chen, Jiancan Wu, Kuien Liu, Xiang Wang*. [[Paper]](https://arxiv.org/abs/2603.26126v1)
- **Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models** <2026-03-27>  
  *Boxin Wang, Chankyu Lee, Nayeon Lee, Sheng-Chieh Lin, Wenliang Dai, Yang Chen, Yangyi Chen, Zhuolin Yang, Zihan Liu, Mohammad Shoeybi, Bryan Catanzaro, Wei Ping*. [[Paper]](https://arxiv.org/abs/2512.13607v2)
- **Do Language Models Follow Occam's Razor? An Evaluation of Parsimony in Inductive and Abductive Reasoning** <2026-03-26>  
  *Yunxin Sun, Abulhair Saparov*. [[Paper]](https://arxiv.org/abs/2509.03345v2)
- **P^2O: Joint Policy and Prompt Optimization** <2026-03-26>  
  *Xinyu Lu, Kaiqi Zhang, Jinglin Yang, Boxi Cao, Yaojie Lu, Hongyu Lin, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.21877v2)
- **TimeLens: Rethinking Video Temporal Grounding with Multimodal LLMs** <2026-03-26>  
  *Jun Zhang, Teng Wang, Yuying Ge, Yixiao Ge, Xinhao Li, Ying Shan, Limin Wang*. [[Paper]](https://arxiv.org/abs/2512.14698v2)
- **MSRL: Scaling Generative Multimodal Reward Modeling via Multi-Stage Reinforcement Learning** <2026-03-26>  
  *Chenglong Wang, Yifu Huo, Yang Gan, Qiaozhi He, Qi Meng, Bei Li, Yan Wang, Junfu Liu, Tianhua Zhou, Jingbo Zhu, Tong Xiao*. [[Paper]](https://arxiv.org/abs/2603.25108v1)
- **Bridging Perception and Reasoning: Token Reweighting for RLVR in Multimodal LLMs** <2026-03-26>  
  *Jinda Lu, Junkang Wu, Jinghan Li, Kexin Huang, Shuo Yang, Guoyin Wang, Jiancan Wu, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2603.25077v1)
- **Prune as You Generate: Online Rollout Pruning for Faster and Better RLVR** <2026-03-25>  
  *Haobo Xu, Sirui Chen, Ruizhong Qiu, Yuchen Yan, Chen Luo, Monica Cheng, Jingrui He, Hanghang Tong*. [[Paper]](https://arxiv.org/abs/2603.24840v1)
- **Towards Effective Experiential Learning: Dual Guidance for Utilization and Internalization** <2026-03-25>  
  *Fei Bai, Zhipeng Chen, Chuan Hao, Ming Yang, Ran Tao, Bryan Dai, Wayne Xin Zhao, Jian Yang, Hongteng Xu*. [[Paper]](https://arxiv.org/abs/2603.24093v1)
- **Rethinking Token-Level Policy Optimization for Multimodal Chain-of-Thought** <2026-03-24>  
  *Yunheng Li, Hangyi Kuang, Hengrui Zhang, Jiangxia Cao, Zhaojie Liu, Qibin Hou, Ming-Ming Cheng*. [[Paper]](https://arxiv.org/abs/2603.22847v1)
- **Sparse but Critical: A Token-Level Analysis of Distributional Shifts in RLVR Fine-Tuning of LLMs** <2026-03-23>  
  *Haoming Meng, Kexin Huang, Shaohang Wei, Chiyu Ma, Shuo Yang, Xue Wang, Guoyin Wang, Bolin Ding, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2603.22446v1)
- **CaP-X: A Framework for Benchmarking and Improving Coding Agents for Robot Manipulation** <2026-03-23>  
  *Max Fu, Justin Yu, Karim El-Refai, Ethan Kou, Haoru Xue, Huang Huang, Wenli Xiao, Guanzhi Wang, Fei-Fei Li, Guanya Shi, Jiajun Wu, Shankar Sastry, Yuke Zhu, Ken Goldberg, Linxi "Jim" Fan*. [[Paper]](https://arxiv.org/abs/2603.22435v1)
- **SpatialReward: Verifiable Spatial Reward Modeling for Fine-Grained Spatial Consistency in Text-to-Image Generation** <2026-03-23>  
  *Sashuai Zhou, Qiang Zhou, Junpeng Ma, Yue Cao, Ruofan Hu, Ziang Zhang, Xiaoda Yang, Zhibin Wang, Jun Song, Cheng Yu, Bo Zheng, Zhou Zhao*. [[Paper]](https://arxiv.org/abs/2603.22228v1)
- **Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment** <2026-03-23>  
  *Aleksander Boruch-Gruszecki, Yangtian Zi, Zixuan Wu, Tejas Oberoi, Carolyn Jane Anderson, Joydeep Biswas, Arjun Guha*. [[Paper]](https://arxiv.org/abs/2508.04865v3)
- **On the Direction of RLVR Updates for LLM Reasoning: Identification and Exploitation** <2026-03-23>  
  *Kexin Huang, Haoming Meng, Junkang Wu, Jinda Lu, Chiyu Ma, Ziqian Chen, Xue Wang, Bolin Ding, Jiancan Wu, Xiang Wang, Xiangnan He, Guoyin Wang, Jingren Zhou*. [[Paper]](https://arxiv.org/abs/2603.22117v1)
- **Native Reasoning Models: Training Language Models to Reason on Unverifiable Data** <2026-03-23>  
  *Yuanfu Wang, Zhixuan Liu, Xiangtian Li, Chaochao Lu, Chao Yang*. [[Paper]](https://arxiv.org/abs/2602.11549v2)
- **Learning to Reason without External Rewards** <2026-03-23>  
  *Xuandong Zhao, Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song*. [[Paper]](https://arxiv.org/abs/2505.19590v4)
- **Prompt replay: speeding up grpo with on-policy reuse of high-signal prompts** <2026-03-22>  
  *Andrei Baroian, Rutger Berger*. [[Paper]](https://arxiv.org/abs/2603.21177v1)
- **WIST: Web-Grounded Iterative Self-Play Tree for Domain-Targeted Reasoning Improvement** <2026-03-22>  
  *Fangyuan Li, Pengfei Li, Shijie Wang, Junqi Gao, Jianxing Liu, Biqing Qi, Yuqiang Li*. [[Paper]](https://arxiv.org/abs/2603.22352v1)
- **Advantage Shaping as Surrogate Reward Maximization: Unifying Pass@K Policy Gradients** <2026-03-21>  
  *Christos Thrampoulidis, Sadegh Mahdavi, Wenlong Deng*. [[Paper]](https://arxiv.org/abs/2510.23049v3)
- **RLVR Training of LLMs Does Not Improve Thinking Ability for General QA: Evaluation Method and a Simple Solution** <2026-03-21>  
  *Kaiyuan Li, Jing-Cheng Pang, Yang Yu*. [[Paper]](https://arxiv.org/abs/2603.20799v1)
- **Grounded Chess Reasoning in Language Models via Master Distillation** <2026-03-20>  
  *Zhenwei Tang, Qianfeng Wen, Seth Grief-Albert, Yahya Elgabra, Blair Yang, Honghua Dong, Ashton Anderson*. [[Paper]](https://arxiv.org/abs/2603.20510v1)
- **ReViSQL: Achieving Human-Level Text-to-SQL** <2026-03-20>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v1)
- **Think and Answer ME: Benchmarking and Exploring Multi-Entity Reasoning Grounding in Remote Sensing** <2026-03-20>  
  *Shuchang Lyu, Haiquan Wen, Guangliang Cheng, Meng Li, Zheng Zhou, You Zhou, Dingding Yao, Zhenwei Shi*. [[Paper]](https://arxiv.org/abs/2603.12788v2)
- **ReLaX: Reasoning with Latent Exploration for Large Reasoning Models** <2026-03-20>  
  *Shimin Zhang, Xianwei Chen, Yufan Shen, Ziyuan Ye, Jibin Wu*. [[Paper]](https://arxiv.org/abs/2512.07558v2)
- **VEPO: Variable Entropy Policy Optimization for Low-Resource Language Foundation Models** <2026-03-19>  
  *Chonghan Liu, Yimin Du, Qi An, Xin He, Cunqi Zhai, Fei Tan, Weijia Lin, Xiaochun Gong, Yongchao Deng, Shousheng Jia, Xiangzheng Zhang*. [[Paper]](https://arxiv.org/abs/2603.19152v1)
- **How Uncertainty Estimation Scales with Sampling in Reasoning Models** <2026-03-19>  
  *Maksym Del, Markus Kängsepp, Marharyta Domnich, Ardi Tampuu, Lisa Yankovskaya, Meelis Kull, Mark Fishel*. [[Paper]](https://arxiv.org/abs/2603.19118v1)
- **Context Bootstrapped Reinforcement Learning** <2026-03-19>  
  *Saaket Agashe, Jayanth Srinivasa, Gaowen Liu, Ramana Kompella, Xin Eric Wang*. [[Paper]](https://arxiv.org/abs/2603.18953v1)
- **HopChain: Multi-Hop Data Synthesis for Generalizable Vision-Language Reasoning** <2026-03-19>  
  *Shenzhi Wang, Shixuan Liu, Jing Zhou, Chang Gao, Xiong-Hui Chen, Binghai Wang, An Yang, Shiji Song, Bowen Yu, Gao Huang, Junyang Lin*. [[Paper]](https://arxiv.org/abs/2603.17024v2)
- **Discounted Beta--Bernoulli Reward Estimation for Sample-Efficient Reinforcement Learning with Verifiable Rewards** <2026-03-19>  
  *Haechan Kim, Soohyun Ryu, Gyouk Chu, Doohyuk Jang, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2603.18444v1)
- **ARISE: Agent Reasoning with Intrinsic Skill Evolution in Hierarchical Reinforcement Learning** <2026-03-18>  
  *Yu Li, Rui Miao, Zhengling Qi, Tian Lan*. [[Paper]](https://arxiv.org/abs/2603.16060v2)
- **Post-Training Local LLM Agents for Linux Privilege Escalation with Verifiable Rewards** <2026-03-18>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v1)
- **Gym-V: A Unified Vision Environment System for Agentic Vision Research** <2026-03-17>  
  *Fanqing Meng, Lingxiao Du, Jiawei Gu, Jiaqi Liao, Linjie Li, Zijian Wu, Xiangyan Liu, Ziqi Zhao, Mengkang Hu, Yue Zhang, Zichen Liu, Jiaheng Zhang, Michael Qizhe Shieh*. [[Paper]](https://arxiv.org/abs/2603.15432v2)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-03-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v2)
- **Masked Auto-Regressive Variational Acceleration: Fast Inference Makes Practical Reinforcement Learning** <2026-03-17>  
  *Yuxuan Gu, Weimin Bai, Yifei Wang, Weijian Luo, He Sun*. [[Paper]](https://arxiv.org/abs/2511.15190v3)
- **Dual Consensus: Escaping from Spurious Majority in Unsupervised RLVR via Two-Stage Vote Mechanism** <2026-03-17>  
  *Kaixuan Du, Meng Cao, Hang Zhang, Yukun Wang, Xiangzhou Huang, Ni Li*. [[Paper]](https://arxiv.org/abs/2603.16223v1)
- **Offline Exploration-Aware Fine-Tuning for Long-Chain Mathematical Reasoning** <2026-03-17>  
  *Yongyu Mu, Jiali Zeng, Fandong Meng, JingBo Zhu, Tong Xiao*. [[Paper]](https://arxiv.org/abs/2603.16206v1)
- **SAGE: Multi-Agent Self-Evolution for LLM Reasoning** <2026-03-17>  
  *Yulin Peng, Xinxin Zhu, Chenxing Wei, Nianbo Zeng, Leilei Wang, Ying Tiffany He, F. Richard Yu*. [[Paper]](https://arxiv.org/abs/2603.15255v2)
- **Molecular Identifier Visual Prompt and Verifiable Reinforcement Learning for Chemical Reaction Diagram Parsing** <2026-03-17>  
  *Jiahe Song, Chuang Wang, Yinfan Wang, Hao Zheng, Rui Nie, Bowen Jiang, Xingjian Wei, Junyuan Gao, Yubin Wang, Bin Wang, Lijun Wu, Jiang Wu, Qian Yu, Conghui He*. [[Paper]](https://arxiv.org/abs/2603.15011v2)
- **Execution-Grounded Credit Assignment for GRPO in Code Generation** <2026-03-17>  
  *Abhijit Kumar, Natalya Kumar, Shikhar Gupta*. [[Paper]](https://arxiv.org/abs/2603.16158v1)
- **DyJR: Preserving Diversity in Reinforcement Learning with Verifiable Rewards via Dynamic Jensen-Shannon Replay** <2026-03-17>  
  *Long Li, Zhijian Zhou, Tianyi Wang, Weidi Xu, Zuming Huang, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2603.16157v1)
- **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** <2026-03-17>  
  *Yuxuan Zhu, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.16140v1)
- **Code-A1: Adversarial Evolving of Code LLM and Test LLM via Reinforcement Learning** <2026-03-16>  
  *Aozhe Wang, Yuchen Yan, Nan Zhou, Zhengxi Lu, Weiming Lu, Jun Xiao, Yueting Zhuang, Yongliang Shen*. [[Paper]](https://arxiv.org/abs/2603.15611v1)
- **Matching Features, Not Tokens: Energy-Based Fine-Tuning of Language Models** <2026-03-16>  
  *Samy Jelassi, Mujin Kwun, Rosie Zhao, Yuanzhi Li, Nicolo Fusi, Yilun Du, Sham M. Kakade, Carles Domingo-Enrich*. [[Paper]](https://arxiv.org/abs/2603.12248v2)
- **Buffer Matters: Unleashing the Power of Off-Policy Reinforcement Learning in Large Language Model Reasoning** <2026-03-16>  
  *Xu Wan, Yansheng Wang, Wenqi Huang, Mingyang Sun*. [[Paper]](https://arxiv.org/abs/2602.20722v2)
- **Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling** <2026-03-16>  
  *Shuyang Jiang, Yusheng Liao, Ya Zhang, Yanfeng Wang, Yu Wang*. [[Paper]](https://arxiv.org/abs/2509.25827v2)
- **VisionCoach: Reinforcing Grounded Video Reasoning via Visual-Perception Prompting** <2026-03-15>  
  *Daeun Lee, Shoubin Yu, Yue Zhang, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2603.14659v1)
- **Nemotron-CrossThink: Scaling Self-Learning beyond Math Reasoning** <2026-03-15>  
  *Syeda Nahida Akter, Shrimai Prabhumoye, Matvei Novikov, Seungju Han, Ying Lin, Evelina Bakhturina, Eric Nyberg, Yejin Choi, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro*. [[Paper]](https://arxiv.org/abs/2504.13941v3)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal Reasoning** <2026-03-15>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v4)
- **An Industrial-Scale Insurance LLM Achieving Verifiable Domain Mastery and Hallucination Control without Competence Trade-offs** <2026-03-15>  
  *Qian Zhu, Xinnan Guo, Jingjing Huo, Jun Li, Pan Liu, Wenyan Yang, Wanqing Xu, Xuan Lin*. [[Paper]](https://arxiv.org/abs/2603.14463v1)
- **ReViSQL: Achieving Human-Level Text-to-SQL** <2026-03-20>  
  *Yuxuan Zhu, Tengjun Jin, Yoojin Choi, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.20004v1)
- **Think and Answer ME: Benchmarking and Exploring Multi-Entity Reasoning Grounding in Remote Sensing** <2026-03-20>  
  *Shuchang Lyu, Haiquan Wen, Guangliang Cheng, Meng Li, Zheng Zhou, You Zhou, Dingding Yao, Zhenwei Shi*. [[Paper]](https://arxiv.org/abs/2603.12788v2)
- **ReLaX: Reasoning with Latent Exploration for Large Reasoning Models** <2026-03-20>  
  *Shimin Zhang, Xianwei Chen, Yufan Shen, Ziyuan Ye, Jibin Wu*. [[Paper]](https://arxiv.org/abs/2512.07558v2)
- **VEPO: Variable Entropy Policy Optimization for Low-Resource Language Foundation Models** <2026-03-19>  
  *Chonghan Liu, Yimin Du, Qi An, Xin He, Cunqi Zhai, Fei Tan, Weijia Lin, Xiaochun Gong, Yongchao Deng, Shousheng Jia, Xiangzheng Zhang*. [[Paper]](https://arxiv.org/abs/2603.19152v1)
- **How Uncertainty Estimation Scales with Sampling in Reasoning Models** <2026-03-19>  
  *Maksym Del, Markus Kängsepp, Marharyta Domnich, Ardi Tampuu, Lisa Yankovskaya, Meelis Kull, Mark Fishel*. [[Paper]](https://arxiv.org/abs/2603.19118v1)
- **Context Bootstrapped Reinforcement Learning** <2026-03-19>  
  *Saaket Agashe, Jayanth Srinivasa, Gaowen Liu, Ramana Kompella, Xin Eric Wang*. [[Paper]](https://arxiv.org/abs/2603.18953v1)
- **HopChain: Multi-Hop Data Synthesis for Generalizable Vision-Language Reasoning** <2026-03-19>  
  *Shenzhi Wang, Shixuan Liu, Jing Zhou, Chang Gao, Xiong-Hui Chen, Binghai Wang, An Yang, Shiji Song, Bowen Yu, Gao Huang, Junyang Lin*. [[Paper]](https://arxiv.org/abs/2603.17024v2)
- **Discounted Beta--Bernoulli Reward Estimation for Sample-Efficient Reinforcement Learning with Verifiable Rewards** <2026-03-19>  
  *Haechan Kim, Soohyun Ryu, Gyouk Chu, Doohyuk Jang, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2603.18444v1)
- **ARISE: Agent Reasoning with Intrinsic Skill Evolution in Hierarchical Reinforcement Learning** <2026-03-18>  
  *Yu Li, Rui Miao, Zhengling Qi, Tian Lan*. [[Paper]](https://arxiv.org/abs/2603.16060v2)
- **Post-Training Local LLM Agents for Linux Privilege Escalation with Verifiable Rewards** <2026-03-18>  
  *Philipp Normann, Andreas Happe, Jürgen Cito, Daniel Arp*. [[Paper]](https://arxiv.org/abs/2603.17673v1)
- **Gym-V: A Unified Vision Environment System for Agentic Vision Research** <2026-03-17>  
  *Fanqing Meng, Lingxiao Du, Jiawei Gu, Jiaqi Liao, Linjie Li, Zijian Wu, Xiangyan Liu, Ziqi Zhao, Mengkang Hu, Yue Zhang, Zichen Liu, Jiaheng Zhang, Michael Qizhe Shieh*. [[Paper]](https://arxiv.org/abs/2603.15432v2)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-03-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v2)
- **Masked Auto-Regressive Variational Acceleration: Fast Inference Makes Practical Reinforcement Learning** <2026-03-17>  
  *Yuxuan Gu, Weimin Bai, Yifei Wang, Weijian Luo, He Sun*. [[Paper]](https://arxiv.org/abs/2511.15190v3)
- **Dual Consensus: Escaping from Spurious Majority in Unsupervised RLVR via Two-Stage Vote Mechanism** <2026-03-17>  
  *Kaixuan Du, Meng Cao, Hang Zhang, Yukun Wang, Xiangzhou Huang, Ni Li*. [[Paper]](https://arxiv.org/abs/2603.16223v1)
- **Offline Exploration-Aware Fine-Tuning for Long-Chain Mathematical Reasoning** <2026-03-17>  
  *Yongyu Mu, Jiali Zeng, Fandong Meng, JingBo Zhu, Tong Xiao*. [[Paper]](https://arxiv.org/abs/2603.16206v1)
- **SAGE: Multi-Agent Self-Evolution for LLM Reasoning** <2026-03-17>  
  *Yulin Peng, Xinxin Zhu, Chenxing Wei, Nianbo Zeng, Leilei Wang, Ying Tiffany He, F. Richard Yu*. [[Paper]](https://arxiv.org/abs/2603.15255v2)
- **Molecular Identifier Visual Prompt and Verifiable Reinforcement Learning for Chemical Reaction Diagram Parsing** <2026-03-17>  
  *Jiahe Song, Chuang Wang, Yinfan Wang, Hao Zheng, Rui Nie, Bowen Jiang, Xingjian Wei, Junyuan Gao, Yubin Wang, Bin Wang, Lijun Wu, Jiang Wu, Qian Yu, Conghui He*. [[Paper]](https://arxiv.org/abs/2603.15011v2)
- **Execution-Grounded Credit Assignment for GRPO in Code Generation** <2026-03-17>  
  *Abhijit Kumar, Natalya Kumar, Shikhar Gupta*. [[Paper]](https://arxiv.org/abs/2603.16158v1)
- **DyJR: Preserving Diversity in Reinforcement Learning with Verifiable Rewards via Dynamic Jensen-Shannon Replay** <2026-03-17>  
  *Long Li, Zhijian Zhou, Tianyi Wang, Weidi Xu, Zuming Huang, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2603.16157v1)
- **Noisy Data is Destructive to Reinforcement Learning with Verifiable Rewards** <2026-03-17>  
  *Yuxuan Zhu, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2603.16140v1)
- **Code-A1: Adversarial Evolving of Code LLM and Test LLM via Reinforcement Learning** <2026-03-16>  
  *Aozhe Wang, Yuchen Yan, Nan Zhou, Zhengxi Lu, Weiming Lu, Jun Xiao, Yueting Zhuang, Yongliang Shen*. [[Paper]](https://arxiv.org/abs/2603.15611v1)
- **Matching Features, Not Tokens: Energy-Based Fine-Tuning of Language Models** <2026-03-16>  
  *Samy Jelassi, Mujin Kwun, Rosie Zhao, Yuanzhi Li, Nicolo Fusi, Yilun Du, Sham M. Kakade, Carles Domingo-Enrich*. [[Paper]](https://arxiv.org/abs/2603.12248v2)
- **Buffer Matters: Unleashing the Power of Off-Policy Reinforcement Learning in Large Language Model Reasoning** <2026-03-16>  
  *Xu Wan, Yansheng Wang, Wenqi Huang, Mingyang Sun*. [[Paper]](https://arxiv.org/abs/2602.20722v2)
- **Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling** <2026-03-16>  
  *Shuyang Jiang, Yusheng Liao, Ya Zhang, Yanfeng Wang, Yu Wang*. [[Paper]](https://arxiv.org/abs/2509.25827v2)
- **VisionCoach: Reinforcing Grounded Video Reasoning via Visual-Perception Prompting** <2026-03-15>  
  *Daeun Lee, Shoubin Yu, Yue Zhang, Mohit Bansal*. [[Paper]](https://arxiv.org/abs/2603.14659v1)
- **Nemotron-CrossThink: Scaling Self-Learning beyond Math Reasoning** <2026-03-15>  
  *Syeda Nahida Akter, Shrimai Prabhumoye, Matvei Novikov, Seungju Han, Ying Lin, Evelina Bakhturina, Eric Nyberg, Yejin Choi, Mostofa Patwary, Mohammad Shoeybi, Bryan Catanzaro*. [[Paper]](https://arxiv.org/abs/2504.13941v3)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal Reasoning** <2026-03-15>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v4)
- **An Industrial-Scale Insurance LLM Achieving Verifiable Domain Mastery and Hallucination Control without Competence Trade-offs** <2026-03-15>  
  *Qian Zhu, Xinnan Guo, Jingjing Huo, Jun Li, Pan Liu, Wenyan Yang, Wanqing Xu, Xuan Lin*. [[Paper]](https://arxiv.org/abs/2603.14463v1)
- **Co-rewarding: Stable Self-supervised RL for Eliciting Reasoning in Large Language Models** <2026-03-15>  
  *Zizhuo Zhang, Jianing Zhu, Xinmu Ge, Zihua Zhao, Zhanke Zhou, Xuan Li, Xiao Feng, Jiangchao Yao, Bo Han*. [[Paper]](https://arxiv.org/abs/2508.00410v3)
- **From $\boldsymbol{\logπ}$ to $\boldsymbolπ$: Taming Divergence in Soft Clipping via Bilateral Decoupled Decay of Probability Gradient Weight** <2026-03-15>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Chaowen Hu, Cong Qin, Zekai Shao, Binbin Zheng, Lu Pan, Ke Zeng*. [[Paper]](https://arxiv.org/abs/2603.14389v1)
- **Eliciting Chain-of-Thought Reasoning for Time Series Analysis using Reinforcement Learning** <2026-03-14>  
  *Felix Parker, Nimeesha Chan, Chi Zhang, Kimia Ghobadi*. [[Paper]](https://arxiv.org/abs/2510.01116v2)
- **PuzzleCraft: Exploration-Aware Curriculum Learning for Puzzle-Based RLVR in VLMs** <2026-03-13>  
  *Ahmadreza Jeddi, Hakki Can Karaimer, Hue Nguyen, Zhongling Wang, Ke Zhao, Javad Rajabi, Ran Zhang, Raghav Goyal, Konstantinos G. Derpanis, Babak Taati, Radek Grzeszczuk*. [[Paper]](https://arxiv.org/abs/2512.14944v2)
- **Thinking in Streaming Video** <2026-03-13>  
  *Zikang Liu, Longteng Guo, Handong Li, Ru Zhen, Xingjian He, Ruyi Ji, Xiaoming Ren, Yanhao Zhang, Haonan Lu, Jing Liu*. [[Paper]](https://arxiv.org/abs/2603.12938v1)
- **SPELL: Self-Play Reinforcement Learning for Evolving Long-Context Language Models** <2026-03-13>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v4)
- **Test-time RL alignment exposes task familiarity artifacts in LLM benchmarks** <2026-03-13>  
  *Kun Wang, Reinhard Heckel*. [[Paper]](https://arxiv.org/abs/2603.12875v1)
- **Rethinking Multiple-Choice Questions for RLVR: Unlocking Potential via Distractor Design** <2026-03-13>  
  *Xu Guo, Qiming Ge, Jian Tong, Kedi Chen, Jin Zhang, Xiaogui Yang, Xuan Gao, Haijun Lv, Zhihui Lu, Yicheng Zou, Qipeng Guo*. [[Paper]](https://arxiv.org/abs/2603.12826v1)
- **mAceReason-Math: A Dataset of High-Quality Multilingual Math Problems Ready For RLVR** <2026-03-13>  
  *Konstantin Dobler, Simon Lehnerer, Federico Scozzafava, Jonathan Janke, Mohamed Ali*. [[Paper]](https://arxiv.org/abs/2603.10767v2)
- **EvolveCoder: Evolving Test Cases via Adversarial Verification for Code Reinforcement Learning** <2026-03-13>  
  *Chi Ruan, Dongfu Jiang, Huaye Zeng, Ping Nie, Wenhu Chen*. [[Paper]](https://arxiv.org/abs/2603.12698v1)
- **MedEyes: Learning Dynamic Visual Focus for Medical Progressive Diagnosis** <2026-03-12>  
  *Chunzheng Zhu, Yangfang Lin, Shen Chen, Yijun Wang, Jianxin Lin*. [[Paper]](https://arxiv.org/abs/2511.22018v2)
- **Controllable Exploration in Hybrid-Policy RLVR for Multi-Modal Reasoning** <2026-03-12>  
  *Zhuoxu Huang, Mengxi Jia, Hao Sun, Xuelong Li, Jungong Han*. [[Paper]](https://arxiv.org/abs/2602.20197v2)
- **Hindsight-Anchored Policy Optimization: Turning Failure into Feedback in Sparse Reward Settings** <2026-03-11>  
  *Yuning Wu, Ke Wang, Devin Chen, Kai Wei*. [[Paper]](https://arxiv.org/abs/2603.11321v1)
- **MedMO: Grounding and Understanding Multimodal Large Language Model for Medical Images** <2026-03-11>  
  *Ankan Deria, Komal Kumar, Adinath Madhavrao Dukre, Eran Segal, Salman Khan, Imran Razzak*. [[Paper]](https://arxiv.org/abs/2602.06965v2)
- **DeReason: A Difficulty-Aware Curriculum Improves Decoupled SFT-then-RL Training for General Reasoning** <2026-03-11>  
  *Hanxu Hu, Yuxuan Wang, Maggie Huan, Jannis Vamvas, Yinya Huang, Zhijiang Guo, Rico Sennrich*. [[Paper]](https://arxiv.org/abs/2603.11193v1)
- **$V_{0.5}$: Generalist Value Model as a Prior for Sparse RL Rollouts** <2026-03-11>  
  *Yi-Kai Zhang, Yueqing Sun, Hongyan Hao, Qi Gu, Xunliang Cai, De-Chuan Zhan, Han-Jia Ye*. [[Paper]](https://arxiv.org/abs/2603.10848v1)
- **Multilingual Reasoning Gym: Multilingual Scaling of Procedural Reasoning Environments** <2026-03-11>  
  *Konstantin Dobler, Simon Lehnerer, Federico Scozzafava, Jonathan Janke, Mohamed Ali*. [[Paper]](https://arxiv.org/abs/2603.10793v1)
- **To Mix or To Merge: Toward Multi-Domain Reinforcement Learning for Large Language Models** <2026-03-11>  
  *Haoqing Wang, Xiang Long, Ziheng Li, Yilong Xu, Tingguang Li, Yehui Tang*. [[Paper]](https://arxiv.org/abs/2602.12566v3)
- **CARE: Towards Clinical Accountability in Multi-Modal Medical Reasoning with an Evidence-Grounded Agentic Framework** <2026-03-11>  
  *Yuexi Du, Jinglu Wang, Shujie Liu, Nicha C. Dvornek, Yan Lu*. [[Paper]](https://arxiv.org/abs/2603.01607v2)
- **Reinforcement Learning with Conditional Expectation Reward** <2026-03-11>  
  *Changyi Xiao, Caijun Xu, Yixin Cao*. [[Paper]](https://arxiv.org/abs/2603.10624v1)
- **Does LLM Alignment Really Need Diversity? An Empirical Study of Adapting RLVR Methods for Moral Reasoning** <2026-03-11>  
  *Zhaowei Zhang, Xiaohan Liu, Xuekai Zhu, Junchao Huang, Ceyao Zhang, Zhiyuan Feng, Yaodong Yang, Xiaoyuan Yi, Xing Xie*. [[Paper]](https://arxiv.org/abs/2603.10588v1)
- **Tackling Length Inflation Without Trade-offs: Group Relative Reward Rescaling for Reinforcement Learning** <2026-03-11>  
  *Zichao Li, Jie Lou, Fangchen Dong, Zhiyuan Fan, Mengjie Ren, Hongyu Lin, Xianpei Han, Debing Zhang, Le Sun, Yaojie Lu, Xing Yu*. [[Paper]](https://arxiv.org/abs/2603.10535v1)
- **Thinking in Streaming Video** <2026-03-13>  
  *Zikang Liu, Longteng Guo, Handong Li, Ru Zhen, Xingjian He, Ruyi Ji, Xiaoming Ren, Yanhao Zhang, Haonan Lu, Jing Liu*. [[Paper]](https://arxiv.org/abs/2603.12938v1)
- **SPELL: Self-Play Reinforcement Learning for Evolving Long-Context Language Models** <2026-03-13>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v4)
- **Test-time RL alignment exposes task familiarity artifacts in LLM benchmarks** <2026-03-13>  
  *Kun Wang, Reinhard Heckel*. [[Paper]](https://arxiv.org/abs/2603.12875v1)
- **Rethinking Multiple-Choice Questions for RLVR: Unlocking Potential via Distractor Design** <2026-03-13>  
  *Xu Guo, Qiming Ge, Jian Tong, Kedi Chen, Jin Zhang, Xiaogui Yang, Xuan Gao, Haijun Lv, Zhihui Lu, Yicheng Zou, Qipeng Guo*. [[Paper]](https://arxiv.org/abs/2603.12826v1)
- **mAceReason-Math: A Dataset of High-Quality Multilingual Math Problems Ready For RLVR** <2026-03-13>  
  *Konstantin Dobler, Simon Lehnerer, Federico Scozzafava, Jonathan Janke, Mohamed Ali*. [[Paper]](https://arxiv.org/abs/2603.10767v2)
- **Think and Answer ME: Benchmarking and Exploring Multi-Entity Reasoning Grounding in Remote Sensing** <2026-03-13>  
  *Shuchang Lyu, Haiquan Wen, Guangliang Cheng, Meng Li, Zheng Zhou, You Zhou, Dingding Yao, Zhenwei Shi*. [[Paper]](https://arxiv.org/abs/2603.12788v1)
- **EvolveCoder: Evolving Test Cases via Adversarial Verification for Code Reinforcement Learning** <2026-03-13>  
  *Chi Ruan, Dongfu Jiang, Huaye Zeng, Ping Nie, Wenhu Chen*. [[Paper]](https://arxiv.org/abs/2603.12698v1)
- **Matching Features, Not Tokens: Energy-Based Fine-Tuning of Language Models** <2026-03-12>  
  *Samy Jelassi, Mujin Kwun, Rosie Zhao, Yuanzhi Li, Nicolo Fusi, Yilun Du, Sham M. Kakade, Carles Domingo-Enrich*. [[Paper]](https://arxiv.org/abs/2603.12248v1)
- **MedEyes: Learning Dynamic Visual Focus for Medical Progressive Diagnosis** <2026-03-12>  
  *Chunzheng Zhu, Yangfang Lin, Shen Chen, Yijun Wang, Jianxin Lin*. [[Paper]](https://arxiv.org/abs/2511.22018v2)
- **Controllable Exploration in Hybrid-Policy RLVR for Multi-Modal Reasoning** <2026-03-12>  
  *Zhuoxu Huang, Mengxi Jia, Hao Sun, Xuelong Li, Jungong Han*. [[Paper]](https://arxiv.org/abs/2602.20197v2)
- **Hindsight-Anchored Policy Optimization: Turning Failure into Feedback in Sparse Reward Settings** <2026-03-11>  
  *Yuning Wu, Ke Wang, Devin Chen, Kai Wei*. [[Paper]](https://arxiv.org/abs/2603.11321v1)
- **MedMO: Grounding and Understanding Multimodal Large Language Model for Medical Images** <2026-03-11>  
  *Ankan Deria, Komal Kumar, Adinath Madhavrao Dukre, Eran Segal, Salman Khan, Imran Razzak*. [[Paper]](https://arxiv.org/abs/2602.06965v2)
- **DeReason: A Difficulty-Aware Curriculum Improves Decoupled SFT-then-RL Training for General Reasoning** <2026-03-11>  
  *Hanxu Hu, Yuxuan Wang, Maggie Huan, Jannis Vamvas, Yinya Huang, Zhijiang Guo, Rico Sennrich*. [[Paper]](https://arxiv.org/abs/2603.11193v1)
- **$V_{0.5}$: Generalist Value Model as a Prior for Sparse RL Rollouts** <2026-03-11>  
  *Yi-Kai Zhang, Yueqing Sun, Hongyan Hao, Qi Gu, Xunliang Cai, De-Chuan Zhan, Han-Jia Ye*. [[Paper]](https://arxiv.org/abs/2603.10848v1)
- **Multilingual Reasoning Gym: Multilingual Scaling of Procedural Reasoning Environments** <2026-03-11>  
  *Konstantin Dobler, Simon Lehnerer, Federico Scozzafava, Jonathan Janke, Mohamed Ali*. [[Paper]](https://arxiv.org/abs/2603.10793v1)
- **To Mix or To Merge: Toward Multi-Domain Reinforcement Learning for Large Language Models** <2026-03-11>  
  *Haoqing Wang, Xiang Long, Ziheng Li, Yilong Xu, Tingguang Li, Yehui Tang*. [[Paper]](https://arxiv.org/abs/2602.12566v3)
- **CARE: Towards Clinical Accountability in Multi-Modal Medical Reasoning with an Evidence-Grounded Agentic Framework** <2026-03-11>  
  *Yuexi Du, Jinglu Wang, Shujie Liu, Nicha C. Dvornek, Yan Lu*. [[Paper]](https://arxiv.org/abs/2603.01607v2)
- **Reinforcement Learning with Conditional Expectation Reward** <2026-03-11>  
  *Changyi Xiao, Caijun Xu, Yixin Cao*. [[Paper]](https://arxiv.org/abs/2603.10624v1)
- **Does LLM Alignment Really Need Diversity? An Empirical Study of Adapting RLVR Methods for Moral Reasoning** <2026-03-11>  
  *Zhaowei Zhang, Xiaohan Liu, Xuekai Zhu, Junchao Huang, Ceyao Zhang, Zhiyuan Feng, Yaodong Yang, Xiaoyuan Yi, Xing Xie*. [[Paper]](https://arxiv.org/abs/2603.10588v1)
- **Tackling Length Inflation Without Trade-offs: Group Relative Reward Rescaling for Reinforcement Learning** <2026-03-11>  
  *Zichao Li, Jie Lou, Fangchen Dong, Zhiyuan Fan, Mengjie Ren, Hongyu Lin, Xianpei Han, Debing Zhang, Le Sun, Yaojie Lu, Xing Yu*. [[Paper]](https://arxiv.org/abs/2603.10535v1)
- **Graph-GRPO: Training Graph Flow Models with Reinforcement Learning** <2026-03-11>  
  *Baoheng Zhu, Deyu Bo, Delvin Ce Zhang, Xiao Wang*. [[Paper]](https://arxiv.org/abs/2603.10395v1)
- **CLIPO: Contrastive Learning in Policy Optimization Generalizes RLVR** <2026-03-10>  
  *Sijia Cui, Pengyu Cheng, Jiajun Song, Yongbo Gai, Guojun Zhang, Zhechao Yu, Jianhe Lin, Xiaoxi Jiang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2603.10101v1)
- **Good Reasoning Makes Good Demonstrations: Implicit Reasoning Quality Supervision via In-Context Reinforcement Learning** <2026-03-10>  
  *Tiehua Mei, Minxuan Lv, Leiyu Pan, Zhenpeng Su, Hongru Hou, Hengrui Chen, Ao Xu, Deqing Yang*. [[Paper]](https://arxiv.org/abs/2603.09803v1)
- **Rewards as Labels: Revisiting RLVR from a Classification Perspective** <2026-03-10>  
  *Zepeng Zhai, Meilin Chen, Jiaxuan Zhao, Junlang Qian, Lei Shen, Yuan Lu*. [[Paper]](https://arxiv.org/abs/2602.05630v4)
- **Decoupling Reasoning and Confidence: Resurrecting Calibration in Reinforcement Learning from Verifiable Rewards** <2026-03-10>  
  *Zhengzhao Ma, Xueru Wen, Boxi Cao, Yaojie Lu, Hongyu Lin, Jinglin Yang, Min He, Xianpei Han, Le Sun*. [[Paper]](https://arxiv.org/abs/2603.09117v1)
- **Bradley-Terry Policy Optimization for Generative Preference Modeling** <2026-03-09>  
  *Shengyu Feng, Yun He, Shuang Ma, Beibin Li, Yuanhao Xiong, Songlin Li, Karishma Mandyam, Julian Katz-Samuels, Shengjie Bi, Licheng Yu, Hejia Zhang, Karthik Abinav Sankararaman, Han Fang, Yiming Yang, Manaal Faruqui*. [[Paper]](https://arxiv.org/abs/2510.15242v3)
- **How Far Can Unsupervised RLVR Scale LLM Training?** <2026-03-09>  
  *Bingxiang He, Yuxin Zuo, Zeyuan Liu, Shangziqi Zhao, Zixuan Fu, Junlin Yang, Cheng Qian, Kaiyan Zhang, Yuchen Fan, Ganqu Cui, Xiusi Chen, Youbang Sun, Xingtai Lv, Xuekai Zhu, Li Sheng, Ran Li, Huan-ang Gao, Yuchen Zhang, Bowen Zhou, Zhiyuan Liu, Ning Ding*. [[Paper]](https://arxiv.org/abs/2603.08660v1)
- **Adaptation of Agentic AI: A Survey of Post-Training, Memory, and Skills** <2026-03-09>  
  *Pengcheng Jiang, Jiacheng Lin, Zhiyi Shi, Zifeng Wang, Luxi He, Yichen Wu, Ming Zhong, Peiyang Song, Qizheng Zhang, Heng Wang, Xueqiang Xu, Hanwen Xu, Pengrui Han, Dylan Zhang, Jiashuo Sun, Chaoqi Yang, Kun Qian, Tian Wang, Changran Hu, Manling Li, Quanzheng Li, Hao Peng, Sheng Wang, Jingbo Shang, Chao Zhang, Jiaxuan You, Liyuan Liu, Pan Lu, Yu Zhang, Heng Ji, Yejin Choi, Dawn Song, Jimeng Sun, Jiawei Han*. [[Paper]](https://arxiv.org/abs/2512.16301v3)
- **Thickening-to-Thinning: Reward Shaping via Human-Inspired Learning Dynamics for LLM Reasoning** <2026-03-09>  
  *Wenze Lin, Zhen Yang, Xitai Jiang, Pony Ma, Gao Huang*. [[Paper]](https://arxiv.org/abs/2602.04265v2)
- **A Simple "Motivation" Can Enhance Reinforcement Finetuning of Large Reasoning Models** <2026-03-09>  
  *Junjie Zhang, Guozheng Ma, Shunyu Liu, Haoyu Wang, Jiaxing Huang, Ting-En Lin, Fei Huang, Yongbin Li, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2506.18485v3)
- **SWE-Fuse: Empowering Software Agents via Issue-free Trajectory Learning and Entropy-aware RLVR Training** <2026-03-09>  
  *Xin-Cheng Wen, Binbin Chen, Haoxuan Lan, Hang Yu, Peng Di, Cuiyun Gao*. [[Paper]](https://arxiv.org/abs/2603.07927v1)
- **SynPlanResearch-R1: Encouraging Tool Exploration for Deep Research with Synthetic Plans** <2026-03-09>  
  *Hansi Zeng, Zoey Li, Yifan Gao, Chenwei Zhang, Xiaoman Pan, Tao Yang, Fengran Mo, Jiacheng Lin, Xian Li, Jingbo Shang*. [[Paper]](https://arxiv.org/abs/2603.07853v1)
- **$\textbf{Re}^{2}$: Unlocking LLM Reasoning via Reinforcement Learning with Re-solving** <2026-03-07>  
  *Pinzheng Wang, Shuli Xu, Juntao Li, Yu Luo, Dong Li, Jianye Hao, Min Zhang*. [[Paper]](https://arxiv.org/abs/2603.07197v1)
- **Countdown-Code: A Testbed for Studying The Emergence and Generalization of Reward Hacking in RLVR** <2026-03-07>  
  *Muhammad Khalifa, Zohaib Khan, Omer Tafveez, Hao Peng, Lu Wang*. [[Paper]](https://arxiv.org/abs/2603.07084v1)
- **Chart-RL: Generalized Chart Comprehension via Reinforcement Learning with Verifiable Rewards** <2026-03-07>  
  *Xin Zhang, Xingyu Li, Rongguang Wang, Ruizhong Miao, Zheng Wang, Dan Roth, Chenyang Li*. [[Paper]](https://arxiv.org/abs/2603.06958v1)
- **From Entropy to Calibrated Uncertainty: Training Language Models to Reason About Uncertainty** <2026-03-06>  
  *Azza Jenane, Nassim Walha, Lukas Kuhn, Florian Buettner*. [[Paper]](https://arxiv.org/abs/2603.06317v1)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal** <2026-03-06>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v3)
- **IntelliAsk: Learning to Ask High-Quality Research Questions via RLVR** <2026-03-06>  
  *Karun Sharma, Vidushee Vats, Shengzhi Li, Yuxiang Wang, Zhongtian Sun, Prayag Tiwari*. [[Paper]](https://arxiv.org/abs/2602.15849v2)
- **RM-R1: Reward Modeling as Reasoning** <2026-03-06>  
  *Xiusi Chen, Gaotang Li, Ziqi Wang, Bowen Jin, Cheng Qian, Yu Wang, Hongru Wang, Yu Zhang, Denghui Zhang, Tong Zhang, Hanghang Tong, Heng Ji*. [[Paper]](https://arxiv.org/abs/2505.02387v4)
- **Reference-guided Policy Optimization for Molecular Optimization via LLM Reasoning** <2026-03-06>  
  *Xuan Li, Zhanke Zhou, Zongze Li, Jiangchao Yao, Yu Rong, Lu Zhang, Bo Han*. [[Paper]](https://arxiv.org/abs/2603.05900v1)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-03-05>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v1)
- **3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding** <2026-03-05>  
  *Xiongkun Linghu, Jiangyong Huang, Baoxiong Jia, Siyuan Huang*. [[Paper]](https://arxiv.org/abs/2603.04976v1)
- **Adaptive Rollout Allocation for Online Reinforcement Learning with Verifiable Rewards** <2026-03-05>  
  *Hieu Trung Nguyen, Bao Nguyen, Wenao Ma, Yuzhi Zhao, Ruifeng She, Viet Anh Nguyen*. [[Paper]](https://arxiv.org/abs/2602.01601v3)
- **CoRPO: Adding a Correctness Bias to GRPO Improves Generalization** <2026-03-04>  
  *Anisha Garg, Claire Zhang, Nishit Neema, David Bick, Ganesh Venkatesh, Joel Hestness*. [[Paper]](https://arxiv.org/abs/2511.04439v3)
- **SPEED-RL: Faster Training of Reasoning Models via Online Curriculum Learning** <2026-03-04>  
  *Ruiqi Zhang, Daman Arora, Song Mei, Andrea Zanette*. [[Paper]](https://arxiv.org/abs/2506.09016v3)
- **Generalization of RLVR Using Causal Reasoning as a Testbed** <2026-03-04>  
  *Brian Lu, Hongyu Zhao, Shuo Sun, Hao Peng, Rui Ding, Hongyuan Mei*. [[Paper]](https://arxiv.org/abs/2512.20760v2)
- **BeamPERL: Parameter-Efficient RL with Verifiable Rewards Specializes Compact LLMs for Structured Beam Mechanics Reasoning** <2026-03-04>  
  *Tarjei Paule Hage, Markus J. Buehler*. [[Paper]](https://arxiv.org/abs/2603.04124v1)
- **SHE: Stepwise Hybrid Examination Reinforcement Learning Framework for E-commerce Search Relevance** <2026-03-04>  
  *Pengkun Jiao, Yiming Jin, Jianhui Yang, Chenhe Dong, Zerui Huang, Shaowei Yao, Xiaojiang Zhou, Dan Ou, Haihong Tang*. [[Paper]](https://arxiv.org/abs/2510.07972v2)
- **Vision-Zero: Scalable VLM Self-Improvement via Strategic Gamified Self-Play** <2026-03-04>  
  *Qinsi Wang, Bo Liu, Tianyi Zhou, Jing Shi, Yueqian Lin, Yiran Chen, Hai Helen Li, Kun Wan, Wentian Zhao*. [[Paper]](https://arxiv.org/abs/2509.25541v2)
- **Beyond Accuracy: Evaluating Visual Grounding In Multimodal Medical Reasoning** <2026-03-03>  
  *Anas Zafar, Leema Krishna Murali, Ashish Vashist*. [[Paper]](https://arxiv.org/abs/2603.03437v1)
- **From Entropy to Calibrated Uncertainty: Training Language Models to Reason About Uncertainty** <2026-03-06>  
  *Azza Jenane, Nassim Walha, Lukas Kuhn, Florian Buettner*. [[Paper]](https://arxiv.org/abs/2603.06317v1)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal** <2026-03-06>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v3)
- **IntelliAsk: Learning to Ask High-Quality Research Questions via RLVR** <2026-03-06>  
  *Karun Sharma, Vidushee Vats, Shengzhi Li, Yuxiang Wang, Zhongtian Sun, Prayag Tiwari*. [[Paper]](https://arxiv.org/abs/2602.15849v2)
- **RM-R1: Reward Modeling as Reasoning** <2026-03-06>  
  *Xiusi Chen, Gaotang Li, Ziqi Wang, Bowen Jin, Cheng Qian, Yu Wang, Hongru Wang, Yu Zhang, Denghui Zhang, Tong Zhang, Hanghang Tong, Heng Ji*. [[Paper]](https://arxiv.org/abs/2505.02387v4)
- **Reference-guided Policy Optimization for Molecular Optimization via LLM Reasoning** <2026-03-06>  
  *Xuan Li, Zhanke Zhou, Zongze Li, Jiangchao Yao, Yu Rong, Lu Zhang, Bo Han*. [[Paper]](https://arxiv.org/abs/2603.05900v1)
- **When Rubrics Fail: Error Enumeration as Reward in Reference-Free RL Post-Training for Virtual Try-On** <2026-03-05>  
  *Wisdom Ikezogwo, Mehmet Saygin Seyfioglu, Ranjay Krishna, Karim Bouyarmane*. [[Paper]](https://arxiv.org/abs/2603.05659v1)
- **3D-RFT: Reinforcement Fine-Tuning for Video-based 3D Scene Understanding** <2026-03-05>  
  *Xiongkun Linghu, Jiangyong Huang, Baoxiong Jia, Siyuan Huang*. [[Paper]](https://arxiv.org/abs/2603.04976v1)
- **Adaptive Rollout Allocation for Online Reinforcement Learning with Verifiable Rewards** <2026-03-05>  
  *Hieu Trung Nguyen, Bao Nguyen, Wenao Ma, Yuzhi Zhao, Ruifeng She, Viet Anh Nguyen*. [[Paper]](https://arxiv.org/abs/2602.01601v3)
- **CoRPO: Adding a Correctness Bias to GRPO Improves Generalization** <2026-03-04>  
  *Anisha Garg, Claire Zhang, Nishit Neema, David Bick, Ganesh Venkatesh, Joel Hestness*. [[Paper]](https://arxiv.org/abs/2511.04439v3)
- **SPEED-RL: Faster Training of Reasoning Models via Online Curriculum Learning** <2026-03-04>  
  *Ruiqi Zhang, Daman Arora, Song Mei, Andrea Zanette*. [[Paper]](https://arxiv.org/abs/2506.09016v3)
- **Generalization of RLVR Using Causal Reasoning as a Testbed** <2026-03-04>  
  *Brian Lu, Hongyu Zhao, Shuo Sun, Hao Peng, Rui Ding, Hongyuan Mei*. [[Paper]](https://arxiv.org/abs/2512.20760v2)
- **BeamPERL: Parameter-Efficient RL with Verifiable Rewards Specializes Compact LLMs for Structured Beam Mechanics Reasoning** <2026-03-04>  
  *Tarjei Paule Hage, Markus J. Buehler*. [[Paper]](https://arxiv.org/abs/2603.04124v1)
- **SHE: Stepwise Hybrid Examination Reinforcement Learning Framework for E-commerce Search Relevance** <2026-03-04>  
  *Pengkun Jiao, Yiming Jin, Jianhui Yang, Chenhe Dong, Zerui Huang, Shaowei Yao, Xiaojiang Zhou, Dan Ou, Haihong Tang*. [[Paper]](https://arxiv.org/abs/2510.07972v2)
- **Vision-Zero: Scalable VLM Self-Improvement via Strategic Gamified Self-Play** <2026-03-04>  
  *Qinsi Wang, Bo Liu, Tianyi Zhou, Jing Shi, Yueqian Lin, Yiran Chen, Hai Helen Li, Kun Wan, Wentian Zhao*. [[Paper]](https://arxiv.org/abs/2509.25541v2)
- **Rewards as Labels: Revisiting RLVR from a Classification Perspective** <2026-03-04>  
  *Zepeng Zhai, Meilin Chen, Jiaxuan Zhao, Junlang Qian, Lei Shen, Yuan Lu*. [[Paper]](https://arxiv.org/abs/2602.05630v2)
- **Beyond Accuracy: Evaluating Visual Grounding In Multimodal Medical Reasoning** <2026-03-03>  
  *Anas Zafar, Leema Krishna Murali, Ashish Vashist*. [[Paper]](https://arxiv.org/abs/2603.03437v1)
- **RuCL: Stratified Rubric-Based Curriculum Learning for Multimodal Large Language Model Reasoning** <2026-03-03>  
  *Yukun Chen, Jiaming Li, Longze Chen, Ze Gong, Jingpeng Li, Zhen Qin, Hengyu Chang, Ancheng Xu, Zhihao Yang, Hamid Alinejad-Rokny, Qiang Qu, Bo Zheng, Min Yang*. [[Paper]](https://arxiv.org/abs/2602.21628v2)
- **The Choice of Divergence: A Neglected Key to Mitigating Diversity Collapse in Reinforcement Learning with Verifiable Reward** <2026-03-03>  
  *Long Li, Zhijian Zhou, Jiaran Hao, Jason Klein Liu, Yanting Miao, Wei Pang, Xiaoyu Tan, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2509.07430v4)
- **Perception-R1: Advancing Multimodal Reasoning Capabilities of MLLMs via Visual Perception Reward** <2026-03-03>  
  *Tong Xiao, Xin Xu, Zhenya Huang, Hongyu Gao, Quan Liu, Qi Liu, Enhong Chen*. [[Paper]](https://arxiv.org/abs/2506.07218v3)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2026-03-02>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v2)
- **Reasoning Core: A Scalable Procedural Data Generation Suite for Symbolic Pre-training and Post-Training** <2026-03-02>  
  *Valentin Lacombe, Valentin Quesnel, Damien Sileo*. [[Paper]](https://arxiv.org/abs/2603.02208v1)
- **LongRLVR: Long-Context Reinforcement Learning Requires Verifiable Context Rewards** <2026-03-02>  
  *Guanzheng Chen, Michael Qizhe Shieh, Lidong Bing*. [[Paper]](https://arxiv.org/abs/2603.02146v1)
- **Efficient RLVR Training via Weighted Mutual Information Data Selection** <2026-03-02>  
  *Xinyu Zhou, Boyu Zhu, Haotian Zhang, Huiming Wang, Zhijiang Guo*. [[Paper]](https://arxiv.org/abs/2603.01907v1)
- **SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning** <2026-03-02>  
  *Bo Liu, Leon Guertler, Simon Yu, Zichen Liu, Penghui Qi, Daniel Balcells, Mickel Liu, Cheston Tan, Weiyan Shi, Min Lin, Wee Sun Lee, Natasha Jaques*. [[Paper]](https://arxiv.org/abs/2506.24119v3)
- **Quark Medical Alignment: A Holistic Multi-Dimensional Alignment and Collaborative Optimization Paradigm** <2026-03-02>  
  *Tianxiang Xu, Jiayi Liu, Yixuan Tong, Jialu Xu, Yunqing Wei, Kaiwen Feng, PanPan Hou, Kangping Yin, Jiyuan Hu, Hao Zhou, Zhenxin Ma, Jian Xu, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2602.11661v2)
- **Spotlight on Token Perception for Multimodal Reinforcement Learning** <2026-03-02>  
  *Siyuan Huang, Xiaoye Qu, Yafu Li, Yun Luo, Zefeng He, Daizong Liu, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2510.09285v2)
- **CARE: Towards Clinical Accountability in Multi-Modal Medical Reasoning with an Evidence-Grounded Agentic Framework** <2026-03-02>  
  *Yuexi Du, Jinglu Wang, Shujie Liu, Nicha C. Dvornek, Yan Lu*. [[Paper]](https://arxiv.org/abs/2603.01607v1)
- **Beyond Length Scaling: Synergizing Breadth and Depth for Generative Reward Models** <2026-03-02>  
  *Qiyuan Zhang, Yufei Wang, Tianhe Wu, Can Xu, Qingfeng Sun, Kai Zheng, Xue Liu, Chen Ma*. [[Paper]](https://arxiv.org/abs/2603.01571v1)
- **LFPO: Likelihood-Free Policy Optimization for Masked Diffusion Models** <2026-03-02>  
  *Chenxing Wei, Jiazhen Kang, Hong Wang, Jianqing Zhang, Hao Jiang, Xiaolong Xu, Ningyuan Sun, Ying He, F. Richard Yu, Yao Shu, Bo Jiang*. [[Paper]](https://arxiv.org/abs/2603.01563v1)
- **Document Reconstruction Unlocks Scalable Long-Context RLVR** <2026-03-02>  
  *Yao Xiao, Lei Wang, Yue Deng, Guanzheng Chen, Ziqi Jin, Jung-jae Kim, Xiaoli Li, Roy Ka-wei Lee, Lidong Bing*. [[Paper]](https://arxiv.org/abs/2602.08237v4)
- **Breaking Barriers: Do Reinforcement Post Training Gains Transfer To Unseen Domains?** <2026-03-02>  
  *Chuxuan Hu, Yuxuan Zhu, Antony Kellermann, Caleb Biddulph, Suppakit Waiwitlikhit, Jason Benn, Daniel Kang*. [[Paper]](https://arxiv.org/abs/2506.19733v3)
- **AnesSuite: A Comprehensive Benchmark and Dataset Suite for Anesthesiology Reasoning in LLMs** <2026-03-02>  
  *Xiang Feng, Wentao Jiang, Zengmao Wang, Yong Luo, Pingbo Xu, Baosheng Yu, Hua Jin, Jing Zhang*. [[Paper]](https://arxiv.org/abs/2504.02404v4)
- **Learning to Reason without External Rewards** <2026-03-02>  
  *Xuandong Zhao, Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song*. [[Paper]](https://arxiv.org/abs/2505.19590v3)
- **Diversity-Enhanced Reasoning for Subjective Questions** <2026-03-01>  
  *Yumeng Wang, Zhiyuan Fan, Jiayu Liu, Jen-tse Huang, Yi R. Fung*. [[Paper]](https://arxiv.org/abs/2507.20187v4)
- **Towards Policy-Adaptive Image Guardrail: Benchmark and Method** <2026-03-01>  
  *Caiyong Piao, Zhiyuan Yan, Haoming Xu, Yunzhen Zhao, Kaiqing Lin, Feiyang Xu, Shuigeng Zhou*. [[Paper]](https://arxiv.org/abs/2603.01228v1)
- **ExGRPO: Learning to Reason from Experience** <2026-02-28>  
  *Runzhe Zhan, Yafu Li, Zhi Wang, Xiaoye Qu, Dongrui Liu, Jing Shao, Derek F. Wong, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2510.02245v2)
- **Learning to Explore with Parameter-Space Noise: A Deep Dive into Parameter-Space Noise for Reinforcement Learning with Verifiable Rewards** <2026-02-28>  
  *Bizhe Bai, Xinyue Wang, Peng Ye, Tao Chen*. [[Paper]](https://arxiv.org/abs/2602.02555v3)
- **Scaf-GRPO: Scaffolded Group Relative Policy Optimization for Enhancing LLM Reasoning** <2026-02-28>  
  *Xichen Zhang, Sitong Wu, Yinghao Zhu, Haoru Tan, Shaozuo Yu, Ziyi He, Jiaya Jia*. [[Paper]](https://arxiv.org/abs/2510.19807v2)
- **Quantile Advantage Estimation: Stabilizing RLVR for LLM Reasoning** <2026-02-28>  
  *Junkang Wu, Kexin Huang, Jiancan Wu, An Zhang, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2509.22611v2)
- **Lookahead Tree-Based Rollouts for Enhanced Trajectory-Level Exploration in Reinforcement Learning with Verifiable Rewards** <2026-02-28>  
  *Shangyu Xing, Siyuan Wang, Chenyuan Yang, Xinyu Dai, Xiang Ren*. [[Paper]](https://arxiv.org/abs/2510.24302v3)
- **Agnostics: Learning to Code in Any Programming Language via Reinforcement with a Universal Learning Environment** <2026-02-28>  
  *Aleksander Boruch-Gruszecki, Yangtian Zi, Zixuan Wu, Tejas Oberoi, Carolyn Jane Anderson, Joydeep Biswas, Arjun Guha*. [[Paper]](https://arxiv.org/abs/2508.04865v2)
- **Recycling Failures: Salvaging Exploration in RLVR via Fine-Grained Off-Policy Guidance** <2026-02-27>  
  *Yanwei Ren, Haotian Zhang, Likang Xiao, Xikai Zhang, Jiaxing Huang, Jiayan Qiu, Baosheng Yu, Quan Chen, Liu Liu*. [[Paper]](https://arxiv.org/abs/2602.24110v1)
- **Linking Process to Outcome: Conditional Reward Modeling for LLM Reasoning** <2026-02-27>  
  *Zheng Zhang, Ziwei Shan, Kaitao Song, Yexin Li, Kan Ren*. [[Paper]](https://arxiv.org/abs/2509.26578v2)
- **Empowering Small VLMs to Think with Dynamic Memorization and Exploration** <2026-02-27>  
  *Jiazhen Liu, Yuchuan Deng, Long Chen*. [[Paper]](https://arxiv.org/abs/2506.23061v2)
- **FAPO: Flawed-Aware Policy Optimization for Efficient and Reliable Reasoning** <2026-02-27>  
  *Yuyang Ding, Chi Zhang, Juntao Li, Haibin Lin, Min Zhang*. [[Paper]](https://arxiv.org/abs/2510.22543v2)
- **Supervised Reinforcement Learning: From Expert Trajectories to Step-wise Reasoning** <2026-02-27>  
  *Yihe Deng, I-Hung Hsu, Jun Yan, Zifeng Wang, Rujun Han, Gufeng Zhang, Yanfei Chen, Wei Wang, Tomas Pfister, Chen-Yu Lee*. [[Paper]](https://arxiv.org/abs/2510.25992v3)
- **Know What You Know: Metacognitive Entropy Calibration for Verifiable RL Reasoning** <2026-02-26>  
  *Qiannian Zhao, Chen Yang, Jinhao Jing, Yunke Zhang, Xuhui Ren, Lu Yu, Shijie Zhang, Hongzhi Yin*. [[Paper]](https://arxiv.org/abs/2602.22751v1)
- **Replacing Multi-Step Assembly of Data Preparation Pipelines with One-Step LLM Pipeline Generation for Table QA** <2026-02-26>  
  *Fengyu Li, Junhao Zhu, Kaishi Song, Lu Chen, Zhongming Yao, Tianyi Li, Christian S. Jensen*. [[Paper]](https://arxiv.org/abs/2602.22721v1)
- **Enhancing Multi-Modal LLMs Reasoning via Difficulty-Aware Group Normalization** <2026-02-26>  
  *Jinghan Li, Junfeng Fang, Jinda Lu, Yuan Wang, Xiaoyan Guo, Tianyu Zhang, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2602.21743v2)
- **ContextRL: Enhancing MLLM's Knowledge Discovery Efficiency with Context-Augmented RL** <2026-02-26>  
  *Xingyu Lu, Jinpeng Wang, YiFan Zhang, Shijie Ma, Xiao Hu, Tianke Zhang, Haonan fan, Kaiyu Jiang, Changyi Liu, Kaiyu Tang, Bin Wen, Fan Yang, Tingting Gao, Han Li, Chun Yuan*. [[Paper]](https://arxiv.org/abs/2602.22623v1)
- **Recycling Failures: Salvaging Exploration in RLVR via Fine-Grained Off-Policy Guidance** <2026-02-27>  
  *Yanwei Ren, Haotian Zhang, Likang Xiao, Xikai Zhang, Jiaxing Huang, Jiayan Qiu, Baosheng Yu, Quan Chen, Liu Liu*. [[Paper]](https://arxiv.org/abs/2602.24110v1)
- **Linking Process to Outcome: Conditional Reward Modeling for LLM Reasoning** <2026-02-27>  
  *Zheng Zhang, Ziwei Shan, Kaitao Song, Yexin Li, Kan Ren*. [[Paper]](https://arxiv.org/abs/2509.26578v2)
- **Empowering Small VLMs to Think with Dynamic Memorization and Exploration** <2026-02-27>  
  *Jiazhen Liu, Yuchuan Deng, Long Chen*. [[Paper]](https://arxiv.org/abs/2506.23061v2)
- **FAPO: Flawed-Aware Policy Optimization for Efficient and Reliable Reasoning** <2026-02-27>  
  *Yuyang Ding, Chi Zhang, Juntao Li, Haibin Lin, Min Zhang*. [[Paper]](https://arxiv.org/abs/2510.22543v2)
- **Supervised Reinforcement Learning: From Expert Trajectories to Step-wise Reasoning** <2026-02-27>  
  *Yihe Deng, I-Hung Hsu, Jun Yan, Zifeng Wang, Rujun Han, Gufeng Zhang, Yanfei Chen, Wei Wang, Tomas Pfister, Chen-Yu Lee*. [[Paper]](https://arxiv.org/abs/2510.25992v3)
- **Document Reconstruction Unlocks Scalable Long-Context RLVR** <2026-02-26>  
  *Yao Xiao, Lei Wang, Yue Deng, Guanzheng Chen, Ziqi Jin, Jung-jae Kim, Xiaoli Li, Roy Ka-wei Lee, Lidong Bing*. [[Paper]](https://arxiv.org/abs/2602.08237v3)
- **Know What You Know: Metacognitive Entropy Calibration for Verifiable RL Reasoning** <2026-02-26>  
  *Qiannian Zhao, Chen Yang, Jinhao Jing, Yunke Zhang, Xuhui Ren, Lu Yu, Shijie Zhang, Hongzhi Yin*. [[Paper]](https://arxiv.org/abs/2602.22751v1)
- **Replacing Multi-Step Assembly of Data Preparation Pipelines with One-Step LLM Pipeline Generation for Table QA** <2026-02-26>  
  *Fengyu Li, Junhao Zhu, Kaishi Song, Lu Chen, Zhongming Yao, Tianyi Li, Christian S. Jensen*. [[Paper]](https://arxiv.org/abs/2602.22721v1)
- **Enhancing Multi-Modal LLMs Reasoning via Difficulty-Aware Group Normalization** <2026-02-26>  
  *Jinghan Li, Junfeng Fang, Jinda Lu, Yuan Wang, Xiaoyan Guo, Tianyu Zhang, Xiang Wang, Xiangnan He*. [[Paper]](https://arxiv.org/abs/2602.21743v2)
- **ContextRL: Enhancing MLLM's Knowledge Discovery Efficiency with Context-Augmented RL** <2026-02-26>  
  *Xingyu Lu, Jinpeng Wang, YiFan Zhang, Shijie Ma, Xiao Hu, Tianke Zhang, Haonan fan, Kaiyu Jiang, Changyi Liu, Kaiyu Tang, Bin Wen, Fan Yang, Tingting Gao, Han Li, Chun Yuan*. [[Paper]](https://arxiv.org/abs/2602.22623v1)
- **Improving Parametric Knowledge Access in Reasoning Language Models** <2026-02-25>  
  *Melody Ma, John Hewitt*. [[Paper]](https://arxiv.org/abs/2602.22193v1)
- **GUI-Libra: Training Native GUI Agents to Reason and Act with Action-aware Supervision and Partially Verifiable RL** <2026-02-25>  
  *Rui Yang, Qianhui Wu, Zhaoyang Wang, Hanyang Chen, Ke Yang, Hao Cheng, Huaxiu Yao, Baoling Peng, Huan Zhang, Jianfeng Gao, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2602.22190v1)
- **UpSkill: Mutual Information Skill Learning for Structured Response Diversity in LLMs** <2026-02-25>  
  *Devan Shah, Owen Yang, Daniel Yang, Chongyi Zheng, Benjamin Eysenbach*. [[Paper]](https://arxiv.org/abs/2602.22296v1)
- **Depth-Breadth Synergy in RLVR: Unlocking LLM Reasoning Gains with Adaptive Exploration** <2026-02-25>  
  *Zhicheng Yang, Zhijiang Guo, Yinya Huang, Yongxin Wang, Dongchun Xie, Hanhui Li, Yiwei Wang, Xiaodan Liang, Jing Tang*. [[Paper]](https://arxiv.org/abs/2508.13755v6)
- **SERL: Self-Examining Reinforcement Learning on Open-Domain** <2026-02-25>  
  *Weixuan Ou, Yanzhao Zheng, Shuoshuo Sun, Wei Zhang, Baohua Dong, Hangcheng Zhu, Ruohui Huang, Gang Yu, Pengwei Yan, Yifan Qiao*. [[Paper]](https://arxiv.org/abs/2511.07922v3)
- **RuCL: Stratified Rubric-Based Curriculum Learning for Multimodal Large Language Model Reasoning** <2026-02-25>  
  *Yukun Chen, Jiaming Li, Longze Chen, Ze Gong, Jingpeng Li, Zhen Qin, Hengyu Chang, Ancheng Xu, Zhihao Yang, Hamid Alinejad-Rokny, Qiang Qu, Bo Zheng, Min Yang*. [[Paper]](https://arxiv.org/abs/2602.21628v1)
- **Spurious Rewards: Rethinking Training Signals in RLVR** <2026-02-25>  
  *Rulin Shao, Shuyue Stella Li, Rui Xin, Scott Geng, Yiping Wang, Sewoong Oh, Simon Shaolei Du, Nathan Lambert, Sewon Min, Ranjay Krishna, Yulia Tsvetkov, Hannaneh Hajishirzi, Pang Wei Koh, Luke Zettlemoyer*. [[Paper]](https://arxiv.org/abs/2506.10947v2)
- **Overconfident Errors Need Stronger Correction: Asymmetric Confidence Penalties for Reinforcement Learning** <2026-02-24>  
  *Yuanda Xu, Hejian Sang, Zhengze Zhou, Ran He, Zhipeng Wang*. [[Paper]](https://arxiv.org/abs/2602.21420v1)
- **EARL: Entropy-Aware RL Alignment of LLMs for Reliable RTL Code Generation** <2026-02-24>  
  *Jiahe Shi, Zhengqi Gao, Ching-Yun Ko, Duane Boning*. [[Paper]](https://arxiv.org/abs/2511.12033v2)
- **Do We Need Adam? Surprisingly Strong and Sparse Reinforcement Learning with SGD in LLMs** <2026-02-24>  
  *Sagnik Mukherjee, Lifan Yuan, Pavan Jayasinha, Dilek Hakkani-Tür, Hao Peng*. [[Paper]](https://arxiv.org/abs/2602.07729v2)
- **Buffer Matters: Unleashing the Power of Off-Policy Reinforcement Learning in Large Language Model Reasoning** <2026-02-24>  
  *Xu Wan, Yansheng Wang, Wenqi Huang, Mingyang Sun*. [[Paper]](https://arxiv.org/abs/2602.20722v1)
- **MASPO: Unifying Gradient Utilization, Probability Mass, and Signal Reliability for Robust and Sample-Efficient LLM Reasoning** <2026-02-24>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Binbin Zheng, Chaowen Hu, Zekai Shao, Cong Qin, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.17550v2)
- **ReSyn: Autonomously Scaling Synthetic Environments for Reasoning Models** <2026-02-23>  
  *Andre He, Nathaniel Weir, Kaj Bostrom, Allen Nie, Darion Cassel, Sam Bayless, Huzefa Rangwala*. [[Paper]](https://arxiv.org/abs/2602.20117v1)
- **EBPO: Empirical Bayes Shrinkage for Stabilizing Group-Relative Policy Optimization** <2026-02-23>  
  *Kevin Han, Yuhang Zhou, Mingze Gao, Gedi Zhou, Serena Li, Abhishek Kumar, Xiangjun Fan, Weiwei Li, Lizhu Zhang*. [[Paper]](https://arxiv.org/abs/2602.05165v3)
- **Think2SQL: Reinforce LLM Reasoning Capabilities for Text2SQL** <2026-02-23>  
  *Simone Papicchio, Simone Rossi, Luca Cagliero, Paolo Papotti*. [[Paper]](https://arxiv.org/abs/2504.15077v4)
- **DSDR: Dual-Scale Diversity Regularization for Exploration in LLM Reasoning** <2026-02-23>  
  *Zhongwei Wan, Yun Shen, Zhihao Dou, Donghao Zhou, Yu Zhang, Xin Wang, Hui Shen, Jing Xiong, Chaofan Tao, Zixuan Zhong, Peizhou Huang, Mi Zhang*. [[Paper]](https://arxiv.org/abs/2602.19895v1)
- **QiMeng-CodeV-R1: Reasoning-Enhanced Verilog Generation** <2026-02-23>  
  *Yaoyu Zhu, Di Huang, Hanqi Lyu, Xiaoyun Zhang, Chongxiao Li, Wenxuan Shi, Yutong Wu, Jianan Mu, Jinghua Wang, Yang Zhao, Pengwei Jin, Shuyao Cheng, Shengwen Liang, Xishan Zhang, Rui Zhang, Zidong Du, Qi Guo, Xing Hu, Yunji Chen*. [[Paper]](https://arxiv.org/abs/2505.24183v5)
- **Cross-lingual Collapse: How Language-Centric Foundation Models Shape Reasoning in Large Language Models** <2026-02-23>  
  *Cheonbok Park, Jeonghoon Kim, Joosung Lee, Sanghwan Bae, Jaegul Choo, Kang Min Yoo*. [[Paper]](https://arxiv.org/abs/2506.05850v3)
- **SenTSR-Bench: Thinking with Injected Knowledge for Time-Series Reasoning** <2026-02-23>  
  *Zelin He, Boran Han, Xiyuan Zhang, Shuai Zhang, Haotian Lin, Qi Zhu, Haoyang Fang, Danielle C. Maddix, Abdul Fatir Ansari, Akash Chandrayan, Abhinav Pradhan, Bernie Wang, Matthew Reimherr*. [[Paper]](https://arxiv.org/abs/2602.19455v1)
- **How to Allocate, How to Learn? Dynamic Rollout Allocation and Advantage Modulation for Policy Optimization** <2026-02-22>  
  *Yangyi Fang, Jiaye Lin, Xiaoliang Fu, Cong Qin, Haolin Shi, Chaowen Hu, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.19208v1)
- **Adaptive Problem Generation via Symbolic Representations** <2026-02-22>  
  *Teresa Yeo, Myeongho Jeon, Dulaj Weerakoon, Rui Qiao, Alok Prakash, Armando Solar-Lezama, Archan Misra*. [[Paper]](https://arxiv.org/abs/2602.19187v1)
- **Generative Reasoning Re-ranker** <2026-02-22>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Wenlin Chen, Santanu Kolay, Sandeep Pandey, Hamed Firooz, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v4)
- **Controllable Exploration in Hybrid-Policy RLVR for Multi-Modal Reasoning** <2026-02-22>  
  *Zhuoxu Huang, Mengxi Jia, Hao Sun, Xuelong Li, Jungong Han*. [[Paper]](https://arxiv.org/abs/2602.20197v1)
- **Diversity-Incentivized Exploration for Versatile Reasoning** <2026-02-21>  
  *Zican Hu, Shilin Zhang, Yafu Li, Jianhao Yan, Xuyang Hu, Leyang Cui, Xiaoye Qu, Chunlin Chen, Yu Cheng, Zhi Wang*. [[Paper]](https://arxiv.org/abs/2509.26209v2)
- **CM2: Reinforcement Learning with Checklist Rewards for Multi-Turn and Multi-Step Agentic Tool Use** <2026-02-20>  
  *Zhen Zhang, Kaiqiang Song, Xun Wang, Yebowen Hu, Weixiang Yan, Chenyang Zhao, Henry Peng Zou, Haoyun Deng, Sathish Reddy Indurthi, Shujian Liu, Simin Ma, Xiaoyang Wang, Xin Eric Wang, Song Wang*. [[Paper]](https://arxiv.org/abs/2602.12268v2)
- **Gradient Regularization Prevents Reward Hacking in Reinforcement Learning from Human Feedback and Verifiable Rewards** <2026-02-20>  
  *Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.18037v1)
- **RetouchIQ: MLLM Agents for Instruction-Based Image Retouching with Generalist Reward** <2026-02-19>  
  *Qiucheng Wu, Jing Shi, Simon Jenni, Kushal Kafle, Tianyu Wang, Shiyu Chang, Handong Zhao*. [[Paper]](https://arxiv.org/abs/2602.17558v1)
- **Efficient Reinforcement Learning for Large Language Models with Intrinsic Exploration** <2026-02-19>  
  *Yan Sun, Jia Guo, Stanley Kok, Zihao Wang, Zujie Wen, Zhiqiang Zhang*. [[Paper]](https://arxiv.org/abs/2511.00794v3)
- **Proof-RM: A Scalable and Generalizable Reward Model for Math Proof** <2026-02-19>  
  *Haotong Yang, Zitong Wang, Shijia Kang, Siqi Yang, Wenkai Yu, Xu Niu, Yike Sun, Yi Hu, Zhouchen Lin, Muhan Zhang*. [[Paper]](https://arxiv.org/abs/2602.02377v2)
- **CaveAgent: Transforming LLMs into Stateful Runtime Operators** <2026-02-19>  
  *Maohao Ran, Zhenglin Wan, Cooper Lin, Yanting Zhang, Hongyu Xin, Hongwei Fan, Yibo Xu, Beier Luo, Yaxin Zhou, Wangbo Zhao, Lijie Yang, Lang Feng, Fuchao Yang, Jingxuan Wu, Yiqiao Huang, Chendong Ma, Dailing Jiang, Jianbo Deng, Sirui Han, Yang You, Bo An, Yike Guo, Jun Song*. [[Paper]](https://arxiv.org/abs/2601.01569v3)
- **References Improve LLM Alignment in Non-Verifiable Domains** <2026-02-18>  
  *Kejian Shi, Yixin Liu, Peifeng Wang, Alexander R. Fabbri, Shafiq Joty, Arman Cohan*. [[Paper]](https://arxiv.org/abs/2602.16802v1)
- **Shrinking the Variance: Shrinkage Baselines for Reinforcement Learning with Verifiable Rewards** <2026-02-18>  
  *Guanning Zeng, Zhaoyi Zhou, Daman Arora, Andrea Zanette*. [[Paper]](https://arxiv.org/abs/2511.03710v2)
- **SPELL: Self-Play Reinforcement Learning for Evolving Long-Context Language Models** <2026-02-18>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v3)
- **DeepVision-103K: A Visually Diverse, Broad-Coverage, and Verifiable Mathematical Dataset for Multimodal Reasoning** <2026-02-18>  
  *Haoxiang Sun, Lizhen Xu, Bing Zhao, Wotao Yin, Wei Wang, Boyu Yang, Rui Wang, Hu Wei*. [[Paper]](https://arxiv.org/abs/2602.16742v1)
- **Synthesizing High-Quality Visual Question Answering from Medical Documents with Generator-Verifier LMMs** <2026-02-18>  
  *Xiaoke Huang, Ningsen Wang, Hui Liu, Xianfeng Tang, Yuyin Zhou*. [[Paper]](https://arxiv.org/abs/2510.25867v2)
- **MedVLThinker: Simple Baselines for Multimodal Medical Reasoning** <2026-02-18>  
  *Xiaoke Huang, Juncheng Wu, Hui Liu, Xianfeng Tang, Yuyin Zhou*. [[Paper]](https://arxiv.org/abs/2508.02669v3)
- **Evolving Language Models without Labels: Majority Drives Selection, Novelty Promotes Variation** <2026-02-18>  
  *Yujun Zhou, Zhenwen Liang, Haolin Liu, Wenhao Yu, Kishan Panaganti, Linfeng Song, Dian Yu, Xiangliang Zhang, Haitao Mi, Dong Yu*. [[Paper]](https://arxiv.org/abs/2509.15194v3)
- **The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes** <2026-02-17>  
  *Mohammad Taufeeque, Stefan Heimersheim, Adam Gleave, Chris Cundy*. [[Paper]](https://arxiv.org/abs/2602.15515v1)
- **Generalized Parallel Scaling with Interdependent Generations** <2026-02-16>  
  *Harry Dong, David Brandfonbrener, Eryk Helenowski, Yun He, Mrinal Kumar, Han Fang, Yuejie Chi, Karthik Abinav Sankararaman*. [[Paper]](https://arxiv.org/abs/2510.01143v3)
- **Reward Modeling from Natural Language Human Feedback** <2026-02-16>  
  *Zongqi Wang, Rui Wang, Yuchuan Wu, Yiyao Yu, Pinyi Zhang, Shaoning Sun, Yujiu Yang, Yongbin Li*. [[Paper]](https://arxiv.org/abs/2601.07349v2)
- **Gradient Regularization Prevents Reward Hacking in Reinforcement Learning from Human Feedback and Verifiable Rewards** <2026-02-20>  
  *Johannes Ackermann, Michael Noukhovitch, Takashi Ishida, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.18037v1)
- **RetouchIQ: MLLM Agents for Instruction-Based Image Retouching with Generalist Reward** <2026-02-19>  
  *Qiucheng Wu, Jing Shi, Simon Jenni, Kushal Kafle, Tianyu Wang, Shiyu Chang, Handong Zhao*. [[Paper]](https://arxiv.org/abs/2602.17558v1)
- **MASPO: Unifying Gradient Utilization, Probability Mass, and Signal Reliability for Robust and Sample-Efficient LLM Reasoning** <2026-02-19>  
  *Xiaoliang Fu, Jiaye Lin, Yangyi Fang, Binbin Zheng, Chaowen Hu, Zekai Shao, Cong Qin, Lu Pan, Ke Zeng, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.17550v1)
- **Efficient Reinforcement Learning for Large Language Models with Intrinsic Exploration** <2026-02-19>  
  *Yan Sun, Jia Guo, Stanley Kok, Zihao Wang, Zujie Wen, Zhiqiang Zhang*. [[Paper]](https://arxiv.org/abs/2511.00794v3)
- **Proof-RM: A Scalable and Generalizable Reward Model for Math Proof** <2026-02-19>  
  *Haotong Yang, Zitong Wang, Shijia Kang, Siqi Yang, Wenkai Yu, Xu Niu, Yike Sun, Yi Hu, Zhouchen Lin, Muhan Zhang*. [[Paper]](https://arxiv.org/abs/2602.02377v2)
- **CaveAgent: Transforming LLMs into Stateful Runtime Operators** <2026-02-19>  
  *Maohao Ran, Zhenglin Wan, Cooper Lin, Yanting Zhang, Hongyu Xin, Hongwei Fan, Yibo Xu, Beier Luo, Yaxin Zhou, Wangbo Zhao, Lijie Yang, Lang Feng, Fuchao Yang, Jingxuan Wu, Yiqiao Huang, Chendong Ma, Dailing Jiang, Jianbo Deng, Sirui Han, Yang You, Bo An, Yike Guo, Jun Song*. [[Paper]](https://arxiv.org/abs/2601.01569v3)
- **References Improve LLM Alignment in Non-Verifiable Domains** <2026-02-18>  
  *Kejian Shi, Yixin Liu, Peifeng Wang, Alexander R. Fabbri, Shafiq Joty, Arman Cohan*. [[Paper]](https://arxiv.org/abs/2602.16802v1)
- **Shrinking the Variance: Shrinkage Baselines for Reinforcement Learning with Verifiable Rewards** <2026-02-18>  
  *Guanning Zeng, Zhaoyi Zhou, Daman Arora, Andrea Zanette*. [[Paper]](https://arxiv.org/abs/2511.03710v2)
- **SPELL: Self-Play Reinforcement Learning for Evolving Long-Context Language Models** <2026-02-18>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v3)
- **DeepVision-103K: A Visually Diverse, Broad-Coverage, and Verifiable Mathematical Dataset for Multimodal Reasoning** <2026-02-18>  
  *Haoxiang Sun, Lizhen Xu, Bing Zhao, Wotao Yin, Wei Wang, Boyu Yang, Rui Wang, Hu Wei*. [[Paper]](https://arxiv.org/abs/2602.16742v1)
- **Synthesizing High-Quality Visual Question Answering from Medical Documents with Generator-Verifier LMMs** <2026-02-18>  
  *Xiaoke Huang, Ningsen Wang, Hui Liu, Xianfeng Tang, Yuyin Zhou*. [[Paper]](https://arxiv.org/abs/2510.25867v2)
- **MedVLThinker: Simple Baselines for Multimodal Medical Reasoning** <2026-02-18>  
  *Xiaoke Huang, Juncheng Wu, Hui Liu, Xianfeng Tang, Yuyin Zhou*. [[Paper]](https://arxiv.org/abs/2508.02669v3)
- **Evolving Language Models without Labels: Majority Drives Selection, Novelty Promotes Variation** <2026-02-18>  
  *Yujun Zhou, Zhenwen Liang, Haolin Liu, Wenhao Yu, Kishan Panaganti, Linfeng Song, Dian Yu, Xiangliang Zhang, Haitao Mi, Dong Yu*. [[Paper]](https://arxiv.org/abs/2509.15194v3)
- **The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes** <2026-02-17>  
  *Mohammad Taufeeque, Stefan Heimersheim, Adam Gleave, Chris Cundy*. [[Paper]](https://arxiv.org/abs/2602.15515v1)
- **Generalized Parallel Scaling with Interdependent Generations** <2026-02-16>  
  *Harry Dong, David Brandfonbrener, Eryk Helenowski, Yun He, Mrinal Kumar, Han Fang, Yuejie Chi, Karthik Abinav Sankararaman*. [[Paper]](https://arxiv.org/abs/2510.01143v3)
- **Reward Modeling from Natural Language Human Feedback** <2026-02-16>  
  *Zongqi Wang, Rui Wang, Yuchuan Wu, Yiyao Yu, Pinyi Zhang, Shaoning Sun, Yujiu Yang, Yongbin Li*. [[Paper]](https://arxiv.org/abs/2601.07349v2)
- **On the Learning Dynamics of RLVR at the Edge of Competence** <2026-02-16>  
  *Yu Huang, Zixin Wen, Yuejie Chi, Yuting Wei, Aarti Singh, Yingbin Liang, Yuxin Chen*. [[Paper]](https://arxiv.org/abs/2602.14872v1)
- **Reinforcement Learning via Self-Distillation** <2026-02-16>  
  *Jonas Hübotter, Frederike Lübeck, Lejs Behric, Anton Baumann, Marco Bagatella, Daniel Marta, Ido Hakimi, Idan Shenfeld, Thomas Kleine Buening, Carlos Guestrin, Andreas Krause*. [[Paper]](https://arxiv.org/abs/2601.20802v2)
- **Implicit Actor Critic Coupling via a Supervised Learning Framework for RLVR** <2026-02-16>  
  *Jiaming Li, Longze Chen, Ze Gong, Yukun Chen, Lu Wang, Wanwei He, Run Luo, Min Yang*. [[Paper]](https://arxiv.org/abs/2509.02522v2)
- **MoRL: Reinforced Reasoning for Unified Motion Understanding and Generation** <2026-02-16>  
  *Hongpeng Wang, Zeyu Zhang, Wenhao Li, Hao Tang*. [[Paper]](https://arxiv.org/abs/2602.14534v1)
- **Learning to Extract Rational Evidence via Reinforcement Learning for Retrieval-Augmented Generation** <2026-02-16>  
  *Xinping Zhao, Shouzheng Huang, Yan Zhong, Xinshuo Hu, Meishan Zhang, Baotian Hu, Min Zhang*. [[Paper]](https://arxiv.org/abs/2507.15586v6)
- **Train Less, Learn More: Adaptive Efficient Rollout Optimization for Group-Based Reinforcement Learning** <2026-02-15>  
  *Zhi Zhang, Zhen Han, Costas Mavromatis, Qi Zhu, Yunyi Zhang, Sheng Guan, Dingmin Wang, Xiong Zhou, Shuai Wang, Soji Adeshina, Vassilis Ioannidis, Huzefa Rangwala*. [[Paper]](https://arxiv.org/abs/2602.14338v1)
- **Text Before Vision: Staged Knowledge Injection Matters for Agentic RLVR in Ultra-High-Resolution Remote Sensing Understanding** <2026-02-15>  
  *Fengxiang Wang, Mingshuo Chen, Yueying Li, Yajie Yang, Yuhao Zhou, Di Wang, Yifan Zhang, Haoyu Wang, Haiyan Zhao, Hongda Sun, Long Lan, Jun Song, Yulin Wang, Jing Zhang, Wenlong Zhang, Bo Du*. [[Paper]](https://arxiv.org/abs/2602.14225v1)
- **MURPHY: Multi-Turn GRPO for Self Correcting Code Generation** <2026-02-15>  
  *Chanakya Ekbote, Vijay Lingam, Sujay Sanghavi, Jun Huan, Behrooz Omidvar-Tehrani, Anoop Deoras, Stefano Soatto*. [[Paper]](https://arxiv.org/abs/2511.07833v2)
- **QuRL: Efficient Reinforcement Learning with Quantized Rollout** <2026-02-15>  
  *Yuhang Li, Reena Elangovan, Xin Dong, Priyadarshini Panda, Brucek Khailany*. [[Paper]](https://arxiv.org/abs/2602.13953v1)
- **Token Hidden Reward: Steering Exploration-Exploitation in Group Relative Deep Reinforcement Learning** <2026-02-15>  
  *Wenlong Deng, Yi Ren, Yushu Li, Boying Gong, Danica J. Sutherland, Xiaoxiao Li, Christos Thrampoulidis*. [[Paper]](https://arxiv.org/abs/2510.03669v4)
- **Look Inward to Explore Outward: Learning Temperature Policy from LLM Internal States via Hierarchical RL** <2026-02-13>  
  *Yixiao Zhou, Yang Li, Dongzhou Cheng, Hehe Fan, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.13035v1)
- **Amortized Reasoning Tree Search: Decoupling Proposal and Decision in Large Language Models** <2026-02-13>  
  *Zesheng Hong, Jiadong Yu, Hui Pan*. [[Paper]](https://arxiv.org/abs/2602.12846v1)
- **Beyond Normalization: Rethinking the Partition Function as a Difficulty Scheduler for RLVR** <2026-02-13>  
  *Dohyung Kim, Minbeom Kim, Jeonghye Kim, Sangmook Lee, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2602.12642v1)
- **VI-CuRL: Stabilizing Verifier-Independent RL Reasoning via Confidence-Guided Variance Reduction** <2026-02-13>  
  *Xin-Qiang Cai, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.12579v1)
- **To Mix or To Merge: Toward Multi-Domain Reinforcement Learning for Large Language Models** <2026-02-13>  
  *Haoqing Wang, Xiang Long, Ziheng Li, Yilong Xu, Tingguang Li, Yehui Tang*. [[Paper]](https://arxiv.org/abs/2602.12566v1)
- **What does RL improve for Visual Reasoning? A Frankenstein-Style Analysis** <2026-02-12>  
  *Xirui Li, Ming Li, Tianyi Zhou*. [[Paper]](https://arxiv.org/abs/2602.12395v1)
- **CM2: Reinforcement Learning with Checklist Rewards for Multi-Turn and Multi-Step Agentic Tool Use** <2026-02-12>  
  *Zhen Zhang, Kaiqiang Song, Xun Wang, Yebowen Hu, Weixiang Yan, Chenyang Zhao, Henry Peng Zou, Haoyun Deng, Sathish Reddy Indurthi, Shujian Liu, Simin Ma, Xiaoyang Wang, Xin Eric Wang, Song Wang*. [[Paper]](https://arxiv.org/abs/2602.12268v1)
- **Composition-RL: Compose Your Verifiable Prompts for Reinforcement Learning of Large Language Models** <2026-02-12>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Yangkun Chen, Weijie Liu, Hao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2602.12036v1)
- **Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments** <2026-02-12>  
  *Romain Froger, Pierre Andrews, Matteo Bettini, Amar Budhiraja, Ricardo Silveira Cabral, Virginie Do, Emilien Garreau, Jean-Baptiste Gaya, Hugo Laurençon, Maxime Lecanu, Kunal Malkan, Dheeraj Mekala, Pierre Ménard, Gerard Moreno-Torres Bertran, Ulyana Piterbarg, Mikhail Plekhanov, Mathieu Rita, Andrey Rusakov, Vladislav Vorotilov, Mengjue Wang, Ian Yu, Amine Benhalloum, Grégoire Mialon, Thomas Scialom*. [[Paper]](https://arxiv.org/abs/2602.11964v1)
- **Detecting RLVR Training Data via Structural Convergence of Reasoning** <2026-02-12>  
  *Hongbo Zhang, Yue Yang, Jianhao Yan, Guangsheng Bao, Yue Zhang, Yue Zhang*. [[Paper]](https://arxiv.org/abs/2602.11792v1)
- **Generative Reasoning Re-ranker** <2026-02-12>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Hamed Firooz, Wenlin Chen, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v3)
- **Quark Medical Alignment: A Holistic Multi-Dimensional Alignment and Collaborative Optimization Paradigm** <2026-02-12>  
  *Tianxiang Xu, Jiayi Liu, Yixuan Tong, Jialu Xu, Yunqing Wei, Kaiwen Feng, PanPan Hou, Kangping Yin, Jiyuan Hu, Hao Zhou, Zhenxin Ma, Jian Xu, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2602.11661v1)
- **Unveiling Implicit Advantage Symmetry: Why GRPO Struggles with Exploration and Difficulty Adaptation** <2026-02-12>  
  *Zhiqi Yu, Zhangquan Chen, Mengting Liu, Heye Zhang, Liangqiong Qu*. [[Paper]](https://arxiv.org/abs/2602.05548v2)
- **PRIME: A Process-Outcome Alignment Benchmark for Verifiable Reasoning in Mathematics and Engineering** <2026-02-12>  
  *Xiangfeng Wang, Hangyu Guo, Yanlin Lai, Mitt Huang, Liang Zhao, Chengyuan Yao, Yinmin Zhang, Qi Han, Xiaoxiao Ren, Chun Yuan, Tong Xu, Zheng Ge, Xiangyu Zhang, Daxin Jiang*. [[Paper]](https://arxiv.org/abs/2602.11570v1)
- **Native Reasoning Models: Training Language Models to Reason on Unverifiable Data** <2026-02-12>  
  *Yuanfu Wang, Zhixuan Liu, Xiangtian Li, Chaochao Lu, Chao Yang*. [[Paper]](https://arxiv.org/abs/2602.11549v1)
- **FaithRL: Learning to Reason Faithfully through Step-Level Faithfulness Maximization** <2026-02-12>  
  *Runquan Gui, Yafu Li, Xiaoye Qu, Ziyan Liu, Yeqiu Cheng, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.03507v2)
- **Credit Where It is Due: Cross-Modality Connectivity Drives Precise Reinforcement Learning for MLLM Reasoning** <2026-02-12>  
  *Zhengbo Jiao, Shaobo Wang, Zifan Zhang, Wei Wang, Bing Zhao, Hu Wei, Linfeng Zhang*. [[Paper]](https://arxiv.org/abs/2602.11455v1)
- **Minerva: Reinforcement Learning with Verifiable Rewards for Cyber Threat Intelligence LLMs** <2026-02-11>  
  *Md Tanvirul Alam, Aritran Piplai, Ionut Cardei, Nidhi Rastogi, Peter J Worth*. [[Paper]](https://arxiv.org/abs/2602.00513v2)
- **On the optimization dynamics of RLVR: Gradient gap and step size thresholds** <2026-02-11>  
  *Joe Suk, Yaqi Duan*. [[Paper]](https://arxiv.org/abs/2510.08539v3)
- **Asymmetric Prompt Weighting for Reinforcement Learning with Verifiable Rewards** <2026-02-11>  
  *Reinhard Heckel, Mahdi Soltanolkotabi, Christos Thramboulidis*. [[Paper]](https://arxiv.org/abs/2602.11128v1)
- **PhyCritic: Multimodal Critic Models for Physical AI** <2026-02-11>  
  *Tianyi Xiong, Shihao Wang, Guilin Liu, Yi Dong, Ming Li, Heng Huang, Jan Kautz, Zhiding Yu*. [[Paper]](https://arxiv.org/abs/2602.11124v1)
- **Learning to Explore with Parameter-Space Noise: A Deep Dive into Parameter-Space Noise for Reinforcement Learning with Verifiable Rewards** <2026-02-11>  
  *Bizhe Bai, Xinyue Wang, Peng Ye, Tao Chen*. [[Paper]](https://arxiv.org/abs/2602.02555v2)
- **Reinforcing Chain-of-Thought Reasoning with Self-Evolving Rubrics** <2026-02-11>  
  *Leheng Sheng, Wenchang Ma, Ruixin Hong, Xiang Wang, An Zhang, Tat-Seng Chua*. [[Paper]](https://arxiv.org/abs/2602.10885v1)
- **The Choice of Divergence: A Neglected Key to Mitigating Diversity Collapse in Reinforcement Learning with Verifiable Reward** <2026-02-11>  
  *Long Li, Zhijian Zhou, Jiaran Hao, Jason Klein Liu, Yanting Miao, Wei Pang, Xiaoyu Tan, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2509.07430v3)
- **Look Inward to Explore Outward: Learning Temperature Policy from LLM Internal States via Hierarchical RL** <2026-02-13>  
  *Yixiao Zhou, Yang Li, Dongzhou Cheng, Hehe Fan, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.13035v1)
- **Amortized Reasoning Tree Search: Decoupling Proposal and Decision in Large Language Models** <2026-02-13>  
  *Zesheng Hong, Jiadong Yu, Hui Pan*. [[Paper]](https://arxiv.org/abs/2602.12846v1)
- **Beyond Normalization: Rethinking the Partition Function as a Difficulty Scheduler for RLVR** <2026-02-13>  
  *Dohyung Kim, Minbeom Kim, Jeonghye Kim, Sangmook Lee, Sojeong Rhee, Kyomin Jung*. [[Paper]](https://arxiv.org/abs/2602.12642v1)
- **VI-CuRL: Stabilizing Verifier-Independent RL Reasoning via Confidence-Guided Variance Reduction** <2026-02-13>  
  *Xin-Qiang Cai, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2602.12579v1)
- **To Mix or To Merge: Toward Multi-Domain Reinforcement Learning for Large Language Models** <2026-02-13>  
  *Haoqing Wang, Xiang Long, Ziheng Li, Yilong Xu, Tingguang Li, Yehui Tang*. [[Paper]](https://arxiv.org/abs/2602.12566v1)
- **What does RL improve for Visual Reasoning? A Frankenstein-Style Analysis** <2026-02-12>  
  *Xirui Li, Ming Li, Tianyi Zhou*. [[Paper]](https://arxiv.org/abs/2602.12395v1)
- **CM2: Reinforcement Learning with Checklist Rewards for Multi-Turn and Multi-Step Agentic Tool Use** <2026-02-12>  
  *Zhen Zhang, Kaiqiang Song, Xun Wang, Yebowen Hu, Weixiang Yan, Chenyang Zhao, Henry Peng Zou, Haoyun Deng, Sathish Reddy Indurthi, Shujian Liu, Simin Ma, Xiaoyang Wang, Xin Eric Wang, Song Wang*. [[Paper]](https://arxiv.org/abs/2602.12268v1)
- **Composition-RL: Compose Your Verifiable Prompts for Reinforcement Learning of Large Language Models** <2026-02-12>  
  *Xin Xu, Clive Bai, Kai Yang, Tianhao Chen, Yangkun Chen, Weijie Liu, Hao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2602.12036v1)
- **Gaia2: Benchmarking LLM Agents on Dynamic and Asynchronous Environments** <2026-02-12>  
  *Romain Froger, Pierre Andrews, Matteo Bettini, Amar Budhiraja, Ricardo Silveira Cabral, Virginie Do, Emilien Garreau, Jean-Baptiste Gaya, Hugo Laurençon, Maxime Lecanu, Kunal Malkan, Dheeraj Mekala, Pierre Ménard, Gerard Moreno-Torres Bertran, Ulyana Piterbarg, Mikhail Plekhanov, Mathieu Rita, Andrey Rusakov, Vladislav Vorotilov, Mengjue Wang, Ian Yu, Amine Benhalloum, Grégoire Mialon, Thomas Scialom*. [[Paper]](https://arxiv.org/abs/2602.11964v1)
- **Detecting RLVR Training Data via Structural Convergence of Reasoning** <2026-02-12>  
  *Hongbo Zhang, Yue Yang, Jianhao Yan, Guangsheng Bao, Yue Zhang, Yue Zhang*. [[Paper]](https://arxiv.org/abs/2602.11792v1)
- **Generative Reasoning Re-ranker** <2026-02-12>  
  *Mingfu Liang, Yufei Li, Jay Xu, Kavosh Asadi, Xi Liu, Shuo Gu, Kaushik Rangadurai, Frank Shyu, Shuaiwen Wang, Song Yang, Zhijing Li, Jiang Liu, Mengying Sun, Fei Tian, Xiaohan Wei, Chonglin Sun, Jacob Tao, Shike Mei, Hamed Firooz, Wenlin Chen, Luke Simon*. [[Paper]](https://arxiv.org/abs/2602.07774v3)
- **Quark Medical Alignment: A Holistic Multi-Dimensional Alignment and Collaborative Optimization Paradigm** <2026-02-12>  
  *Tianxiang Xu, Jiayi Liu, Yixuan Tong, Jialu Xu, Yunqing Wei, Kaiwen Feng, PanPan Hou, Kangping Yin, Jiyuan Hu, Hao Zhou, Zhenxin Ma, Jian Xu, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2602.11661v1)
- **Unveiling Implicit Advantage Symmetry: Why GRPO Struggles with Exploration and Difficulty Adaptation** <2026-02-12>  
  *Zhiqi Yu, Zhangquan Chen, Mengting Liu, Heye Zhang, Liangqiong Qu*. [[Paper]](https://arxiv.org/abs/2602.05548v2)
- **PRIME: A Process-Outcome Alignment Benchmark for Verifiable Reasoning in Mathematics and Engineering** <2026-02-12>  
  *Xiangfeng Wang, Hangyu Guo, Yanlin Lai, Mitt Huang, Liang Zhao, Chengyuan Yao, Yinmin Zhang, Qi Han, Xiaoxiao Ren, Chun Yuan, Tong Xu, Zheng Ge, Xiangyu Zhang, Daxin Jiang*. [[Paper]](https://arxiv.org/abs/2602.11570v1)
- **Native Reasoning Models: Training Language Models to Reason on Unverifiable Data** <2026-02-12>  
  *Yuanfu Wang, Zhixuan Liu, Xiangtian Li, Chaochao Lu, Chao Yang*. [[Paper]](https://arxiv.org/abs/2602.11549v1)
- **FaithRL: Learning to Reason Faithfully through Step-Level Faithfulness Maximization** <2026-02-12>  
  *Runquan Gui, Yafu Li, Xiaoye Qu, Ziyan Liu, Yeqiu Cheng, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.03507v2)
- **Credit Where It is Due: Cross-Modality Connectivity Drives Precise Reinforcement Learning for MLLM Reasoning** <2026-02-12>  
  *Zhengbo Jiao, Shaobo Wang, Zifan Zhang, Wei Wang, Bing Zhao, Hu Wei, Linfeng Zhang*. [[Paper]](https://arxiv.org/abs/2602.11455v1)
- **Minerva: Reinforcement Learning with Verifiable Rewards for Cyber Threat Intelligence LLMs** <2026-02-11>  
  *Md Tanvirul Alam, Aritran Piplai, Ionut Cardei, Nidhi Rastogi, Peter J Worth*. [[Paper]](https://arxiv.org/abs/2602.00513v2)
- **On the optimization dynamics of RLVR: Gradient gap and step size thresholds** <2026-02-11>  
  *Joe Suk, Yaqi Duan*. [[Paper]](https://arxiv.org/abs/2510.08539v3)
- **Asymmetric Prompt Weighting for Reinforcement Learning with Verifiable Rewards** <2026-02-11>  
  *Reinhard Heckel, Mahdi Soltanolkotabi, Christos Thramboulidis*. [[Paper]](https://arxiv.org/abs/2602.11128v1)
- **PhyCritic: Multimodal Critic Models for Physical AI** <2026-02-11>  
  *Tianyi Xiong, Shihao Wang, Guilin Liu, Yi Dong, Ming Li, Heng Huang, Jan Kautz, Zhiding Yu*. [[Paper]](https://arxiv.org/abs/2602.11124v1)
- **Learning to Explore with Parameter-Space Noise: A Deep Dive into Parameter-Space Noise for Reinforcement Learning with Verifiable Rewards** <2026-02-11>  
  *Bizhe Bai, Xinyue Wang, Peng Ye, Tao Chen*. [[Paper]](https://arxiv.org/abs/2602.02555v2)
- **Reinforcing Chain-of-Thought Reasoning with Self-Evolving Rubrics** <2026-02-11>  
  *Leheng Sheng, Wenchang Ma, Ruixin Hong, Xiang Wang, An Zhang, Tat-Seng Chua*. [[Paper]](https://arxiv.org/abs/2602.10885v1)
- **The Choice of Divergence: A Neglected Key to Mitigating Diversity Collapse in Reinforcement Learning with Verifiable Reward** <2026-02-11>  
  *Long Li, Zhijian Zhou, Jiaran Hao, Jason Klein Liu, Yanting Miao, Wei Pang, Xiaoyu Tan, Wei Chu, Zhe Wang, Shirui Pan, Chao Qu, Yuan Qi*. [[Paper]](https://arxiv.org/abs/2509.07430v3)
- **Internalizing Meta-Experience into Memory for Guided Reinforcement Learning in Large Language Models** <2026-02-10>  
  *Shiting Huang, Zecheng Li, Yu Zeng, Qingnan Ren, Zhen Fang, Qisheng Su, Kou Shi, Lin Chen, Zehui Chen, Feng Zhao*. [[Paper]](https://arxiv.org/abs/2602.10224v1)
- **ATTNPO: Attention-Guided Process Supervision for Efficient Reasoning** <2026-02-10>  
  *Shuaiyi Nie, Siyu Ding, Wenyuan Zhang, Linhao Yu, Tianmeng Yang, Yao Chen, Tingwen Liu, Weichong Yin, Yu Sun, Hua Wu*. [[Paper]](https://arxiv.org/abs/2602.09953v1)
- **From Off-Policy to On-Policy: Enhancing GUI Agents via Bi-level Expert-to-Policy Assimilation** <2026-02-10>  
  *Zezhou Wang, Ziyun Zhang, Xiaoyi Zhang, Zhuzhong Qian, Yan Lu*. [[Paper]](https://arxiv.org/abs/2601.05787v2)
- **Flexible Entropy Control in RLVR with Gradient-Preserving Perspective** <2026-02-10>  
  *Kun Chen, Peng Shi, Fanfan Liu, Haibo Qiu, Zhixiong Zeng, Siqi Yang, Wenji Mao*. [[Paper]](https://arxiv.org/abs/2602.09782v1)
- **$n$-Musketeers: Reinforcement Learning Shapes Collaboration Among Language Models** <2026-02-09>  
  *Ryozo Masukawa, Sanggeon Yun, Hyunwoo Oh, SuhgHeon Jeong, Raheeb Hassa, Hanning Chen, Wenjun Huang, Mahdi Imani, Pietro Mercati, Nathaniel D. Bastian, Mohsen Imani*. [[Paper]](https://arxiv.org/abs/2602.09173v1)
- **f-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment** <2026-02-09>  
  *Rajdeep Haldar, Lantao Mei, Guang Lin, Yue Xing, Qifan Song*. [[Paper]](https://arxiv.org/abs/2602.05946v2)
- **Bayesian Preference Learning for Test-Time Steerable Reward Models** <2026-02-09>  
  *Jiwoo Hong, Shao Tang, Zhipeng Wang*. [[Paper]](https://arxiv.org/abs/2602.08819v1)
- **Learning Self-Correction in Vision-Language Models via Rollout Augmentation** <2026-02-09>  
  *Yi Ding, Ziliang Qiu, Bolian Li, Ruqi Zhang*. [[Paper]](https://arxiv.org/abs/2602.08503v1)
- **Contextual Rollout Bandits for Reinforcement Learning with Verifiable Rewards** <2026-02-09>  
  *Xiaodong Lu, Xiaohan Wang, Jiajun Chai, Guojun Yin, Wei Lin, Zhijun Chen, Yu Luo, Fuzhen Zhuang, Yikun Ban, Deqing Wang*. [[Paper]](https://arxiv.org/abs/2602.08499v1)
- **Beyond Correctness: Learning Robust Reasoning via Transfer** <2026-02-09>  
  *Hyunseok Lee, Soheil Abbasloo, Jihoon Tack, Jinwoo Shin*. [[Paper]](https://arxiv.org/abs/2602.08489v1)
- **No Prompt Left Behind: Exploiting Zero-Variance Prompts in LLM Reinforcement Learning via Entropy-Guided Advantage Shaping** <2026-02-09>  
  *Thanh-Long V. Le, Myeongho Jeon, Kim Vu, Viet Lai, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2509.21880v3)
- **OPE: Overcoming Information Saturation in Parallel Thinking via Outline-Guided Path Exploration** <2026-02-09>  
  *Qi Guo, Jianing Wang, Deyang Kong, Xiangyu Xi, Jianfei Zhang, Yi Lu, Jingang Wang, Wei Wang, Shikun Zhang, Wei Ye*. [[Paper]](https://arxiv.org/abs/2602.08344v1)
- **New Skills or Sharper Primitives? A Probabilistic Perspective on the Emergence of Reasoning in RLVR** <2026-02-09>  
  *Zhilin Wang, Yafu Li, Shunkai Zhang, Zhi Wang, Haoran Zhang, Xiaoye Qu, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.08281v1)
- **Document Reconstruction Unlocks Scalable Long-Context RLVR** <2026-02-09>  
  *Yao Xiao, Lei Wang, Yue Deng, Guanzheng Chen, Ziqi Jin, Jung-jae Kim, Xiaoli Li, Roy Ka-wei Lee, Lidong Bing*. [[Paper]](https://arxiv.org/abs/2602.08237v1)
- **When Is Compositional Reasoning Learnable from Verifiable Rewards?** <2026-02-08>  
  *Daniel Barzilai, Yotam Wolf, Ronen Basri*. [[Paper]](https://arxiv.org/abs/2602.07992v1)
- **Solver-in-the-Loop: MDP-Based Benchmarks for Self-Correction and Behavioral Rationality in Operations Research** <2026-02-08>  
  *Ruicheng Ao, David Simchi-Levi, Xinshang Wang*. [[Paper]](https://arxiv.org/abs/2601.21008v2)
- **Do We Need Adam? Surprisingly Strong and Sparse Reinforcement Learning with SGD in LLMs** <2026-02-07>  
  *Sagnik Mukherjee, Lifan Yuan, Pavan Jayasinha, Dilek Hakkani-Tür, Hao Peng*. [[Paper]](https://arxiv.org/abs/2602.07729v1)
- **GrndCtrl: Grounding World Models via Self-Supervised Reward Alignment** <2026-02-07>  
  *Haoyang He, Jay Patrikar, Dong-Ki Kim, Max Smith, Daniel McGann, Ali-akbar Agha-mohammadi, Shayegan Omidshafiei, Sebastian Scherer*. [[Paper]](https://arxiv.org/abs/2512.01952v2)
- **A Unified Framework for Rethinking Policy Divergence Measures in GRPO** <2026-02-07>  
  *Qingyuan Wu, Yuhui Wang, Simon Sinong Zhan, Yanning Dai, Shilong Deng, Sarra Habchi, Qi Zhu, Matthias Gallé, Chao Huang*. [[Paper]](https://arxiv.org/abs/2602.05494v2)
- **EBPO: Empirical Bayes Shrinkage for Stabilizing Group-Relative Policy Optimization** <2026-02-07>  
  *Kevin Han, Yuhang Zhou, Mingze Gao, Gedi Zhou, Serena Li, Abhishek Kumar, Xiangjun Fan, Weiwei Li, Lizhu Zhang*. [[Paper]](https://arxiv.org/abs/2602.05165v2)
- **Think2SQL: Reinforce LLM Reasoning Capabilities for Text2SQL** <2026-02-06>  
  *Simone Papicchio, Simone Rossi, Luca Cagliero, Paolo Papotti*. [[Paper]](https://arxiv.org/abs/2504.15077v3)
- **MedMO: Grounding and Understanding Multimodal Large Language Model for Medical Images** <2026-02-06>  
  *Ankan Deria, Komal Kumar, Adinath Madhavrao Dukre, Eran Segal, Salman Khan, Imran Razzak*. [[Paper]](https://arxiv.org/abs/2602.06965v1)
- **Back to Basics: Revisiting Exploration in Reinforcement Learning for LLM Reasoning via Generative Probabilities** <2026-02-06>  
  *Pengyi Li, Elizaveta Goncharova, Andrey Kuznetsov, Ivan Oseledets*. [[Paper]](https://arxiv.org/abs/2602.05281v2)
- **Generating Data-Driven Reasoning Rubrics for Domain-Adaptive Reward Modeling** <2026-02-06>  
  *Kate Sanders, Nathaniel Weir, Sapana Chaudhary, Kaj Bostrom, Huzefa Rangwala*. [[Paper]](https://arxiv.org/abs/2602.06795v1)
- **F-GRPO: Don't Let Your Policy Learn the Obvious and Forget the Rare** <2026-02-06>  
  *Daniil Plyusov, Alexey Gorbatovski, Boris Shaposhnikov, Viacheslav Sinii, Alexey Malakhov, Daniil Gavrilov*. [[Paper]](https://arxiv.org/abs/2602.06717v1)
- **Evaluating and Enhancing the Vulnerability Reasoning Capabilities of Large Language Models** <2026-02-06>  
  *Li Lu, Yanjie Zhao, Hongzhou Rao, Kechi Zhang, Haoyu Wang*. [[Paper]](https://arxiv.org/abs/2602.06687v1)
- **MedMO: Grounding and Understanding Multimodal Large Language Model for Medical Images** <2026-02-06>  
  *Ankan Deria, Komal Kumar, Adinath Madhavrao Dukre, Eran Segal, Salman Khan, Imran Razzak*. [[Paper]](https://arxiv.org/abs/2602.06965v1)
- **Back to Basics: Revisiting Exploration in Reinforcement Learning for LLM Reasoning via Generative Probabilities** <2026-02-06>  
  *Pengyi Li, Elizaveta Goncharova, Andrey Kuznetsov, Ivan Oseledets*. [[Paper]](https://arxiv.org/abs/2602.05281v2)
- **Generating Data-Driven Reasoning Rubrics for Domain-Adaptive Reward Modeling** <2026-02-06>  
  *Kate Sanders, Nathaniel Weir, Sapana Chaudhary, Kaj Bostrom, Huzefa Rangwala*. [[Paper]](https://arxiv.org/abs/2602.06795v1)
- **F-GRPO: Don't Let Your Policy Learn the Obvious and Forget the Rare** <2026-02-06>  
  *Daniil Plyusov, Alexey Gorbatovski, Boris Shaposhnikov, Viacheslav Sinii, Alexey Malakhov, Daniil Gavrilov*. [[Paper]](https://arxiv.org/abs/2602.06717v1)
- **Evaluating and Enhancing the Vulnerability Reasoning Capabilities of Large Language Models** <2026-02-06>  
  *Li Lu, Yanjie Zhao, Hongzhou Rao, Kechi Zhang, Haoyu Wang*. [[Paper]](https://arxiv.org/abs/2602.06687v1)
- **dUltra: Ultra-Fast Diffusion Language Models via Reinforcement Learning** <2026-02-06>  
  *Shirui Chen, Jiantao Jiao, Lillian J. Ratliff, Banghua Zhu*. [[Paper]](https://arxiv.org/abs/2512.21446v2)
- **POINTS-GUI-G: GUI-Grounding Journey** <2026-02-06>  
  *Zhongyin Zhao, Yuan Liu, Yikun Liu, Haicheng Wang, Le Tian, Xiao Zhou, Yangxiu You, Zilin Yu, Yang Yu, Jie Zhou*. [[Paper]](https://arxiv.org/abs/2602.06391v1)
- **CoBA-RL: Capability-Oriented Budget Allocation for Reinforcement Learning in LLMs** <2026-02-06>  
  *Zhiyuan Yao, Yi-Kai Zhang, Yuxin Chen, Yueqing Sun, Zishan Xu, Yu Yang, Tianhao Hu, Qi Gu, Hui Su, Xunliang Cai*. [[Paper]](https://arxiv.org/abs/2602.03048v3)
- **B-GRPO: Unsupervised Speech Emotion Recognition based on Batched-Group Relative Policy Optimization** <2026-02-06>  
  *Yingying Gao, Shilei Zhang, Runyan Yang, Zihao Cui, Junlan Feng*. [[Paper]](https://arxiv.org/abs/2602.06290v1)
- **VowelPrompt: Hearing Speech Emotions from Text via Vowel-level Prosodic Augmentation** <2026-02-06>  
  *Yancheng Wang, Osama Hanna, Ruiming Xie, Xianfeng Rui, Maohao Shen, Xuedong Zhang, Christian Fuegen, Jilong Wu, Debjyoti Paul, Arthur Guo, Zhihong Lei, Ozlem Kalinli, Qing He, Yingzhen Yang*. [[Paper]](https://arxiv.org/abs/2602.06270v1)
- **$f$-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment** <2026-02-05>  
  *Rajdeep Haldar, Lantao Mei, Guang Lin, Yue Xing, Qifan Song*. [[Paper]](https://arxiv.org/abs/2602.05946v1)
- **Anchored Policy Optimization: Mitigating Exploration Collapse Via Support-Constrained Rectification** <2026-02-05>  
  *Tianyi Wang, Long Li, Hongcan Guo, Yibiao Chen, Yixia Li, Yong Wang, Yun Chen, Guanhua Chen*. [[Paper]](https://arxiv.org/abs/2602.05717v1)
- **Rewards as Labels: Revisiting RLVR from a Classification Perspective** <2026-02-05>  
  *Zepeng Zhai, Meilin Chen, Jiaxuan Zhao, Junlang Qian, Lei Shen, Yuan Lu*. [[Paper]](https://arxiv.org/abs/2602.05630v1)
- **Unveiling Implicit Advantage Symmetry: Why GRPO Struggles with Exploration and Difficulty Adaptation** <2026-02-05>  
  *Zhiqi Yu, Zhangquan Chen, Mengting Liu, Heye Zhang, Liangqiong Qu*. [[Paper]](https://arxiv.org/abs/2602.05548v1)
- **A Unified Framework for Rethinking Policy Divergence Measures in GRPO** <2026-02-05>  
  *Qingyuan Wu, Yuhui Wang, Simon Sinong Zhan, Yanning Dai, Shilong Deng, Sarra Habchi, Qi Zhu, Matthias Gallé, Chao Huang*. [[Paper]](https://arxiv.org/abs/2602.05494v1)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-02-05>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v2)
- **Length-Unbiased Sequence Policy Optimization: Revealing and Controlling Response Length Variation in RLVR** <2026-02-05>  
  *Fanfan Liu, Youyang Yin, Peng Shi, Siqi Yang, Zhixiong Zeng, Haibo Qiu*. [[Paper]](https://arxiv.org/abs/2602.05261v1)
- **EBPO: Empirical Bayes Shrinkage for Stabilizing Group-Relative Policy Optimization** <2026-02-05>  
  *Kevin Han, Yuhang Zhou, Mingze Gao, Gedi Zhou, Serena Li, Abhishek Kumar, Xiangjun Fan, Weiwei Li, Lizhu Zhang*. [[Paper]](https://arxiv.org/abs/2602.05165v1)
- **Beyond Correctness: Rewarding Faithful Reasoning in Retrieval-Augmented Generation** <2026-02-04>  
  *Zhichao Xu, Zongyu Wu, Yun Zhou, Aosong Feng, Kang Zhou, Sangmin Woo, Kiran Ramnath, Yijun Tian, Xuan Qi, Weikang Qiu, Lin Lee Cheong, Haibo Ding*. [[Paper]](https://arxiv.org/abs/2510.13272v2)
- **Extending RLVR to Open-Ended Tasks via Verifiable Multiple-Choice Reformulation** <2026-02-04>  
  *Mengyu Zhang, Siyu Ding, Weichong Yin, Yu Sun, Hua Wu*. [[Paper]](https://arxiv.org/abs/2511.02463v3)
- **Thickening-to-Thinning: Reward Shaping via Human-Inspired Learning Dynamics for LLM Reasoning** <2026-02-04>  
  *Wenze Lin, Zhen Yang, Xitai Jiang, Pony Ma, Gao Huang*. [[Paper]](https://arxiv.org/abs/2602.04265v1)
- **The Invisible Leash: Why RLVR May or May Not Escape Its Origin** <2026-02-04>  
  *Fang Wu, Weihao Xuan, Ximing Lu, Mingjie Liu, Yi Dong, Zaid Harchaoui, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2507.14843v4)
- **Monitorability as a Free Gift: How RLVR Spontaneously Aligns Reasoning** <2026-02-03>  
  *Zidi Xiong, Shan Chen, Himabindu Lakkaraju*. [[Paper]](https://arxiv.org/abs/2602.03978v1)
- **Learning Query-Specific Rubrics from Human Preferences for DeepResearch Report Generation** <2026-02-03>  
  *Changze Lv, Jie Zhou, Wentao Zhao, Jingwen Xu, Zisu Huang, Muzhao Tian, Shihan Dou, Tao Gui, Le Tian, Xiao Zhou, Xiaoqing Zheng, Xuanjing Huang, Jie Zhou*. [[Paper]](https://arxiv.org/abs/2602.03619v1)
- **Learning to Reason Faithfully through Step-Level Faithfulness Maximization** <2026-02-03>  
  *Runquan Gui, Yafu Li, Xiaoye Qu, Ziyan Liu, Yeqiu Cheng, Yu Cheng*. [[Paper]](https://arxiv.org/abs/2602.03507v1)
- **Beyond Variance: Prompt-Efficient RLVR via Rare-Event Amplification and Bidirectional Pairing** <2026-02-03>  
  *Xin Sheng, Jiaxin Li, Yujuan Pang, Ran Peng, Yong Ma*. [[Paper]](https://arxiv.org/abs/2602.03452v1)
- **Adaptive Rollout Allocation for Online Reinforcement Learning with Verifiable Rewards** <2026-02-03>  
  *Hieu Trung Nguyen, Bao Nguyen, Wenao Ma, Yuzhi Zhao, Ruifeng She, Viet Anh Nguyen*. [[Paper]](https://arxiv.org/abs/2602.01601v2)
- **MedSAM-Agent: Empowering Interactive Medical Image Segmentation with Multi-turn Agentic Reinforcement Learning** <2026-02-03>  
  *Shengyuan Liu, Liuxin Bao, Qi Yang, Wanting Geng, Boyun Zheng, Chenxin Li, Wenting Chen, Houwen Peng, Yixuan Yuan*. [[Paper]](https://arxiv.org/abs/2602.03320v1)
- **Depth-Breadth Synergy in RLVR: Unlocking LLM Reasoning Gains with Adaptive Exploration** <2026-02-03>  
  *Zhicheng Yang, Zhijiang Guo, Yinya Huang, Yongxin Wang, Dongchun Xie, Hanhui Li, Yiwei Wang, Xiaodan Liang, Jing Tang*. [[Paper]](https://arxiv.org/abs/2508.13755v5)
- **Self-Hinting Language Models Enhance Reinforcement Learning** <2026-02-03>  
  *Baohao Liao, Hanze Dong, Xinxing Xu, Christof Monz, Jiang Bian*. [[Paper]](https://arxiv.org/abs/2602.03143v1)
- **Test-time Recursive Thinking: Self-Improvement without External Feedback** <2026-02-03>  
  *Yufan Zhuang, Chandan Singh, Liyuan Liu, Yelong Shen, Dinghuai Zhang, Jingbo Shang, Jianfeng Gao, Weizhu Chen*. [[Paper]](https://arxiv.org/abs/2602.03094v1)
- **Golden Goose: A Simple Trick to Synthesize Unlimited RLVR Tasks from Unverifiable Internet Text** <2026-02-02>  
  *Ximing Lu, David Acuna, Jaehun Jung, Jian Hu, Di Zhang, Shizhe Diao, Yunheng Zou, Shaokun Zhang, Brandon Cui, Mingjie Liu, Hyunwoo Kim, Prithviraj Ammanabrolu, Jan Kautz, Yi Dong, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2601.22975v2)
- **Proof-RM: A Scalable and Generalizable Reward Model for Math Proof** <2026-02-02>  
  *Haotong Yang, Zitong Wang, Shijia Kang, Siqi Yang, Wenkai Yu, Xu Niu, Yike Sun, Yi Hu, Zhouchen Lin, Muhan Zhang*. [[Paper]](https://arxiv.org/abs/2602.02377v1)
- **Think Dense, Not Long: Dynamic Decoupled Conditional Advantage for Efficient Reasoning** <2026-02-02>  
  *Keqin Peng, Yuanxin Ouyang, Xuebo Liu, Zhiliang Tian, Ruijian Han, Yancheng Yuan, Liang Ding*. [[Paper]](https://arxiv.org/abs/2602.02099v1)
- **Less Noise, More Voice: Reinforcement Learning for Reasoning via Instruction Purification** <2026-02-02>  
  *Yiju Guo, Tianyi Hu, Zexu Sun, Yankai Lin*. [[Paper]](https://arxiv.org/abs/2601.21244v2)
- **Grad2Reward: From Sparse Judgment to Dense Rewards for Improving Open-Ended LLM Reasoning** <2026-02-02>  
  *Zheng Zhang, Ao Lu, Yuanhao Zeng, Ziwei Shan, Jinjin Guo, Lufei Li, Yexin Li, Kan Ren*. [[Paper]](https://arxiv.org/abs/2602.01791v1)
- **The Multiple Ticket Hypothesis: Random Sparse Subnetworks Suffice for RLVR** <2026-02-02>  
  *Israel Adewuyi, Solomon Okibe, Vladmir Ivanov*. [[Paper]](https://arxiv.org/abs/2602.01599v1)
- **A Relative-Budget Theory for Reinforcement Learning with Verifiable Rewards in Large Language Model Reasoning** <2026-02-02>  
  *Akifumi Wachi, Hirota Kinoshita, Shokichi Takakura, Rei Higuchi, Taiji Suzuki*. [[Paper]](https://arxiv.org/abs/2602.01523v1)
- **GOPO: Policy Optimization using Ranked Rewards** <2026-02-01>  
  *Kyuseong Choi, Dwaipayan Saha, Woojeong Kim, Anish Agarwal, Raaz Dwivedi*. [[Paper]](https://arxiv.org/abs/2602.03876v1)
- **End-to-End Agentic RAG System Training for Traceable Diagnostic Reasoning** <2026-02-01>  
  *Qiaoyu Zheng, Yuze Sun, Chaoyi Wu, Weike Zhao, Pengcheng Qiu, Yongguo Yu, Kun Sun, Jian Zhang, Yanfeng Wang, Ya Zhang, Weidi Xie*. [[Paper]](https://arxiv.org/abs/2508.15746v2)
- **Probing RLVR training instability through the lens of objective-level hacking** <2026-02-01>  
  *Yiming Dong, Kun Fu, Haoyu Li, Xinyuan Zhu, Yurou Liu, Lijing Shao, Jieping Ye, Zheng Wang*. [[Paper]](https://arxiv.org/abs/2602.01103v1)
- **SetPO: Set-Level Policy Optimization for Diversity-Preserving LLM Reasoning** <2026-02-01>  
  *Chenyi Li, Yuan Zhang, Bo Wang, Guoqing Ma, Wei Tang, Haoyang Huang, Nan Duan*. [[Paper]](https://arxiv.org/abs/2602.01062v1)
- **DISPO: Enhancing Training Efficiency and Stability in Reinforcement Learning for Large Language Model Mathematical Reasoning** <2026-02-01>  
  *Batuhan K. Karaman, Aditya Rawal, Suhaila Shakiah, Mohammad Ghavamzadeh, Mingyi Hong, Arijit Biswas, Ruida Zhou*. [[Paper]](https://arxiv.org/abs/2602.00983v1)
- **Agentic Policy Optimization via Instruction-Policy Co-Evolution** <2026-01-31>  
  *Han Zhou, Xingchen Wan, Ivan Vulić, Anna Korhonen*. [[Paper]](https://arxiv.org/abs/2512.01945v2)
- **Resource-Efficient Reinforcement for Reasoning Large Language Models via Dynamic One-Shot Policy Refinement** <2026-01-31>  
  *Yunjian Zhang, Sudong Wang, Yang Li, Peiran Xu, Conghao Zhou, Xiaoyue Ma, Jianing Li, Yao Zhu*. [[Paper]](https://arxiv.org/abs/2602.00815v1)
- **Adaptive Ability Decomposing for Unlocking Large Reasoning Model Effective Reinforcement Learning** <2026-01-31>  
  *Zhipeng Chen, Xiaobo Qin, Wayne Xin Zhao, Youbin Wu, Ji-Rong Wen*. [[Paper]](https://arxiv.org/abs/2602.00759v1)
- **Learning Reasoning Reward Models from Expert Demonstration via Inverse Reinforcement Learning** <2026-01-31>  
  *Claudio Fanconi, Nicolás Astorga, Mihaela van der Schaar*. [[Paper]](https://arxiv.org/abs/2510.01857v2)
- **Agentic Reward Modeling: Verifying GUI Agent via Online Proactive Interaction** <2026-01-31>  
  *Chaoqun Cui, Jing Huang, Shijing Wang, Liming Zheng, Qingchao Kong, Zhixiong Zeng*. [[Paper]](https://arxiv.org/abs/2602.00575v1)
- **Minerva: Reinforcement Learning with Verifiable Rewards for Cyber Threat Intelligence LLMs** <2026-01-31>  
  *Md Tanvirul Alam, Aritran Piplai, Ionut Cardei, Nidhi Rastogi, Peter J Worth*. [[Paper]](https://arxiv.org/abs/2602.00513v1)
- **LLMs as High-Dimensional Nonlinear Autoregressive Models with Attention: Training, Alignment and Inference** <2026-01-31>  
  *Vikram Krishnamurthy*. [[Paper]](https://arxiv.org/abs/2602.00426v1)
- **Breaking the Exploration Bottleneck: Rubric-Scaffolded Reinforcement Learning for General LLM Reasoning** <2026-01-30>  
  *Yang Zhou, Sunzhu Li, Shunyu Liu, Wenkai Fang, Kongcheng Zhang, Jiale Zhao, Jingwen Yang, Yihe Zhou, Jianwei Lv, Tongya Zheng, Hengtong Lu, Wei Chen, Yan Xie, Mingli Song*. [[Paper]](https://arxiv.org/abs/2508.16949v6)
- **Golden Goose: A Simple Trick to Synthesize Unlimited RLVR Tasks from Unverifiable Internet Text** <2026-01-30>  
  *Ximing Lu, David Acuna, Jaehun Jung, Jian Hu, Di Zhang, Shizhe Diao, Yunheng Zou, Shaokun Zhang, Brandon Cui, Mingjie Liu, Hyunwoo Kim, Prithviraj Ammanabrolu, Jan Kautz, Yi Dong, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2601.22975v1)
- **MulFeRL: Enhancing Reinforcement Learning with Verbal Feedback in a Multi-turn Loop** <2026-01-30>  
  *Xuancheng Li, Haitao Li, Yujia Zhou, YiqunLiu, Qingyao Ai*. [[Paper]](https://arxiv.org/abs/2601.22900v1)
- **Warm Up Before You Train: Unlocking General Reasoning in Resource-Constrained Settings** <2026-01-30>  
  *Safal Shrestha, Minwu Kim, Aadim Nepal, Anubhav Shrestha, Keith Ross*. [[Paper]](https://arxiv.org/abs/2505.13718v3)
- **Metis-SPECS: Decoupling Multimodal Learning via Self-distilled Preference-based Cold Start** <2026-01-30>  
  *Kun Chen, Peng Shi, Haibo Qiu, Zhixiong Zeng, Siqi Yang, Wenji Mao, Lin Ma*. [[Paper]](https://arxiv.org/abs/2510.25801v3)
- **Sharpness-Guided Group Relative Policy Optimization via Probability Shaping** <2026-01-30>  
  *Tue Le, Linh Ngo Van, Trung Le*. [[Paper]](https://arxiv.org/abs/2511.00066v3)
- **Learn More with Less: Uncertainty Consistency Guided Query Selection for RLVR** <2026-01-30>  
  *Hao Yi, Yulan Hu, Xin Li, Sheng Ouyang, Lizhong Ding, Yong Liu*. [[Paper]](https://arxiv.org/abs/2601.22595v1)
- **SSL: Sweet Spot Learning for Differentiated Guidance in Agentic Optimization** <2026-01-30>  
  *Jinyang Wu, Changpeng Yang, Yuhao Shen, Fangzhi Xu, Bolin Ni, Chonghua Liao, Yuchen Liu, Hongzhen Wang, Shuai Nie, Shuai Zhang, Haoran Luo, Jiaming Xu*. [[Paper]](https://arxiv.org/abs/2601.22491v1)
- **HeaPA: Difficulty-Aware Heap Sampling and On-Policy Query Augmentation for LLM Reinforcement Learning** <2026-01-30>  
  *Weiqi Wang, Xin Liu, Binxuan Huang, Hejie Cui, Rongzhi Zhang, Changlong Yu, Shuowei Jin, Jingfeng Yang, Qingyu Yin, Zhengyang Wang, Zheng Li, Yifan Gao, Priyanka Nigam, Bing Yin, Lihong Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.22448v1)
- **Prepare Reasoning Language Models for Multi-Agent Debate with Self-Debate Reinforcement Learning** <2026-01-29>  
  *Chenxi Liu, Yanshuo Chen, Ruibo Chen, Tianyi Xiong, Tong Zheng, Heng Huang*. [[Paper]](https://arxiv.org/abs/2601.22297v1)
- **ViSurf: Visual Supervised-and-Reinforcement Fine-Tuning for Large Vision-and-Language Models** <2026-01-29>  
  *Yuqi Liu, Liangyu Chen, Jiazhen Liu, Mingkang Zhu, Zhisheng Zhong, Bei Yu, Jiaya Jia*. [[Paper]](https://arxiv.org/abs/2510.10606v3)
- **Less Noise, More Voice: Reinforcement Learning for Reasoning via Instruction Purification** <2026-01-29>  
  *Yiju Guo, Tianyi Hu, Zexu Sun, Yankai Lin*. [[Paper]](https://arxiv.org/abs/2601.21244v1)
- **Do Reasoning Models Enhance Embedding Models?** <2026-01-29>  
  *Wun Yu Chan, Shaojin Chen, Huihao Jing, Kwun Hang Lau, Elton Chun-Chai Li, Zihao Wang, Haoran Li, Yangqiu Song*. [[Paper]](https://arxiv.org/abs/2601.21192v1)
- **Llama-3.1-FoundationAI-SecurityLLM-Reasoning-8B Technical Report** <2026-01-28>  
  *Zhuoran Yang, Ed Li, Jianliang He, Aman Priyanshu, Baturay Saglam, Paul Kassianik, Sajana Weerawardhena, Anu Vellore, Blaine Nelson, Neusha Javidnia, Arthur Goldblatt, Fraser Burch, Avi Zohary, Assaf Eisenman, Mahdi Sabbaghi, Supriti Vijay, Rahim Dharssi, Dhruv Kedia, Kojin Oshiba, Yaron Singer, Amin Karbasi*. [[Paper]](https://arxiv.org/abs/2601.21051v1)
- **Solver-in-the-Loop: MDP-Based Benchmarks for Self-Correction and Behavioral Rationality in Operations Research** <2026-01-28>  
  *Ruicheng Ao, David Simchi-Levi, Xinshang Wang*. [[Paper]](https://arxiv.org/abs/2601.21008v1)
- **Training Reasoning Models on Saturated Problems via Failure-Prefix Conditioning** <2026-01-28>  
  *Minwu Kim, Safal Shrestha, Keith Ross*. [[Paper]](https://arxiv.org/abs/2601.20829v1)
- **Reinforcement Learning via Self-Distillation** <2026-01-28>  
  *Jonas Hübotter, Frederike Lübeck, Lejs Behric, Anton Baumann, Marco Bagatella, Daniel Marta, Ido Hakimi, Idan Shenfeld, Thomas Kleine Buening, Carlos Guestrin, Andreas Krause*. [[Paper]](https://arxiv.org/abs/2601.20802v1)
- **P2S: Probabilistic Process Supervision for General-Domain Reasoning Question Answering** <2026-01-28>  
  *Wenlin Zhong, Chengyuan Liu, Yiquan Wu, Bovin Tan, Changlong Sun, Yi Wang, Xiaozhong Liu, Kun Kuang*. [[Paper]](https://arxiv.org/abs/2601.20649v1)
- **Harder Is Better: Boosting Mathematical Reasoning via Difficulty-Aware GRPO and Multi-Aspect Question Reformulation** <2026-01-28>  
  *Yanqi Dai, Yuxiang Ji, Xiao Zhang, Yong Wang, Xiangxiang Chu, Zhiwu Lu*. [[Paper]](https://arxiv.org/abs/2601.20614v1)
- **Ranking-aware Reinforcement Learning for Ordinal Ranking** <2026-01-28>  
  *Aiming Hao, Chen Zhu, Jiashu Zhu, Jiahong Wu, Xiangxiang Chu*. [[Paper]](https://arxiv.org/abs/2601.20585v1)
- **RubricHub: A Comprehensive and Highly Discriminative Rubric Dataset via Automated Coarse-to-Fine Generation** <2026-01-28>  
  *Sunzhu Li, Jiale Zhao, Miteto Wei, Huimin Ren, Yang Zhou, Jingwen Yang, Shunyu Liu, Kaike Zhang, Wei Chen*. [[Paper]](https://arxiv.org/abs/2601.08430v2)
- **Endogenous Reprompting: Self-Evolving Cognitive Alignment for Unified Multimodal Models** <2026-01-28>  
  *Zhenchen Tang, Songlin Yang, Zichuan Wang, Bo Peng, Yang Li, Beibei Dong, Jing Dong*. [[Paper]](https://arxiv.org/abs/2601.20305v1)
- **Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning** <2026-01-28>  
  *Jiayun Wu, Jiashuo Liu, Zhiyuan Zeng, Tianyang Zhan, Tianle Cai, Wenhao Huang*. [[Paper]](https://arxiv.org/abs/2512.19920v3)
- **Rewarding Intellectual Humility Learning When Not To Answer In Large Language Models** <2026-01-27>  
  *Abha Jha, Akanksha Mahajan, Ashwath Vaithinathan Aravindan, Praveen Saravanan, Sai Sailaja Policharla, Sonal Chaturbhuj Gehlot*. [[Paper]](https://arxiv.org/abs/2601.20126v1)
- **Coupled Variational Reinforcement Learning for Language Model General Reasoning** <2026-01-27>  
  *Xueru Wen, Jie Lou, Yanjiang Liu, Hongyu Lin, Ben He, Xianpei Han, Le Sun, Yaojie Lu, Debing Zhang*. [[Paper]](https://arxiv.org/abs/2512.12576v2)
- **DiVE-k: Differential Visual Reasoning for Fine-grained Image Recognition** <2026-01-27>  
  *Raja Kumar, Arka Sadhu, Ram Nevatia*. [[Paper]](https://arxiv.org/abs/2511.18305v2)
- **Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward** <2026-01-26>  
  *Peter Chen, Xiaopeng Li, Ziniu Li, Wotao Yin, Xi Chen, Tianyi Lin*. [[Paper]](https://arxiv.org/abs/2512.16912v3)
- **From Verifiable Dot to Reward Chain: Harnessing Verifiable Reference-based Rewards for Reinforcement Learning of Open-ended Generation** <2026-01-26>  
  *Yuxin Jiang, Yufei Wang, Qiyuan Zhang, Xingshan Zeng, Liangyou Li, Jierun Chen, Chaofan Tao, Haoli Bai, Lifeng Shang*. [[Paper]](https://arxiv.org/abs/2601.18533v1)
- **PaperSearchQA: Learning to Search and Reason over Scientific Papers with RLVR** <2026-01-26>  
  *James Burgess, Jan N. Hansen, Duo Peng, Yuhui Zhang, Alejandro Lozano, Min Woo Sun, Emma Lundberg, Serena Yeung-Levy*. [[Paper]](https://arxiv.org/abs/2601.18207v1)
- **When Sharpening Becomes Collapse: Sampling Bias and Semantic Coupling in RL with Verifiable Rewards** <2026-01-26>  
  *Mingyuan Fan, Weiguang Han, Daixin Wang, Cen Chen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2601.15609v2)
- **SeRL: Self-Play Reinforcement Learning for Large Language Models with Limited Data** <2026-01-25>  
  *Wenkai Fang, Shunyu Liu, Yang Zhou, Kongcheng Zhang, Tongya Zheng, Kaixuan Chen, Mingli Song, Dacheng Tao*. [[Paper]](https://arxiv.org/abs/2505.20347v2)
- **Not All Steps are Informative: On the Linearity of LLMs' RLVR Training** <2026-01-25>  
  *Tianle Wang, Zhongyuan Wu, Shenghao Jin, Hao Xu, Wei Chen, Ning Miao*. [[Paper]](https://arxiv.org/abs/2601.04537v2)
- **Online Difficulty Filtering for Reasoning Oriented Reinforcement Learning** <2026-01-25>  
  *Sanghwan Bae, Jiwoo Hong, Min Young Lee, Hanbyul Kim, JeongYeon Nam, Donghyun Kwak*. [[Paper]](https://arxiv.org/abs/2504.03380v2)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal** <2026-01-24>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v2)
- **VaseVQA: Multimodal Agent and Benchmark for Ancient Greek Pottery** <2026-01-24>  
  *Jinchao Ge, Tengfei Cheng, Biao Wu, Zeyu Zhang, Shiya Huang, Judith Bishop, Gillian Shepherd, Meng Fang, Ling Chen, Yang Zhao*. [[Paper]](https://arxiv.org/abs/2509.17191v2)
- **Beyond Outcome Verification: Verifiable Process Reward Models for Structured Reasoning** <2026-01-23>  
  *Massimiliano Pronesti, Anya Belz, Yufang Hou*. [[Paper]](https://arxiv.org/abs/2601.17223v1)
- **Reasoning Promotes Robustness in Theory of Mind Tasks** <2026-01-23>  
  *Ian B. de Haan, Peter van der Putten, Max van Duijn*. [[Paper]](https://arxiv.org/abs/2601.16853v1)
- **PhysProver: Advancing Automatic Theorem Proving for Physics** <2026-01-22>  
  *Hanning Zhang, Ruida Wang, Rui Pan, Wenyuan Wang, Bingxu Meng, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2601.15737v1)
- **Your Group-Relative Advantage Is Biased** <2026-01-22>  
  *Fengkai Yang, Zherui Chen, Xiaohan Wang, Xiaodong Lu, Jiajun Chai, Guojun Yin, Wei Lin, Shuai Ma, Fuzhen Zhuang, Deqing Wang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2601.08521v2)
- **Can LLM Infer Risk Information From MCP Server System Logs?** <2026-01-22>  
  *Jiayi Fu, Yuansen Zhang, Yinggui Wang*. [[Paper]](https://arxiv.org/abs/2511.05867v3)
- **DARL: Encouraging Diverse Answers for General Reasoning without Verifiers** <2026-01-21>  
  *Chongxuan Huang, Lei Lin, Xiaodong Shi, Wenping Hu, Ruiming Tang*. [[Paper]](https://arxiv.org/abs/2601.14700v1)
- **LightOnOCR: A 1B End-to-End Multilingual Vision-Language Model for State-of-the-Art OCR** <2026-01-20>  
  *Said Taghadouini, Adrien Cavaillès, Baptiste Aubertin*. [[Paper]](https://arxiv.org/abs/2601.14251v1)
- **ICPO: Illocution-Calibrated Policy Optimization for Multi-Turn Conversation** <2026-01-20>  
  *Zhebo Wang, Xiaohu Mu, Zijie Zhou, Mohan Li, Wenpeng Xing, Dezhang Kong, Meng Han*. [[Paper]](https://arxiv.org/abs/2601.15330v1)
- **Balancing Classification and Calibration Performance in Decision-Making LLMs via Calibration Aware Reinforcement Learning** <2026-01-19>  
  *Duygu Nur Yaldiz, Evangelia Spiliopoulou, Zheng Qi, Siddharth Varia, Srikanth Doss, Nikolaos Pappas*. [[Paper]](https://arxiv.org/abs/2601.13284v1)
- **Rethinking Entropy Interventions in RLVR: An Entropy Change Perspective** <2026-01-19>  
  *Zhezheng Hao, Hong Wang, Haoyang Liu, Jian Luo, Jiarui Yu, Hande Dong, Qiang Lin, Can Wang, Jiawei Chen*. [[Paper]](https://arxiv.org/abs/2510.10150v2)
- **Graph Reasoning Paradigm: Structured and Symbolic Reasoning with Topology-Aware Reinforcement Learning for Large Language Models** <2026-01-19>  
  *Runxuan Liu, Xianhao Ou, Xinyan Ma, Jiyuan Wang, Jiafeng Liang, Jiaqi Li, Tao He, Zheng Chu, Rongchuan Mu, Zekun Wang, Baoxin Wang, Dayong Wu, Ming Liu, Shijin Wang, Guoping Hu, Bing Qin*. [[Paper]](https://arxiv.org/abs/2601.12995v1)
- **Incentivizing In-depth Reasoning over Long Contexts with Process Advantage Shaping** <2026-01-18>  
  *Miao Peng, Weizhou Shen, Nuo Chen, Chenliang Li, Ming Yan, Jia Li*. [[Paper]](https://arxiv.org/abs/2601.12465v1)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-01-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v1)
- **Post-Training as Reweighting: A Stochastic View of Reasoning Trajectories in Language Models** <2026-01-17>  
  *Dake Bu, Wei Huang, Andi Han, Atsushi Nitanda, Bo Xue, Qingfu Zhang, Hau-San Wong, Taiji Suzuki*. [[Paper]](https://arxiv.org/abs/2511.07368v2)
- **AGGC: Adaptive Group Gradient Clipping for Stabilizing Large Language Model Training** <2026-01-17>  
  *Zhiyuan Li, Yuan Wu, Yi Chang*. [[Paper]](https://arxiv.org/abs/2601.11864v1)
- **Reasoning Promotes Robustness in Theory of Mind Tasks** <2026-01-23>  
  *Ian B. de Haan, Peter van der Putten, Max van Duijn*. [[Paper]](https://arxiv.org/abs/2601.16853v1)
- **PhysProver: Advancing Automatic Theorem Proving for Physics** <2026-01-22>  
  *Hanning Zhang, Ruida Wang, Rui Pan, Wenyuan Wang, Bingxu Meng, Tong Zhang*. [[Paper]](https://arxiv.org/abs/2601.15737v1)
- **Your Group-Relative Advantage Is Biased** <2026-01-22>  
  *Fengkai Yang, Zherui Chen, Xiaohan Wang, Xiaodong Lu, Jiajun Chai, Guojun Yin, Wei Lin, Shuai Ma, Fuzhen Zhuang, Deqing Wang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2601.08521v2)
- **When Sharpening Becomes Collapse: Sampling Bias and Semantic Coupling in RL with Verifiable Rewards** <2026-01-22>  
  *Mingyuan Fan, Weiguang Han, Daixin Wang, Cen Chen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2601.15609v1)
- **Can LLM Infer Risk Information From MCP Server System Logs?** <2026-01-22>  
  *Jiayi Fu, Yuansen Zhang, Yinggui Wang*. [[Paper]](https://arxiv.org/abs/2511.05867v3)
- **DARL: Encouraging Diverse Answers for General Reasoning without Verifiers** <2026-01-21>  
  *Chongxuan Huang, Lei Lin, Xiaodong Shi, Wenping Hu, Ruiming Tang*. [[Paper]](https://arxiv.org/abs/2601.14700v1)
- **LightOnOCR: A 1B End-to-End Multilingual Vision-Language Model for State-of-the-Art OCR** <2026-01-20>  
  *Said Taghadouini, Adrien Cavaillès, Baptiste Aubertin*. [[Paper]](https://arxiv.org/abs/2601.14251v1)
- **ICPO: Illocution-Calibrated Policy Optimization for Multi-Turn Conversation** <2026-01-20>  
  *Zhebo Wang, Xiaohu Mu, Zijie Zhou, Mohan Li, Wenpeng Xing, Dezhang Kong, Meng Han*. [[Paper]](https://arxiv.org/abs/2601.15330v1)
- **Balancing Classification and Calibration Performance in Decision-Making LLMs via Calibration Aware Reinforcement Learning** <2026-01-19>  
  *Duygu Nur Yaldiz, Evangelia Spiliopoulou, Zheng Qi, Siddharth Varia, Srikanth Doss, Nikolaos Pappas*. [[Paper]](https://arxiv.org/abs/2601.13284v1)
- **Rethinking Entropy Interventions in RLVR: An Entropy Change Perspective** <2026-01-19>  
  *Zhezheng Hao, Hong Wang, Haoyang Liu, Jian Luo, Jiarui Yu, Hande Dong, Qiang Lin, Can Wang, Jiawei Chen*. [[Paper]](https://arxiv.org/abs/2510.10150v2)
- **Graph Reasoning Paradigm: Structured and Symbolic Reasoning with Topology-Aware Reinforcement Learning for Large Language Models** <2026-01-19>  
  *Runxuan Liu, Xianhao Ou, Xinyan Ma, Jiyuan Wang, Jiafeng Liang, Jiaqi Li, Tao He, Zheng Chu, Rongchuan Mu, Zekun Wang, Baoxin Wang, Dayong Wu, Ming Liu, Shijin Wang, Guoping Hu, Bing Qin*. [[Paper]](https://arxiv.org/abs/2601.12995v1)
- **Incentivizing In-depth Reasoning over Long Contexts with Process Advantage Shaping** <2026-01-18>  
  *Miao Peng, Weizhou Shen, Nuo Chen, Chenliang Li, Ming Yan, Jia Li*. [[Paper]](https://arxiv.org/abs/2601.12465v1)
- **Aletheia: What Makes RLVR For Code Verifiers Tick?** <2026-01-17>  
  *Vatsal Venkatkrishna, Indraneil Paul, Iryna Gurevych*. [[Paper]](https://arxiv.org/abs/2601.12186v1)
- **Post-Training as Reweighting: A Stochastic View of Reasoning Trajectories in Language Models** <2026-01-17>  
  *Dake Bu, Wei Huang, Andi Han, Atsushi Nitanda, Bo Xue, Qingfu Zhang, Hau-San Wong, Taiji Suzuki*. [[Paper]](https://arxiv.org/abs/2511.07368v2)
- **AGGC: Adaptive Group Gradient Clipping for Stabilizing Large Language Model Training** <2026-01-17>  
  *Zhiyuan Li, Yuan Wu, Yi Chang*. [[Paper]](https://arxiv.org/abs/2601.11864v1)
- **Efficient Reinforcement Learning with Semantic and Token Entropy for LLM Reasoning** <2026-01-16>  
  *Hongye Cao, Zhixin Bai, Ziyue Peng, Boyan Wang, Tianpei Yang, Jing Huo, Yuyao Zhang, Yang Gao*. [[Paper]](https://arxiv.org/abs/2512.04359v3)
- **Spurious Rewards Paradox: Mechanistically Understanding How RLVR Activates Memorization Shortcuts in LLMs** <2026-01-16>  
  *Lecheng Yan, Ruizhe Li, Guanhua Chen, Qing Li, Jiahui Geng, Wenxi Li, Vincent Wang, Chris Lee*. [[Paper]](https://arxiv.org/abs/2601.11061v1)
- **Many Minds from One Model: Bayesian-Inspired Transformers for Population Diversity** <2026-01-15>  
  *Diji Yang, Yi Zhang*. [[Paper]](https://arxiv.org/abs/2512.25063v2)
- **Better LLM Reasoning via Dual-Play** <2026-01-15>  
  *Zhengxin Zhang, Chengyu Huang, Aochong Oliver Li, Claire Cardie*. [[Paper]](https://arxiv.org/abs/2511.11881v3)
- **Dual-Uncertainty Guided Policy Learning for Multimodal Reasoning** <2026-01-15>  
  *Rui Liu, Dian Yu, Tong Zheng, Runpeng Dai, Zongxia Li, Wenhao Yu, Zhenwen Liang, Linfeng Song, Haitao Mi, Pratap Tokekar, Dong Yu*. [[Paper]](https://arxiv.org/abs/2510.01444v2)
- **Future-as-Label: Scalable Supervision from Real-World Outcomes** <2026-01-14>  
  *Benjamin Turtel, Paul Wilczewski, Danny Franklin, Kris Skothiem*. [[Paper]](https://arxiv.org/abs/2601.06336v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-01-14>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v1)
- **Precision over Diversity: High-Precision Reward Generalizes to Robust Instruction Following** <2026-01-13>  
  *Yirong Zeng, Yufei Liu, Xiao Ding, Yutai Hou, Yuxian Wang, Haonan Song, Wu Ning, Dandan Tu, Qixun Zhang, Bibo Cai, Yuxiang He, Ting Liu*. [[Paper]](https://arxiv.org/abs/2601.04954v2)
- **JudgeRLVR: Judge First, Generate Second for Efficient Reasoning** <2026-01-13>  
  *Jiangshan Duo, Hanyu Li, Hailin Zhang, Yudong Wang, Sujian Li, Liang Zhao*. [[Paper]](https://arxiv.org/abs/2601.08468v1)
- **RubricHub: A Comprehensive and Highly Discriminative Rubric Dataset via Automated Coarse-to-Fine Generation** <2026-01-13>  
  *Sunzhu Li, Jiale Zhao, Miteto Wei, Huimin Ren, Yang Zhou, Jingwen Yang, Shunyu Liu, Kaike Zhang, Wei Chen*. [[Paper]](https://arxiv.org/abs/2601.08430v1)
- **The End of Reward Engineering: How LLMs Are Redefining Multi-Agent Coordination** <2026-01-13>  
  *Haoran Su, Yandong Sun, Congjia Yu*. [[Paper]](https://arxiv.org/abs/2601.08237v1)
- **ICPO: Intrinsic Confidence-Driven Group Relative Preference Optimization for Efficient Reinforcement Learning** <2026-01-13>  
  *Jinpeng Wang, Chao Li, Ting Ye, Mengyuan Zhang, Wei Liu, Jian Luan*. [[Paper]](https://arxiv.org/abs/2511.21005v5)
- **Beyond Single-Shot: Multi-step Tool Retrieval via Query Planning** <2026-01-12>  
  *Wei Fang, James Glass*. [[Paper]](https://arxiv.org/abs/2601.07782v1)
- **Can Reasoning Help Large Language Models Capture Human Annotator Disagreement?** <2026-01-12>  
  *Jingwei Ni, Yu Fan, Vilém Zouhar, Donya Rooein, Alexander Hoyle, Mrinmaya Sachan, Markus Leippold, Dirk Hovy, Elliott Ash*. [[Paper]](https://arxiv.org/abs/2506.19467v3)
- **SPEC-RL: Accelerating On-Policy Reinforcement Learning with Speculative Rollouts** <2026-01-12>  
  *Bingshuai Liu, Ante Wang, Zijun Min, Liang Yao, Haibo Zhang, Yang Liu, Xu Han, Peng Li, Anxiang Zeng, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2509.23232v3)
- **Reward Modeling from Natural Language Human Feedback** <2026-01-12>  
  *Zongqi Wang, Rui Wang, Yuchuan Wu, Yiyao Yu, Pinyi Zhang, Shaoning Sun, Yujiu Yang, Yongbin Li*. [[Paper]](https://arxiv.org/abs/2601.07349v1)
- **Segmental Advantage Estimation: Enhancing PPO for Long-Context LLM Training** <2026-01-12>  
  *Xue Gong, Qi Yi, Ziyuan Nan, Guanhua Huang, Kejiao Li, Yuhao Jiang, Ruibin Xiong, Zenan Xu, Jiaming Guo, Shaohui Peng, Bo Zhou*. [[Paper]](https://arxiv.org/abs/2601.07320v1)
- **ReasonTabQA: A Comprehensive Benchmark for Table Question Answering from Real World Industrial Scenarios** <2026-01-12>  
  *Changzai Pan, Jie Zhang, Kaiwen Wei, Chenshuo Pan, Yu Zhao, Jingwang Huang, Jian Yang, Zhenhe Wu, Haoyang Zeng, Xiaoyan Gu, Weichao Sun, Yanbo Zhai, Yujie Mao, Zhuoru Jiang, Jiang Zhong, Shuangyong Song, Yongxiang Li, Zhongjiang He*. [[Paper]](https://arxiv.org/abs/2601.07280v1)
- **Thinking with Deltas: Incentivizing Reinforcement Learning via Differential Visual Reasoning Policy** <2026-01-11>  
  *Shujian Gao, Yuan Wang, Jiangtao Yan, Zuxuan Wu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2601.06801v1)
- **GanitLLM: Difficulty-Aware Bengali Mathematical Reasoning through Curriculum-GRPO** <2026-01-11>  
  *Shubhashis Roy Dipta, Khairul Mahbub, Nadia Najjar*. [[Paper]](https://arxiv.org/abs/2601.06767v1)
- **Plasticity vs. Rigidity: The Impact of Low-Rank Adapters on Reasoning on a Micro-Budget** <2026-01-10>  
  *Zohaib Khan, Omer Tafveez, Zoha Hayat Bhatti*. [[Paper]](https://arxiv.org/abs/2601.06677v1)
- **Revisiting Entropy in Reinforcement Learning for Large Reasoning Models** <2026-01-10>  
  *Renren Jin, Pengzhi Gao, Yuqi Ren, Zhuowen Han, Tongxuan Zhang, Wuwei Huang, Wei Liu, Jian Luan, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2511.05993v2)
- **IIB-LPO: Latent Policy Optimization via Iterative Information Bottleneck** <2026-01-09>  
  *Huilin Deng, Hongchen Luo, Yue Zhu, Long Li, Zhuoyue Chen, Xinghao Zhao, Ming Li, Jihai Zhang, Mengchang Wang, Yang Cao, Yu Kang*. [[Paper]](https://arxiv.org/abs/2601.05870v1)
- **Shorter but not Worse: Frugal Reasoning via Easy Samples as Length Regularizers in Math RLVR** <2026-01-09>  
  *Abdelaziz Bounhar, Hadi Abdine, Evan Dufraisse, Ahmad Chamma, Amr Mohamed, Dani Bouch, Michalis Vazirgiannis, Guokan Shang*. [[Paper]](https://arxiv.org/abs/2511.01937v2)
- **From Off-Policy to On-Policy: Enhancing GUI Agents via Bi-level Expert-to-Policy Assimilation** <2026-01-09>  
  *Zezhou Wang, Ziyun Zhang, Xiaoyi Zhang, Zhuzhong Qian, Yan Lu*. [[Paper]](https://arxiv.org/abs/2601.05787v1)
- **Orchestrating Tokens and Sequences: Dynamic Hybrid Policy Optimization for RLVR** <2026-01-09>  
  *Zijun Min, Bingshuai Liu, Ante Wang, Long Zhang, Anxiang Zeng, Haibo Zhang, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2601.05607v1)
- **Learning to Extract Rational Evidence via Reinforcement Learning for Retrieval-Augmented Generation** <2026-01-09>  
  *Xinping Zhao, Shouzheng Huang, Yan Zhong, Xinshuo Hu, Meishan Zhang, Baotian Hu, Min Zhang*. [[Paper]](https://arxiv.org/abs/2507.15586v5)
- **Reinforced Efficient Reasoning via Semantically Diverse Exploration** <2026-01-08>  
  *Ziqi Zhao, Zhaochun Ren, Jiahong Zou, Liu Yang, Zhiwei Xu, Xuri Ge, Zhumin Chen, Xinyu Ma, Daiting Shi, Shuaiqiang Wang, Dawei Yin, Xin Xin*. [[Paper]](https://arxiv.org/abs/2601.05053v1)
- **Character-R1: Enhancing Role-Aware Reasoning in Role-Playing Agents via RLVR** <2026-01-08>  
  *Yihong Tang, Kehai Chen, Xuefeng Bai, Benyou Wang, Zeming Liu, Haifeng Wang, Min Zhang*. [[Paper]](https://arxiv.org/abs/2601.04611v1)
- **Not All Steps are Informative: On the Linearity of LLMs' RLVR Training** <2026-01-08>  
  *Tianle Wang, Zhongyuan Wu, Shenghao Jin, Hao Xu, Wei Chen, Ning Miao*. [[Paper]](https://arxiv.org/abs/2601.04537v1)
- **Trade-R1: Bridging Verifiable Rewards to Stochastic Environments via Process-Level Reasoning Verification** <2026-01-08>  
  *Rui Sun, Yifan Sun, Sheng Xu, Li Zhao, Jing Li, Daxin Jiang, Cheng Hua, Zuo Bai*. [[Paper]](https://arxiv.org/abs/2601.03948v2)
- **Rate or Fate? RLV$^\varepsilon$R: Reinforcement Learning with Verifiable Noisy Rewards** <2026-01-07>  
  *Ali Rad, Khashayar Filom, Darioush Keivan, Peyman Mohajerin Esfahani, Ehsan Kamalinejad*. [[Paper]](https://arxiv.org/abs/2601.04411v1)
- **Anti-Length Shift: Dynamic Outlier Truncation for Training Efficient Reasoning Models** <2026-01-07>  
  *Wei Wu, Liyi Chen, Congxi Xiao, Tianfu Wang, Qimeng Wang, Chengqiang Lu, Yan Gao, Yi Wu, Yao Hu, Hui Xiong*. [[Paper]](https://arxiv.org/abs/2601.03969v1)
- **Step Potential Advantage Estimation: Harnessing Intermediate Confidence and Correctness for Efficient Mathematical Reasoning** <2026-01-07>  
  *Fei Wu, Zhenrong Zhang, Qikai Chang, Jianshu Zhang, Quan Liu, Jun Du*. [[Paper]](https://arxiv.org/abs/2601.03823v1)
- **ETR: Outcome-Guided Elastic Trust Regions for Policy Optimization** <2026-01-07>  
  *Shijie Zhang, Kevin Zhang, Zheyuan Gu, Xiang Guo, Rujun Guo, Shaoyu Liu, Guanjun Jiang, Xiaozhao Wang*. [[Paper]](https://arxiv.org/abs/2601.03723v1)
- **Efficient Reinforcement Learning with Semantic and Token Entropy for LLM Reasoning** <2026-01-16>  
  *Hongye Cao, Zhixin Bai, Ziyue Peng, Boyan Wang, Tianpei Yang, Jing Huo, Yuyao Zhang, Yang Gao*. [[Paper]](https://arxiv.org/abs/2512.04359v3)
- **Spurious Rewards Paradox: Mechanistically Understanding How RLVR Activates Memorization Shortcuts in LLMs** <2026-01-16>  
  *Lecheng Yan, Ruizhe Li, Guanhua Chen, Qing Li, Jiahui Geng, Wenxi Li, Vincent Wang, Chris Lee*. [[Paper]](https://arxiv.org/abs/2601.11061v1)
- **Many Minds from One Model: Bayesian-Inspired Transformers for Population Diversity** <2026-01-15>  
  *Diji Yang, Yi Zhang*. [[Paper]](https://arxiv.org/abs/2512.25063v2)
- **Better LLM Reasoning via Dual-Play** <2026-01-15>  
  *Zhengxin Zhang, Chengyu Huang, Aochong Oliver Li, Claire Cardie*. [[Paper]](https://arxiv.org/abs/2511.11881v3)
- **Dual-Uncertainty Guided Policy Learning for Multimodal Reasoning** <2026-01-15>  
  *Rui Liu, Dian Yu, Tong Zheng, Runpeng Dai, Zongxia Li, Wenhao Yu, Zhenwen Liang, Linfeng Song, Haitao Mi, Pratap Tokekar, Dong Yu*. [[Paper]](https://arxiv.org/abs/2510.01444v2)
- **Future-as-Label: Scalable Supervision from Real-World Outcomes** <2026-01-14>  
  *Benjamin Turtel, Paul Wilczewski, Danny Franklin, Kris Skothiem*. [[Paper]](https://arxiv.org/abs/2601.06336v2)
- **GeoRA: Geometry-Aware Low-Rank Adaptation for RLVR** <2026-01-14>  
  *Jiaying Zhang, Lei Shi, Jiguo Li, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing He*. [[Paper]](https://arxiv.org/abs/2601.09361v1)
- **Precision over Diversity: High-Precision Reward Generalizes to Robust Instruction Following** <2026-01-13>  
  *Yirong Zeng, Yufei Liu, Xiao Ding, Yutai Hou, Yuxian Wang, Haonan Song, Wu Ning, Dandan Tu, Qixun Zhang, Bibo Cai, Yuxiang He, Ting Liu*. [[Paper]](https://arxiv.org/abs/2601.04954v2)
- **Your Group-Relative Advantage Is Biased** <2026-01-13>  
  *Fengkai Yang, Zherui Chen, Xiaohan Wang, Xiaodong Lu, Jiajun Chai, Guojun Yin, Wei Lin, Shuai Ma, Fuzhen Zhuang, Deqing Wang, Yaodong Yang, Jianxin Li, Yikun Ban*. [[Paper]](https://arxiv.org/abs/2601.08521v1)
- **JudgeRLVR: Judge First, Generate Second for Efficient Reasoning** <2026-01-13>  
  *Jiangshan Duo, Hanyu Li, Hailin Zhang, Yudong Wang, Sujian Li, Liang Zhao*. [[Paper]](https://arxiv.org/abs/2601.08468v1)
- **RubricHub: A Comprehensive and Highly Discriminative Rubric Dataset via Automated Coarse-to-Fine Generation** <2026-01-13>  
  *Sunzhu Li, Jiale Zhao, Miteto Wei, Huimin Ren, Yang Zhou, Jingwen Yang, Shunyu Liu, Kaike Zhang, Wei Chen*. [[Paper]](https://arxiv.org/abs/2601.08430v1)
- **The End of Reward Engineering: How LLMs Are Redefining Multi-Agent Coordination** <2026-01-13>  
  *Haoran Su, Yandong Sun, Congjia Yu*. [[Paper]](https://arxiv.org/abs/2601.08237v1)
- **ICPO: Intrinsic Confidence-Driven Group Relative Preference Optimization for Efficient Reinforcement Learning** <2026-01-13>  
  *Jinpeng Wang, Chao Li, Ting Ye, Mengyuan Zhang, Wei Liu, Jian Luan*. [[Paper]](https://arxiv.org/abs/2511.21005v5)
- **Beyond Single-Shot: Multi-step Tool Retrieval via Query Planning** <2026-01-12>  
  *Wei Fang, James Glass*. [[Paper]](https://arxiv.org/abs/2601.07782v1)
- **Can Reasoning Help Large Language Models Capture Human Annotator Disagreement?** <2026-01-12>  
  *Jingwei Ni, Yu Fan, Vilém Zouhar, Donya Rooein, Alexander Hoyle, Mrinmaya Sachan, Markus Leippold, Dirk Hovy, Elliott Ash*. [[Paper]](https://arxiv.org/abs/2506.19467v3)
- **SPEC-RL: Accelerating On-Policy Reinforcement Learning with Speculative Rollouts** <2026-01-12>  
  *Bingshuai Liu, Ante Wang, Zijun Min, Liang Yao, Haibo Zhang, Yang Liu, Xu Han, Peng Li, Anxiang Zeng, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2509.23232v3)
- **Reward Modeling from Natural Language Human Feedback** <2026-01-12>  
  *Zongqi Wang, Rui Wang, Yuchuan Wu, Yiyao Yu, Pinyi Zhang, Shaoning Sun, Yujiu Yang, Yongbin Li*. [[Paper]](https://arxiv.org/abs/2601.07349v1)
- **Segmental Advantage Estimation: Enhancing PPO for Long-Context LLM Training** <2026-01-12>  
  *Xue Gong, Qi Yi, Ziyuan Nan, Guanhua Huang, Kejiao Li, Yuhao Jiang, Ruibin Xiong, Zenan Xu, Jiaming Guo, Shaohui Peng, Bo Zhou*. [[Paper]](https://arxiv.org/abs/2601.07320v1)
- **ReasonTabQA: A Comprehensive Benchmark for Table Question Answering from Real World Industrial Scenarios** <2026-01-12>  
  *Changzai Pan, Jie Zhang, Kaiwen Wei, Chenshuo Pan, Yu Zhao, Jingwang Huang, Jian Yang, Zhenhe Wu, Haoyang Zeng, Xiaoyan Gu, Weichao Sun, Yanbo Zhai, Yujie Mao, Zhuoru Jiang, Jiang Zhong, Shuangyong Song, Yongxiang Li, Zhongjiang He*. [[Paper]](https://arxiv.org/abs/2601.07280v1)
- **Thinking with Deltas: Incentivizing Reinforcement Learning via Differential Visual Reasoning Policy** <2026-01-11>  
  *Shujian Gao, Yuan Wang, Jiangtao Yan, Zuxuan Wu, Yu-Gang Jiang*. [[Paper]](https://arxiv.org/abs/2601.06801v1)
- **GanitLLM: Difficulty-Aware Bengali Mathematical Reasoning through Curriculum-GRPO** <2026-01-11>  
  *Shubhashis Roy Dipta, Khairul Mahbub, Nadia Najjar*. [[Paper]](https://arxiv.org/abs/2601.06767v1)
- **Plasticity vs. Rigidity: The Impact of Low-Rank Adapters on Reasoning on a Micro-Budget** <2026-01-10>  
  *Zohaib Khan, Omer Tafveez, Zoha Hayat Bhatti*. [[Paper]](https://arxiv.org/abs/2601.06677v1)
- **Revisiting Entropy in Reinforcement Learning for Large Reasoning Models** <2026-01-10>  
  *Renren Jin, Pengzhi Gao, Yuqi Ren, Zhuowen Han, Tongxuan Zhang, Wuwei Huang, Wei Liu, Jian Luan, Deyi Xiong*. [[Paper]](https://arxiv.org/abs/2511.05993v2)
- **IIB-LPO: Latent Policy Optimization via Iterative Information Bottleneck** <2026-01-09>  
  *Huilin Deng, Hongchen Luo, Yue Zhu, Long Li, Zhuoyue Chen, Xinghao Zhao, Ming Li, Jihai Zhang, Mengchang Wang, Yang Cao, Yu Kang*. [[Paper]](https://arxiv.org/abs/2601.05870v1)
- **Shorter but not Worse: Frugal Reasoning via Easy Samples as Length Regularizers in Math RLVR** <2026-01-09>  
  *Abdelaziz Bounhar, Hadi Abdine, Evan Dufraisse, Ahmad Chamma, Amr Mohamed, Dani Bouch, Michalis Vazirgiannis, Guokan Shang*. [[Paper]](https://arxiv.org/abs/2511.01937v2)
- **From Off-Policy to On-Policy: Enhancing GUI Agents via Bi-level Expert-to-Policy Assimilation** <2026-01-09>  
  *Zezhou Wang, Ziyun Zhang, Xiaoyi Zhang, Zhuzhong Qian, Yan Lu*. [[Paper]](https://arxiv.org/abs/2601.05787v1)
- **Orchestrating Tokens and Sequences: Dynamic Hybrid Policy Optimization for RLVR** <2026-01-09>  
  *Zijun Min, Bingshuai Liu, Ante Wang, Long Zhang, Anxiang Zeng, Haibo Zhang, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2601.05607v1)
- **Learning to Extract Rational Evidence via Reinforcement Learning for Retrieval-Augmented Generation** <2026-01-09>  
  *Xinping Zhao, Shouzheng Huang, Yan Zhong, Xinshuo Hu, Meishan Zhang, Baotian Hu, Min Zhang*. [[Paper]](https://arxiv.org/abs/2507.15586v5)
- **Reinforced Efficient Reasoning via Semantically Diverse Exploration** <2026-01-08>  
  *Ziqi Zhao, Zhaochun Ren, Jiahong Zou, Liu Yang, Zhiwei Xu, Xuri Ge, Zhumin Chen, Xinyu Ma, Daiting Shi, Shuaiqiang Wang, Dawei Yin, Xin Xin*. [[Paper]](https://arxiv.org/abs/2601.05053v1)
- **Character-R1: Enhancing Role-Aware Reasoning in Role-Playing Agents via RLVR** <2026-01-08>  
  *Yihong Tang, Kehai Chen, Xuefeng Bai, Benyou Wang, Zeming Liu, Haifeng Wang, Min Zhang*. [[Paper]](https://arxiv.org/abs/2601.04611v1)
- **Not All Steps are Informative: On the Linearity of LLMs' RLVR Training** <2026-01-08>  
  *Tianle Wang, Zhongyuan Wu, Shenghao Jin, Hao Xu, Wei Chen, Ning Miao*. [[Paper]](https://arxiv.org/abs/2601.04537v1)
- **Trade-R1: Bridging Verifiable Rewards to Stochastic Environments via Process-Level Reasoning Verification** <2026-01-08>  
  *Rui Sun, Yifan Sun, Sheng Xu, Li Zhao, Jing Li, Daxin Jiang, Cheng Hua, Zuo Bai*. [[Paper]](https://arxiv.org/abs/2601.03948v2)
- **Rate or Fate? RLV$^\varepsilon$R: Reinforcement Learning with Verifiable Noisy Rewards** <2026-01-07>  
  *Ali Rad, Khashayar Filom, Darioush Keivan, Peyman Mohajerin Esfahani, Ehsan Kamalinejad*. [[Paper]](https://arxiv.org/abs/2601.04411v1)
- **Anti-Length Shift: Dynamic Outlier Truncation for Training Efficient Reasoning Models** <2026-01-07>  
  *Wei Wu, Liyi Chen, Congxi Xiao, Tianfu Wang, Qimeng Wang, Chengqiang Lu, Yan Gao, Yi Wu, Yao Hu, Hui Xiong*. [[Paper]](https://arxiv.org/abs/2601.03969v1)
- **Step Potential Advantage Estimation: Harnessing Intermediate Confidence and Correctness for Efficient Mathematical Reasoning** <2026-01-07>  
  *Fei Wu, Zhenrong Zhang, Qikai Chang, Jianshu Zhang, Quan Liu, Jun Du*. [[Paper]](https://arxiv.org/abs/2601.03823v1)
- **ETR: Outcome-Guided Elastic Trust Regions for Policy Optimization** <2026-01-07>  
  *Shijie Zhang, Kevin Zhang, Zheyuan Gu, Xiang Guo, Rujun Guo, Shaoyu Liu, Guanjun Jiang, Xiaozhao Wang*. [[Paper]](https://arxiv.org/abs/2601.03723v1)
- **Think Outside the Policy: In-Context Steered Policy Optimization** <2026-01-07>  
  *Hsiu-Yuan Huang, Chenming Tang, Weijie Liu, Clive Bai, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2510.26519v2)
- **DeepSearch: Overcome the Bottleneck of Reinforcement Learning with Verifiable Rewards via Monte Carlo Tree Search** <2026-01-07>  
  *Fang Wu, Weihao Xuan, Heli Qi, Ximing Lu, Aaron Tu, Li Erran Li, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2509.25454v3)
- **The Invisible Leash: Why RLVR May or May Not Escape Its Origin** <2026-01-07>  
  *Fang Wu, Weihao Xuan, Ximing Lu, Mingjie Liu, Yi Dong, Zaid Harchaoui, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2507.14843v3)
- **UltraLogic: Enhancing LLM Reasoning through Large-Scale Data Synthesis and Bipolar Float Reward** <2026-01-06>  
  *Yile Liu, Yixian Liu, Zongwei Li, Yufei Huang, Xinhua Feng, Zhichao Hu, Jinglu Hu, Jianfeng Yan, Fengzong Lian, Yuhong Liu*. [[Paper]](https://arxiv.org/abs/2601.03205v1)
- **Do Not Step Into the Same River Twice: Learning to Reason from Trial and Error** <2026-01-06>  
  *Chenming Tang, Hsiu-Yuan Huang, Weijie Liu, Clive Bai, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2510.26109v3)
- **Evaluating Parameter Efficient Methods for RLVR** <2025-12-30>  
  *Qingyu Yin, Yulun Wu, Zhennan Shen, Sunbowen Li, Zhilin Wang, Yanshu Li, Chak Tou Leong, Jiale Kang, Jinjin Gu*. [[Paper]](https://arxiv.org/abs/2512.23165v2)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2025-12-30>  
  *Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v2)
- **Audited Skill-Graph Self-Improvement for Agentic LLMs via Verifiable Rewards, Experience Synthesis, and Continual Memory** <2025-12-28>  
  *Ken Huang, Jerry Huang*. [[Paper]](https://arxiv.org/abs/2512.23760v1)
- **No Prompt Left Behind: Exploiting Zero-Variance Prompts in LLM Reinforcement Learning via Entropy-Guided Advantage Shaping** <2025-12-27>  
  *Thanh-Long V. Le, Myeongho Jeon, Kim Vu, Viet Lai, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2509.21880v2)
- **Search Self-play: Pushing the Frontier of Agent Capability without Supervision** <2025-12-26>  
  *Hongliang Lu, Yuhang Wen, Pengyu Cheng, Ruijin Ding, Jiaqi Guo, Haotian Xu, Chutian Wang, Haonan Chen, Xiaoxi Jiang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2510.18821v2)
- **StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs through Knowledge-Reasoning Fusion** <2025-12-26>  
  *Yutong Wu, Di Huang, Ruosi Wan, Yue Peng, Shijie Shang, Chenrui Cao, Lei Qi, Rui Zhang, Zidong Du, Jie Yan, Xing Hu*. [[Paper]](https://arxiv.org/abs/2508.04440v3)
- **AnesSuite: A Comprehensive Benchmark and Dataset Suite for Anesthesiology Reasoning in LLMs** <2025-12-25>  
  *Xiang Feng, Wentao Jiang, Zengmao Wang, Yong Luo, Pingbo Xu, Baosheng Yu, Hua Jin, Bo Du, Jing Zhang*. [[Paper]](https://arxiv.org/abs/2504.02404v3)
- **Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards** <2025-12-25>  
  *Xinyu Tang, Yuliang Zhan, Zhixun Li, Wayne Xin Zhao, Zhenduo Zhang, Zujie Wen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2512.21625v1)
- **Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning** <2025-12-25>  
  *Jiayun Wu, Jiashuo Liu, Zhiyuan Zeng, Tianyang Zhan, Tianle Cai, Wenhao Huang*. [[Paper]](https://arxiv.org/abs/2512.19920v2)
- **IIB-LPO: Latent Policy Optimization via Iterative Information Bottleneck** <2026-01-09>  
  *Huilin Deng, Hongchen Luo, Yue Zhu, Long Li, Zhuoyue Chen, Xinghao Zhao, Ming Li, Jihai Zhang, Mengchang Wang, Yang Cao, Yu Kang*. [[Paper]](https://arxiv.org/abs/2601.05870v1)
- **Shorter but not Worse: Frugal Reasoning via Easy Samples as Length Regularizers in Math RLVR** <2026-01-09>  
  *Abdelaziz Bounhar, Hadi Abdine, Evan Dufraisse, Ahmad Chamma, Amr Mohamed, Dani Bouch, Michalis Vazirgiannis, Guokan Shang*. [[Paper]](https://arxiv.org/abs/2511.01937v2)
- **From Off-Policy to On-Policy: Enhancing GUI Agents via Bi-level Expert-to-Policy Assimilation** <2026-01-09>  
  *Zezhou Wang, Ziyun Zhang, Xiaoyi Zhang, Zhuzhong Qian, Yan Lu*. [[Paper]](https://arxiv.org/abs/2601.05787v1)
- **SPEC-RL: Accelerating On-Policy Reinforcement Learning via Speculative Rollouts** <2026-01-09>  
  *Bingshuai Liu, Ante Wang, Zijun Min, Liang Yao, Haibo Zhang, Yang Liu, Anxiang Zeng, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2509.23232v2)
- **Orchestrating Tokens and Sequences: Dynamic Hybrid Policy Optimization for RLVR** <2026-01-09>  
  *Zijun Min, Bingshuai Liu, Ante Wang, Long Zhang, Anxiang Zeng, Haibo Zhang, Jinsong Su*. [[Paper]](https://arxiv.org/abs/2601.05607v1)
- **Learning to Extract Rational Evidence via Reinforcement Learning for Retrieval-Augmented Generation** <2026-01-09>  
  *Xinping Zhao, Shouzheng Huang, Yan Zhong, Xinshuo Hu, Meishan Zhang, Baotian Hu, Min Zhang*. [[Paper]](https://arxiv.org/abs/2507.15586v5)
- **Reinforced Efficient Reasoning via Semantically Diverse Exploration** <2026-01-08>  
  *Ziqi Zhao, Zhaochun Ren, Jiahong Zou, Liu Yang, Zhiwei Xu, Xuri Ge, Zhumin Chen, Xinyu Ma, Daiting Shi, Shuaiqiang Wang, Dawei Yin, Xin Xin*. [[Paper]](https://arxiv.org/abs/2601.05053v1)
- **Precision over Diversity: High-Precision Reward Generalizes to Robust Instruction Following** <2026-01-08>  
  *Yirong Zeng, Yufei Liu, Xiao Ding, Yutai Hou, Yuxian Wang, Haonan Song, Wu Ning, Dandan Tu, Qixun Zhang, Bibo Cai, Yuxiang He, Ting Liu*. [[Paper]](https://arxiv.org/abs/2601.04954v1)
- **Character-R1: Enhancing Role-Aware Reasoning in Role-Playing Agents via RLVR** <2026-01-08>  
  *Yihong Tang, Kehai Chen, Xuefeng Bai, Benyou Wang, Zeming Liu, Haifeng Wang, Min Zhang*. [[Paper]](https://arxiv.org/abs/2601.04611v1)
- **Not All Steps are Informative: On the Linearity of LLMs' RLVR Training** <2026-01-08>  
  *Tianle Wang, Zhongyuan Wu, Shenghao Jin, Hao Xu, Wei Chen, Ning Miao*. [[Paper]](https://arxiv.org/abs/2601.04537v1)
- **Trade-R1: Bridging Verifiable Rewards to Stochastic Environments via Process-Level Reasoning Verification** <2026-01-08>  
  *Rui Sun, Yifan Sun, Sheng Xu, Li Zhao, Jing Li, Daxin Jiang, Cheng Hua, Zuo Bai*. [[Paper]](https://arxiv.org/abs/2601.03948v2)
- **Rate or Fate? RLV$^\varepsilon$R: Reinforcement Learning with Verifiable Noisy Rewards** <2026-01-07>  
  *Ali Rad, Khashayar Filom, Darioush Keivan, Peyman Mohajerin Esfahani, Ehsan Kamalinejad*. [[Paper]](https://arxiv.org/abs/2601.04411v1)
- **Anti-Length Shift: Dynamic Outlier Truncation for Training Efficient Reasoning Models** <2026-01-07>  
  *Wei Wu, Liyi Chen, Congxi Xiao, Tianfu Wang, Qimeng Wang, Chengqiang Lu, Yan Gao, Yi Wu, Yao Hu, Hui Xiong*. [[Paper]](https://arxiv.org/abs/2601.03969v1)
- **Step Potential Advantage Estimation: Harnessing Intermediate Confidence and Correctness for Efficient Mathematical Reasoning** <2026-01-07>  
  *Fei Wu, Zhenrong Zhang, Qikai Chang, Jianshu Zhang, Quan Liu, Jun Du*. [[Paper]](https://arxiv.org/abs/2601.03823v1)
- **ETR: Outcome-Guided Elastic Trust Regions for Policy Optimization** <2026-01-07>  
  *Shijie Zhang, Kevin Zhang, Zheyuan Gu, Xiang Guo, Rujun Guo, Shaoyu Liu, Guanjun Jiang, Xiaozhao Wang*. [[Paper]](https://arxiv.org/abs/2601.03723v1)
- **Think Outside the Policy: In-Context Steered Policy Optimization** <2026-01-07>  
  *Hsiu-Yuan Huang, Chenming Tang, Weijie Liu, Clive Bai, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2510.26519v2)
- **DeepSearch: Overcome the Bottleneck of Reinforcement Learning with Verifiable Rewards via Monte Carlo Tree Search** <2026-01-07>  
  *Fang Wu, Weihao Xuan, Heli Qi, Ximing Lu, Aaron Tu, Li Erran Li, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2509.25454v3)
- **The Invisible Leash: Why RLVR May or May Not Escape Its Origin** <2026-01-07>  
  *Fang Wu, Weihao Xuan, Ximing Lu, Mingjie Liu, Yi Dong, Zaid Harchaoui, Yejin Choi*. [[Paper]](https://arxiv.org/abs/2507.14843v3)
- **UltraLogic: Enhancing LLM Reasoning through Large-Scale Data Synthesis and Bipolar Float Reward** <2026-01-06>  
  *Yile Liu, Yixian Liu, Zongwei Li, Yufei Huang, Xinhua Feng, Zhichao Hu, Jinglu Hu, Jianfeng Yan, Fengzong Lian, Yuhong Liu*. [[Paper]](https://arxiv.org/abs/2601.03205v1)
- **Do Not Step Into the Same River Twice: Learning to Reason from Trial and Error** <2026-01-06>  
  *Chenming Tang, Hsiu-Yuan Huang, Weijie Liu, Clive Bai, Saiyong Yang, Yunfang Wu*. [[Paper]](https://arxiv.org/abs/2510.26109v3)
- **Many Minds from One Model: Bayesian Transformers for Population Intelligence** <2025-12-31>  
  *Diji Yang, Yi Zhang*. [[Paper]](https://arxiv.org/abs/2512.25063v1)
- **Evaluating Parameter Efficient Methods for RLVR** <2025-12-30>  
  *Qingyu Yin, Yulun Wu, Zhennan Shen, Sunbowen Li, Zhilin Wang, Yanshu Li, Chak Tou Leong, Jiale Kang, Jinjin Gu*. [[Paper]](https://arxiv.org/abs/2512.23165v2)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2025-12-30>  
  *Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v2)
- **Audited Skill-Graph Self-Improvement for Agentic LLMs via Verifiable Rewards, Experience Synthesis, and Continual Memory** <2025-12-28>  
  *Ken Huang, Jerry Huang*. [[Paper]](https://arxiv.org/abs/2512.23760v1)
- **No Prompt Left Behind: Exploiting Zero-Variance Prompts in LLM Reinforcement Learning via Entropy-Guided Advantage Shaping** <2025-12-27>  
  *Thanh-Long V. Le, Myeongho Jeon, Kim Vu, Viet Lai, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2509.21880v2)
- **Search Self-play: Pushing the Frontier of Agent Capability without Supervision** <2025-12-26>  
  *Hongliang Lu, Yuhang Wen, Pengyu Cheng, Ruijin Ding, Jiaqi Guo, Haotian Xu, Chutian Wang, Haonan Chen, Xiaoxi Jiang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2510.18821v2)
- **StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs through Knowledge-Reasoning Fusion** <2025-12-26>  
  *Yutong Wu, Di Huang, Ruosi Wan, Yue Peng, Shijie Shang, Chenrui Cao, Lei Qi, Rui Zhang, Zidong Du, Jie Yan, Xing Hu*. [[Paper]](https://arxiv.org/abs/2508.04440v3)
- **AnesSuite: A Comprehensive Benchmark and Dataset Suite for Anesthesiology Reasoning in LLMs** <2025-12-25>  
  *Xiang Feng, Wentao Jiang, Zengmao Wang, Yong Luo, Pingbo Xu, Baosheng Yu, Hua Jin, Bo Du, Jing Zhang*. [[Paper]](https://arxiv.org/abs/2504.02404v3)
- **Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards** <2025-12-25>  
  *Xinyu Tang, Yuliang Zhan, Zhixun Li, Wayne Xin Zhao, Zhenduo Zhang, Zujie Wen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2512.21625v1)
- **Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning** <2025-12-25>  
  *Jiayun Wu, Jiashuo Liu, Zhiyuan Zeng, Tianyang Zhan, Tianle Cai, Wenhao Huang*. [[Paper]](https://arxiv.org/abs/2512.19920v2)
- **dUltra: Ultra-Fast Diffusion Language Models via Reinforcement Learning** <2025-12-24>  
  *Shirui Chen, Jiantao Jiao, Lillian J. Ratliff, Banghua Zhu*. [[Paper]](https://arxiv.org/abs/2512.21446v1)
- **SSL4RL: Revisiting Self-supervised Learning as Intrinsic Reward for Visual-Language Reasoning** <2025-12-24>  
  *Xiaojun Guo, Runyu Zhou, Yifei Wang, Qi Zhang, Chenheng Zhang, Stefanie Jegelka, Xiaohan Wang, Jiajun Chai, Guojun Yin, Wei Lin, Yisen Wang*. [[Paper]](https://arxiv.org/abs/2510.16416v3)
- **Reinforcement Learning with Verifiable yet Noisy Rewards under Imperfect Verifiers** <2025-12-24>  
  *Xin-Qiang Cai, Wei Wang, Feng Liu, Tongliang Liu, Gang Niu, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2510.00915v3)
- **Thinking-Free Policy Initialization Makes Distilled Reasoning Models More Effective and Efficient Reasoners** <2025-12-24>  
  *Xin Xu, Cliveb AI, Kai Yang, Tianhao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2509.26226v2)
- **The Silent Scholar Problem: A Probabilistic Framework for Breaking Epistemic Asymmetry in LLM Agents** <2025-12-24>  
  *Zan-Kai Chong, Hiroyuki Ohsaki, Bryan Ng*. [[Paper]](https://arxiv.org/abs/2512.20884v1)
- **Generalization of RLVR Using Causal Reasoning as a Testbed** <2025-12-23>  
  *Brian Lu, Hongyu Zhao, Shuo Sun, Hao Peng, Rui Ding, Hongyuan Mei*. [[Paper]](https://arxiv.org/abs/2512.20760v1)
- **Reinforcement Learning for Large Model: A Survey** <2025-12-23>  
  *Weijia Wu, Chen Gao, Joya Chen, Kevin Qinghong Lin, Qingwei Meng, Yiming Zhang, Yuke Qiu, Hong Zhou, Mike Zheng Shou*. [[Paper]](https://arxiv.org/abs/2508.08189v3)
- **Scaling Reinforcement Learning for Content Moderation with Large Language Models** <2025-12-23>  
  *Hamed Firooz, Rui Liu, Yuchen Lu, Zhenyu Hou, Fangzhou Xiong, Xiaoyang Zhang, Changshu Jian, Zhicheng Zhu, Jiayuan Ma, Jacob Tao, Chaitali Gupta, Xiaochang Peng, Shike Mei, Hang Cui, Yang Qin, Shuo Tang, Jason Gaedtke, Arpit Mittal*. [[Paper]](https://arxiv.org/abs/2512.20061v1)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal** <2025-12-22>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v1)
- **SPELL: Self-Play Reinforcement Learning for evolving Long-Context Language Models** <2025-12-22>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v2)
- **Solver-Informed RL: Grounding Large Language Models for Authentic Optimization Modeling** <2025-12-22>  
  *Yitian Chen, Jingfan Xia, Siyu Shao, Dongdong Ge, Yinyu Ye*. [[Paper]](https://arxiv.org/abs/2505.11792v3)
- **Sharpness-Controlled Group Relative Policy Optimization with Token-Level Probability Shaping** <2025-12-22>  
  *Tue Le, Nghi D. Q. Bui, Linh Ngo Van, Trung Le*. [[Paper]](https://arxiv.org/abs/2511.00066v2)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2025-12-21>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v1)
- **Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward** <2025-12-21>  
  *Peter Chen, Xiaopeng Li, Ziniu Li, Wotao Yin, Xi Chen, Tianyi Lin*. [[Paper]](https://arxiv.org/abs/2512.16912v2)
- **A Theoretical Lens for RL-Tuned Language Models via Energy-Based Models** <2025-12-21>  
  *Zhiquan Tan, Yinrong Hong*. [[Paper]](https://arxiv.org/abs/2512.18730v1)
- **PLaID++: A Preference Aligned Language Model for Targeted Inorganic Materials Design** <2025-12-21>  
  *Andy Xu, Rohan Desai, Larry Wang, Gabriel Hope, Ethan Ritz*. [[Paper]](https://arxiv.org/abs/2509.07150v3)
- **Stable and Efficient Single-Rollout RL for Multimodal Reasoning** <2025-12-20>  
  *Rui Liu, Dian Yu, Lei Ke, Haolin Liu, Yujun Zhou, Zhenwen Liang, Haitao Mi, Pratap Tokekar, Dong Yu*. [[Paper]](https://arxiv.org/abs/2512.18215v1)
- **AdaTooler-V: Adaptive Tool-Use for Images and Videos** <2025-12-19>  
  *Chaoyang Wang, Kaituo Feng, Dongyang Chen, Zhongyu Wang, Zhixun Li, Sicheng Gao, Meng Meng, Xu Zhou, Manyuan Zhang, Yuzhang Shang, Xiangyu Yue*. [[Paper]](https://arxiv.org/abs/2512.16918v2)
- **MEML-GRPO: Heterogeneous Multi-Expert Mutual Learning for RLVR Advancement** <2025-12-18>  
  *Weitao Jia, Jinghui Lu, Haiyang Yu, Siqi Wang, Guozhi Tang, An-Lan Wang, Weijie Yin, Dingkang Yang, Yuxiang Nie, Bin Shan, Hao Feng, Irene Li, Kun Yang, Han Wang, Jingqun Tang, Teng Fu, Changhong Jin, Chao Feng, Xiaohui Lv, Can Huang*. [[Paper]](https://arxiv.org/abs/2508.09670v2)
- **Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning** <2025-12-18>  
  *Weiqin Wang, Yile Wang, Kehao Chen, Hui Huang*. [[Paper]](https://arxiv.org/abs/2512.15146v2)
- **Many Minds from One Model: Bayesian Transformers for Population Intelligence** <2025-12-31>  
  *Diji Yang, Yi Zhang*. [[Paper]](https://arxiv.org/abs/2512.25063v1)
- **Evaluating Parameter Efficient Methods for RLVR** <2025-12-30>  
  *Qingyu Yin, Yulun Wu, Zhennan Shen, Sunbowen Li, Zhilin Wang, Yanshu Li, Chak Tou Leong, Jiale Kang, Jinjin Gu*. [[Paper]](https://arxiv.org/abs/2512.23165v2)
- **OpenSIR: Open-Ended Self-Improving Reasoner** <2025-12-30>  
  *Wai-Chung Kwan, Joshua Ong Jun Leang, Pavlos Vougiouklis, Jeff Z. Pan, Marco Valentino, Pasquale Minervini*. [[Paper]](https://arxiv.org/abs/2511.00602v2)
- **Audited Skill-Graph Self-Improvement for Agentic LLMs via Verifiable Rewards, Experience Synthesis, and Continual Memory** <2025-12-28>  
  *Ken Huang, Jerry Huang*. [[Paper]](https://arxiv.org/abs/2512.23760v1)
- **No Prompt Left Behind: Exploiting Zero-Variance Prompts in LLM Reinforcement Learning via Entropy-Guided Advantage Shaping** <2025-12-27>  
  *Thanh-Long V. Le, Myeongho Jeon, Kim Vu, Viet Lai, Eunho Yang*. [[Paper]](https://arxiv.org/abs/2509.21880v2)
- **Search Self-play: Pushing the Frontier of Agent Capability without Supervision** <2025-12-26>  
  *Hongliang Lu, Yuhang Wen, Pengyu Cheng, Ruijin Ding, Jiaqi Guo, Haotian Xu, Chutian Wang, Haonan Chen, Xiaoxi Jiang, Guanjun Jiang*. [[Paper]](https://arxiv.org/abs/2510.18821v2)
- **StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs through Knowledge-Reasoning Fusion** <2025-12-26>  
  *Yutong Wu, Di Huang, Ruosi Wan, Yue Peng, Shijie Shang, Chenrui Cao, Lei Qi, Rui Zhang, Zidong Du, Jie Yan, Xing Hu*. [[Paper]](https://arxiv.org/abs/2508.04440v3)
- **AnesSuite: A Comprehensive Benchmark and Dataset Suite for Anesthesiology Reasoning in LLMs** <2025-12-25>  
  *Xiang Feng, Wentao Jiang, Zengmao Wang, Yong Luo, Pingbo Xu, Baosheng Yu, Hua Jin, Bo Du, Jing Zhang*. [[Paper]](https://arxiv.org/abs/2504.02404v3)
- **Rethinking Sample Polarity in Reinforcement Learning with Verifiable Rewards** <2025-12-25>  
  *Xinyu Tang, Yuliang Zhan, Zhixun Li, Wayne Xin Zhao, Zhenduo Zhang, Zujie Wen, Zhiqiang Zhang, Jun Zhou*. [[Paper]](https://arxiv.org/abs/2512.21625v1)
- **Mitigating LLM Hallucination via Behaviorally Calibrated Reinforcement Learning** <2025-12-25>  
  *Jiayun Wu, Jiashuo Liu, Zhiyuan Zeng, Tianyang Zhan, Tianle Cai, Wenhao Huang*. [[Paper]](https://arxiv.org/abs/2512.19920v2)
- **dUltra: Ultra-Fast Diffusion Language Models via Reinforcement Learning** <2025-12-24>  
  *Shirui Chen, Jiantao Jiao, Lillian J. Ratliff, Banghua Zhu*. [[Paper]](https://arxiv.org/abs/2512.21446v1)
- **SSL4RL: Revisiting Self-supervised Learning as Intrinsic Reward for Visual-Language Reasoning** <2025-12-24>  
  *Xiaojun Guo, Runyu Zhou, Yifei Wang, Qi Zhang, Chenheng Zhang, Stefanie Jegelka, Xiaohan Wang, Jiajun Chai, Guojun Yin, Wei Lin, Yisen Wang*. [[Paper]](https://arxiv.org/abs/2510.16416v3)
- **Reinforcement Learning with Verifiable yet Noisy Rewards under Imperfect Verifiers** <2025-12-24>  
  *Xin-Qiang Cai, Wei Wang, Feng Liu, Tongliang Liu, Gang Niu, Masashi Sugiyama*. [[Paper]](https://arxiv.org/abs/2510.00915v3)
- **Thinking-Free Policy Initialization Makes Distilled Reasoning Models More Effective and Efficient Reasoners** <2025-12-24>  
  *Xin Xu, Cliveb AI, Kai Yang, Tianhao Chen, Yang Wang, Saiyong Yang, Can Yang*. [[Paper]](https://arxiv.org/abs/2509.26226v2)
- **The Silent Scholar Problem: A Probabilistic Framework for Breaking Epistemic Asymmetry in LLM Agents** <2025-12-24>  
  *Zan-Kai Chong, Hiroyuki Ohsaki, Bryan Ng*. [[Paper]](https://arxiv.org/abs/2512.20884v1)
- **Generalization of RLVR Using Causal Reasoning as a Testbed** <2025-12-23>  
  *Brian Lu, Hongyu Zhao, Shuo Sun, Hao Peng, Rui Ding, Hongyuan Mei*. [[Paper]](https://arxiv.org/abs/2512.20760v1)
- **Reinforcement Learning for Large Model: A Survey** <2025-12-23>  
  *Weijia Wu, Chen Gao, Joya Chen, Kevin Qinghong Lin, Qingwei Meng, Yiming Zhang, Yuke Qiu, Hong Zhou, Mike Zheng Shou*. [[Paper]](https://arxiv.org/abs/2508.08189v3)
- **Scaling Reinforcement Learning for Content Moderation with Large Language Models** <2025-12-23>  
  *Hamed Firooz, Rui Liu, Yuchen Lu, Zhenyu Hou, Fangzhou Xiong, Xiaoyang Zhang, Changshu Jian, Zhicheng Zhu, Jiayuan Ma, Jacob Tao, Chaitali Gupta, Xiaochang Peng, Shike Mei, Hang Cui, Yang Qin, Shuo Tang, Jason Gaedtke, Arpit Mittal*. [[Paper]](https://arxiv.org/abs/2512.20061v1)
- **CARE What Fails: Contrastive Anchored-REflection for Verifiable Multimodal** <2025-12-22>  
  *Yongxin Wang, Zhicheng Yang, Meng Cao, Mingfei Han, Haokun Lin, Yingying Zhu, Xiaojun Chang, Xiaodan Liang*. [[Paper]](https://arxiv.org/abs/2512.19554v1)
- **SPELL: Self-Play Reinforcement Learning for evolving Long-Context Language Models** <2025-12-22>  
  *Ziyi Yang, Weizhou Shen, Chenliang Li, Ruijun Chen, Fanqi Wan, Ming Yan, Xiaojun Quan, Fei Huang*. [[Paper]](https://arxiv.org/abs/2509.23863v2)
- **Solver-Informed RL: Grounding Large Language Models for Authentic Optimization Modeling** <2025-12-22>  
  *Yitian Chen, Jingfan Xia, Siyu Shao, Dongdong Ge, Yinyu Ye*. [[Paper]](https://arxiv.org/abs/2505.11792v3)
- **Sharpness-Controlled Group Relative Policy Optimization with Token-Level Probability Shaping** <2025-12-22>  
  *Tue Le, Nghi D. Q. Bui, Linh Ngo Van, Trung Le*. [[Paper]](https://arxiv.org/abs/2511.00066v2)
- **CORE: Concept-Oriented Reinforcement for Bridging the Definition-Application Gap in Mathematical Reasoning** <2025-12-21>  
  *Zijun Gao, Zhikun Xu, Xiao Ye, Ben Zhou*. [[Paper]](https://arxiv.org/abs/2512.18857v1)
- **Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward** <2025-12-21>  
  *Peter Chen, Xiaopeng Li, Ziniu Li, Wotao Yin, Xi Chen, Tianyi Lin*. [[Paper]](https://arxiv.org/abs/2512.16912v2)
- **A Theoretical Lens for RL-Tuned Language Models via Energy-Based Models** <2025-12-21>  
  *Zhiquan Tan, Yinrong Hong*. [[Paper]](https://arxiv.org/abs/2512.18730v1)
- **PLaID++: A Preference Aligned Language Model for Targeted Inorganic Materials Design** <2025-12-21>  
  *Andy Xu, Rohan Desai, Larry Wang, Gabriel Hope, Ethan Ritz*. [[Paper]](https://arxiv.org/abs/2509.07150v3)
- **Stable and Efficient Single-Rollout RL for Multimodal Reasoning** <2025-12-20>  
  *Rui Liu, Dian Yu, Lei Ke, Haolin Liu, Yujun Zhou, Zhenwen Liang, Haitao Mi, Pratap Tokekar, Dong Yu*. [[Paper]](https://arxiv.org/abs/2512.18215v1)
- **AdaTooler-V: Adaptive Tool-Use for Images and Videos** <2025-12-19>  
  *Chaoyang Wang, Kaituo Feng, Dongyang Chen, Zhongyu Wang, Zhixun Li, Sicheng Gao, Meng Meng, Xu Zhou, Manyuan Zhang, Yuzhang Shang, Xiangyu Yue*. [[Paper]](https://arxiv.org/abs/2512.16918v2)
- **MEML-GRPO: Heterogeneous Multi-Expert Mutual Learning for RLVR Advancement** <2025-12-18>  
  *Weitao Jia, Jinghui Lu, Haiyang Yu, Siqi Wang, Guozhi Tang, An-Lan Wang, Weijie Yin, Dingkang Yang, Yuxiang Nie, Bin Shan, Hao Feng, Irene Li, Kun Yang, Han Wang, Jingqun Tang, Teng Fu, Changhong Jin, Chao Feng, Xiaohui Lv, Can Huang*. [[Paper]](https://arxiv.org/abs/2508.09670v2)
- **Beyond Majority Voting: Towards Fine-grained and More Reliable Reward Signal for Test-Time Reinforcement Learning** <2025-12-18>  
  *Weiqin Wang, Yile Wang, Kehao Chen, Hui Huang*. [[Paper]](https://arxiv.org/abs/2512.15146v2)
- **Well Begun, Half Done: Reinforcement Learning with Prefix Optimization for LLM Reasoning** <2025-12-17>  
  *Yiliu Sun, Zicheng Zhao, Yang Wei, Yanfang Zhang, Chen Gong*. [[Paper]](https://arxiv.org/abs/2512.15274v1)
- **Puzzle Curriculum GRPO for Vision-Centric Reasoning** <2025-12-16>  
  *Ahmadreza Jeddi, Hakki Can Karaimer, Hue Nguyen, Zhongling Wang, Ke Zhao, Javad Rajabi, Ran Zhang, Raghav Goyal, Babak Taati, Radek Grzeszczuk*. [[Paper]](https://arxiv.org/abs/2512.14944v1)
- **TimeLens: Rethinking Video Temporal Grounding with Multimodal LLMs** <2025-12-16>  
  *Jun Zhang, Teng Wang, Yuying Ge, Yixiao Ge, Xinhao Li, Ying Shan, Limin Wang*. [[Paper]](https://arxiv.org/abs/2512.14698v1)
- **Efficient Reinforcement Learning with Semantic and Token Entropy for LLM Reasoning** <2025-12-16>  
  *Hongye Cao, Zhixin Bai, Ziyue Peng, Boyan Wang, Tianpei Yang, Jing Huo, Yuyao Zhang, Yang Gao*. [[Paper]](https://arxiv.org/abs/2512.04359v2)
- **A Scientific Reasoning Model for Organic Synthesis Procedure Generation** <2025-12-15>  
  *Guoqing Liu, Junren Li, Zihan Zhao, Eray Inanc, Krzysztof Maziarz, Jose Garrido Torres, Victor Garcia Satorras, Shoko Ueda, Christopher M. Bishop, Marwin Segler*. [[Paper]](https://arxiv.org/abs/2512.13668v1)
- **Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models** <2025-12-15>  
  *Boxin Wang, Chankyu Lee, Nayeon Lee, Sheng-Chieh Lin, Wenliang Dai, Yang Chen, Yangyi Chen, Zhuolin Yang, Zihan Liu, Mohammad Shoeybi, Bryan Catanzaro, Wei Ping*. [[Paper]](https://arxiv.org/abs/2512.13607v1)
- **TraPO: A Semi-Supervised Reinforcement Learning Framework for Boosting LLM Reasoning** <2025-12-15>  
  *Shenzhi Yang, Guangcheng Zhu, Xing Zheng, Yingfan MA, Zhongqi Chen, Bowen Song, Weiqiang Wang, Junbo Zhao, Gang Chen, Haobo Wang*. [[Paper]](https://arxiv.org/abs/2512.13106v1)
- **Coupled Variational Reinforcement Learning for Language Model General Reasoning** <2025-12-14>  
  *Xueru Wen, Jie Lou, Yanjiang Liu, Hongyu Lin, Ben He, Xianpei Han, Le Sun, Yaojie Lu, Debing Zhang*. [[Paper]](https://arxiv.org/abs/2512.12576v1)
- **More Than the Final Answer: Improving Visual Extraction and Logical Consistency in Vision-Language Models** <2025-12-13>  
  *Hoang Anh Just, Yifei Fan, Handong Zhao, Jiuxiang Gu, Ruiyi Zhang, Simon Jenni, Kushal Kafle, Ruoxi Jia, Jing Shi*. [[Paper]](https://arxiv.org/abs/2512.12487v1)
- **Beyond Pass@1: Self-Play with Variational Problem Synthesis Sustains RLVR** <2025-12-13>  
  *Xiao Liang, Zhongzhi Li, Yeyun Gong, Yelong Shen, Ying Nian Wu, Zhijiang Guo, Weizhu Chen*. [[Paper]](https://arxiv.org/abs/2508.14029v4)
- **Long-horizon Reasoning Agent for Olympiad-Level Mathematical Problem Solving** <2025-12-12>  
  *Songyang Gao, Yuzhe Gu, Zijian Wu, Lingkai Kong, Wenwei Zhang, Zhongrui Cai, Fan Zheng, Tianyou Ma, Junhao Shen, Haiteng Zhao, Duanyang Zhang, Huilun Zhang, Kuikun Liu, Chengqi Lyu, Yanhui Duan, Chiyu Chen, Ningsheng Ma, Jianfei Gao, Han Lyu, Dahua Lin, Kai Chen*. [[Paper]](https://arxiv.org/abs/2512.10739v2)
- **ICPO: Intrinsic Confidence-Driven Group Relative Preference Optimization for Efficient Reinforcement Learning** <2025-12-12>  
  *Jinpeng Wang, Chao Li, Ting Ye, Mengyuan Zhang, Wei Liu, Jian Luan*. [[Paper]](https://arxiv.org/abs/2511.21005v4)
- **Game-RL: Synthesizing Multimodal Verifiable Game Data to Boost VLMs' General Reasoning** <2025-12-11>  
  *Jingqi Tong, Jixin Tang, Hangcheng Li, Yurong Mou, Ming Zhang, Jun Zhao, Yanbo Wen, Fan Song, Jiahao Zhan, Yuyang Lu, Chaoran Tao, Zhiyuan Guo, Jizhou Yu, Tianhao Cheng, Zhiheng Xi, Changhao Jiang, Zhangyue Yin, Yining Zheng, Weifeng Ge, Guanhua Chen, Tao Gui, Xipeng Qiu, Qi Zhang, Xuanjing Huang*. [[Paper]](https://arxiv.org/abs/2505.13886v8)
- **OPV: Outcome-based Process Verifier for Efficient Long Chain-of-Thought Verification** <2025-12-11>  
  *Zijian Wu, Lingkai Kong, Wenwei Zhang, Songyang Gao, Yuzhe Gu, Zhongrui Cai, Tianyou Ma, Yuhong Liu, Zhi Wang, Runyuan Ma, Guangyu Wang, Wei Li, Conghui He, Dahua Lin, Kai Chen*. [[Paper]](https://arxiv.org/abs/2512.10756v1)
- **Training Task Reasoning LLM Agents for Multi-turn Task Planning via Single-turn Reinforcement Learning** <2025-12-08>  
  *Hanjiang Hu, Changliu Liu, Na Li, Yebin Wang*. [[Paper]](https://arxiv.org/abs/2509.20616v2)
- **ReLaX: Reasoning with Latent Exploration for Large Reasoning Models** <2025-12-08>  
  *Shimin Zhang, Xianwei Chen, Yufan Shen, Ziyuan Ye, Jibin Wu*. [[Paper]](https://arxiv.org/abs/2512.07558v1)
- **InfiGUI-G1: Advancing GUI Grounding with Adaptive Exploration Policy Optimization** <2025-12-08>  
  *Yuhang Liu, Zeyu Liu, Shuanghe Zhu, Pengxiang Li, Congkai Xie, Jiasheng Wang, Xavier Hu, Xiaotian Han, Jianbo Yuan, Xinyao Wang, Shengyu Zhang, Hongxia Yang, Fei Wu*. [[Paper]](https://arxiv.org/abs/2508.05731v2)



<h2 id="core-papers">🧠 Core Papers</h2>

<h3 id="rlvr-foundations">RLVR Foundations</h3>

<h4>2026</h4>

1. **Verifiable Rewards Beyond Math and Code: Lightweight Corpus-Grounded Process Supervision for Factual Question Answering.**   <2026.05>   
    *Shicheng Fan, Haochang Hao, Dehai Min, Weihao Liu, Philip S. Yu, Lu Cheng.*    **arXiv**   
    [[Paper]](https://arxiv.org/abs/2605.29648) [[Code]](https://github.com/shichengf/CorVer)
2. **Feynman-0 Flash: First Steps Toward Scalable RL on Science Tasks.**  <2026.12>  
    *Xiangyi Li, Bingran You, Bo Liu, Wenjun Ke, Shuyi Wang, Felix Schwarzfischer, Ria Rosenauer, Min Chen, Xu Huang, Ben Burtenshaw, Carrie Chen, Patrick Butler, Binxu Li, Wenbo Chen, Hanchung Lee.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2612.07814)
3. **Probe with Participation Trophies: Random-Reward RL as a Probe of LLM Capability.**  <2026.10>  
    *Yu Mao, Lei Yu, Zining Zhu, Yusheng Zheng, Haohang Li, Freda Shi, Yutong Yin, Zhaoran Wang, Jingcheng Niu.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2610.01066) [[Code]](https://github.com/mynotwo/rl-random-prob)
4. **Tail-Likelihood Reinforcement Learning.**  <2026.09>  
    *Shrinivas Ramasubramanian, Daman Arora, Fahim Tajwar, Guanning Zeng, Qingyang Wu, Zhongzhu Zhou, Chenfeng Xu, Haiwen Feng, Yuda Song, Aarti Singh, Ruslan Salakhutdinov, J. Andrew Bagnell, Jeff Schneider, Andrea Zanette.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2609.02987) [[Code]](https://github.com/Zanette-Labs/TailRL)

<h4>2025</h4>

1. **Optimizing Anytime Reasoning via Budget Relative Policy Optimization.**   <2025.06>   
    *Penghui Qi, Zichen Liu, Tianyu Pang, Chao Du, Wee Sun Lee, Min Lin.*    **arXiv**   
    [[Paper]](https://arxiv.org/abs/2505.13438)
2. **Response-Level Rewards Are All You Need for Online Reinforcement Learning in LLMs: A Mathematical Perspective.**  <2025.06>    
    *Shenghua He, Tian Xia, Xuan Zhou, Hui Wei.*  **arXiv**   
    [[Paper]](https://www.arxiv.org/abs/2506.02553)
3. **Act Only When It Pays: Efficient Reinforcement Learning for LLM Reasoning via Selective Rollouts.** <2025.06>   
   *Haizhong Zheng, Yang Zhou, Brian R. Bartoldson, Bhavya Kailkhura, Fan Lai, Jiawei Zhao, Beidi Chen.* **arXiv**  
   [[Paper]](https://www.arxiv.org/abs/2506.02177) [[Code]](https://github.com/Infini-AI-Lab/GRESO/)
4. **KDRL: Post-Training Reasoning LLMs via Unified Knowledge Distillation and Reinforcement Learning.** <2025.06>  
    *Hongling Xu, Qi Zhu, Heyuan Deng, Jinpeng Li, Lu Hou.*, **arXiv**  
   [[Paper]](https://arxiv.org/pdf/2506.02208v1)
5. **Rewarding the Unlikely: Lifting GRPO Beyond Distribution Sharpening.** <2025.06>  
    *Andre He, Daniel Fried, Sean Welleck.* **arXiv**  
   [[Paper]](https://www.arxiv.org/abs/2506.02355)
6. **Critique-GRPO: Advancing LLM Reasoning with Natural Language and Numerical Feedback** <2025.06>  
    *Xiaoying Zhang, Hao Sun, Yipeng Zhang, Kaituo Feng, Chaochao Lu, Chao Yang, Helen Meng* **arXiv**    
   [[Paper]](https://www.arxiv.org/abs/2506.03106) [[Code]](https://github.com/zhangxy-2019/critique-GRPO)
7. **Beyond Markovian: Reflective Exploration via Bayes-Adaptive RL for LLM Reasoning.** <2025.05>  
   *Shenao Zhang, Yaqing Wang, Yinxiao Liu, Tianqi Liu, Peter Grabowski, Eugene Ie, Zhaoran Wang, Yunxuan Li.* **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.20561)
8. **S-GRPO: Early Exit via Reinforcement Learning in Reasoning Models.** <2025.05>  
    *Muzhi Dai, Chenxu Yang, Qingyi Si.* **arXiv**  
   [[Paper]](https://arxiv.org/abs/2505.07686)
9. **Temporal Sampling for Forgotten Reasoning in LLMs** <2025.05>   
   *Yuetai Li, Zhangchen Xu, Fengqing Jiang, Bhaskar Ramasubramanian, Luyao Niu, Bill Yuchen Lin, Xiang Yue, Radha Poovendran.* **arXiv**    
   [[Paper]](https://arxiv.org/abs/2505.20196) [[Code]](https://github.com/uw-nsl/Temporal_Forgetting)
10. **DAPO: An Open-Source LLM Reinforcement Learning System at Scale.**  <2025.05>   
   *Yu et al.* **arXiv**    
   [[Paper]](https://arxiv.org/abs/2503.14476) [[Code]](https://github.com/BytedTsinghua-SIA/DAPO)
11. **RM-R1: Reward Modeling as Reasoning**  <2025.05>  
    *Xiusi Chen, Gaotang Li, Ziqi Wang, Bowen Jin, Cheng Qian, Yu Wang, Hongru Wang, Yu Zhang, Denghui Zhang, Tong Zhang, Hanghang Tong, Heng Ji.* **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.02387) [[Code]](https://github.com/RM-R1-UIUC/RM-R1)
12. **GRPO-LEAD: A Difficulty-Aware Reinforcement Learning Approach for Concise Mathematical Reasoning in Language Models.**  <2025.04>   
    *Jixiao Zhang, Chunsheng Zuo.* **arXiv**   
    [[Paper]](https://arxiv.org/abs/2504.09696)
13. **VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks.** <2025.04>
    *Yu Yue, Yufeng Yuan, Qiying Yu, Xiaochen Zuo, Ruofei Zhu, Wenyuan Xu, Jiaze Chen, Chengyi Wang, TianTian Fan, Zhengyin Du, Xiangpeng Wei, Xiangyu Yu, Gaohong Liu, Juncai Liu, Lingjun Liu, Haibin Lin, Zhiqi Lin, Bole Ma, Chi Zhang, Mofan Zhang, Wang Zhang, Hang Zhu, Ru Zhang, Xin Liu, Mingxuan Wang, Yonghui Wu, Lin Yan.* **arXiv**
    [Paper]()
14. **Online Difficulty Filtering for Reasoning Oriented Reinforcement Learning.**  <2025.04>   
    *Sanghwan Bae, Jiwoo Hong, Min Young Lee, Hanbyul Kim, JeongYeon Nam, Donghyun Kwak.*  **arXiv**   
    [[Paper]](https://arxiv.org/abs/2504.03380)
15. **SRPO: A Cross-Domain Implementation of Large-Scale Reinforcement Learning on LLM.** <2025.04>   
    *Xiaojiang Zhang, Jinghui Wang, Zifei Cheng, Wenhao Zhuang, Zheng Lin, Minglei Zhang, Shaojie Wang, Yinghan Cui, Chao Wang, Junyi Peng, Shimiao Jiang, Shiqi Kuang, Shouyu Yin, Chaohang Wen, Haotian Zhang, Bin Chen, Bing Yu.*  **arXiv**   
    [[Paper]](https://arxiv.org/abs/2504.14286)
16. **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning.**  <2025.01>  
    *DeepSeek-AI.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2501.12948)
17. **ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models.**  <2025.05>  
    *Mingjie Liu, Shizhe Diao, Ximing Lu, Jian Hu, Xin Dong, Yejin Choi, Jan Kautz, Yi Dong.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.24864)
18. **GHPO: Adaptive Guidance for Stable and Efficient LLM Reinforcement Learning.**  <2025.07>  
    *Ziru Liu, Cheng Gong, Xinyu Fu, Yaofang Liu, Ran Chen, Shoubo Hu, Suiyun Zhang, Rui Liu, Qingfu Zhang, Dandan        Tu.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2507.10628)
19. **GPG: A Simple and Strong Reinforcement Learning Baseline for Model Reasoning.**  <2025.04>  
    *Xiangxiang Chu, Hailang Huang, Xiao Zhang, Fei Wei, Yong Wang.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2504.02546)
20. **SeRL: Self-Play Reinforcement Learning for Large Language Models with Limited Data.**  <2025.05>  
    *Wenkai Fang, Shunyu Liu, Yang Zhou, Kongcheng Zhang, Tongya Zheng, Kaixuan Chen, Mingli Song, Dacheng Tao.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.20347)
21. **SPEED-RL: Faster Training of Reasoning Models via Online Curriculum Learning.**  <2025.06>  
    *Ruiqi Zhang, Daman Arora, Song Mei, Andrea Zanette.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.09016)
22. **Bingo: Boosting Efficient Reasoning of LLMs via Dynamic and Significance-based Reinforcement Learning.**  <2025.06>  
    *Hanbing Liu, Lang Cao, Yuanyi Ren, Mengyu Zhou, Haoyu Dong, Xiaojun Ma, Shi Han, Dongmei Zhang.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.08125)
23. **Reinforcement Pre-Training.**  <2025.06>  
    *Qingxiu Dong, Li Dong, Yao Tang, Tianzhu Ye, Yutao Sun, Zhifang Sui, Furu Wei.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.08007)
24. **Reinforcement Learning with Verifiable Rewards: GRPO’s Effective Loss, Dynamics, and Success Amplification.**  <2025.03>  
    *Youssef Mroueh.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2503.06639)
25. **Interleaved Reasoning for Large Language Models via Reinforcement Learning.**  <2025.05>
    *Roy Xie, David Qiu, Deepak Gopinath, Dong Lin, Yanchao Sun, Chong Wang, Saloni Potdar, Bhuwan Dhingra.*  **NeurIPS 2025 MTI-LLM**
    [[Paper]](https://arxiv.org/abs/2505.19640)

<h4>2024</h4>

1. **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** <2024.02>  
   *Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y.K. Li, Y. Wu, Daya Guo.* **arXiv**   
    [[Paper]](https://arxiv.org/abs/2402.03300) [[Code]](https://github.com/deepseek-ai/DeepSeek-Math)
2. **ReFT: Reasoning with Reinforced Fine-Tuning** <2024.01>  
   *Trung Quoc Luong, Xinbo Zhang, Zhanming Jie, Peng Sun, Xiaoran Jin, Hang Li.* **arXiv / ACL 2024**  
   [[Paper]](https://arxiv.org/abs/2401.08967) [[Code]](https://github.com/lqtrung1998/mwp_ReFT)

<h4>2023</h4>

1. **RLTF: Reinforcement Learning from Unit Test Feedback** <2023.07>  
   *Jiate Liu, Yiqin Zhu, Kaiwen Xiao, Qiang Fu, Xiao Han, Wei Yang, Deheng Ye.* **TMLR 2023**  
   [[Paper]](https://arxiv.org/abs/2307.04349) [[Code]](https://github.com/Zyq-scut/RLTF)

<h4>2020</h4>

1. **Mastering Complex Control in MOBA Games with Deep Reinforcement Learning** <2019.12>
   *Deheng Ye, Zhao Liu, Mingfei Sun, Bei Shi, Peilin Zhao, Hao Wu, Hongsheng Yu, Shaojie Yang, Xipeng Wu, Qingwei Guo, Qiaobo Chen, Yinyuting Yin, Hao Zhang, Tengfei Shi, Liang Wang, Qiang Fu, Wei Yang, Lanxiao Huang.* **AAAI 2020**
   [[Paper]](https://arxiv.org/abs/1912.09729)


---

<h3 id="rlvr-foundations">Unsupervised RLVR</h3>

<h4>2025</h4>

1. **Can Large Reasoning Models Self-Train?** <2025.05> 
    *Sheikh Shafayat, Fahim Tajwar, Ruslan Salakhutdinov, Jeff Schneider, Andrea Zanette.* **arXiv**   
    [[Paper]](https://arxiv.org/abs/2505.21444) 
2. **Right Question is Already Half the Answer: Fully Unsupervised LLM Reasoning Incentivization. **    <2025.05>   
    *Qingyang Zhang, Haitao Wu, Changqing Zhang, Peilin Zhao, Yatao Bian.*     **arXiv**
    [[Paper]](https://arxiv.org/abs/2504.05812)  
4.  **Maximizing Confidence Alone Improves Reasoning**  <2025.05>     
    *Mihir Prabhudesai, Lili Chen, Alex Ippoliti, Katerina Fragkiadaki, Hao Liu, Deepak Pathak.*   **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.22660)
5.  **Learning to Reason without External Rewards.**   **arXiv**
    *Xuandong Zhao, Zhewei Kang, Aosong Feng, Sergey Levine, Dawn Song.*      **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.19590)
6. **NOVER: Incentive Training for Language Models via Verifier-Free Reinforcement Learning.**  <2025.05>  
    *Wei Liu, Siya Qi, Xinyu Wang, Chen Qian, Yali Du, Yulan He.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.16022)
7. **Absolute Zero: Reinforced Self-Play Reasoning with Zero Data.**  <2025.05>  
    *Andrew Zhao et al.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.03335)
---

<h3 id="rlvr-foundations">Entropy in RLVR</h3>

<h4>2025</h4>

1. **Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning** <2025.06>  
    *Shenzhi Wang, Le Yu, Chang Gao, Chujie Zheng, Shixuan Liu, Rui Lu, Kai Dang, Xionghui Chen, Jianxin Yang, Zhenru Zhang, Yuqiong Liu, An Yang, Andrew Zhao, Yang Yue, Shiji Song, Bowen Yu, Gao Huang, Junyang Lin.* **arXiv**    
    [[Paper]](https://arxiv.org/abs/2506.01939)
2. **The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models.** <2025.05>   
    *Ganqu Cui, Yuchen Zhang, Jiacheng Chen, Lifan Yuan, Zhi Wang, Yuxin Zuo, Haozhan Li, Yuchen Fan, Huayu Chen, Weize Chen, Zhiyuan Liu, Hao Peng, Lei Bai, Wanli Ouyang, Yu Cheng, Bowen Zhou, Ning Ding.* **arXiv**    
    [[Paper]](https://arxiv.org/abs/2505.22617) [[Code]](https://github.com/PRIME-RL/Entropy-Mechanism-of-RL)
3. **One-shot Entropy Minimization.** <2025.05>  
    *Zitian Gao, Lynx Chen, Joey Zhou, Bryan Dai.* **arXiv**  
   [[Paper]](https://www.arxiv.org/pdf/2505.20282) [[Code]](https://github.com/zitian-gao/one-shot-em)
4. **The Unreasonable Effectiveness of Entropy Minimization in LLM Reasoning.** <2025.05>  
   *Shivam Agarwal, Zimin Zhang, Lifan Yuan, Jiawei Han, Hao Peng.* **arXiv**  
   [[Paper]](https://arxiv.org/abs/2505.15134)
5. **FR3E: First Return, Entropy-Eliciting Explore.**  <2025.07>  
   *Tianyu Zheng, Tianshun Xing, Qingshui Gu, Taoran Liang, Xingwei Qu, Xin Zhou, Yizhi Li, Zhoufutu Wen, Chenghua Lin, Wenhao Huang, Qian Liu, Ge Zhang, Zejun Ma*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2507.07017)
6. **Pass@k Training for Adaptively Balancing Exploration and Exploitation of Large Reasoning Models.**  <2025.08>  
   *Zhipeng Chen, Xiaobo Qin, Youbin Wu, Yue Ling, Qinghao Ye, Wayne Xin Zhao, Guang Shi.*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2508.10751)
---

<h3 id="rlvr-analysis">RLVR Analysis</h3>

<h4>2026</h4>

1. **Rethinking Self-Distillation for Multi-Teacher Capability Merging.**  <2026.10>  
    *Roy Xie, Dan Friedman, Feng Nan, Yukun Huang, Zhichao Xu, Chengjiu Zhang, Jun Xu, Manaal Faruqui, Vivek Rathod, Bhuwan Dhingra.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2610.04272)
2. **Endogenous Forgetting in RL Post-Training.**  <2026.11>  
    *Jingyan Shen, Stephanie Milani, Akshay Krishnamurthy, Jordan T. Ash.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2611.35529)

<h4>2025</h4>

1. **Spurious Rewards: Rethinking Training Signals in RLVR.**  <2025.05>  
    *Rulin Shao, Shuyue Stella Li, Rui Xin, Scott Geng, Yiping Wang, Sewoong Oh, Simon Shaolei Du, Nathan Lambert, Sewon Min, Ranjay Krishna, Yulia Tsvetkov, Hannaneh Hajishirzi, Pang Wei Koh, Luke Zettlemoyer.*  **Preprint**  
    [[Paper]](https://github.com/ruixin31/Rethink_RLVR/blob/main/paper/rethink-rlvr.pdf) [[Code]](https://github.com/ruixin31/Rethink_RLVR)
2. **Reinforcement Learning Finetunes Small Subnetworks in Large Language Models.**  <2025.05>  
    *Sagnik Mukherjee, Lifan Yuan, Dilek Hakkani-Tur, Hao Peng.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2505.11711)
3. **Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?**  <2025.04>  
    *Yang Yue, Zhiqi Chen, Rui Lu, Andrew Zhao, Zhaokai Wang, Shiji Song, Gao Huang.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2504.13837) [[Code]](https://github.com/LeapLabTHU/limit-of-RLVR)
4. **The Surprising Effectiveness of Negative Reinforcement in LLM Reasoning.**  <2025.06>  
    *Xinyu Zhu, Mengzhou Xia, Zhepei Wei, Wei-Lin Chen, Danqi Chen, Yu Meng.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.01347) [[Code]](https://github.com/TianHongZXY/RLVR-Decomposed)
5. **Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination.**  <2025.07>  
    *Mingqi Wu, Zhihao Zhang, Qiaole Dong, Zhiheng Xi, Jun Zhao, Senjie Jin, Xiaoran Fan, Yuhao Zhou, Huijie Lv, Ming Zhang, Yanwei Fu, Qin Liu, Songyang Zhang, Qi Zhang.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2507.10532)
6. **One Token to Fool LLM-as-a-Judge.**  <2025.07>  
    *Yulai Zhao, Haolin Liu, Dian Yu, S. Y. Kung, Haitao Mi, Dong Yu.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2507.08794)

---
<h3 id="mllm">Multimodal LLM</h3>

<h4>2026</h4>

1. **Ψ-0.6: Adaptive Streams of Thought in a Unified Vision-Language World Model.**  <2026.10><br>
    *Khai Loong Aw, Klemen Kotar, Baihan Zhang, Yifan Liu, Lilian Chen, Atlas Kazemian, Rahul Venkatesh, Daniel Yamins.*  **arXiv**<br>
    [[Paper]](https://arxiv.org/abs/2610.32177) [[Code]](https://github.com/neuroailab/psi-0.6)

<h4>2025</h4>

1. *SRPO: Enhancing Multimodal LLM Reasoning via Reflection-Aware Reinforcement Learning.***  <2025.06> 
    *Zhongwei Wan, Zhihao Dou, Che Liu, Yu Zhang, Dongfei Cui, Qinjian Zhao, Hui Shen, Jing Xiong, Yi Xin, Yifan Jiang, Yangfan He, Mi Zhang, Shen Yan.*   **arXiv**   
    [[Paper]](https://arxiv.org/abs/2506.01713) [[Code]](https://srpo.pages.dev/)
2. **R1-Omni: Explainable Omni-Multimodal Emotion Recognition with Reinforcement Learning** <2025.05>   
    *Jiaxing Zhao, Xihan Wei, Liefeng Bo*  **arXiv**   
    [[Paper]](https://arxiv.org/abs/2503.05379) [[Code]](https://github.com/HumanMLLM/R1-Omni)
3. **R1-VL: Learning to Reason with Multimodal Large Language Models via Step-Wise GRPO.**  <2025.03>  
   *Jingyi Zhang, Jiaxing Huang, Huanjin Yao, Shunyu Liu, Xikun Zhang, Shijian Lu, Dacheng Tao.*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2503.12937)
4. **VL-Rethinker: Incentivizing Self-Reflection of Vision-Language Models with Reinforcement Learning.**  <2025.04>  
   *Haozhe Wang, Chao Qu, Zuming Huang, Wei Chu, Fangzhen Lin, Wenhu Chen.*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2504.08837)
5. **GTR: Guided Thought Reinforcement Prevents Thought Collapse in RL-based VLM Agent Training.**  <2025.03>  
   *Tong Wei, Yijun Yang, Junliang Xing, Yuanchun Shi, Zongqing Lu, Deheng Ye.*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2503.08525)

---
<h3 id="evaluation">Evaluation Issue </h3>

<h4>2025</h4>

1. **A Sober Look at Progress in Language Model Reasoning: Pitfalls and Paths to Reproducibility.**  <2025.04>  
    *Andreas Hochlehnert, Hardik Bhatnagar, Vishaal Udandarao, Samuel Albanie, Ameya Prabhu, Matthias Bethge.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2504.07086)
2. **Incorrect Baseline Evaluations Call into Question Recent LLM-RL Claims.**  <2025.05>  
    *Nikhil Chandak, Shashwat Goel, Ameya Prabhu.*  **Blog**  
    [[Paper]](https://safe-lip-9a8.notion.site/Incorrect-Baseline-Evaluations-Call-into-Question-Recent-LLM-RL-Claims-2012f1fbf0ee8094ab8ded1953c15a37)
3. **Evaluation is All You Need: Strategic Overclaiming of LLM Reasoning Capabilities Through Evaluation Design.**  <2025.06>  
    *Lin Sun, Weihong Lin, Jinzhu Wu, Yongfu Zhu, Xiaoqi Jian, Guangxiang Zhao, Linglin Zhang, Sai-er Hu, Yuhan Wu, Xiangzheng Zhang.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.04734)
4. **AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions.**  <2025.06>  
    *Polina Kirichenko, Shauli Ravfogel, Roee Aharoni, Yonatan Belinkov.*  **arXiv**  
    [[Paper]](https://arxiv.org/abs/2506.09038)
5. **IFBench: Generalizing Verifiable Instruction Following.**  <2025.07>  
   *Valentina Pyatkin, Saumya Malik, Victoria Graf, Hamish Ivison, Shengyi Huang, Pradeep Dasigi, Nathan Lambert, Hannaneh Hajishirzi.*  **arXiv**  
   [[Paper]](https://arxiv.org/abs/2507.02833) [[Code]](https://github.com/allenai/if-bench)
 
--- 

<h2 id="blogs">📚 Awesome Blogs about RLVR</h2>

[SemiAnalysis](https://semianalysis.com/2025/06/08/scaling-reinforcement-learning-environments-reward-hacking-agents-scaling-data/): 
Scaling Reinforcement Learning: Environments, Reward Hacking, Agents, Scaling Data.    

[Reinforcement Learning from Verifiable Rewards](https://rlvrbook.com/):  
Reference book on verifier design, RLVR training signals, reward hacking, search/test-time verification, and agentic RLVR.


---

[//]: # ([//]: # &#40;&#41;)
[//]: # ([//]: # &#40;<h2 id="surveys-and-theory">📚 Surveys and Theory</h2>&#41;)
[//]: # ()
[//]: # ()
[//]: # (<h2 id="datasets-and-benchmarks">🏗️ Datasets and Benchmarks</h2>)

[//]: # ()
[//]: # (---)

<h2 id="toolkits-and-libraries">🛠️ Toolkits and Libraries</h2>

- 【[open-r1](https://github.com/huggingface/open-r1)】-- Fully open reproduction of DeepSeek-R1. ![GitHub Stars](https://img.shields.io/github/stars/huggingface/open-r1?style=social)
- 【[PRIME](https://github.com/PRIME-RL/PRIME)】 -- Scalable RL solution for advanced reasoning of language models.  ![GitHub Stars](https://img.shields.io/github/stars/PRIME-RL/PRIME?style=social)
- 【[simpleRL-reason](https://github.com/hkust-nlp/simpleRL-reason)】 -- Simple RL training for reasoning.  ![GitHub Stars](https://img.shields.io/github/stars/hkust-nlp/simpleRL-reason?style=social)
- 【[TinyZero](https://github.com/Jiayi-Pan/TinyZero)】 -- Minimal reproduction of DeepSeek R1-Zero. ![GitHub Stars](https://img.shields.io/github/stars/Jiayi-Pan/TinyZero?style=social)
- 【[OpenR](https://github.com/openreasoner/openr)】 -- OpenR: An Open Source Framework for Advanced Reasoning with LLMs![GitHub Stars](https://img.shields.io/github/stars/openreasoner/openr?style=social)
- 【[verl](https://github.com/volcengine/verl)】 -- verl: Volcano Engine Reinforcement Learning for LLMs. ![GitHub Stars](https://img.shields.io/github/stars/volcengine/verl?style=social)
- 【[rl](https://github.com/pytorch/rl)】 -- A modular, primitive-first, python-first PyTorch library for Reinforcement Learning. ![GitHub Stars](https://img.shields.io/github/stars/pytorch/rl?style=social)
- 【[all-rl-algorithms](https://github.com/FareedKhan-dev/all-rl-algorithms)】 -- Implementation of all RL algorithms in a simpler way. ![GitHub Stars](https://img.shields.io/github/stars/FareedKhan-dev/all-rl-algorithms?style=social)
- 【[AReaL](https://github.com/inclusionAI/AReaL)】 -- Distributed RL System for LLM Reasoning. ![GitHub Stars](https://img.shields.io/github/stars/inclusionAI/AReaL?style=social)
- 【[rllm](https://github.com/agentica-project/rllm)】 -- Democratizing Reinforcement Learning for LLMs. ![GitHub Stars](https://img.shields.io/github/stars/agentica-project/rllm?style=social)
- 【[MARTI](https://github.com/TsinghuaC3I/MARTI)】 -- A Framework for LLM-based Multi-Agent Reinforced Training and Inference.  ![GitHub Stars](https://img.shields.io/github/stars/TsinghuaC3I/MARTI?style=social)
- 【[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) 】-- An Easy-to-use, Scalable and High-performance RLHF Framework based on Ray. ![GitHub Stars](https://img.shields.io/github/stars/OpenRLHF/OpenRLHF?style=social)
- 【[ROLL](https://github.com/alibaba/ROLL)】-- An Efficient and User-Friendly Scaling Library for Reinforcement Learning with Large Language Models. ![GitHub Stars](https://img.shields.io/github/stars/alibaba/ROLL?style=social)
- 【[polgrad](https://github.com/SaifPunjwani/polgrad)】 -- Reference semantics, conformance testing, and pathology diagnostics for LLM policy-gradient post-training losses. ![GitHub Stars](https://img.shields.io/github/stars/SaifPunjwani/polgrad?style=social)

<h2>💡 Other Awesome Lists</h2>

- **[Awesome-RL-based-LLM-Reasoning](https://github.com/bruno686/Awesome-RL-based-LLM-Reasoning)** Materials that enhance LLM reasoning with reinforcement learning. 
- **[Awesome-LLM-Reasoning](https://github.com/atfortes/Awesome-LLM-Reasoning)**  Curated collection of papers and resources on how to unlock the reasoning ability of LLMs and MLLMs.
- **[Awesome-Controllable-Generation](https://github.com/atfortes/Awesome-Controllable-Generation)**  Collection of papers and resources on Controllable Generation using Diffusion Models.
- **[Chain-of-ThoughtsPapers](https://github.com/Timothyxxx/Chain-of-ThoughtsPapers)**  A trend starting from "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models".
- **[LM-reasoning](https://github.com/jeffhj/LM-reasoning)**  Collection of papers and resources on Reasoning in Large Language Models.
- **[Prompt4ReasoningPapers](https://github.com/zjunlp/Prompt4ReasoningPapers)**  Repository for the paper "Reasoning with Language Model Prompting: A Survey".
- **[ReasoningNLP](https://github.com/FreedomIntelligence/ReasoningNLP)**  Paper list on reasoning in NLP.
- **[Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM)**  Curated list of Large Language Model.
- **[Awesome LLM Self-Consistency](https://github.com/SuperBruceJia/Awesome-LLM-Self-Consistency)**  Curated list of Self-consistency in Large Language Models.
- **[Deep-Reasoning-Papers](https://github.com/floodsung/Deep-Reasoning-Papers)**  Recent Papers including Neural-Symbolic Reasoning, Logical Reasoning, and Visual Reasoning.

<p align="right" style="font-size: 14px; color: #555; margin-top: 20px;">
    <a href="#top" style="text-decoration: none; color: #007bff; font-weight: bold;">
        ↑ Back to Top ↑
    </a>
</p>

---

<h2 id="contributing">🤝 Contributing</h2>

Have a new paper, tool, or idea? Please open a [Pull Request](https://github.com/yourname/awesome-llm-rlvr/pulls) or submit an [Issue](https://github.com/yourname/awesome-llm-rlvr/issues).  
Let’s make LLMs reason better, faster, and more verifiably.

### Contributors

<a href="https://github.com/smiles724/Awesome-LLM-RLVR/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=smiles724/Awesome-LLM-RLVR" />
</a>


---

<h2 id="star"> ⭐ Star History</h2>

[![Star History Chart](https://api.star-history.com/svg?repos=smiles724/Awesome-LLM-RLVR&type=Date)](https://www.star-history.com/#smiles724/Awesome-LLM-RLVR&Date)
---

<h2 id="license">🧾 License</h2>

MIT License © 2025 <a href="mailto:fangwu97@stanford.edu">Fang Wu</a> and Contributors
