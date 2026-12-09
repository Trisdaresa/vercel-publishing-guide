# Publishing Your First Website on Vercel

**A self-paced guide for a young developer learning HTML**

You already know how to make a web page. This guide teaches you the part most people never learn: how to put that page on the internet so that anyone, anywhere, can open it with a link.

You will do it in eight lessons, in this order:

| Lesson | What you do | Time |
|---|---|---|
| 1 | Build a page that works on your own computer | 20 min |
| 2 | Learn the tags that do almost everything | 40 min |
| 3 | Make it look good with CSS | 40 min |
| 4 | Publish it live, with no account | 10 min |
| 5 | Claim the site and make an account | 20 min |
| 6 | Deploy from the dashboard | 15 min |
| 7 | Connect GitHub so every change publishes itself | 60 min |
| 8 | Add more pages and polish | 60 min |

Do them in order. Lesson 7 is the one that turns this into a real skill, so don't stop at Lesson 4.

---

## 0. Before you start

### What you need

- A computer with Windows, macOS or Linux. Windows is assumed in the instructions; Mac steps are almost the same.
- A web browser (Chrome, Edge, Firefox, Safari — any).
- A text editor. **Visual Studio Code** is free, and it is the one professionals use. Download it from `code.visualstudio.com`. (You *can* start with Notepad, but you will hate it within an hour. Get VS Code.)
- An internet connection.
- A folder on your computer where you keep your website. For example `C:\Users\YourName\Documents\my-website`.

### The one rule you must understand first

**Everything you publish is public.** Not "public like a secret link" — public like a billboard on the road. Anyone with the address can read it, save it, and read the code you wrote.

So:

- Never put your home address, phone number, school name, or your parents' details on a published site.
- Never put a password, an API key, or any secret in your files. Comments (`<!-- like this -->`) are public too.
- Use a first name or a nickname, not your full name, until you understand who can see what.

If you follow that, publishing is safe and fun.

### About accounts (read this with a parent)

Two services in this guide have age rules in their terms of service:

- **Vercel** requires you to be **16 or older** to hold an account.
- **GitHub** requires you to be **13 or older**.

Lesson 4 needs no account at all, so you can do that one today. For Lessons 5 to 8, if you are under the required age, ask a parent to create the account and sit with you — the account stays theirs, and you use the site as a project on it. That is completely normal and it is how a lot of families do it.

---

## 1. Lesson 1 — Build a page that works on your own computer

### 1.1 Make the folder

1. Open File Explorer.
2. Go to `Documents`.
3. Right-click → **New → Folder**. Name it `my-website`.
4. Double-click into it. This folder is your whole website. Everything lives here.

### 1.2 Open it in VS Code

1. Open VS Code.
2. **File → Open Folder…** → choose `my-website` → **Select Folder**.
3. If it asks "Do you trust the authors of the files in this folder?" say **Yes, I trust the authors**. (It's your own folder.)

You now see a sidebar on the left with your folder name and nothing inside it.

### 1.3 Create your first file

1. In the sidebar, click the **New File** icon (a page with a `+`), or press `Ctrl+N`.
2. Name the file exactly: `index.html`

**`index.html` is special.** It is the file a web server shows when someone visits your folder's address with no file name. If you name it `Index.html`, `index.HTML`, `home.html` or `index.htm`, your site will show a 404 or a directory listing instead. Lowercase, exactly `index.html`.

3. Press Enter. You now have an empty `index.html`.

### 1.4 Type this in

Copy it exactly. Don't worry about understanding every line yet — Lesson 2 explains them.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My First Website</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <h1>Hello, I'm learning to code</h1>

  <p>
    This is my first website. I built it myself, and this page is
    running on the internet, not just on my laptop.
  </p>

  <h2>Things I am learning</h2>
  <ul>
    <li>HTML — the structure of a page</li>
    <li>CSS — how a page looks</li>
    <li>Git — how to save and track changes</li>
    <li>Vercel — how to publish a page</li>
  </ul>

  <p>
    My favourite website is
    <a href="https://developer.mozilla.org" target="_blank">MDN Web Docs</a>,
    because it explains everything.
  </p>

</body>
</html>
```

4. Save with `Ctrl+S`.

### 1.5 See it in a browser

Two ways:

- **Double-click `index.html`** in File Explorer. It opens in your default browser.
- Or drag the file from File Explorer into an open browser window.

Look at the address bar. It says something like:

```
file:///C:/Users/YourName/Documents/my-website/index.html
```

The `file:///` is the important part. It means the page is being read **straight off your hard disk**. Nobody else in the world can see it. That is the whole difference this guide is about: getting a `https://` address instead.

### 1.6 The classic first mistake

If the browser shows your HTML as plain text (you can see `<h1>` written on the page), the file was saved as `.txt`.

Fix: in File Explorer, turn on **View → File name extensions**. Then rename the file so it ends in `.html`, not `.html.txt`. Windows hides the real extension by default, which is why this catches everyone once.

### 1.7 Rules for file names

These rules matter now and will save you a lot of pain in Lesson 8:

- All lowercase.
- No spaces. Use `-` or `_` instead: `my-photo.jpg`, not `My Photo.JPG`.
- No characters like `?`, `#`, `%`, `&`, `:`.
- Pick one style and stick to it.

Vercel runs on Linux, where `Photo.jpg` and `photo.jpg` are two different files. Your Windows computer does not care, so a mistake here works fine locally and breaks on the live site. That is why the rules exist.

---

## 2. Lesson 2 — The tags that do almost everything

An HTML page is a tree of **elements**. An element is an **opening tag**, some content, and a **closing tag**:

```html
<p>This is a paragraph.</p>
```

Some elements are empty and have no closing tag:

```html
<img src="photo.jpg" alt="A photo of a dog">
<br>
```

Some elements take **attributes** — extra information written inside the opening tag as `name="value"`:

```html
<a href="https://example.com">Click me</a>
```

### The skeleton

| Tag | What it does |
|---|---|
| `<!DOCTYPE html>` | Tells the browser "this is modern HTML". Always the first line. |
| `<html>` | Wraps the whole document. `lang="en"` says the page is in English. |
| `<head>` | Information **about** the page. Not shown on screen. |
| `<title>` | The text in the browser tab and in search results. |
| `<body>` | Everything the visitor actually sees. |

### Text

| Tag | Use |
|---|---|
| `<h1>` | The main heading of the page. Use **one** per page. |
| `<h2>`, `<h3>` | Section headings, then subsections. Don't skip levels. |
| `<p>` | A paragraph. |
| `<strong>` | Important text (usually bold). |
| `<em>` | Emphasised text (usually italic). |
| `<br>` | A line break. Use rarely — paragraphs do this better. |

### Lists

```html
<ul>
  <li>First item (unordered — bullets)</li>
  <li>Second item</li>
</ul>

<ol>
  <li>First step (ordered — numbers)</li>
  <li>Second step</li>
</ol>
```

### Links

```html
<a href="about.html">A page in my own site</a>
<a href="https://example.com">Another website</a>
<a href="https://example.com" target="_blank">Opens in a new tab</a>
```

### Images

```html
<img src="images/dog.svg" alt="A cartoon dog">
```

- `src` is the path to the picture. `images/dog.svg` means "a folder called `images`, then a file called `dog.svg` inside it".
- `alt` is the text shown if the image fails, and the text a screen reader reads to a blind visitor. Always write it.

### Grouping: `div` and `span`

`<div>` groups things into a block (a box on its own line). `<span>` groups a bit of text inside a line. You will use them constantly with CSS.

### Exercise 2

Change your page so it has:

1. A `<h1>` with your name or nickname.
2. Two `<h2>` sections: "About me" and "What I want to build".
3. A list of three things you want to build.
4. One link to a site you actually use.
5. One `<!-- comment -->` anywhere, containing a note to yourself.

Save, refresh the browser (press `F5`), and check. Nothing is published yet — you are just editing a file.

---

## 3. Lesson 3 — Make it look good with CSS

HTML says **what** things are. CSS says **how they look**. They live in separate files, which is a good habit from day one.

### 3.1 Create `style.css`

In VS Code, create a new file next to `index.html`, named `style.css`. Your `index.html` already points at it:

```html
<link rel="stylesheet" href="style.css">
```

That line is why the CSS file must be spelled exactly `style.css`, in the same folder.

### 3.2 How CSS is written

```css
selector {
  property: value;
  another-property: value;
}
```

- **selector** — what you are styling: `body`, `h1`, or `.card` (a class).
- **property** — what you are changing: `color`, `font-size`, `margin`.
- **value** — the setting: `white`, `24px`, `2rem`.
- Every line ends with a semicolon. Forgetting one silently breaks the rule below it.

### 3.3 Paste this in

```css
body {
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  background-color: #f4f6f8;
  color: #1b1f24;
  max-width: 720px;
  margin: 0 auto;
  padding: 40px 24px 80px;
  line-height: 1.65;
}

h1 {
  font-size: 2.4rem;
  line-height: 1.15;
  margin-bottom: 0.25em;
}

h2 {
  margin-top: 2.2em;
  padding-bottom: 0.3em;
  border-bottom: 2px solid #d7dde3;
}

p, li {
  font-size: 1.05rem;
}

a {
  color: #0b63ce;
}

ul {
  padding-left: 1.2em;
}

li {
  margin-bottom: 0.4em;
}
```

Save. Refresh the browser. Your page changed shape — narrower, centred, with a background colour.

### 3.4 The four ideas in that file

1. **`max-width: 720px; margin: 0 auto;`** — this is what centres the text column on a wide screen. `margin: 0 auto` means "no margin top/bottom, automatic left/right", and automatic left/right is how you centre a block.
2. **`padding`** is space **inside** a box. **`margin`** is space **outside** it. If a box's background colour is too tight around the text, you need padding.
3. **`#f4f6f8`** is a colour written in hex: red, green, blue, two digits each. `#ffffff` is white, `#000000` is black. You can also write `rgb(244, 246, 248)`.
4. **`rem` and `em`** are relative sizes. `1rem` is the browser's base font size (usually 16px), so `2.4rem` scales if the visitor has made their default text bigger — which some people need. Prefer `rem` over `px` for text.

### 3.5 Classes, for when you need to style one thing

Add `class="card"` in HTML:

```html
<div class="card">
  <h2>A project I finished</h2>
  <p>I made a page about my favourite games.</p>
</div>
```

Then style it in CSS with a dot:

```css
.card {
  background: white;
  border: 1px solid #d7dde3;
  border-radius: 12px;
  padding: 20px 24px;
  margin-top: 24px;
}
```

A class can be used as many times as you like. That is the point of it.

### Exercise 3

- Change the background colour to something you like.
- Give `h1` a different colour.
- Wrap your list in a `.card` div and see the box appear.
- Add `border-radius` and a `box-shadow` to the card.

---

## 4. Lesson 4 — Publish it live, with no account

This is the lesson where it becomes real. Ten minutes.

### 4.1 What is about to happen

Vercel is a hosting company. You give it your files; it puts them on servers all over the world behind a real `https://` address. It has a free plan called **Hobby**.

Vercel has a tool called **Vercel Drop** that works with no account, no Git, no command line: you drag your folder into a web page and it deploys. Perfect for a first publish.

The catch, and it is a fair one: **a no-account deployment is temporary.** It expires after a countdown. Vercel shows you the timer. You can keep it permanently by clicking **Claim Project** and creating a free account before the timer runs out. If it expires, nothing is lost — your files are still on your computer; you just drop them again.

### 4.2 Check your folder before you drop it

Your folder must look exactly like this:

```
my-website/
├── index.html
├── style.css
└── images/
    └── dog.svg
```

The single most common failure: dropping the folder that *contains* `my-website`, so the site ends up at `/my-website/index.html` and the root gives a 404. **Drop the folder that has `index.html` directly inside it.**

### 4.3 Deploy

1. Open `vercel.com/drop` in your browser.
2. **Drag the `my-website` folder** from File Explorer onto the drop area on the page.
   - Or click the upload area and choose the folder.
   - You can also drop a single `.html` file, or a `.zip` of the folder.
3. Wait. Upload takes a few seconds for a page this size.
4. Vercel gives you a live URL like `https://my-website-abc123.vercel.app`.
5. Open it. Open it on your phone too, on mobile data, not wifi.

That is it. You have published a website. Somebody in another country can open that link right now.

### 4.4 What the no-account limits are

- **Static sites only.** HTML, CSS, JavaScript, images. If Vercel thinks your folder is a framework project (React, Next.js), it will ask you to sign up first.
- **One file no bigger than 100 MB.**
- **1 GB total.** A page like yours is a few kilobytes. You will never notice.
- **Temporary.** Claim it before the countdown ends to keep it.
- Each no-account drop creates a new project with a new URL.

### 4.5 Claim it (recommended)

On the success page there is a **Claim Project** button and a countdown. Click claim, create a free account (Lesson 5), and the project moves to your account, stops expiring, and stays live forever.

**Do not share the claim link with anyone.** Whoever has it can take the project. Treat it like a password.

### 4.6 Updating a dropped site

You cannot edit a live site. You edit files on your computer, then you publish again:

1. Change `index.html` or `style.css`, save.
2. Check it locally with `file:///`.
3. Drop the folder onto Vercel again — or, if the project is claimed and signed in, open the project in the Vercel dashboard and drop the folder onto it.

This manual repeat-the-upload loop is exactly the annoyance Lesson 7 removes.

---

## 5. Lesson 5 — Claim it and make an account

Do this with an adult if you are under 16 (Vercel's rule) — see Section 0.

### 5.1 Sign up

1. Go to `vercel.com/signup`.
2. Choose a sign-in method. **"Continue with GitHub"** is the best option if you plan to do Lesson 7, because it means one identity instead of two. Email works fine otherwise.
3. Follow the prompts.
4. When asked about a **team**: a team is just the account that owns projects. Use your own name or a nickname. Every account gets a free personal team.
5. Stay on the **Hobby** plan. It is free. Do not enter payment details.

### 5.2 What Hobby includes (enough for years)

- Unlimited deployments.
- Automatic HTTPS on every project.
- A free `*.vercel.app` address per project.
- Preview deployments for every branch (Lesson 7).
- 10 GB of deployment storage.
- Generous monthly traffic — far more than a learning site can use.

**Hobby is for personal, non-commercial use.** Learning, a portfolio, a school project: fine. A shop that takes money, or client work: not allowed on Hobby.

### 5.3 The dashboard, briefly

When you sign in you land on a dashboard. Four things matter:

| Area | What it is |
|---|---|
| **Projects** | One project = one website. Yours is here. |
| **Project → Deployments** | Every version you ever published, newest first. Each has a URL. |
| **Project → Domains** | The addresses that point at this project. |
| **Project → Settings** | Build settings, Git connection, project name, deletion. |

Click into a deployment and you can see its **logs** — the record of what Vercel did while building it. When something fails, the answer is almost always in there.

---

## 6. Lesson 6 — Deploy from the dashboard

Now that you have an account, deploying works slightly differently: you choose the team and the project name, and the result is a permanent project.

### 6.1 Deploy

1. Go to `vercel.com/drop` while signed in.
2. Drop your `my-website` folder.
3. Choose the **team** (your personal one).
4. Enter a **project name**. This becomes part of your address: name it `my-website` and your site lives at `https://my-website.vercel.app`.
   - Lowercase, letters, numbers and hyphens only.
   - If the name is already taken by someone else, Vercel picks a similar one or adds a suffix.
5. Click **Deploy**.

### 6.2 Choosing your homepage

If your folder has `index.html` at the top level, Vercel uses it automatically and you are done.

If it does not — say you have `home.html` and `about.html` but no `index.html` — Vercel asks which page should load at the root (`/`). Pick one from the **Root (/)** menu. If you pick "No root page", the root address returns a 404 even though every individual file still works.

### 6.3 Renaming the project

Project → **Settings → General → Project Name**. Renaming also changes the `.vercel.app` address, so any link you already shared stops working. Rename early, before you send the link to anyone.

### 6.4 A custom domain (later, optional)

Free `*.vercel.app` addresses are fine while learning. When you want something like `ali.dev`, buy the domain from any registrar, then:

1. Project → **Settings → Domains → Add**.
2. Type the domain, follow the DNS instructions Vercel shows (an `A` record, or a `CNAME` to `cname.vercel-dns.com`).
3. Wait for verification. HTTPS is issued automatically once DNS points at Vercel.

---

## 7. Lesson 7 — The professional way: GitHub + auto-deploy

Lesson 4 was publishing by hand. This lesson makes publishing a side effect of saving your work. It is how real teams ship, and after this you are not "someone who uploaded a folder" — you are someone who deploys.

### 7.1 Why bother

- Every change you commit is saved forever. You can go back and see what you wrote last Tuesday, or undo a mistake that broke the page.
- You write code, save, commit, push — and the live site updates in about 30 seconds, with no dragging of folders.
- Every branch gets its own preview URL, so you can try something risky without touching the real site.
- Your code exists in two places. Losing your laptop does not lose your work.

### 7.2 Create a GitHub account

`github.com` → **Sign up**. You must be 13 or older; if you are younger, use a parent's account with them present. Use a real email address you can check — you need it to verify.

### 7.3 Install GitHub Desktop

You *can* do this entirely in a terminal. For a first project, **GitHub Desktop** (`desktop.github.com`) is better, because you can see what is happening instead of typing commands you do not understand yet.

Install it, sign in with the GitHub account, and set your name and email when it asks — that name is attached to every change you make.

### 7.4 Put your site in a repository

A **repository** (repo) is a project folder that Git tracks.

1. Open GitHub Desktop → **File → New Repository…**
2. **Name:** `my-website`
3. **Local path:** choose `Documents` (or anywhere outside OneDrive, which sometimes fights with Git).
4. Leave "Initialize with README" **checked**.
5. **Create Repository**.

You now have an empty repo folder. Copy your `index.html`, `style.css` and `images` folder into it.

6. GitHub Desktop shows the new files on the left under **Changes**.
7. Bottom left, in the **Summary** box, type: `Add my first website`.
8. Click **Commit to main**.
9. Click **Publish repository** at the top.
10. Leave **Keep this code private** checked if you prefer — Vercel can still deploy a private repo. Uncheck it if you want others to read your code.

Your code is now on GitHub.

### 7.5 Connect the repo to Vercel

1. In Vercel, **Add New… → Project**.
2. Under "Import Git Repository", find `my-website` → **Import**.
   - First time only: Vercel asks for permission to read your GitHub repos. Approve it. You can limit it to just this repo.
3. **Configure Project** screen:
   - **Framework Preset:** `Other`. Your site is plain HTML — there is nothing to build.
   - **Root Directory:** leave as `./`.
   - **Build Command:** leave empty.
   - **Output Directory:** leave empty (Vercel serves the folder as-is).
4. **Deploy**.

After about 20 seconds you get a production URL. That URL now updates itself every time you push to the `main` branch.

### 7.6 The loop you will use forever

From now on, this is the whole job:

1. Edit a file in VS Code. Save.
2. Check it locally via `file:///`.
3. GitHub Desktop → the changed file appears under **Changes**.
4. Write a short summary, e.g. `Change the heading colour`, and click **Commit to main**.
5. Click **Push origin**.
6. Open Vercel → your project → **Deployments**. A new deployment appears with status **Building**, then **Ready**.
7. Reload your live URL. Press `Ctrl+Shift+R` to bypass the browser cache if you do not see the change.

**Write a real summary every time.** "Fix broken image path" tells future-you what happened. "update" tells nobody anything.

### 7.7 Production and previews

This is the concept that makes Vercel worth using:

- **`main` branch = production.** Push to `main` and the main address updates. This is the version you show people.
- **Any other branch = preview.** Push a branch, and Vercel builds it at a separate URL recorded on that deployment. Nothing you do there touches the live site until you merge.

So the safe way to try something big:

1. GitHub Desktop → **Branch → New Branch**, call it `new-design`, based on `main`.
2. Make your changes, commit, **Publish branch**.
3. Vercel builds a preview URL. Open it. Show it to someone.
4. Happy? GitHub Desktop → **Branch → Merge into current branch** (or open a Pull Request on GitHub and merge it).
5. `main` updates, production updates.

You can change which branch is production: Project → **Settings → Git → Production Branch**.

### 7.8 Undo a bad deploy

Deployments are not overwritten; they pile up. If a change breaks the site:

1. Project → **Deployments**.
2. Find the last deployment that worked.
3. Its `⋯` menu → **Promote to Production** (or **Redeploy**).

The old version is live again in seconds, while you fix the code properly.

### 7.9 The command-line version (when you are ready)

Same thing, typed instead of clicked. Install **Git for Windows** (`git-scm.com`), then in the project folder:

```bash
git init
git add .
git commit -m "Add my first website"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/my-website.git
git push -u origin main
```

Day to day:

```bash
git status                  # what changed?
git add .                   # stage everything
git commit -m "message"     # save a snapshot
git push                    # send it to GitHub, Vercel deploys
```

Learn these four and you can work on any codebase in the world.

---

## 8. Lesson 8 — More pages, and polish

### 8.1 A second page

Create `about.html`. It needs the same skeleton as `index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>About me</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>

  <nav>
    <a href="index.html">Home</a>
    <a href="about.html">About</a>
  </nav>

  <h1>About me</h1>
  <p>I am learning to build websites. This page is the second one I published.</p>

</body>
</html>
```

Add the same `<nav>` block to `index.html` so the two pages link to each other.

Notice the link is `href="about.html"`, not `href="C:\Users\...\about.html"`. **Always use relative paths inside your own site.** Absolute local paths work on your laptop and break the moment they are deployed.

Style the nav:

```css
nav {
  display: flex;
  gap: 20px;
  padding-bottom: 24px;
  border-bottom: 1px solid #d7dde3;
}

nav a {
  text-decoration: none;
  font-weight: 600;
}
```

### 8.2 A folder for images

Keep images in `images/` and reference them as `images/name.svg`. Lowercase, no spaces — see Lesson 1.7 for why.

### 8.3 Make it work on a phone

The line that does this is already in your `<head>`:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

Without it, phones render your page as if the screen were 980px wide and everything looks tiny. With it, the page uses the real screen width.

To check: open your live URL on a phone, or in the desktop browser press `F12` → click the phone/tablet icon (device toolbar) → choose a phone.

Because you used `max-width` and `rem` instead of fixed pixel widths, it mostly works already. For anything that does not, media queries:

```css
@media (max-width: 600px) {
  h1 { font-size: 1.8rem; }
  body { padding: 24px 16px 60px; }
}
```

Everything inside those braces applies only when the screen is 600px wide or narrower.

### 8.4 A favicon

The little icon in the browser tab. Put `favicon.ico` (or `favicon.svg`) in the top folder of your site and add:

```html
<link rel="icon" href="favicon.svg" type="image/svg+xml">
```

### 8.5 Your own 404 page

Create a file named exactly `404.html` in the top folder. Vercel serves it automatically when someone hits an address that does not exist. Make it friendly and include a link home — a real site does not leave visitors on a dead end.

### 8.6 Before you call it finished

Tick every line. These are the checks that catch 90% of "why is my site broken" problems.

| Check | Done |
|---|---|
| `index.html`, `style.css`, `images/` and any other pages are all in the top folder of the repo | ☐ |
| Every image loads on the live site, not just locally | ☐ |
| Every link works on the live site | ☐ |
| Looks right at phone width | ☐ |
| No personal details you would not put on a public poster | ☐ |
| `404.html` exists | ☐ |
| Read your own page out loud — fix the typos, people judge sites by them | ☐ |

---

## 9. Troubleshooting

| What you see | What it means | Fix |
|---|---|---|
| **404: NOT_FOUND** at your `.vercel.app` address | Vercel is serving the project, but no `index.html` at the root it serves. | Your `index.html` is one folder too deep. Check the repo root has `index.html` directly, not `my-website/index.html`. Or set the root page in project settings. |
| Blank white page | Usually a broken stylesheet link, or HTML that was never saved. | Press `F12` → **Console** and **Network** tabs. Red errors tell you which file failed. |
| The page has no styling, but text is there | `style.css` not found. | The `<link>` says `style.css`, so the file must be exactly `style.css` in the same folder, lowercase. |
| Images broken on the live site but fine locally | Path case or spaces. Linux is case-sensitive. | Rename to all lowercase, no spaces, and update the `src`. |
| My old version still shows | Browser cache, or you are looking at the wrong deployment | `Ctrl+Shift+R`. Then check Vercel → Deployments: is the newest one **Ready** and labelled **Production**? |
| **Deployment failed** | Build error. For plain HTML this usually means a misconfigured build command. | Open the deployment → **Building** logs. For static HTML: Framework Preset `Other`, Build Command empty. |
| "This deployment has expired" | A no-account drop whose countdown ended. | Nothing is lost. Drop the folder again, or use the Git-connected project from Lesson 7, which never expires. |
| Page shows raw HTML code | Saved as `.txt`, or served with the wrong type. | Rename to `.html` with file extensions visible. |
| Site loads at `/index.html` but not at `/` | No root page selected for a folder without `index.html`. | Rename the file you want to `index.html`, or pick the root page in project settings. |
| Link shared with a friend is dead | You renamed the project. | Renaming changes the `.vercel.app` address. Share the new one, or attach a custom domain so it never changes again. |
| Push does nothing on the live site | The Vercel project is not connected to that repo, or you pushed to a different branch. | Project → Settings → Git: check the repository and production branch. |

**The habit that solves most of these:** open the browser console (`F12`) and read the red lines. It names the file and the line number. That is not cheating — it is the job.

---

## 10. Safety and good habits

Publishing puts your work where strangers can see it. Keep these habits:

1. **No personal information.** No address, phone, school, parents' names, or photos that show your street or a school uniform. First name or nickname is plenty.
2. **No secrets in your files.** Anyone can read the source. A password or key baked into a page is a published password.
3. **Do not share the claim link.** It transfers ownership of the project to whoever opens it.
4. **Do not share your account login**, and turn on two-factor authentication on GitHub and Vercel once you are set up.
5. **Hobby plan is non-commercial.** Learning and portfolios: yes. Selling things: no.
6. **Commit often, in small steps.** "Fixed the nav" five times beats "big update" once. You will thank yourself the first time something breaks.
7. **Read the terms once.** Ten minutes at `vercel.com/legal/terms` tells you what the free plan really allows, and that is more than most adults know.

---

## 11. Challenges

Each one is publishable, and each teaches one new thing. Do them in order.

1. **Colour page.** Make a page listing five colours with their hex codes, each word coloured in that exact colour.
2. **Recipe card.** One recipe: ingredients as a `<ul>`, steps as an `<ol>`, a photo, and a `.card` style.
3. **Two-page site.** `index.html` and `about.html`, with a nav that works both ways.
4. **Link wall.** Ten links to sites you actually use, each opening in a new tab, with one sentence saying why.
5. **Table.** A comparison table (three games, four columns) using `<table>`, `<tr>`, `<th>`, `<td>`.
6. **First Git project.** Rebuild your site from scratch and publish it through the GitHub + Vercel flow from Lesson 7, without using Drop.
7. **Preview branch.** Create a branch, change the colours completely, preview it, then merge it.
8. **Responsive layout.** Two cards side by side on a laptop that stack vertically on a phone, using `display: flex` and one media query.
9. **JavaScript.** Add a button that changes the page heading when clicked (`document.querySelector` and `addEventListener`).
10. **A real thing.** Build one page about a subject you actually care about, with five sections, a custom 404, a favicon, and your own domain if you have one. Send the link to someone.

When you can do #10 without following this guide, you have the skill.

---

## 12. Glossary

| Term | Meaning |
|---|---|
| **HTML** | The language that describes the structure of a page. |
| **CSS** | The language that describes how a page looks. |
| **Static site** | A site made of plain files (HTML/CSS/JS/images) served as-is. No server code runs. |
| **Deployment** | One published version of your site, with its own permanent URL. |
| **Production** | The deployment your main address points at right now. |
| **Preview** | A deployment built from a non-production branch, with its own URL. |
| **Project** | Vercel's name for one site. One project can have many deployments. |
| **Repository (repo)** | A folder whose entire history Git tracks. |
| **Commit** | A saved snapshot with a message. |
| **Push** | Sending your commits to GitHub. |
| **Branch** | A parallel line of work. `main` is the normal one. |
| **Merge** | Combining a branch back into another. |
| **Root (`/`)** | The address's default path — what you get when you open the bare domain. |
| **404** | "That address does not exist." |
| **CLI** | Command-line interface. Typing commands instead of clicking. |

---

<div class="page-break"></div>

## 13. Progress checklist

Print this, tick as you go.

| # | Task | Done |
|---|---|---|
| 1 | VS Code installed, `my-website` folder open in it | ☐ |
| 2 | `index.html` created, page opens via `file:///` | ☐ |
| 3 | Text, headings, list and link on the page | ☐ |
| 4 | `style.css` linked and visibly changing the page | ☐ |
| 5 | Site published with no account, opened on a phone | ☐ |
| 6 | Project claimed, Vercel account created | ☐ |
| 7 | Deployed from the dashboard with a project name | ☐ |
| 8 | GitHub account created, GitHub Desktop installed | ☐ |
| 9 | Repo created and pushed to GitHub | ☐ |
| 10 | Repo imported to Vercel, production URL live | ☐ |
| 11 | One edit published by commit + push, no dragging | ☐ |
| 12 | A preview branch created and merged | ☐ |
| 13 | Second page with working nav | ☐ |
| 14 | Loads correctly at phone width | ☐ |
| 15 | `404.html` and favicon added | ☐ |

---

## Appendix A — The starter files

### `index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>My First Website</title>
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="images/dog.svg" type="image/svg+xml">
</head>
<body>

  <nav>
    <a href="index.html">Home</a>
    <a href="about.html">About</a>
  </nav>

  <h1>Hello, I'm learning to code</h1>

  <p>
    This is my first website. I built it myself, and it is running on the
    internet, not just on my laptop.
  </p>

  <img src="images/dog.svg" alt="A cartoon dog" width="160">

  <h2>Things I am learning</h2>
  <ul>
    <li>HTML — the structure of a page</li>
    <li>CSS — how a page looks</li>
    <li>Git — how to save and track changes</li>
    <li>Vercel — how to publish a page</li>
  </ul>

  <div class="card">
    <h2>My first project</h2>
    <p>I made this page and put it on the internet with my own hands.</p>
  </div>

  <p>
    My favourite website is
    <a href="https://developer.mozilla.org" target="_blank">MDN Web Docs</a>,
    because it explains everything.
  </p>

</body>
</html>
```

### `style.css`

```css
body {
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  background-color: #f4f6f8;
  color: #1b1f24;
  max-width: 720px;
  margin: 0 auto;
  padding: 40px 24px 80px;
  line-height: 1.65;
}

nav {
  display: flex;
  gap: 20px;
  padding-bottom: 24px;
  border-bottom: 1px solid #d7dde3;
}

nav a {
  text-decoration: none;
  font-weight: 600;
}

h1 {
  font-size: 2.4rem;
  line-height: 1.15;
  margin-bottom: 0.25em;
}

h2 {
  margin-top: 2.2em;
  padding-bottom: 0.3em;
  border-bottom: 2px solid #d7dde3;
}

p, li {
  font-size: 1.05rem;
}

a {
  color: #0b63ce;
}

img {
  border-radius: 12px;
  margin: 16px 0;
}

.card {
  background: white;
  border: 1px solid #d7dde3;
  border-radius: 12px;
  padding: 20px 24px;
  margin-top: 24px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
}

@media (max-width: 600px) {
  h1 { font-size: 1.8rem; }
  body { padding: 24px 16px 60px; }
}
```

### `about.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>About me</title>
  <link rel="stylesheet" href="style.css">
  <link rel="icon" href="images/dog.svg" type="image/svg+xml">
</head>
<body>

  <nav>
    <a href="index.html">Home</a>
    <a href="about.html">About</a>
  </nav>

  <h1>About me</h1>
  <p>I am learning to build websites. This is the second page I have published.</p>

</body>
</html>
```

---

## Appendix B — The command-line route (optional)

If you would rather type than click, or want to deploy without any account at all:

1. Install Node.js (`nodejs.org`, LTS version) and Git (`git-scm.com`).
2. Install the Vercel command line:

```bash
npm install -g vercel
```

3. From inside your website folder:

```bash
vercel deploy --temporary
```

That uploads the folder and prints a live URL plus a claim URL, with no login. Same countdown as Vercel Drop: claim it before it expires to keep it.

Once you have an account:

```bash
vercel login
vercel deploy          # preview deployment
vercel deploy --prod   # production
```

Useful commands:

```bash
vercel ls              # your deployments
vercel logs <url>      # logs for a deployment
vercel domains         # domains on the project
```

The CLI is faster than the dashboard once you know it — but the Git flow from Lesson 7 is still the one that gives you history, previews and a backup, so don't skip it just because the CLI is shinier.

---

## Appendix C — Where to look things up

| Need | Where |
|---|---|
| Any HTML tag or CSS property | `developer.mozilla.org` — the reference everyone uses |
| Git concepts, visual | `learngitbranching.js.org` |
| Vercel docs (Drop, Git, domains) | `vercel.com/docs` |
| Is this CSS supported in browsers? | `caniuse.com` |
| Free images you may use | `unsplash.com`, `pexels.com` (check the licence) |
| Practise without publishing | `codepen.io` |

Read the docs before asking. That habit is worth more than any single tag you will learn this month.
