---
layout: default
img: hal9k
img_link: http://en.wikipedia.org/wiki/HAL_9000
caption: "In 2001 A Space Odyssey, HAL 9000 speaks in a calm voice and conversational manner in constrast to the humans."
title: FAQ
active_tab: faq
---

## (in) Frequently Asked Questions

### Reference books

* There is no official textbook for the course, but if you would like to read further about NLP and LLMs, here are recommended free/reference books:
    * [Speech and Language Processing (3rd ed.)](https://web.stanford.edu/~jurafsky/slp3/) by [Dan Jurafsky](http://www.stanford.edu/~jurafsky) and [James Martin](http://www.cs.colorado.edu/~martin).
    * [Foundations of Large Language Models](https://arxiv.org/pdf/2501.09223) by [Tong Xiao](https://www.nlplab.com/members/xiaotong) and [Jingbo Zhu](https://www.nlplab.com/members/zhujingbo.html).
    * [Natural Language Processing](https://github.com/jacobeisenstein/gt-nlp-class/blob/master/notes/eisenstein-nlp-notes.pdf) by [Jacob Eisenstein](https://jacobeisenstein.github.io/).
    * [Neural Network Methods for Natural Language Processing](http://u.cs.biu.ac.il/~yogo/nnlp.pdf) by Yoav Goldberg.

### Email &amp; Communication Policy

* We use **[{{ site.platform }}]({{ site.canvas }})** exclusively for all course announcements, discussions, submissions, and grades (Coursys and Gradescope are not used).
* For syllabus, quizzes, programming assignments, project, or exam clarification questions, **do not** email the instructor or TAs directly. Post on the [{{ site.forumname }}]({{ site.forum }}) so all students benefit from clarification responses.
* If you must email the instructor directly for personal matters inappropriate for the forum, use your SFU email address only and include `cmpt713:` as the subject prefix.
* Do not email the TAs directly (without cc:ing the instructor) under any circumstance.
* Before posting or emailing, **read this FAQ**.

### How to ask a question

How to ask a question on the [{{ site.forumname }}]({{ site.forum }}):

* Do not ask two or more unrelated questions in the same thread. Ask each question as a separate topic.
* First check your code on a CSIL Linux machine. If the problem goes away, the issue is with your local environment.
* Describe your computing environment, what steps reproduce the issue, and what you have already tried.
* Check existing threads before opening a new one.

### Grading

* The course grade is computed using the weighted breakdown listed on the [Course Information]({{ site.baseurl }}/index.html) page.
* Tentative grade cutoffs (subject to change):

  | **Final Grade** | **Final marks** |
  | A+ | >98 |
  | A  | >93 |
  | A- | >90 |
  | B+ | >85 |
  | B  | >80 |
  | B- | >75 |
  | C+ | >70 |
  | C  | >65 |
  | C- | >60 |
  | D  | >50 |
  | F  | &le;50 |
  {: .table}

### Quizzes, Programming Assignments &amp; Grace Days

* **Canvas Only**: All conceptual quizzes, programming assignments, and project deliverables are submitted and graded on [{{ site.platform }}]({{ site.canvas }}).
* **Online Conceptual Quizzes (10%)**: Quizzes 1–4 replace written conceptual homeworks and allow **unlimited attempts** before each quiz deadline.
* **Programming Assignments (8% — PA1 &amp; PA2, 4% each)**: Both programming assignments are **auto-graded only**; **no written report or notebook write-up is required**.
* All deadlines are 11:59 PM Pacific Time unless otherwise announced on Canvas.
* Each **programming assignment** comes with 2 grace days (provided you have a valid submission by the deadline). There are **no grace days** for online quizzes or final project deliverables.
* To request an extension due to a medical issue, submit the [official SFU Academic Concession Self-Declaration Form](https://www.sfu.ca/content/dam/sfu/students/academicsuccess/academicconcessions/2022-SFU_AcademicConcession_SelfDeclarationForm.pdf).

### Teams &amp; Collaboration Policy

* **Team size**: Teams consist of **{{ site.group.minsize }} to {{ site.group.maxsize }} students**. Teams are formed starting in **Week 2** (Project Launch) and finalized by Week 4.
* **Shared teams**: You work in the **same team** for both the programming assignments (PA1–PA2) and the final project.
* **Scaled project expectations**: Larger teams are welcome to tackle more ambitious research projects, with **proportionally higher expectations for project scope and deliverables**.
* **Individual contributions &amp; free-rider penalty**: Every project submission must include a clear individual contributions description (and git history / documentation as appropriate). **TAs review the contributions description during grading, and free-riders will incur grade penalties** (up to zero marks on group components if a member did not contribute).
* Use `git` for version control and effective collaboration.

### Academic Honesty

* Unacceptable behaviour in assignments and projects includes:
    * Handing in work that is not 100% your team's own work without proper citation/attribution.
    * Sharing code fragments across different teams.
    * Copying and obfuscating code.
    * Submitting work previously submitted for another course at any institution.
* Unacceptable behaviour in exams includes:
    * Using any unpermitted resources or unauthorized software/network access during an in-person CSIL computer exam.
    * Looking at another student's screen or paper during an exam.
* See Simon Fraser University's [Policy S10-01](https://www.sfu.ca/policies/gazette/student/s10-01.html).
* Minimum requested penalties: `-100%` on the assignment/component for coursework dishonesty, and an `F` in the course for exam dishonesty, reported on your University record.

### CSIL

* For remote access to CSIL, set up [SFU VPN](https://www.sfu.ca/information-systems/services/sfu-vpn.html) and follow the [CSIL remote access guide](https://www.sfu.ca/fas/computing/support/csil/remote-access.html).
* CSIL SSH runs on port 24: `ssh -p 24 [username]@csil-cpu1.csil.sfu.ca`.
* Clone your repositories inside `$HOME` (not inside `$HOME/sfuhome`).
* Review the [CSIL guide to Linux](https://www.sfu.ca/fas/computing/support/csil/unix.html) and [CSIL hardware](https://www.sfu.ca/fas/computing/support/csil/hardware.html) if you are new to CSIL Linux machines.

### Exams

* Both the **Midterm Exam (15%, Week 7)** and **Final Exam (25%, Exam Period)** are held **in-person on CSIL computers**.
* **Fall 2026 rules apply**: Sample exams will be provided; a **calculator** and **one page (double-sided) cheat sheet** are allowed.
* **Exam scope**:
    * **Midterm**: Weeks 1–6 classic NLP/ML concepts and gradient calculations.
    * **Final**: ~80–85% Transformers, pretraining, and posttraining (conceptual, quantitative, and diagnostic analysis) + ~15–20% advanced topics, with light continuity from Weeks 1–6 foundations.
* If you must miss an exam due to a valid medical emergency, contact the instructor prior to the exam and submit official documentation. **Make-up exams will not be given under any circumstances.**

### Mark Appeals

* Requests for re-evaluation must be submitted to the course instructor within two weeks after marks are released (or before the final exam, whichever comes first). TAs only correct arithmetic or data-entry errors.
* Re-evaluation covers the entire deliverable and the resulting mark may increase or decrease.

### Disclaimers

* All course information on this website is tentative and subject to change. Confirm official deadlines and announcements on [{{ site.platform }}]({{ site.canvas }}) and in class.
