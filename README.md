# Karthik S: portfolio

My portfolio as a Cloud and DevOps engineer.

**Live site:** https://karthik-1202.github.io

## How it is deployed

Every push to `main` runs the [Deploy portfolio](.github/workflows/deploy.yml) workflow in GitHub Actions:

1. **Check:** `scripts/check_site.py` fails the build if the page points to a missing image or section.
2. **Package:** only the site files are uploaded. The README and scripts stay out of the published site.
3. **Deploy:** the package is published to GitHub Pages. This job has only the permissions it needs, and no secrets are stored in the repository.

Pull requests run the check without deploying.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole site: content, styles and script |
| `photo.jpg` | Portrait |
| `badges/` | Certification badges from Credly |
| `scripts/check_site.py` | Link and file check used by the workflow |

## Run it locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.
