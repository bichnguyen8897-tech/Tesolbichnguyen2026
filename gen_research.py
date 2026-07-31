from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Scholarship &amp; Coursework</p>
    <h1>Academic Research</h1>
    <p>My graduate research centers on how large language models can support
    &mdash; and where they should not replace &mdash; human judgment in
    language assessment, alongside earlier coursework on vocabulary and
    curriculum evaluation.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <article class="resource">
      <p class="meta">Literature review · Graduate coursework</p>
      <h3>Automated Essay Scoring and Large Language Models: A Literature Review</h3>
      <p>Traces the history of Automated Essay Scoring from its earliest
      statistical tool, Project Essay Grade (Page, 1966), through Latent
      Semantic Analysis, neural network and pretrained transformer methods,
      up to today's Large Language Models &mdash; comparing each generation's
      correlation with human raters and its limitations (surface-feature
      reliance, cost of retraining, inability to capture meaning). Closes by
      identifying an open gap in the literature: how well fine-tuned LLMs can
      approximate human rater judgment at scale in high-stakes writing
      assessment.</p>
      <a class="download" href="downloads/Literature_Review_AES_and_LLMs.pdf">Download literature review <span class="filesize">(PDF, 73 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Term paper · Graduate coursework · Empirical case study</p>
      <h3>Lexical Coverage and Readability in an ESL Reading Textbook: A Case Study of <em>Reading Explorer 2</em> (Third Edition)</h3>
      <p>Examines lexical coverage &mdash; the percentage of words in a text a
      reader already knows &mdash; and readability as predictors of reading
      comprehension, building on Laufer (1989), Hu and Nation (2000), and
      Schmitt, Grabe, and Jiang (2011). Calculates lexical coverage and
      Flesch Reading Ease scores chapter-by-chapter for <em>Reading
      Explorer 2</em> (Third Edition). <strong>Findings:</strong> lexical
      coverage ranged from 86.86% to 98.81% and Flesch Reading Ease scores
      ranged from 66.55 to 77.30 across chapters, placing most chapters at
      an instructional level &mdash; comprehensible with teacher support
      rather than fully independent reading &mdash; with direct implications
      for how teachers and curriculum designers choose leveled reading
      materials.</p>
      <a class="download" href="downloads/Term_Paper_Reading_Explorer_Lexical_Coverage.pdf">Download term paper <span class="filesize">(PDF, 147 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Curriculum evaluation project</p>
      <h3>Evaluation of a National English Curriculum (Grades 1&ndash;2)</h3>
      <p>An evaluation of Vietnam's Ministry of Education and Training
      General Education Program for introductory English (Grades 1&ndash;2,
      ages 6&ndash;7), analyzing its purpose, goals, content, and pedagogy
      &mdash; including its use of Total Physical Response, task-based
      learning, and project-based learning to build early cultural awareness
      and foundational language skills ahead of English becoming a compulsory
      subject in Grade 3. The evaluation examines the curriculum's student
      and environment analysis and its implementation feasibility, flagging
      the urban&ndash;rural resource gap and heavy reliance on informal,
      in-class assessment, and closes with policy recommendations: continuous
      teacher training, regionally flexible pacing and materials, and pilot
      programs ahead of nationwide rollout.</p>
      <a class="download" href="downloads/Curriculum_Evaluation_Project.pdf">Download evaluation <span class="filesize">(PDF, 106 KB)</span></a>
    </article>

  </div>
</section>

<section class="section section--dark">
  <div class="wrap prose">
    <h2>Conference &amp; professional development</h2>
    <p>Presentations and workshops at I-TESOL and TESOL conferences on
    teaching methodology, curriculum, assessment, and classroom technology,
    along with an Educational Administration Workshop &mdash; see the
    <a href="about.html">CV</a> for details.</p>
  </div>
</section>
"""

write("research.html", page(
    title="Academic Research",
    description="Academic research by Bich Nguyen, including a literature review on automated essay scoring and LLMs, a case-study term paper on lexical coverage, and a curriculum evaluation.",
    current="research.html",
    body=body,
))
