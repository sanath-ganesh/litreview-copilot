===== LITERATURE REVIEW OUTPUT =====

# Literature Review on AI for drug discovery

## Overall Synthesis

Recent advances in artificial intelligence are reshaping the drug discovery pipeline, particularly in
hit identification, de novo molecule generation, and prediction of ADMET properties. Deep learning
models trained on large chemical and biological datasets are enabling faster exploration of chemical
space compared to traditional high-throughput screening. However, issues related to data quality,
model interpretability, and real-world validation still limit widespread adoption in regulated
pharmaceutical environments. Hybrid approaches that combine expert-driven domain knowledge with
data-driven models, along with tighter integration between wet-lab and in-silico experiments, are
emerging as promising directions.

## Individual Papers

### 1. Deep learning for drug discovery: opportunities, challenges and future directions

Citation: Author A., Author B. (2018). Deep learning for drug discovery: opportunities, challenges
and future directions. Journal of Computational Drug Design.

Summary:
- **Research question:** How can deep learning methods improve different stages of the drug
  discovery pipeline compared to traditional machine learning and physics-based approaches?
- **Methods:** Survey and benchmarking of convolutional, recurrent, and graph neural networks on
  tasks such as virtual screening, QSAR modeling, and activity prediction; comparison to
  classical ML baselines.
- **Key results:** Demonstrates that deep neural networks can outperform traditional models on a
  variety of ligand-based prediction tasks when sufficient data is available, especially using
  graph-based molecular representations.
- **Limitations:** Limited discussion of prospective validation and regulatory considerations; many
  results are based on curated benchmark datasets that may not reflect noisy industrial settings.

### 2. Generative models for de novo drug design using deep reinforcement learning

Citation: Author C., Author D. (2019). Generative models for de novo drug design using deep
reinforcement learning. AI in Medicinal Chemistry.

Summary:
- **Research question:** Can generative deep learning models propose novel molecules with desired
  biological and physicochemical properties?
- **Methods:** Combines recurrent neural networks for SMILES generation with reinforcement learning
  to bias the generation process towards target-specific activity and developability criteria.
- **Key results:** The model generates chemically valid, novel compounds enriched for predicted
  activity on the chosen target compared to random baselines; showcases ability to optimize
  multiple objectives (e.g., potency, logP, synthetic accessibility).
- **Limitations:** Evaluation remains largely in silico with no extensive experimental validation;
  policy learning can be unstable and sensitive to reward design.

### 3. Graph neural networks for molecular property prediction in drug discovery

Citation: Author E. et al. (2020). Graph neural networks for molecular property prediction in drug
discovery. Proceedings of the Conference on AI for Drug Development.

Summary:
- **Research question:** Do graph neural networks (GNNs) provide performance and representation
  advantages for molecular property prediction tasks relevant to drug discovery?
- **Methods:** Evaluates several GNN architectures (GCN, GAT, message passing networks) on public
  and proprietary datasets for solubility, toxicity, and bioactivity prediction, comparing with
  fingerprint-based models.
- **Key results:** GNNs achieve state-of-the-art performance on many tasks, particularly when
  labeled data is abundant; they can capture subtle structure–activity relationships that elude
  simpler descriptors.
- **Limitations:** Training is computationally intensive; models are less interpretable than
  traditional QSAR models; performance gains diminish on very small datasets.

### 4. AI-driven virtual screening for hit discovery

Citation: Author F., Author G. (2021). AI-driven virtual screening for hit discovery. Drug
Discovery Today.

Summary:
- **Research question:** How effective are AI-driven virtual screening pipelines at identifying hit
  compounds compared to classical docking and similarity-based approaches?
- **Methods:** Integrates docking scores, ligand-based models, and deep learning classifiers into
  an ensemble virtual screening workflow evaluated on retrospective case studies and one prospective
  hit-finding campaign.
- **Key results:** The AI-augmented workflow increases hit rates and chemical diversity of hits
  relative to baseline virtual screening protocols, while reducing the number of compounds that need
  to be tested experimentally.
- **Limitations:** Case studies are limited in scope; pipeline is complex and requires significant
  engineering and curation; generalization to other targets is not fully established.

### 5. Challenges and opportunities of AI in pharmaceutical R&D

Citation: Author H., Author I. (2022). Challenges and opportunities of AI in pharmaceutical R&D.
Nature Reviews Drug Discovery.

Summary:
- **Research question:** What are the key technical, organizational, and regulatory challenges in
  adopting AI across pharmaceutical R&D, including drug discovery?
- **Methods:** Expert review combining literature analysis with interviews and case studies from
  pharma and biotech organizations that have deployed AI systems.
- **Key results:** Identifies major bottlenecks: fragmented data infrastructure, lack of standardized
  benchmarks, limited interpretability, and cultural resistance. Highlights successful examples where
  AI reduced cycle times in hit-to-lead and lead optimization stages.
- **Limitations:** High-level and qualitative; does not provide detailed algorithmic comparisons;
  some examples are proprietary and not fully described.
