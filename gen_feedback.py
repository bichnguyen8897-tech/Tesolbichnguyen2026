from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Evidence of Impact</p>
    <h1>Student Feedback &amp; Teaching Video</h1>
    <p>End-of-semester student evaluations from five sections I've taught at
    the English Language Center. All ratings and comments below are
    anonymous and unattributed, as collected by the program; no student
    names or identifying details are included anywhere on this site.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>"Would you recommend this teacher again?" (0&ndash;10 scale)</h2>
    <div class="stat-row">
      <div class="stat"><span class="num">9.44</span><span class="label">AA Grammar, W25</span></div>
      <div class="stat"><span class="num">8.50</span><span class="label">AA Grammar, S25</span></div>
      <div class="stat"><span class="num">9.07</span><span class="label">FC Grammar, F24</span></div>
      <div class="stat"><span class="num">9.58</span><span class="label">FB Speaking &amp; Grammar, F25</span></div>
      <div class="stat"><span class="num">8.50</span><span class="label">FB Reading, W26</span></div>
    </div>
    <p class="text-soft">Average across five sections: <strong>9.02 / 10</strong>. Each section had roughly 12&ndash;20 student respondents.</p>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>In students' own words</h2>
    <p class="prose">A selection of anonymous, unattributed comments from course
    evaluations, reproduced as submitted (including original spelling/grammar).</p>
    <div class="quote-grid">
      <blockquote class="feedback-quote">
        <p>&ldquo;She always was able to teach many times for his students if they don't understand yet.&rdquo;</p>
        <footer>FC Grammar, Fall 2024</footer>
      </blockquote>
      <blockquote class="feedback-quote">
        <p>&ldquo;She is committed, and she takes care of each student individually before to move forward &mdash; that was very helpful especially for me.&rdquo;</p>
        <footer>AA Grammar, Winter 2025</footer>
      </blockquote>
      <blockquote class="feedback-quote">
        <p>&ldquo;Bich Nguyen explains grammar rules clearly, gives useful practice exercises, and provides helpful feedback to support improvement.&rdquo;</p>
        <footer>AA Grammar, Spring 2025</footer>
      </blockquote>
      <blockquote class="feedback-quote">
        <p>&ldquo;What I liked most about Bich Nguyen's teaching was how organized, patient, and encouraging she always was. This teacher is truly amazing &mdash; she made learning easier and much more enjoyable.&rdquo;</p>
        <footer>FB Speaking &amp; Grammar, Fall 2025</footer>
      </blockquote>
      <blockquote class="feedback-quote">
        <p>&ldquo;Nguyen Bich has an effective teaching style because she presents information in a clear and organized way, making it easier for students to understand and follow the lessons.&rdquo;</p>
        <footer>FB Reading, Winter 2026</footer>
      </blockquote>
      <blockquote class="feedback-quote">
        <p>&ldquo;It wasn't in her control, but I would like to have harder topics and assignments that challenge me to improve, especially when I recognize that she has the potential as a teacher to help us improve our grammar skills at a higher level.&rdquo;</p>
        <footer>AA Grammar, Winter 2025 &mdash; suggestion for improvement</footer>
      </blockquote>
    </div>
    <p class="prose text-soft" style="margin-top: 1.5rem;">Suggestions for improvement across sections included requests for
    more homework/practice, a faster or slower pace depending on the group,
    and more challenging material for stronger students &mdash; feedback I
    use each semester to adjust pacing and rigor.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Teaching video</h2>
    <div class="placeholder-box">
      <p><strong>Coming soon.</strong> A recorded teaching sample will be
      embedded or linked here. If you're reviewing this portfolio before
      that's added, please reach out by <a href="mailto:bichnguyen8897@gmail.com">email</a>
      and I'm happy to share a video directly.</p>
    </div>
  </div>
</section>
"""

write("feedback.html", page(
    title="Student Feedback & Teaching Video",
    description="Anonymous student evaluation ratings and comments for Bich Nguyen across five semesters teaching at BYU's English Language Center.",
    current="feedback.html",
    body=body,
))
