from build import page, write

body = """
<section class="section section--tight">
  <div class="wrap prose">
    <p class="eyebrow">Evidence of Practice</p>
    <h1>Teaching Videos</h1>
    <p>Four short clips from a Novice-Mid&ndash;Novice-High community ESL
    class, using a communicative approach to teach adjectives &mdash; from
    introducing the grammar point through to guided practice activities. No
    students appear in any of these clips.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="video-grid">
      <div class="video-card">
        <div class="video-embed">
          <iframe src="https://www.youtube.com/embed/hhsRK2-dEvM" title="Short Clip 3: Introducing Adjectives" loading="lazy" allowfullscreen></iframe>
        </div>
        <div class="video-card-body">
          <h3>Introducing Adjectives</h3>
          <p>Communicative introduction and presentation of adjectives.</p>
        </div>
      </div>
      <div class="video-card">
        <div class="video-embed">
          <iframe src="https://www.youtube.com/embed/mbFjHHzcHOg" title="Reviewing Adjectives Through Games" loading="lazy" allowfullscreen></iframe>
        </div>
        <div class="video-card-body">
          <h3>Reviewing Through Games</h3>
          <p>Reviewing the previous lesson's grammar point through communicative games.</p>
        </div>
      </div>
      <div class="video-card">
        <div class="video-embed">
          <iframe src="https://www.youtube.com/embed/3TR10IRv7Yc" title="Instructions for Controlled Practice" loading="lazy" allowfullscreen></iframe>
        </div>
        <div class="video-card-body">
          <h3>Instructions for Controlled Practice</h3>
          <p>Giving clear instructions for a controlled grammar practice activity.</p>
        </div>
      </div>
      <div class="video-card">
        <div class="video-embed">
          <iframe src="https://www.youtube.com/embed/tiL6Zxiq8DI" title="Communicative Practice Activities" loading="lazy" allowfullscreen></iframe>
        </div>
        <div class="video-card-body">
          <h3>Communicative Practice Activities</h3>
          <p>Guided communicative activities putting the grammar point into practice.</p>
        </div>
      </div>
    </div>
  </div>
</section>
"""

write("videos.html", page(
    title="Teaching Videos",
    description="Four short teaching video clips from Bich Nguyen's ESL classroom, demonstrating a communicative approach to teaching grammar.",
    current="videos.html",
    body=body,
))
