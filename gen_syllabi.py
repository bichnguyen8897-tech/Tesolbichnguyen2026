from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Course Design</p>
    <h1>Syllabi</h1>
    <p>Four full syllabi from courses I designed and taught at the English
    Language Center, Brigham Young University's intensive English program for
    adult learners. Each syllabus sets out course emphasis, learning outcomes
    tied to the ACTFL proficiency scale, required materials, and grading.</p>
    <ul class="scale-rule">
      <li>Novice</li>
      <li>Intermediate</li>
      <li>Advanced</li>
      <li>Superior</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <article class="resource">
      <p class="meta">Foundation level · Grammar</p>
      <h3>Grammar Foundation</h3>
      <p>Focuses on the learning and application of traditional grammar
      structures and concepts in both speaking and writing. Course emphasis:
      45% grammar form, 45% speaking (meaning/use), 10% writing.</p>
      <p><strong>Selected learning outcomes:</strong> students notice target
      grammar in listening and reading, use target grammar appropriately in
      spoken and written English, and engage in level-appropriate tasks such
      as narrating and describing across major time frames.</p>
      <a class="download" href="downloads/Syllabus_Foundation_Grammar.pdf">Download syllabus <span class="filesize">(PDF, 136 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Foundation level · Speaking &amp; Grammar</p>
      <h3>Speaking &amp; Grammar Foundations</h3>
      <p>Focuses on (1) the production of accurate grammar in oral language
      and (2) accurate pronunciation in spontaneous speech. Writing supports
      grammar-form learning, but the emphasis stays on oral development of
      target grammar; students also learn and apply pronunciation techniques.</p>
      <p><strong>Selected learning outcomes:</strong> students notice target
      grammar mainly through listening, use target grammar to participate
      appropriately in simple conversation, and use correct intonation for
      statements and questions.</p>
      <a class="download" href="downloads/Syllabus_Foundation_Speaking_and_Grammar.pdf">Download syllabus <span class="filesize">(PDF, 208 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Foundation level · Reading</p>
      <h3>Reading Foundation</h3>
      <p>Helps students improve reading ability by focusing on understanding
      main ideas and details, implementing reading strategies, acquiring new
      vocabulary, phonetic decoding, extensive reading, and oral/reading
      fluency. Course emphasis: 70% reading (skills/strategies, vocabulary,
      fluency, and oral fluency &amp; pronunciation), 15% listening &amp;
      speaking, 10% writing, 5% grammar.</p>
      <p><strong>Selected learning outcomes:</strong> students understand
      explicit main ideas and details in level-appropriate text, implement
      reading strategies such as previewing and scanning, acquire new
      vocabulary using context clues, and read level-appropriate text aloud
      comprehensibly.</p>
      <a class="download" href="downloads/Syllabus_Foundation_Reading.pdf">Download syllabus <span class="filesize">(PDF, 140 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Advanced level · Grammar</p>
      <h3>Advanced Grammar</h3>
      <p>Moves from an emphasis on spoken accuracy toward written accuracy.
      Students learn grammar principles and concepts, then apply them to
      spontaneously produced written and spoken text.</p>
      <p><strong>Grading:</strong> a proficiency grade (grammar tests 40%,
      midterms &amp; final 20%, presentations 20%, speaking &amp; writing
      10%) and a separate learning-experience grade for active participation.
      A minimum proficiency score above 74% is generally required to advance
      to the next level. The course includes a late-assignment policy: late
      proficiency work does not automatically lose points if completed before
      the next grade-report date.</p>
      <a class="download" href="downloads/Syllabus_Advanced_Grammar.pdf">Download syllabus <span class="filesize">(PDF, 108 KB)</span></a>
    </article>

  </div>
</section>
"""

write("syllabi.html", page(
    title="Syllabi",
    description="Four course syllabi designed and taught by Bich Nguyen: Foundation Grammar, Foundation Speaking & Grammar, Foundation Reading, and Advanced Grammar.",
    current="syllabi.html",
    body=body,
))
