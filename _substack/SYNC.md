# Sync plan: Substack ↔ tomhsyu.com

**Substack is home. The site points to it.** Subscriptions, email delivery and comments happen on Substack, so every issue's full text lives there. tomhsyu.com gets a short post per issue (TLDR, opening paragraph, key chart) that links to the full post and to the subscribe page. This keeps the site current without splitting readers or search traffic between two copies of the same essay.

Why not a full repost: two full copies compete in search, and a reader who finishes the essay on the site has no reason to click through to subscribe. A full repost with a `canonical_url` pointing to Substack would fix the search side but not the subscription side. Revisit if the site ever becomes the main traffic source.

## Per-issue checklist (after the post goes live on Substack)

1. **Archive.** Copy `published.md`, `summary.md`, `publish-kit.md` and `charts/` into `_substack/NN-slug/`. Add a row to `_substack/README.md`.
2. **Key chart.** Copy the lead chart to `assets/images/substack/YYYY-MM-DD-<name>.png`.
3. **Site post.** Create `_posts/YYYY-MM-DD-<substack-slug>.md` from the Issue 1 post: same title, subtitle as `excerpt`, category `Field Notes`, `permalink: /field-notes/<substack-slug>/` (the category has a space, so without it the URL gets `%20`), TLDR, key chart, opening paragraph, then the "Read the full post" button and `{% include substack-subscribe.html %}`. Use the publish date on Substack. In front matter, set `tags:` to the post's Substack tags, exactly, and `header: og_image: /assets/images/substack/<key chart>.png` so shared links show the chart.
4. **Index.** Add a line under "Field Notes" in `_pages/flaneur.md` (newest first) with a Post button and a Substack button.
5. **Check.** `bundle exec jekyll serve`, open the post and /flaneur/, click both links.
6. **Share.** LinkedIn post links to Substack, not to the site.

Unpublished drafts never go in this repo (it is public).

## Consolidating the other outlets (recommended, not done)

- **policylearning.ai:** freeze it. No new posts; leave it up. It has never published a post, so there is nothing to redirect yet.
- **Buttondown:** close it. It has no subscribers to migrate and has never sent an issue. Its only signup form is on policylearning.ai, so remove or repoint that form first.
- **tomhsyu.com sidebar bio** still says "Economist at Amazon Web Services". Update it when convenient.

## Subscribe links

Every subscribe link points to the Substack homepage, `https://tomhsyu.substack.com/`. New visitors get Substack's welcome screen, which nudges them to subscribe and lets them continue to the site. Never link `/subscribe` (plan picker, reads like a paywall) or use the email embed. The `{% include substack-subscribe.html %}` box is a button to the homepage.
