from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Assessment Design</p>
    <h1>Assessment</h1>
    <p>Listening, reading, grammar, speaking, and writing assessments I've
    designed from the ground up, each documented with explicit validity,
    reliability, and test-design reasoning &mdash; not just the test items
    themselves.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <article class="resource">
      <p class="meta">Listening · Advanced Low · Teacher edition with answer key</p>
      <h3>Listening Assessment &mdash; Note-Taking, Pronunciation, Comprehension &amp; Grammar</h3>
      <p>A four-section, 50-minute listening assessment that treats listening
      as more than comprehension alone. Section I has students take guided
      notes from a short academic talk and answer from notes only, testing
      note-taking as a skill in its own right. Section II checks receptive
      pronunciation awareness &mdash; word-stress recognition and decoding
      connected speech ("gonna," "didja") into standard form. Section III is
      a conversation-based comprehension test (main idea, detail, inference,
      speaker attitude) with the same length-balanced answer choices used
      throughout my assessments. Section IV recycles the same conversation
      for a grammar-in-context cloze and error correction targeting passive
      voice, reported-speech backshift, and subject-verb agreement &mdash;
      so grammar is assessed as it actually appears in spoken discourse,
      not in isolation.</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <caption>Time &amp; point allocation</caption>
          <thead>
            <tr><th scope="col">Section</th><th scope="col">Focus</th><th scope="col">Time</th><th scope="col">Points</th></tr>
          </thead>
          <tbody>
            <tr><td>I. Note-Taking</td><td>Guided outline + short answer</td><td>15 min</td><td>15</td></tr>
            <tr><td>II. Pronunciation</td><td>Word stress, connected speech</td><td>10 min</td><td>10</td></tr>
            <tr><td>III. Listening Comprehension</td><td>Main idea, detail, inference, attitude</td><td>15 min</td><td>15</td></tr>
            <tr><td>IV. Grammar in Context</td><td>Cloze passage + error correction</td><td>10 min</td><td>10</td></tr>
            <tr><td><strong>Total</strong></td><td></td><td><strong>50 min</strong></td><td><strong>50</strong></td></tr>
          </tbody>
        </table>
      </div>
      <a class="download" href="downloads/Bich_Nguyen_Listening_Assessment_AdvLow.pdf">Download assessment + answer key <span class="filesize">(PDF, 80 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Reading · Intermediate Low</p>
      <h3>Reading Assessment &mdash; Intermediate Low</h3>
      <p>Four reading passages (two narrative, two expository) written for
      the Intermediate Low proficiency level, each followed by five
      comprehension questions covering main idea, detail, inference,
      organization, and vocabulary-in-context. Answer choices are held to a
      consistent length across options so length doesn't cue the correct
      answer, and distractors reflect plausible misreadings rather than
      clearly irrelevant choices.</p>
      <a class="download" href="downloads/Bich_Nguyen_Reading_Assessment_IntLow.pdf">Download assessment <span class="filesize">(PDF, 78 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Grammar · Advanced Low · Teacher edition with answer key</p>
      <h3>Grammar Assessment &mdash; Present Perfect &amp; Future Tense</h3>
      <p>Two parallel 40-minute test forms (A and B) targeting present perfect
      and future tense at Advanced Low, so the test can be re-administered
      (e.g., as pretest/posttest) without a practice effect. Each form moves
      from controlled recognition (multiple choice) to controlled production
      (fill-in-the-blank, error correction) to freer production (sentence
      transformation, guided writing).</p>
      <div class="data-table-wrap">
        <table class="data-table">
          <caption>Time &amp; point allocation per form</caption>
          <thead>
            <tr><th scope="col">Part</th><th scope="col">Focus</th><th scope="col">Time</th><th scope="col">Points</th></tr>
          </thead>
          <tbody>
            <tr><td>I. Multiple Choice</td><td>Recognition (10 items)</td><td>8 min</td><td>10</td></tr>
            <tr><td>II. Fill in the Blank</td><td>Controlled production (10 items)</td><td>10 min</td><td>10</td></tr>
            <tr><td>III. Error Correction</td><td>Editing (5 items)</td><td>8 min</td><td>5</td></tr>
            <tr><td>IV. Sentence Transformation</td><td>Guided production (5 items)</td><td>8 min</td><td>10</td></tr>
            <tr><td>V. Guided Writing</td><td>Free production (1 task)</td><td>6 min</td><td>10</td></tr>
            <tr><td><strong>Total</strong></td><td></td><td><strong>40 min</strong></td><td><strong>45</strong></td></tr>
          </tbody>
        </table>
      </div>
      <a class="download" href="downloads/Bich_Nguyen_Grammar_Tests_AdvLow_TeacherKey.pdf">Download assessment + answer key <span class="filesize">(PDF, 116 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Speaking &amp; Writing · Language Assessment Task (LAT) portfolio</p>
      <h3>Speaking &amp; Writing Language Assessment Tasks</h3>
      <p>A five-part assessment portfolio: a 12-item oral test and matching
      speaking rubric, a parallel writing test and rubric, and a Can-Do
      self- and peer-evaluation project. Items progress from Novice to
      Superior and sample varied task types &mdash; description, narration,
      opinion, problem resolution, and quote interpretation &mdash; using the
      GRASPS framework (Goal, Role, Audience, Situation, Product, Standards)
      for authentic, real-world relevance. Every item specifies exact
      preparation and response time, and every response is scored against the
      same analytic rubric with concrete, observable band descriptors to
      reduce rater disagreement.</p>
      <a class="download" href="downloads/Bich_Nguyen_Speaking_Writing_LAT_Portfolio.pdf">Download assessment portfolio <span class="filesize">(PDF, 139 KB)</span></a>
    </article>

  </div>
</section>

<section class="section section--panel">
  <div class="wrap prose">
    <h2>How I think about assessment design</h2>
    <p>Across all four of these projects I apply the same three principles:
    <strong>validity</strong> (does the item measure the construct it claims
    to?), <strong>reliability</strong> (would the same student get a
    consistent score across raters, forms, or occasions?), and
    <strong>test design</strong> (does item type and sequencing sample a
    broad, representative range of the skill, rather than one narrow slice of
    it?). This framework comes directly from my graduate coursework in
    language assessment and from the AI-integrated assessment work described
    on the <a href="research.html">Academic Research</a> page.</p>
  </div>
</section>
"""

write("assessment.html", page(
    title="Assessment",
    description="Listening, reading, grammar, speaking, and writing assessments designed by Bich Nguyen, with validity, reliability, and test-design documentation.",
    current="assessment.html",
    body=body,
))
