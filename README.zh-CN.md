# GWAS-KG Skills

GWAS-KG Skills 是一个面向 GWAS / PheWAS / statistical genetics 文献的知识库与 agent skill 项目。它的目标不是简单总结论文，而是把文献中的研究 idea、分析流程、软件、参数、输入输出和英文原文证据结构化保存，方便人工查阅、跨文献比较，也方便 AI agent 在后续项目中按既定意图复用这些分析方法。

## 项目目标

这个项目主要解决三个问题：

1. 文献 idea 怎么比较
   每篇文献的核心问题、研究动机和主要贡献会记录到 `knowledge-base/ideas.md` 和对应 paper record 中，保留英文 evidence 和中文解析。

2. 分析方法怎么复用
   每一种分析方法单独维护一个 method module，例如 `ld-clumping.md`、`cojo.md`、`gene-based-burden-test.md`、`colocalization.md`、`variant-annotation.md`。模块中记录所有使用过该方法的文献、原文证据、中文解释、参数、软件、上游输入、下游输出和与其他文献的差异。

3. 新文献怎么入库
   新增文献时，先判断论文实际使用了哪些方法。如果已有模块，就追加并比较差异；如果没有对应模块，就新增 method module。避免把文献没有做的分析硬归类进去。

## 当前内容

当前知识库包含 4 篇 paper records：

- `Biological insights into schizophrenia from ancestrally diverse populations`
- `Genetic analysis of circulating metabolic traits in 619,372 individuals`
- `Population-scale gene-based analysis of whole-genome sequencing provides insights into metabolic health`
- `Whole-genome sequencing of 490,640 UK Biobank participants`

当前方法模块覆盖的主题包括：

- GWAS / meta-analysis / single-variant association
- LD clumping, LD pruning, lead variant and locus definition
- COJO, SuSiE / fine-mapping, colocalization
- TWAS, enhancer-gene links, genetic correlation, Mendelian randomization
- PRS-PheWAS, gene-mask / carrier PheWAS
- gene-based burden test, rare variant replication, rare variant sensitivity analysis
- variant annotation, ancestry assignment, WGS processing QC, genotype concordance QC
- UTR collapsing, structural variant analysis, clinical variant carrier analysis
- WGS vs WES / imputed-array sequencing platform comparison

## 目录结构

```text
GWAS-KG-skills/
├── README.md
├── README.zh-CN.md
├── gwas-kg-literature/
│   ├── SKILL.md
│   ├── references/
│   │   ├── extraction-schema.md
│   │   ├── module-template.md
│   │   ├── paper-template.md
│   │   └── update-rules.md
│   └── scripts/
│       ├── extract_pdf_text.py
│       ├── check_module_overlap.py
│       └── add_paper_record.py
└── knowledge-base/
    ├── ideas.md
    ├── papers/
    ├── methods/
    ├── registry/
    └── sources/
```

## 关键文件说明

- `gwas-kg-literature/SKILL.md`
  AI agent 使用本项目时的核心操作说明。它定义了文献解析、证据保留、模块新增和跨文献比较规则。

- `knowledge-base/ideas.md`
  按文献记录主要 idea、研究动机和贡献，重点保留 introduction 中能说明研究问题的英文原文证据。

- `knowledge-base/papers/`
  每篇文献一个 paper record，记录 metadata、main idea、识别出的 method modules、paper-level workflow 和未解决问题。

- `knowledge-base/methods/`
  每个分析主题一个 Markdown 文件。这里是知识图谱的主体，用于比较同一方法在不同论文中的用法。

- `knowledge-base/registry/`
  轻量索引，包括 paper registry 和 method module registry，方便脚本和 agent 快速定位已有内容。

- `knowledge-base/sources/`
  PDF、Word supplement 或其他材料抽取出的原始文本证据。方法模块中的 evidence 应该能追溯到这里或原始文献。

## 方法模块写法

每个 method module 通常包含：

- `Module Summary`：该方法的目的、典型上游、输入、软件、输出和下游用途。
- `Cross-Paper Comparison`：不同文献中同一方法的核心差异。
- `Paper Records`：逐篇文献记录 evidence、中文解析、参数、软件、输入输出和 confidence。
- `Parameter Notes`：明确哪些参数已报告，哪些在抽取文本中没有报告。

写作原则：

- 忠实反映文献，不补论文没有写的内容。
- 英文 evidence 要足够完整，方便人工核对。
- 中文解析负责解释“作者做了什么”，不做过度推断。
- 如果一个方法只是辅助步骤，要明确标注。例如 COJO 或 LD clumping 可能只是 sensitivity analysis，不一定是主发现流程。
- 如果方法名相近但目的不同，要拆开。例如 PRS-PheWAS 和 gene-mask carrier PheWAS 不应混在一起。

## 新增文献流程

1. 抽取 PDF 或 supplement 文本到 `knowledge-base/sources/`。
2. 在 `knowledge-base/papers/` 新增 paper record。
3. 更新 `knowledge-base/ideas.md`，记录该文核心 idea 和贡献。
4. 根据文献实际方法检查已有 method modules。
5. 对已有模块追加该文记录，并比较与旧文献的参数和流程差异。
6. 对没有覆盖的新方法新增 method module。
7. 更新 `knowledge-base/registry/papers.yaml` 和 `knowledge-base/registry/method-modules.yaml`。
8. 运行校验和 overlap 检查。

## 常用命令

抽取 PDF 文本：

```powershell
python gwas-kg-literature\scripts\extract_pdf_text.py <paper.pdf> knowledge-base\sources\<citation-key>.md
```

检查候选方法是否已有模块：

```powershell
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "burden test"
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "LD pruning"
python gwas-kg-literature\scripts\check_module_overlap.py knowledge-base\methods "WGS vs WES"
```

校验 skill 结构：

```powershell
python C:\Users\86460\.codex\skills\.system\skill-creator\scripts\quick_validate.py gwas-kg-literature
```

## 给 AI Agent 的使用提示

如果把本项目交给 AI agent 使用，应要求 agent：

1. 先阅读 `gwas-kg-literature/SKILL.md`。
2. 解析新文献前先查 `knowledge-base/registry/method-modules.yaml` 和 `knowledge-base/methods/`。
3. 不要把所有遗传分析都归入 GWAS/meta-analysis；要按文献真实流程拆分。
4. 对每个方法记录 input、software、parameters、output、upstream 和 downstream。
5. 对已有方法重点记录“不同点”，相同点简要说明。
6. 保留足够英文 evidence，并写出忠实的中文解析。

## 当前定位

这个项目目前仍处于本地知识库开发阶段，尚未正式安装为 Codex skill。当前重点是把文献解析规则、知识库结构和方法模块稳定下来；验证成熟后，可以再考虑把 `gwas-kg-literature/` 加入 Codex skills 中复用。
