from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Materials &amp; Curriculum Development</p>
    <h1>Materials &amp; Curriculum</h1>
    <p>Original curriculum and instructional materials I've designed &mdash;
    from a full English-for-Specific-Purposes curriculum for law students, to
    a leveled writing unit, to an online course design.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <article class="resource">
      <p class="meta">ESP curriculum · Group project · Brigham Young University</p>
      <h3>English for Law Curriculum</h3>
      <p>A full four-skill (writing, reading, speaking, listening) curriculum
      built from a needs analysis of law students' academic and professional
      communication needs. Each skill area defines level descriptors across
      function, text, and comprehensibility, so students and instructors can
      see concretely what "adapting language to fit the audience, material,
      context, and time constraints" looks like in an academic-legal
      register &mdash; including expository, persuasive, and synthesis
      writing, and formal spoken registers.</p>
      <p class="text-soft">Co-developed with classmates as a group project for
      my Curriculum and Materials Development course at Brigham Young
      University.</p>
      <a class="download" href="downloads/English_for_Law_Curriculum.pdf">Download curriculum <span class="filesize">(PDF, 112 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Materials · Foundation B writing</p>
      <h3>Writing Textbook Unit &mdash; Foundation B</h3>
      <p>A multi-lesson writing unit built around paragraph structure (topic
      sentences, supporting sentences), verb-tense review (present, past, and
      future simple, each with structure tables and graded exercises), and an
      integrated writing task that asks students to combine all three tenses
      in a short narrative about a meaningful friendship. Each grammar point
      moves from controlled practice (fill-in-the-blank, sentence
      transformation) to freer, personalized production (paired interviews,
      short passages about the student's own life).</p>
      <a class="download" href="downloads/Writing_Materials_Foundation_B.pdf">Download materials <span class="filesize">(PDF, 224 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Course design · Online English Class</p>
      <h3>Online English Course Design</h3>
      <p>Curriculum, lesson plans, digital materials, learning activities, and
      assessments for a self-founded online English course &mdash; covering
      course design, student onboarding, and progress monitoring end to end.
      Full materials available on request.</p>
    </article>

  </div>
</section>
"""

write("materials.html", page(
    title="Materials & Curriculum Development",
    description="Original curriculum and materials development by Bich Nguyen: an English for Law ESP curriculum, a Foundation B writing unit, and an online English course design.",
    current="materials.html",
    body=body,
))
