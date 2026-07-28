# Upload Instructions

## Option A: GitHub Pages (recommended, free)

1. **Create a GitHub account** at github.com if you don't have one.
2. **Create a new repository.**
   - Click the "+" in the top right → "New repository."
   - Name it something like `teaching-portfolio` (or `yourusername.github.io`
     if you want it at the shortest possible URL — see note below).
   - Set it to **Public** (GitHub Pages requires a public repo on free
     accounts).
   - Don't initialize with a README (you already have one).
3. **Upload the site files.**
   - Easiest way if you're not comfortable with git: on your new repo's
     page, click "uploading an existing file," then drag in *everything
     inside* the `site/` folder (not the `site` folder itself — its
     *contents*: `index.html`, `css/`, `images/`, `downloads/`, etc.) so
     `index.html` sits at the repository's root.
   - If you do use git from the command line:
     ```
     cd site
     git init
     git add .
     git commit -m "Initial portfolio site"
     git branch -M main
     git remote add origin https://github.com/YOUR-USERNAME/teaching-portfolio.git
     git push -u origin main
     ```
4. **Turn on GitHub Pages.**
   - In your repository, go to **Settings → Pages**.
   - Under "Build and deployment," set **Source** to "Deploy from a
     branch."
   - Set **Branch** to `main` and folder to `/ (root)`. Save.
5. **Wait a minute or two**, then refresh — GitHub will show you the live
   URL, typically:
   ```
   https://YOUR-USERNAME.github.io/teaching-portfolio/
   ```
   (If you named the repo `YOUR-USERNAME.github.io` exactly, your URL is
   just `https://YOUR-USERNAME.github.io/` with no extra path.)
6. **Check every page and every download link** once it's live — hosting
   file paths are case-sensitive on GitHub Pages even if they weren't on
   your computer, so if something 404s, check that the filename case
   matches exactly.

## Option B: Netlify (also free, drag-and-drop)

1. Go to netlify.com and sign up.
2. From your dashboard, choose "Add new site" → "Deploy manually."
3. Drag the entire `site/` folder onto the upload area.
4. Netlify gives you a live URL immediately (you can later set a custom
   domain or a nicer subdomain under Site settings → Domain management).

## Option C: Any other static web host

This site is plain HTML/CSS with no build step, no server, and no
database — it will work on literally any static host (Cloudflare Pages,
Vercel, a university web server via FTP, etc.). Just upload the contents
of `site/` so `index.html` is at the root of wherever your host expects
your homepage.

## A custom domain (optional)

Once your GitHub Pages or Netlify site is live, both platforms let you
point a custom domain (e.g., `bichnguyenesl.com`) at it for free — you'd
just need to buy the domain name from a registrar (Namecheap, Google
Domains, etc., usually $10–15/year) and follow that platform's "custom
domain" instructions (GitHub: Settings → Pages → Custom domain; Netlify:
Domain settings → Add custom domain).

## Updating the site later

- **GitHub Pages**: edit files directly on GitHub.com (each file has a
  pencil/edit icon), or re-upload changed files through the same "Add
  file → Upload files" flow, or push changes via git if you're using the
  command line. The live site updates automatically within a minute or two
  of any change to the `main` branch.
- **Netlify**: drag and drop the updated folder again through "Deploys,"
  or connect it to a GitHub repo for automatic redeploys on every push.
