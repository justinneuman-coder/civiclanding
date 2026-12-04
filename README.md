# Civic Landing

Source for [civiclanding.com](https://civiclanding.com): big infrastructure, local understanding. The Regional Record is a free, sourced, public record of data center proposals, local measures, host agreements, candidate sites, employer losses and power records across New England and New York.

## Layout

- `site/` is the published website. Cloudflare serves this folder as is. There is no build step.
- `tools/` holds the scripts that generated the town pages, the count fixes and the page tests. They are the scripts as run for version 20 and still carry local paths; they will be folded into one build.

## Deploying

Cloudflare Workers watches this repository. A push to `main` goes live. `wrangler.jsonc` tells Cloudflare to serve the `site/` folder as static files; the Worker is named `civiclanding-site`. No build command.

Changes that touch numbers go to a `preview` branch first. Cloudflare gives that branch its own preview address. Merge to `main` once it has been checked.

## Forms and the inbox

Every form on the site posts to `/api/submit`, handled by `worker/index.js`. Each submission is saved as one JSON file in the private repo `justinneuman-coder/civiclanding-inbox`, filed by type and month. Nothing is emailed. The Worker needs one secret, `INBOX_TOKEN`: a fine-grained GitHub token with Contents read and write on `civiclanding-inbox` only. Without it, forms answer "not connected yet" and save nothing.

There are no email addresses on the site. After running any page generator, run `tools/inbox_forms.py` again to turn new email links into links to the contact form.

## Count rules

These numbers appear on many pages and must agree.

- **Local measures adopted: 49.** Every adopted entry in the policy list, minus state-level actions. This is the figure for the homepage, Open Questions, the contents page, the door pages and The Power Line.
- **Moratorium clock: 51 rows.** The 49 local measures plus 2 state actions.
- **Power Line table: 51 rows, 49 counted.** Cromwell and Peru are shown for reference and not counted. 9 set a size line.
- **Data center proposals: 48.**
- **What Worked: 35 cases.** 7 confirmed, 19 operating with proof pending, 4 earlier precedents, 5 models from elsewhere.
- **Candidate sites: 110**, of which 50 have a line voltage or former plant size on record. Never "grid access."
- **Where are the watts: 2 of 81** closed sites have a public electrical record.
- **Town pages: 252.**

## Rules for public pages

Third person. Public officials and company officers may be named; private residents are not. Every fact carries a source. A developer's claim is labeled as a claim. Lost load is not spare capacity. Corrections are printed, not silently made.

## Corrections

info@civiclanding.com
