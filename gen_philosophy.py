from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Teaching Philosophy</p>
    <h1>Teaching, to me, is not a one-directional transfer of knowledge</h1>
    <p>It is a relationship built on meaningful interaction &mdash; one in which
    roles are not fixed, and both people in the classroom are changed by the
    exchange. Students come to see the world, and their place in it, as larger
    than they had imagined. Teachers, in turn, come to see themselves as capable
    of helping students reach further than they thought possible.</p>
    <p>My philosophy of teaching rests on five core beliefs &mdash; that teaching
    is empowering, that students deserve respect, that education exists to
    produce real improvement in knowledge and skill, that responsibility is
    shared between teacher and student, and that learning can only flourish in
    a safe environment. These beliefs shape how I plan lessons, how I interact
    with students, and how I approach each of the four language skills and
    grammar in the ESL classroom.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="downloads/Bich_Nguyen_Teaching_Philosophy.pdf">Download full statement (PDF, 40 KB)</a>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>Core beliefs</h2>
    <ul class="belief-list belief-list--numbered">
      <li>
        <h3>Empowerment Through Teaching</h3>
        <p>Meaningful interaction between teacher and student is the heart of
        the classroom, and that interaction is not limited by the roles each
        person occupies. When teachers and students engage authentically with
        one another, students begin to see the world beyond the classroom
        walls &mdash; and teachers grow too, as guiding students toward their
        goals pushes teachers to see their own potential more clearly.</p>
      </li>
      <li>
        <h3>Respect for Students</h3>
        <p>I do not see the teacher-student relationship as a hierarchy in
        which the teacher holds all the knowledge and the student holds none.
        Students bring real value to every lesson: they help one another
        learn, and they help me become a better teacher through their
        questions, feedback, and perspectives.</p>
      </li>
      <li>
        <h3>Improvement and Knowledge</h3>
        <p>The purpose of education is measurable improvement in knowledge and
        skill. I hold myself accountable to this outcome: every lesson,
        activity, and assessment I design is meant to move students
        demonstrably forward, not simply to fill class time.</p>
      </li>
      <li>
        <h3>Shared Responsibility</h3>
        <p>Both teacher and student carry responsibility for what happens in
        the classroom. I commit fully to planning thoughtfully, teaching
        consistently, and following through on my commitments &mdash; and I
        expect students to take ownership of their own learning through
        effort, honest self-assessment, and a willingness to engage.</p>
      </li>
      <li>
        <h3>A Safe Environment</h3>
        <p>Students learn best when they feel secure enough to take risks.
        Building that safety is one of my first priorities in any course,
        because without it, students hold back &mdash; and holding back is the
        enemy of language learning, which depends on production, mistakes,
        and revision.</p>
      </li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Philosophy in practice: skill-specific approaches</h2>
    <p class="prose">These core beliefs shape not only how I relate to
    students, but how I teach each language skill.</p>
    <div class="card-grid">
      <div class="card">
        <h3>Speaking</h3>
        <p>Prioritizes authenticity and output. I build lessons around
        task-based activities that mirror genuine communication, with the
        ultimate goal always being production &mdash; students speaking in
        situations that resemble the real communicative demands they'll face
        outside the classroom.</p>
      </div>
      <div class="card">
        <h3>Listening</h3>
        <p>Begins with pronunciation and phonics, because students cannot
        comprehend what they cannot decode. From that foundation, I build
        listening skills and strategies using authentic materials, so
        students train their ears on real language, not simplified speech.</p>
      </div>
      <div class="card">
        <h3>Writing</h3>
        <p>Process matters more than product. Rather than judging students
        solely on a finished piece, I emphasize planning, drafting, receiving
        feedback, and revising &mdash; treating writing as a skill developed
        through iteration.</p>
      </div>
      <div class="card">
        <h3>Reading</h3>
        <p>Builds basic linguistic knowledge, including syntax, alongside
        concrete reading strategies &mdash; skimming, scanning, predicting,
        inferring &mdash; taught together rather than assuming one will
        develop without the other.</p>
      </div>
      <div class="card">
        <h3>Grammar</h3>
        <p>Best taught in context. I favor authenticity and production over
        isolated drills, teaching structures as they arise in real
        communication and giving students opportunities to produce the target
        forms themselves.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap prose">
    <h2>Beyond the adult classroom</h2>
    <p>All of my direct classroom experience is with adult learners, but the
    five core beliefs above are age-general principles, not adult-specific
    ones &mdash; I'd carry the same commitment to empowerment, respect, shared
    responsibility, safety, and measurable growth into a K&ndash;12 setting.
    For a closer look at how I think about curriculum design for young
    learners specifically, see my evaluation of Vietnam's Grade 1&ndash;2
    national English curriculum on the <a href="research.html">Academic
    Research</a> page.</p>
  </div>
</section>
"""

write("philosophy.html", page(
    title="Teaching Philosophy",
    description="Bich Nguyen's teaching philosophy: five core beliefs about teaching and learning, and skill-specific approaches to speaking, listening, writing, reading, and grammar.",
    current="philosophy.html",
    body=body,
))
