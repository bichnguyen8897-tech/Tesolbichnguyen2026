from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap">
    <p class="eyebrow">Curriculum Vitae</p>
    <h1>CV / Résumé</h1>
    <p class="prose">Dedicated ESL educator and M.A. TESOL candidate with experience
    teaching diverse adult learners, preparing students for IELTS, developing
    standards-aligned curricula and materials, assessing language proficiency,
    and mentoring instructors. Skilled in communicative and task-based teaching,
    differentiated instruction, educational technology, AI-supported learning,
    and student-centered feedback.</p>
    <div class="btn-row">
      <a class="btn btn--primary" href="downloads/Bich_Nguyen_Teaching_CV.pdf">Download full CV (PDF, 68 KB)</a>
      <a class="btn btn--ghost" href="mailto:bichnguyen8897@gmail.com">Email me</a>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>Teaching strengths</h2>
    <ul>
      <li>Communicative &amp; task-based teaching</li>
      <li>Lesson planning &amp; differentiation</li>
      <li>Language assessment &amp; feedback</li>
      <li>Curriculum &amp; materials development</li>
      <li>IELTS preparation &amp; academic English</li>
      <li>Teacher training &amp; mentoring</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Education</h2>
    <ul class="belief-list">
      <li>
        <h3>M.A. TESOL</h3>
        <p class="text-soft">Brigham Young University · 2024 &ndash; 2026</p>
      </li>
      <li>
        <h3>B.A. Business Administration</h3>
        <p class="text-soft">University of Finance and Marketing · 2021 &ndash; 2023</p>
      </li>
      <li>
        <h3>A.A. International Business</h3>
        <p class="text-soft">University of Finance and Marketing · 2015 &ndash; 2018</p>
      </li>
    </ul>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>Professional experience</h2>

    <ul class="belief-list">
      <li>
        <h3>ESL Teacher</h3>
        <p class="text-soft"><em>English Language Center, Brigham Young University</em> · Sep 2024 &ndash; Present</p>
        <ul>
          <li>Teach learner-centered English courses to culturally and linguistically diverse adult students using communicative and task-based approaches.</li>
          <li>Plan lessons and develop instructional materials aligned with course outcomes, proficiency targets, and students' academic needs.</li>
          <li>Monitor student learning through formative and summative assessments and use results to adjust instruction and provide targeted support.</li>
          <li>Integrate educational technology and AI-supported tools to strengthen engagement, language practice, and timely feedback.</li>
        </ul>
      </li>
      <li>
        <h3>Head Teacher</h3>
        <p class="text-soft"><em>IELTS Fighter</em> · May 2023 &ndash; Jun 2024</p>
        <ul>
          <li>Led curriculum alignment, standardized lesson planning, and assessment development for IELTS preparation programs.</li>
          <li>Trained teachers in instructional methodology, classroom management, lesson delivery, and effective student feedback.</li>
          <li>Observed and mentored instructors, reviewed student-progress data, and supported improvements in teaching quality.</li>
        </ul>
      </li>
      <li>
        <h3>ESL Teacher</h3>
        <p class="text-soft"><em>IELTS Fighter</em> · Jan 2023 &ndash; Jun 2024</p>
        <ul>
          <li>Taught IELTS listening, reading, writing, and speaking courses and adapted instruction to students' proficiency levels and learning needs.</li>
          <li>Designed practice activities and test-preparation materials and provided individualized feedback to help students improve performance.</li>
        </ul>
      </li>
      <li>
        <h3>Founder &amp; ESL Teacher</h3>
        <p class="text-soft"><em>Online English Class</em> · 2021 &ndash; 2023</p>
        <ul>
          <li>Created and taught online English courses, including curriculum, lesson plans, digital materials, learning activities, and assessments.</li>
          <li>Managed student recruitment, onboarding, instruction, progress monitoring, feedback, and day-to-day course operations.</li>
        </ul>
      </li>
      <li>
        <h3>Customer Service Representative</h3>
        <p class="text-soft"><em>OOCL (Orient Overseas Container Line) Logistics</em> · 2019 &ndash; 2022</p>
        <ul>
          <li>Communicated clearly with customers about shipment status and coordinated solutions with internal teams and logistics partners.</li>
          <li>Resolved shipping delays, documentation concerns, and service problems while maintaining professional, timely communication.</li>
          <li>Trained new employees in customer-service procedures, communication standards, and problem-solving practices.</li>
        </ul>
      </li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <h2>Curriculum, materials &amp; assessment projects</h2>
    <div class="card-grid">
      <div class="card">
        <h3>Reading Assessment Development</h3>
        <p class="text-soft">English Language Center</p>
        <p>Developed and revised reading-comprehension questions for clarity, accuracy, consistency, and appropriate difficulty.</p>
      </div>
      <div class="card">
        <h3>AI-Integrated Language Assessment</h3>
        <p class="text-soft">Brigham Young University</p>
        <p>Designed AI-supported assessment tools and examined reliability, validity, ethics, feedback quality, and classroom applications.</p>
      </div>
      <div class="card">
        <h3>Listening Materials Development</h3>
        <p class="text-soft">English Language Center</p>
        <p>Created level-appropriate listening lessons using task-based principles; designed scaffolding and practice aligned with learner proficiency and course outcomes.</p>
      </div>
      <div class="card">
        <h3>Reading, Writing &amp; Grammar Materials</h3>
        <p class="text-soft">English Language Center</p>
        <p>Co-authored materials with structured explanations, models, and scaffolded practice, aligned with curriculum standards and outcomes.</p>
      </div>
      <div class="card">
        <h3>English for Law Curriculum</h3>
        <p class="text-soft">Brigham Young University · Group project</p>
        <p>Co-developed an ESP curriculum for law students' academic and professional communication needs; contributed the speaking and listening strand.</p>
      </div>
      <div class="card">
        <h3>English Communication Materials for Athletes</h3>
        <p class="text-soft">Brigham Young University</p>
        <p>Designed practical speaking and listening lessons for athletes communicating in international and cross-cultural settings.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--panel">
  <div class="wrap">
    <h2>Research &amp; professional development</h2>
    <ul>
      <li>Research on AI integration in ESL language assessment &mdash; see <a href="research.html">Academic Research</a>.</li>
      <li>I-TESOL and TESOL conference and workshop attendance in teaching methodology, curriculum, assessment, and classroom technology.</li>
      <li>Educational Administration Workshop.</li>
    </ul>
    <div class="btn-row">
      <a class="btn btn--primary" href="downloads/Bich_Nguyen_Teaching_CV.pdf">Download full CV (PDF, 68 KB)</a>
    </div>
  </div>
</section>
"""

write("about.html", page(
    title="CV / Résumé",
    description="Full curriculum vitae for Bich Nguyen: ESL teaching experience, education, curriculum and assessment projects, and professional development.",
    current="about.html",
    body=body,
))
