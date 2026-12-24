# Mirroring the TaxDollarWatch Website

The full static website published at **https://taxdollarwatch.com** is open source under the **MIT License** (see [`LICENSE`](./LICENSE)). Anyone may copy, mirror, re-host, and share it, for example to keep the playbook available if the main domain is ever offline.

You can build a complete, deployable copy and put it online in **under a minute**. No accounts with TaxDollarWatch are needed, and the build uses only Python 3 (standard library, no packages to install).

## 1. Get the repository

```bash
git clone https://github.com/TaxDollarWatch/local-gov-audit-kit.git
cd local-gov-audit-kit
```

(Or download the repository as a ZIP from GitHub and unzip it.)

## 2. Build the mirror (1 command)

```bash
python3 scripts/build_site_mirror.py
```

This creates a `mirror-dist/` folder containing the complete website:

| Path in `mirror-dist/` | What it is |
|---|---|
| `index.html`, `404.html`, `assets/`, `og.jpg`, favicons | The website pages, styles, scripts, and images (from [`site/`](./site)) |
| `ai/index.html`, `ai.txt`, `llms.txt` | Plain, AI-friendly versions of the playbook |
| `human-templates/`, `methodology/`, `version.json` | Templates, methodology, and version info |
| `robots.txt`, `sitemap.xml`, `_redirects` | Search-engine and hosting helper files |
| `kit/` + `kit/manifest.json` | Plain copies of the 24 kit files, plus a manifest with the SHA-256 hash and size of every kit file and of the `.zip` |
| `downloads/local-gov-audit-kit.zip` | A freshly built, deterministic download of the kit |
| `.nojekyll` | Tells GitHub Pages to serve every file as-is |

Use `--output /some/folder` to write somewhere else. Running the build twice on the same kit files produces a byte-identical `.zip`.

To preview locally:

```bash
python3 -m http.server 8000 --directory mirror-dist
# then open http://localhost:8000/
```

## 3. Deploy it (pick one host)

### GitHub Pages
1. Click **Fork** on this repository (top right of the GitHub page).
2. Build the mirror as above, then publish `mirror-dist/` to a `gh-pages` branch of your fork:
   ```bash
   cd mirror-dist
   git init -b gh-pages
   git add -A
   git commit -m "Mirror site"
   git remote add origin https://github.com/<your-username>/local-gov-audit-kit.git
   git push -f origin gh-pages
   cd ..
   ```
3. In your fork, open **Settings → Pages**, set **Source** to *Deploy from a branch*, choose branch `gh-pages` and folder `/ (root)`, and click **Save**.
4. After a minute your mirror is live at `https://<your-username>.github.io/local-gov-audit-kit/`.

Note: the pages use root-relative links (for example `/assets/...` and `/ai/`). Those work on a custom domain or on a user site (`https://<your-username>.github.io/`), but on a project path such as `/<your-username>.github.io/local-gov-audit-kit/` some links and assets will point to the wrong place. For GitHub Pages, the simplest fix is to use a custom domain, or to publish from a repository named `<your-username>.github.io`.

### Cloudflare Pages
- **Command line:**
  ```bash
  npx wrangler pages deploy mirror-dist --project-name taxdollarwatch-mirror
  ```
  (Log in with `npx wrangler login` the first time.)
- **Dashboard:** open **Workers & Pages → Create → Pages → Upload assets**, then drag and drop the `mirror-dist/` folder.

### Netlify
- **Drag and drop:** open https://app.netlify.com/drop and drop the `mirror-dist/` folder onto the page.
- **Command line:**
  ```bash
  npx netlify-cli deploy --prod --dir=mirror-dist
  ```

### IPFS
- **From the folder** (with a local IPFS node, [Kubo](https://docs.ipfs.tech/install/command-line/)):
  ```bash
  ipfs add -r --cid-version=1 mirror-dist/
  ```
  The last CID printed is the root of the site. Open it at `https://<gateway>/ipfs/<CID>/`.
- **From a CAR file** (a single portable archive of the same content):
  ```bash
  npx ipfs-car pack mirror-dist --output taxdollarwatch-site.car
  npx ipfs-car roots taxdollarwatch-site.car     # shows the root CID
  ipfs dag import taxdollarwatch-site.car        # import into your node, then pin it
  ```

## 4. Hosting on your own domain

The mirror keeps a few references to the original domain. If you host on a different custom domain, update them so search engines index *your* copy correctly:

- `sitemap.xml`: change `https://taxdollarwatch.com/...` to your domain.
- `robots.txt`: change the `Sitemap:` line to your domain.
- `index.html`, `ai/index.html`, and `404.html`: update any `canonical`, `og:url`, or `og:image` tags that point to `https://taxdollarwatch.com`.
- `version.json`, `ai.txt`, and `llms.txt`: optional; these link back to the original site and repository.

Links to the GitHub repository can stay as they are.

## 5. License

Keep the MIT License notice with your copy: include [`LICENSE`](./LICENSE) (it is also inside `kit/LICENSE` and the downloadable `.zip`). The MIT License lets you use, copy, modify, and redistribute the site and kit, as long as the copyright notice and permission notice are included.
