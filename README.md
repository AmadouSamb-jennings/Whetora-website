# Whetora blog builder
`pages.py` holds the service pages (list S) and blog articles (list G). `build.py` turns them into the live site's pages, the blog list, the home page cards, the footer links and the sitemap.

1. Clone `main` into one folder and this branch into another.
2. Add the article to G in `pages.py`. Copy the shape of an existing one and add `date='YYYY-MM-DD'`. Images: subcontractors, crm, voice, refurbishment, leads, reviews, content, custom, other.
3. Run `SITE=/path/to/main-clone python3 build.py`. It is safe to run twice.
4. After AJ approves: commit in the `main` clone and push to `main`. Netlify publishes it, using about 30 credits. Then push the new `pages.py` to this branch.

`extras/` is copied into the site by build.py. It holds the function that tells Bing and other IndexNow engines about new pages after each publish, and its public key file. Commit those files to main with the next approved article.


The full demo pages (/demos/subcontractors/ and /demos/refurbishment/) are written by build.py. Their apps are demos/core.js, sub.js, ref.js and demo.css in the site itself: leave those alone in the weekly blog run.
