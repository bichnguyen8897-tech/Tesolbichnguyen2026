from build import page, write

body = """
<section class="hero">
  <div class="wrap">
    <div>
      <p class="eyebrow">ESL Teacher · Curriculum, Assessment &amp; Teacher Development</p>
      <h1>Bich Nguyen</h1>
      <p class="role">M.A. TESOL Candidate, Brigham Young University</p>
      <p class="lede">I teach learner-centered English courses to culturally and
      linguistically diverse adult students, and I build the curricula,
      materials, and assessments that support them &mdash; grounded in
      communicative and task-based teaching.</p>
      <div class="btn-row">
        <a class="btn btn--primary" href="about.html">View my CV</a>
        <a class="btn btn--ghost" href="philosophy.html">Read my teaching philosophy</a>
        <a class="btn btn--ghost" href="downloads/Bich_Nguyen_Teaching_CV.pdf">Download résumé (PDF, 68 KB)</a>
      </div>
    </div>
    <div class="hero-photo">
      <img src="images/bich-nguyen-headshot.jpg" alt="Professional headshot of Bich Nguyen, smiling, wearing a dark blazer over a white blouse." width="500" height="666">
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <p class="eyebrow">A note on how this site is organized</p>
    <h2>One proficiency scale, one classroom philosophy</h2>
    <p class="prose">Throughout my syllabi and assessments, I describe student
    growth along the ACTFL proficiency continuum &mdash; Novice, Intermediate,
    Advanced, and Superior. That same continuum runs through this portfolio as
    a visual thread, because it reflects how I actually think about teaching:
    as a series of concrete, observable steps toward a student doing more with
    English than they could before. It applies across the four skills
    (reading, writing, listening, and speaking) and the subskills that support
    them &mdash; grammar, pronunciation, and vocabulary &mdash; all of which
    you'll see reflected in the syllabi, lesson plans, and assessments that
    follow.</p>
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
    <p class="eyebrow">Explore the portfolio</p>
    <h2>What's here</h2>
    <div class="card-grid">
      <div class="card">
        <h3>CV / Résumé</h3>
        <p>Full professional experience, education, and teaching strengths, in an accessible on-page format plus downloadable PDF.</p>
        <a class="card-link" href="about.html">View CV</a>
      </div>
      <div class="card">
        <h3>Teaching Philosophy</h3>
        <p>Five core beliefs about teaching and learning, and how each shapes my approach to speaking, listening, writing, reading, and grammar.</p>
        <a class="card-link" href="philosophy.html">Read philosophy</a>
      </div>
      <div class="card">
        <h3>Assessment</h3>
        <p>Listening, reading, grammar, speaking, and writing assessments I designed, with validity, reliability, and test-design notes.</p>
        <a class="card-link" href="assessment.html">See assessments</a>
      </div>
      <div class="card">
        <h3>Syllabi</h3>
        <p>Five full course syllabi &mdash; Foundation Grammar, Foundation Speaking &amp; Grammar, Foundation Reading, Advanced Grammar, and Listening &amp; Speaking &mdash; with outcomes and grading.</p>
        <a class="card-link" href="syllabi.html">Browse syllabi</a>
      </div>
      <div class="card">
        <h3>Lesson Plans</h3>
        <p>Six original lesson plans covering future tense, comparatives, reading and vocabulary strategy, and listening and speaking instruction for adult ESL learners.</p>
        <a class="card-link" href="lesson-plans.html">See lesson plans</a>
      </div>
      <div class="card">
        <h3>Materials &amp; Curriculum</h3>
        <p>An English for Law curriculum, a writing textbook unit, a passive voice grammar unit, and an online-course design &mdash; original curriculum and materials development work.</p>
        <a class="card-link" href="materials.html">See materials</a>
      </div>
      <div class="card">
        <h3>Student Feedback</h3>
        <p>Anonymous course-evaluation ratings and student comments from five semesters of teaching.</p>
        <a class="card-link" href="feedback.html">See feedback</a>
      </div>
      <div class="card">
        <h3>Teaching Videos</h3>
        <p>Four short classroom video clips demonstrating a communicative approach to teaching grammar.</p>
        <a class="card-link" href="videos.html">Watch videos</a>
      </div>
      <div class="card">
        <h3>Academic Research</h3>
        <p>My literature review on AI in writing assessment, plus a term paper on lexical coverage and a curriculum evaluation project.</p>
        <a class="card-link" href="research.html">See research</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
    <div class="resource" style="margin-bottom:0;">
      <p class="meta">A note on age range</p>
      <p style="margin-bottom:0;">My classroom teaching experience is with
      adult learners. For evidence of young-learner curriculum knowledge, see
      my evaluation of Vietnam's Ministry of Education Grade 1&ndash;2
      national English curriculum &mdash; covering Total Physical Response,
      task-based, and project-based methods for 6&ndash;7-year-olds &mdash; on
      the <a href="research.html">Academic Research</a> page. The core beliefs
      in my <a href="philosophy.html">teaching philosophy</a> (empowerment,
      respect, shared responsibility, safety, measurable growth) are
      age-general principles I'd carry into a K&ndash;12 setting.</p>
    </div>
  </div>
</section>

<section class="section section--dark">
  <div class="wrap">
    <p class="eyebrow">In brief</p>
    <h2>Teaching strengths</h2>
    <div class="stat-row">
      <div class="stat" style="background:transparent;border-color:#33453B;">
        <span class="num">5</span>
        <span class="label" style="color:#CFE8E0;">Semesters teaching at BYU's ELC</span>
      </div>
      <div class="stat" style="background:transparent;border-color:#33453B;">
        <span class="num">9.1</span>
        <span class="label" style="color:#CFE8E0;">Avg. "recommend again" score (of 10)</span>
      </div>
      <div class="stat" style="background:transparent;border-color:#33453B;">
        <span class="num">4</span>
        <span class="label" style="color:#CFE8E0;">Original course syllabi designed/taught</span>
      </div>
      <div class="stat" style="background:transparent;border-color:#33453B;">
        <span class="num">3</span>
        <span class="label" style="color:#CFE8E0;">Research projects on assessment &amp; curriculum</span>
      </div>
    </div>
  </div>
</section>
"""

write("index.html", page(
    title="Home",
    description="Teaching portfolio of Bich Nguyen, ESL teacher and M.A. TESOL candidate at Brigham Young University: CV, teaching philosophy, syllabi, lesson plans, assessments, and research.",
    current="index.html",
    body=body,
))
