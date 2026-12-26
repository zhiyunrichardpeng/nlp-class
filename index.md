---
layout: default
img: C-3PO
img_link: "http://en.wikipedia.org/wiki/Languages_in_Star_Wars"
caption: "In Star Wars, C-3PO is fluent in over six million forms of communication."
title: Course Information
active_tab: main_page
---

## {{ site.course_code }}: Natural Language Processing <span class="text-muted">{{ site.semester }} ({{ site.course_level }})</span>

Imagine a world where you can pick up a phone and talk in English,
while at the other end of the line your words are [spoken in
Chinese](https://www.youtube.com/watch?v=Nu-nlQqFCKg). Imagine a
[computer animated representation of
yourself](http://mitpress.mit.edu/books/embodied-conversational-agents)
speaking fluently what you have written in an email. Imagine a computer [writing new poetry and stories](https://www.gwern.net/GPT-3) from a prompt or [generating art
based on descriptions](https://huggingface.co/spaces/stabilityai/stable-diffusion). Imagine
automatically uncovering protein/drug interactions in [petabytes
of medical abstracts](http://fable.chop.edu/). Imagine feeding a
computer an ancient script that no living person can read, then
listening as [the computer reads aloud in this dead
language](https://isi.edu/natural-language/mt/decipher.html).
Imagine a computer that can [do better than humans at answering
questions](https://www.youtube.com/watch?v=lI-M7O_bRNg).

Natural Language Processing (NLP) is the automatic analysis and generation of human
languages by computational algorithms. In this **graduate course ({{ site.course_code }})**,
we explore the linguistic, mathematical, and practical foundations of modern NLP systems
and Large Language Models (LLMs)—from tokenization, probabilistic language modeling, and
text classification to neural sequence models, Transformers, pretraining, parameter-efficient
adaptation, post-training and alignment, retrieval-augmented generation (RAG), LLM agents,
NLP safety, generative architectures (CNNs, VAEs, and diffusion models) applied to language,
and grounded multimodal language understanding.

#### Instructor
* [Zhiyun (Richard) Peng](https://zhiyunrichardpeng.github.io/) (`zpa18@sfu.ca`)

#### Teaching Assistants
{% for ta in site.tas %}
* {{ ta.name }}{% if ta.email != "TBD" %} (`{{ ta.email }}`){% endif %}, Office hour: {{ ta.officehour }}.
{% endfor %}

#### Asking for help
* Ask for help on the [{{ site.forumname }}]({{ site.forum }})
* Instructor office hours: {{ site.officehour }}
* <b>No emails</b> to the TAs; send emails to the instructor strictly for personal matters
* Use only your SFU email address and include `cmpt713:` as the subject prefix
* Always post course questions to the [{{ site.forumname }}]({{ site.forum }}) instead of emailing so all students benefit from clarifications.

#### Time and place
* **Section**: {{ site.course_section }}
* **Term dates**: {{ site.calendar_term_dates }} (SFU Reading Break: {{ site.reading_break }}; Exam Period: {{ site.exam_period }})
* **Lectures**:
  * **Tuesday**: 1:30 PM – 2:20 PM, **BLU 10021** (Blusson Hall, Burnaby campus)
  * **Thursday**: 12:30 PM – 2:20 PM, **BLU 10021** (Blusson Hall, Burnaby campus)
* **Last day of classes**: {{ site.lastday }}
* **Course platform**: [{{ site.platform }}]({{ site.canvas }}) only (Coursys and Gradescope are not used)

#### Prerequisites &amp; Requirements
There are no formal prerequisites for this graduate course; however, students are expected to be comfortable with the following:
* **Proficiency in Python**: Programming assignments are implemented in Python using NumPy and PyTorch.
* **Calculus and Linear Algebra** (MATH 151, MATH 232/240 or equivalent): Comfort with multivariable derivatives and matrix calculus.
* **Basic Probability and Statistics** (CMPT 210 or STAT 270 or equivalent).
* **Basic Machine Learning** (CMPT 726 / CMPT 410 or equivalent): Strongly recommended.
* **Self-Learning Tutorials**: Optional self-learning tutorials (Tutorials 0–10) are provided on the [Schedule]({{ site.baseurl }}/schedule.html) to review prerequisite math, Python/Unix, and PyTorch fundamentals.

#### Reference Books &amp; Materials
* No required paid textbook. Free online readings and lecture slides are provided via the course website and [{{ site.platform }}]({{ site.canvas }}).
* Recommended references:
  * [Speech and Language Processing (3rd ed.)](https://web.stanford.edu/~jurafsky/slp3/) by [Dan Jurafsky](http://www.stanford.edu/~jurafsky) and [James Martin](http://www.cs.colorado.edu/~martin).
  * [Natural Language Processing](https://github.com/jacobeisenstein/gt-nlp-class/blob/master/notes/eisenstein-nlp-notes.pdf) by [Jacob Eisenstein](https://jacobeisenstein.github.io/).
  * [A Primer on Neural Network Models for Natural Language Processing](http://u.cs.biu.ac.il/~yogo/nnlp.pdf) by Yoav Goldberg (see also [Neural Network Methods for Natural Language Processing](http://www.morganclaypool.com/doi/10.2200/S00762ED1V01Y201703HLT037)).
  * [Foundations of Large Language Models](https://arxiv.org/pdf/2501.09223) by [Tong Xiao](https://www.nlplab.com/members/xiaotong) and [Jingbo Zhu](https://www.nlplab.com/members/zhujingbo.html).

#### Grading
All quizzes, programming assignments, and project deliverables are submitted and graded exclusively on **[{{ site.platform }}]({{ site.canvas }})** (Coursys and Gradescope are not used). The grading breakdown totals **100%**:

* **Online Conceptual Quizzes ({{ site.quizzes.total_weight }})**
  * Canvas-only online quizzes (Quizzes 1–4, Weeks 1–9) replacing written conceptual assignments.
  * **Unlimited attempts** are allowed before each quiz deadline.
* **Programming Assignments (8% total — 4% each)**
  * Completed in your course team (**{{ site.group.minsize }}–{{ site.group.maxsize }} students**, same team as the Final Project).
  * **Auto-graded only** (no written report or notebook write-up required).
  {% for hw in site.programming_homeworks %}{% if hw.enabled %}
  * **{{ hw.label }}**: [{{ hw.title }}]({{ site.baseurl }}/{{ hw.page }}) ({{ hw.weight }}) — Out {{ hw.startdate }}, Due {{ hw.deadline }}
  {% endif %}{% endfor %}
* **Midterm Exam ({{ site.exams.midterm.weight }})**
  * {{ site.exams.midterm.date }} — {{ site.exams.location }}.
  * Focuses on **{{ site.exams.midterm.focus }}**.
* **Final Exam ({{ site.exams.final.weight }})**
  * {{ site.exams.final.date }} — {{ site.exams.location }}.
  * Focuses on **{{ site.exams.final.focus }}**.
* **Final Project ({{ site.project_dates.total_weight }} total)** — Launched {{ site.project_dates.launch }} (teams of **{{ site.group.minsize }}–{{ site.group.maxsize }} students**):
  * Project Proposal: {{ site.project_dates.proposal_weight }} — Due {{ site.project_dates.proposal }}
  * Project Milestone: {{ site.project_dates.milestone_weight }} — Due {{ site.project_dates.milestone }}
  * Video &amp; Live Presentation: {{ site.project_dates.presentation_weight }} — {{ site.project_dates.presentation }} *(Live presentations take place in Week 13; the instructor takes live notes and forwards them to the TA.)*
  * Final Report &amp; Code: {{ site.project_dates.report_code_weight }} — Due {{ site.project_dates.report_code }} *(The TA grades Video &amp; Live Presentation together with Report &amp; Code in a unified evaluation during the Exam Period.)*
* **Participation (3%)**: In-person lecture attendance.

#### Teamwork &amp; Project Policy
* Students form teams of **{{ site.group.minsize }}–{{ site.group.maxsize }} members** in Week 2 and remain in the same team for both programming assignments and the final project.
* Project scope and deliverables are scaled to team size (teams of 3 are expected to take on proportionally broader experimental scope than teams of 2).
* Every project submission must include a clear **individual contributions description**; TAs review these descriptions during grading, and **free-riders will receive grade penalties**.

#### Exams
* Both the Midterm and Final exams are held **in-person on CSIL computers** (exact room TBD).
* **Fall 2026 exam rules apply**:
  * Sample exams will be provided for both the midterm and final exam.
  * A **calculator** and **one page (double-sided) cheat sheet** are allowed.
* **Midterm scope**: {{ site.exams.midterm.focus }}.
* **Final scope**: {{ site.exams.final.focus }}.
