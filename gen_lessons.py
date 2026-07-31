from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Instruction</p>
    <h1>Lesson Plans</h1>
    <p>Six original lesson plans from adult ESL and IELTS-preparation
    classes, spanning grammar, comparatives, reading / vocabulary, and
    listening / speaking instruction. Each plan includes learner context,
    grammar or skill focus, learning outcomes, and a full procedure &mdash;
    downloadable in full below.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">

    <article class="resource">
      <p class="meta">Grammar · Novice High &ndash; Intermediate Low</p>
      <h3>Lesson 1: Expressing Future Plans and Predictions</h3>
      <p><strong>Class context:</strong> A 20-student Grammar &amp; Communication
      class (mostly Latin American students, with some from China, Japan, and
      Korea), described as collaborative with a friendly, comfortable
      classroom atmosphere.</p>
      <p><strong>Learning outcomes:</strong> identify and explain the
      difference between <em>will</em> and <em>be going to</em>; use
      <em>will</em> for spontaneous decisions and predictions.</p>
      <p><strong>Prerequisites:</strong> simple present tense, the verb
      <em>be</em>, and basic S+V+O sentence structure.</p>
      <a class="download" href="downloads/Lesson_Plan_1_Future_Tense.pdf">Download lesson plan <span class="filesize">(PDF, 106 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Grammar · Foundation B (Intermediate Low &ndash; Mid)</p>
      <h3>Lesson 2: Comparative Structures Using Adjectives</h3>
      <p><strong>Class context:</strong> A 12-student class with learners from
      Latin American, Asian, and African countries.</p>
      <p><strong>Focus:</strong> comparative structures (<em>S + be +
      adj-er / more + adj + than</em>), including suffix rules for
      one-syllable, two-syllable (-y), and multi-syllable adjectives, plus
      irregular forms (good, bad, far). Anticipates common challenges, such as
      forgetting <em>than</em> or confusing spelling rules.</p>
      <p><strong>Prerequisites:</strong> descriptive adjectives, the verb
      <em>be</em>, basic sentence structure.</p>
      <a class="download" href="downloads/Lesson_Plan_2_Comparatives.pdf">Download lesson plan <span class="filesize">(PDF, 89 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Grammar · Foundation B / Novice High &ndash; Intermediate Low</p>
      <h3>Lesson 3: Past Continuous for Actions in Progress</h3>
      <p><strong>Class context:</strong> A 12-student Foundation B class with
      learners from Latin American, Asian, and African countries.</p>
      <p><strong>Learning outcomes:</strong> identify the form of the past
      continuous; explain when it's used to describe actions in progress at a
      specific past time; use it accurately in controlled and communicative
      speaking activities.</p>
      <p><strong>Prerequisites:</strong> past progressive exposure, basic
      S + was/were + V-ing + O structure. Opens with a reading text,
      <em>Last Night at the Dorm</em>, that models the target structure in
      context.</p>
      <a class="download" href="downloads/Lesson_Plan_3_Grammar_Speaking.pdf">Download lesson plan <span class="filesize">(PDF, 105 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Grammar / Speaking · High-Intermediate</p>
      <h3>Lesson 4: Superlative Adjectives</h3>
      <p><strong>Class context:</strong> 12&ndash;18 adult learners, a mix of
      high-intermediate IEP students and pre-matriculated university students,
      who had studied comparatives with adjectives in the previous lesson.</p>
      <p><strong>Learning outcomes:</strong> recognize superlative adjectives
      in a reading; form correct superlatives for short and long adjectives
      (<em>the + adj-est</em> / <em>the most + adj</em>); use superlatives
      accurately to describe real people, places, and experiences; communicate
      opinions using superlatives in speaking and writing.</p>
      <a class="download" href="downloads/Lesson_Plan_4_Comparatives_Practice.pdf">Download lesson plan <span class="filesize">(PDF, 115 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Reading &amp; Vocabulary · High-Intermediate</p>
      <h3>Lesson 5: Context Clues Through Karaoke &amp; Music, Plus Extensive Reading</h3>
      <p><strong>Class context:</strong> 12&ndash;18 adult learners who had
      already practiced vocabulary and reading-skill strategies in prior
      lessons.</p>
      <p><strong>Focus:</strong> using context clues to determine the meaning
      of unfamiliar vocabulary (<em>distract, pay attention, beat, mood,
      energy, steady, range, seem, control, social</em>) while reading about a
      high-interest topic &mdash; karaoke and music &mdash; paired with
      sustained independent reading.</p>
      <p><strong>Learning outcomes:</strong> recognize and use target
      vocabulary in context; apply context clues to infer word meaning;
      read independently to build fluency and enjoyment; discuss opinions
      about music and karaoke orally using the target vocabulary.</p>
      <a class="download" href="downloads/Lesson_Plan_5_Reading_Vocabulary.pdf">Download lesson plan <span class="filesize">(PDF, 71 KB)</span></a>
    </article>

    <article class="resource">
      <p class="meta">Listening &amp; Speaking · High-Intermediate &ndash; Advanced</p>
      <h3>Lesson 6: Listening for Gist &amp; Detail; Speaking Part 2 Long Turn</h3>
      <p><strong>Class context:</strong> An IELTS-preparation listening and
      speaking class of 10&ndash;15 adult learners at IELTS Fighter, most
      already comfortable with short conversational exchanges but needing
      targeted practice organizing longer responses and catching specific
      detail under timed listening conditions.</p>
      <p><strong>Learning outcomes:</strong> distinguish gist-type from
      detail-type listening questions and predict the expected answer type
      before listening; plan and deliver a coherent 1&ndash;2 minute extended
      spoken response using a four-part structure; use at least three
      discourse markers to organize a spoken narrative.</p>
      <a class="download" href="downloads/Lesson_Plan_6_Listening_Speaking.pdf">Download lesson plan <span class="filesize">(PDF, 52 KB)</span></a>
    </article>

  </div>
</section>
"""

write("lesson-plans.html", page(
    title="Lesson Plans",
    description="Six original adult ESL and IELTS-prep lesson plans by Bich Nguyen covering future tense, past continuous, comparatives, superlatives, reading / vocabulary strategies, and listening / speaking.",
    current="lesson-plans.html",
    body=body,
))
