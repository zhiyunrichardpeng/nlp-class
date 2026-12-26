---
layout: default
img: escherbabel
img_link: http://en.wikipedia.org/wiki/Tower_of_Babel_(M._C._Escher)
caption: "1928 woodcut by M. C. Escher showing the Tower of Babel."
title: "Project"
active_tab: project
---

# Final Project ({{ site.project_dates.total_weight }} of Course Grade)

<span class="text-info"><strong>Launched:</strong> {{ site.project_dates.launch }}</span> |
<span class="text-warning"><strong>Final Report &amp; Code Due:</strong> {{ site.project_dates.report_code }}</span>

The class project is an opportunity for you to apply your graduate NLP and LLM skills towards an in-depth application and/or research problem. Your project should aim to answer a scientific question and provide genuine experimental or theoretical insight similar to typical NLP research papers.

All project deliverables are submitted and graded exclusively on **[{{ site.project_dates.submit_platform }}]({{ site.project_dates.submit_url }})** (Coursys and Gradescope are not used).

## Team Size, Scope &amp; Accountability Policy

* **Team size**: **{{ site.group.minsize }}–{{ site.group.maxsize }} students** per team, formed starting in **Week 2** (finalized by Week 4).
* **Shared team across coursework**: You remain in the **same team** for both the programming assignments (PA1–PA2) and the final project.
* **Deliverables scaled to team size**: Project scope, experimental depth, and deliverables are scaled to team size (teams of 3 are expected to take on proportionally broader scope than teams of 2).
* **Individual contributions &amp; free-rider penalty**: Every project submission must include a clear **Breakdown of Contributions** describing what each team member did. TAs carefully review these contribution descriptions during grading, and **free-riders will receive grade penalties** (reduced individual marks).

## Project Ideas

Pick a topic you are passionate about and ensure you have a well-defined dataset and evaluation protocol.

Below is a reference list of [project proposals](https://1sfu-my.sharepoint.com/:w:/g/personal/zpa18_sfu_ca/IQDCRv1c6SI7S4r2kZUM5WjiAa3ffDGkJ5pjVHR0z3sdw6k?e=EFqjLT) (including low-resource/Indigenous language processing and multimodal/physically based AI directions).

Possible project types include:
* Re-implementing / reproducing a recent NLP paper and conducting systematic ablations
* Applying or adapting an existing neural/LLM architecture to a new NLP task, language, or domain
* Designing and evaluating a new NLP model, post-training/alignment method, RAG pipeline, or LLM agent system
* Investigating NLP safety, robustness, hallucination, evaluation benchmarks, or interpretability
* Experimental and/or theoretical analysis of a language model, generative text model, or grounded multimodal NLP system

For inspiration, browse recent papers at top venues:
* NLP: ACL, EMNLP, TACL, NAACL, EACL ([ACL Anthology](https://aclanthology.org/))
* Machine Learning: NeurIPS, ICLR, ICML
* Past student projects: [past terms]({{ site.baseurl }}/project_titles.html) and [Stanford CS224n](https://nlp.stanford.edu/courses/cs224n/)
* Datasets &amp; tools: [Resources]({{ site.baseurl }}/resources.html)

## Project Deliverables &amp; Timeline

### 1. Project Proposal ({{ site.project_dates.proposal_weight }} — Due {{ site.project_dates.proposal }})

Submit a PDF (`proposal.pdf`, 1–2 pages in [ACL/EMNLP conference format](https://github.com/acl-org/acl-style-files) — [Overleaf template](https://www.overleaf.com/latex/templates/association-for-computational-linguistics-acl-conference/jvxskxpnznfj)) on [{{ site.project_dates.submit_platform }}]({{ site.project_dates.submit_url }}) covering:

* **Problem Statement &amp; Motivation**: Target task, specific research question/aspect you aim to improve, and motivation.
* **Related Work**: Brief survey of relevant papers (with BibTeX citations) and how your work relates to them.
* **Approach**: Algorithms, models, and training/alignment/evaluation methods you plan to use.
* **Experimental Setup**: Datasets, implementation plan (what is reused vs. original), evaluation metrics, and baselines.
* **Timeline &amp; Work Breakdown**: Planned milestone goals and clear allocation of responsibilities across all team members (scaled appropriately to your team size of {{ site.group.minsize }}–{{ site.group.maxsize }}).

### 2. Project Milestone ({{ site.project_dates.milestone_weight }} — Due {{ site.project_dates.milestone }})

Submit a PDF (`milestone.pdf`, 3–6 pages in ACL/EMNLP format) on [{{ site.project_dates.submit_platform }}]({{ site.project_dates.submit_url }}) describing your progress so far and concrete plans for the final 3 weeks:

* **Progress &amp; Challenges**: Completed pipeline/baselines, data analysis, and issues encountered.
* **Preliminary Results**: Initial quantitative/qualitative findings and error analysis.
* **Remaining Plan**: Concrete experiments and deliverables planned before Week 13 presentations.
* **Breakdown of Contributions**: Updated summary of each team member's contributions to date.

### 3. Video &amp; Live Presentation ({{ site.project_dates.presentation_weight }} — {{ site.project_dates.presentation }})

* **Live Presentations**: Held in-class during **Week 13** ({{ site.project_dates.presentation_location }}; exact schedule and time slots will be posted on Canvas). During the live presentations, **the instructor takes live evaluation notes and sends them to the TA**.
* **Project Video**: Due in Week 13 prior to the live presentations (exact deadline and length guidelines posted on Canvas). Submit an accessible video link (OneDrive, Google Drive, or YouTube) or upload via Canvas as instructed.
* **Unified TA Grading**: The TA grades **Video &amp; Live Presentation (10%)** together with **Final Report &amp; Code (20%)** during the Exam Period, combining the instructor's live presentation notes with your submitted video, report, and code.

### 4. Final Project Report &amp; Code ({{ site.project_dates.report_code_weight }} — Due {{ site.project_dates.report_code }})

Submit the following on [{{ site.project_dates.submit_platform }}]({{ site.project_dates.submit_url }}) under `Final Project Report & Code`:

* **`report.pdf`**: Final research report in ACL/EMNLP conference format, including:
  * **Introduction**: Problem motivation, objectives, and key findings.
  * **Related Work**: Relevant prior literature with BibTeX references.
  * **Approach**: Clear explanation of models/algorithms (with mathematical notation and diagrams) and explicit disclosure of any external code/models used.
  * **Experiments &amp; Analysis**: Datasets, baselines, metrics, quantitative tables/plots, qualitative examples, and ablations.
  * **Conclusion &amp; Limitations**: Key takeaways, limitations, and future directions.
  * **Breakdown of Contributions (Required)**: Detailed, honest breakdown of each team member's individual contributions. *TAs review this section during grading, and free-riders will incur grade penalties.*
* **`source.zip`** (and GitHub repository link): Your source code, `project.ipynb` (if applicable), `requirements.txt`, and clear instructions to reproduce results. Do not include large datasets or model weights in the zip file (link to SFU Vault / Hugging Face / cloud storage if needed).
* **`output.zip`** (if applicable): Evaluation scripts and test outputs needed to verify reported results.

Helpful presentation guides: [CS224u Presenting Your Work (PDF)]({{ site.baseurl }}/assets/cached/cs224u/cs224u-2019-presenting.pdf) and [video tutorial](https://www.youtube.com/watch?v=WXLb4h2A724).

There are **no grace days** for project deliverables — please submit early and verify your uploads on Canvas.

## Project Grading Framework ({{ site.project_dates.total_weight }} Total)

| Component | Course Weight | Timeline &amp; Evaluation |
| :--- | :---: | :--- |
| **Project Proposal** | {{ site.project_dates.proposal_weight }} | Due {{ site.project_dates.proposal }} (Canvas) |
| **Project Milestone** | {{ site.project_dates.milestone_weight }} | Due {{ site.project_dates.milestone }} (Canvas) |
| **Video &amp; Live Presentation** | {{ site.project_dates.presentation_weight }} | {{ site.project_dates.presentation }} — Live talks in Wk 13 (instructor takes notes &amp; sends to TA); graded by TA together with Report &amp; Code |
| **Final Report &amp; Code** | {{ site.project_dates.report_code_weight }} | Due {{ site.project_dates.report_code }} (Canvas) — Unified TA grading with Video &amp; Live Presentation |
| **Total** | **{{ site.project_dates.total_weight }}** | Evaluated on originality, technical substance (scaled to team size), experimental rigor, clarity, and individual contributions |
{: .table}
